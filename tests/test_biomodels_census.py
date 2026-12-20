"""tools/biomodels_census.py: what it counts in an SBML document, how it lists the
curated ids, and what it writes. No network: BioModels is stood in for."""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import sys
import time
import zipfile

import pytest
from conftest import REPO

pytest.importorskip("libsbml")

_spec = importlib.util.spec_from_file_location("biomodels_census",
                                               REPO / "tools" / "biomodels_census.py")
census_tool = importlib.util.module_from_spec(_spec)
sys.modules["biomodels_census"] = census_tool
_spec.loader.exec_module(census_tool)


def _sbml(body: str = "", *, ns: str = "", attrs: str = "", level: str = "2",
          version: str = "4") -> str:
    """A small model: one compartment, species A and B, and ``body`` inside <model>."""
    base = f"http://www.sbml.org/sbml/level{level}/version{version}"
    if level == "3":
        base = f"http://www.sbml.org/sbml/level3/version{version}/core"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="{base}" level="{level}" version="{version}" {ns} {attrs}>
  <model id="m">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="A" compartment="c" initialAmount="1" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
      <species id="B" compartment="c" initialAmount="0" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters><parameter id="k" value="1" constant="true"/></listOfParameters>
    {body}
  </model>
</sbml>"""


MATH = 'xmlns="http://www.w3.org/1998/Math/MathML"'
DELAY = "http://www.sbml.org/sbml/symbols/delay"


def _reaction(math: str, fast: bool = False) -> str:
    return f"""<listOfReactions>
      <reaction id="r" reversible="false" fast="{'true' if fast else 'false'}">
        <listOfReactants><speciesReference species="A" stoichiometry="1"/></listOfReactants>
        <listOfProducts><speciesReference species="B" stoichiometry="1"/></listOfProducts>
        <kineticLaw><math {MATH}>{math}</math></kineticLaw>
      </reaction>
    </listOfReactions>"""


def _delay(lag: str) -> str:
    return (f"<apply><times/><ci>k</ci><apply><csymbol encoding='text' definitionURL='{DELAY}'>"
            f"delay</csymbol><ci>A</ci>{lag}</apply></apply>")


PLAIN = "<apply><times/><ci>k</ci><ci>A</ci></apply>"


def test_a_plain_model_uses_nothing_left_out():
    record = census_tool.scan(_sbml(_reaction(PLAIN)))
    assert not census_tool.uses_left_out(record)
    assert record == {"delay": False, "algebraic": False, "fast": False,
                      "required_packages": [], "events": False, "event_delay": False}


def test_a_delay_counts_but_a_zero_delay_does_not():
    assert census_tool.scan(_sbml(_reaction(_delay("<cn>2</cn>"))))["delay"]
    # delay(x, 0) is x itself, which BNGsim reads.
    assert not census_tool.scan(_sbml(_reaction(_delay("<cn>0</cn>"))))["delay"]
    # A lag that is not a number literal counts, whatever its value.
    assert census_tool.scan(_sbml(_reaction(_delay("<ci>k</ci>"))))["delay"]


def test_an_algebraic_rule_and_a_fast_reaction_count():
    rule = f"<listOfRules><algebraicRule><math {MATH}><apply><minus/><ci>A</ci>" \
           f"<ci>B</ci></apply></math></algebraicRule></listOfRules>"
    assert census_tool.scan(_sbml(rule))["algebraic"]
    assert census_tool.scan(_sbml(_reaction(PLAIN, fast=True)))["fast"]


def test_a_required_package_counts_except_comp():
    qual = 'xmlns:qual="http://www.sbml.org/sbml/level3/version1/qual/version1"'
    text = _sbml(ns=qual, attrs='qual:required="true"', level="3", version="1")
    assert census_tool.scan(text)["required_packages"] == ["qual"]
    comp = 'xmlns:comp="http://www.sbml.org/sbml/level3/version1/comp/version1"'
    text = _sbml(ns=comp, attrs='comp:required="true"', level="3", version="1")
    assert census_tool.scan(text)["required_packages"] == []
    layout = 'xmlns:layout="http://www.sbml.org/sbml/level3/version1/layout/version1"'
    text = _sbml(ns=layout, attrs='layout:required="false"', level="3", version="1")
    assert census_tool.scan(text)["required_packages"] == []


def test_a_delayed_event_is_recorded_but_not_left_out():
    event = f"""<listOfEvents><event id="e">
      <trigger><math {MATH}><apply><gt/><csymbol encoding="text"
        definitionURL="http://www.sbml.org/sbml/symbols/time">t</csymbol><cn>1</cn></apply></math></trigger>
      <delay><math {MATH}><cn>2</cn></math></delay>
      <listOfEventAssignments><eventAssignment variable="A"><math {MATH}><cn>0</cn></math>
      </eventAssignment></listOfEventAssignments></event></listOfEvents>"""
    record = census_tool.scan(_sbml(event))
    assert record["events"] and record["event_delay"]
    assert not census_tool.uses_left_out(record)


def test_an_omex_is_opened_and_a_file_that_is_not_sbml_gives_nothing():
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("manifest.xml", "<omexManifest/>")
        z.writestr("model.xml", _sbml(_reaction(PLAIN, fast=True)))
        z.writestr("model.mat", b"\x00\x01")
    texts = census_tool.sbml_documents("m.omex", buf.getvalue())
    assert len(texts) == 1 and census_tool.scan(texts[0])["fast"]
    assert census_tool.sbml_documents("m.omex", b"not a zip") == []
    assert census_tool.sbml_documents("m.xml", b"<cellml/>") == []
    # The <sbml> element after a long preamble is still found.
    long = "<!-- " + "x" * 10_000 + " -->\n" + _sbml()
    assert census_tool.sbml_documents("m.xml", long.encode()) != []


def test_listing_skips_missing_ids_keeps_unreachable_ones_and_stops_at_the_count():
    answers = {1: 200, 2: 404, 3: None, 4: 200, 5: 200}
    asked = []

    def lookup(mid):
        n = int(mid[5:])
        asked.append(n)
        status = answers.get(n, 404)
        return status, ({"main": [{"name": f"{mid}.xml"}]} if status == 200 else None)

    listed = census_tool.list_curated(3, 50, lookup)
    assert list(listed) == ["BIOMD0000000001", "BIOMD0000000003", "BIOMD0000000004"]
    assert listed["BIOMD0000000003"]["status"] is None
    assert asked == [1, 2, 3, 4, 3, 3]  # stops once three are listed, then asks 3 twice more
    assert len(census_tool.list_curated(99, 50, lookup)) == 4  # ... or at max_id


def test_listing_with_concurrent_lookups_keeps_id_order_and_reports_progress():
    # Lookups that finish in reverse order must still list in id order, stop at the
    # same entry, and report each block.
    present = {2, 5, 6, 9, 13, 20, 21, 33}

    def lookup(mid):
        n = int(mid[5:])
        time.sleep((40 - n) * 0.0005)
        status = 200 if n in present else 404
        return status, ({"main": []} if status == 200 else None)

    serial = census_tool.list_curated(6, 50, lookup)
    blocks = []
    concurrent = census_tool.list_curated(6, 50, lookup, workers=4,
                                          progress=lambda last, n: blocks.append((last, n)))
    assert list(concurrent) == list(serial) == [f"BIOMD{n:010d}" for n in (2, 5, 6, 9, 13, 20)]
    assert blocks == [(16, 5)]  # one full block of 16 ids, then the stop inside the next


def test_listing_asks_again_for_an_id_that_did_not_answer():
    calls = {}

    def lookup(mid):
        n = int(mid[5:])
        calls[n] = calls.get(n, 0) + 1
        if n == 2 and calls[n] == 1:
            return None, None  # no answer the first time
        return (200, {"main": []}) if n <= 3 else (404, None)

    listed = census_tool.list_curated(3, 10, lookup)
    assert [e["status"] for e in listed.values()] == [200, 200, 200]
    assert calls[2] == 2


def test_fetch_checks_the_sha256_and_reuses_a_matching_cached_file(tmp_path):
    data = _sbml().encode()
    good = hashlib.sha256(data).hexdigest()
    calls = []

    def get(url):
        calls.append(url)
        return 200, data

    main = [{"name": "m.xml", "sha256sum": good}, {"name": "m.cellml"}]
    got, failed = census_tool.fetch("BIOMD0000000001", main, tmp_path, get)
    assert [n for n, _ in got] == ["m.xml"] and failed == [] and len(calls) == 1
    got, failed = census_tool.fetch("BIOMD0000000001", main, tmp_path, get)
    assert len(calls) == 1  # from the cache
    bad = [{"name": "n.xml", "sha256sum": "0" * 64}]
    got, failed = census_tool.fetch("BIOMD0000000002", bad, tmp_path, get)
    assert got == [] and failed == ["n.xml"]


def test_the_census_counts_and_writes(tmp_path):
    files = {
        "BIOMD0000000001": _sbml(_reaction(_delay("<cn>2</cn>"))),
        "BIOMD0000000002": _sbml(_reaction(PLAIN, fast=True)),
        "BIOMD0000000004": _sbml(_reaction(PLAIN)),
    }
    listed = {mid: {"status": 200, "main": [{"name": f"{mid}.xml"}]} for mid in files}
    listed["BIOMD0000000005"] = {"status": 200, "main": [{"name": "model.cellml"}]}
    listed["BIOMD0000000006"] = {"status": None, "main": []}

    def files_of(mid, main):
        if mid in files:
            return [(main[0]["name"], files[mid].encode())], []
        return [], []

    rows, counts = census_tool.census(listed, files_of)
    assert counts["sbml"] == 3 and counts["listed"] == 5
    assert counts["delay"] == ["BIOMD0000000001"] and counts["fast"] == ["BIOMD0000000002"]
    assert counts["left_out"] == ["BIOMD0000000001", "BIOMD0000000002"]
    assert counts["no_sbml"] == ["BIOMD0000000005"]
    assert counts["unreachable"] == ["BIOMD0000000006"]
    folder = census_tool.write(tmp_path, "2026-12-20", 6, rows, counts)
    summary = json.loads((folder / "summary.json").read_text())
    assert summary["curated_reported_by_biomodels"] == 6
    text = (folder / "README.md").read_text()
    assert "| **any of these** | 2 | 66.7% |" in text
    assert (folder / "models.csv").read_text().count("\n") == 6  # header + 5 rows
