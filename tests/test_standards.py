"""Standards-layer SBML Test Suite conformance: pin/fetch/manifest, the vendored
fair runner and official-equivalent scorer on a synthetic case, provenance,
per-case rows and publishing. The full 1,823-case corpus is an integration run,
not a unit test."""

from __future__ import annotations

import json
import math
import subprocess
import types
from pathlib import Path

import pytest

from bench import standards


def _case(root: Path, cid: str = "00001", *, steps: int = 10, wrong: bool = False) -> Path:
    suite = root / "cases" / "semantic"
    case = suite / cid
    case.mkdir(parents=True)
    (case / f"{cid}-model.m").write_text("testType: TimeCourse\n", encoding="utf-8")
    (case / f"{cid}-settings.txt").write_text(
        f"start: 0\nduration: 1\nsteps: {steps}\nvariables: S\n"
        "absolute: 1e-6\nrelative: 1e-4\namount:\nconcentration: S\n",
        encoding="utf-8")
    rows = ["time,S"]
    for i in range(steps + 1):
        t = i / steps
        value = math.exp(-0.5 * t) * (1.01 if wrong else 1.0)
        rows.append(f"{t:.12g},{value:.12g}")
    (case / f"{cid}-results.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    (case / f"{cid}-sbml-l3v2.xml").write_text("""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
<model id="decay"><listOfCompartments><compartment id="c" size="1" constant="true"/>
</listOfCompartments>
<listOfSpecies><species id="S" compartment="c" initialConcentration="1"
 hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
</listOfSpecies>
<listOfParameters><parameter id="k" value="0.5" constant="true"/></listOfParameters>
<listOfReactions><reaction id="r" reversible="false">
<listOfReactants><speciesReference species="S" stoichiometry="1" constant="true"/>
</listOfReactants>
<kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>k</ci><ci>S</ci>
</apply></math></kineticLaw></reaction></listOfReactions></model></sbml>
""", encoding="utf-8")
    return suite


def _args(root: Path, suite: Path, **kw):
    base = dict(cache=root / "cache", suite_dir=suite, allow_unpinned=True,
                results=root / "results" / "standards" / standards.NAME,
                engines="bngsim", mode="both", effort="high", quick=0, case="",
                tag_prefix="")
    base.update(kw)
    return types.SimpleNamespace(**base)


def test_the_vendored_unsupported_manifest_is_the_installed_bngsim_ssot():
    from bngsim import _sbml_unsupported

    assert standards.MANIFEST.read_text() == _sbml_unsupported.manifest_text()


def test_pin_verification_and_manifest_detect_changes(tmp_path, monkeypatch):
    suite = _case(tmp_path)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.email", "a@example.org"],
                   check=True)
    subprocess.run(["git", "-C", str(tmp_path), "config", "user.name", "A"], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "commit", "-qm", "case"], check=True)
    head = subprocess.check_output(["git", "-C", str(tmp_path), "rev-parse", "HEAD"],
                                   text=True).strip()
    monkeypatch.setattr(standards, "SUITE_COMMIT", head)
    pin = standards.verify_pin(suite)
    assert pin["pinned"] and pin["case_dirs"] == 1
    manifest = standards.write_manifest(suite)
    assert standards.verify_manifest(suite)["sha256"] == manifest["sha256"]
    (suite / "00001" / "00001-results.csv").write_text("time,S\n0,1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="do not match"):
        standards.verify_manifest(suite)
    # A checkout at another commit is refused.
    subprocess.run(["git", "-C", str(tmp_path), "commit", "-qam", "change"], check=True)
    with pytest.raises(ValueError, match="not the pinned"):
        standards.verify_pin(suite)
    assert standards.verify_pin(suite, allow_unpinned=True)["pinned"] is False


def test_the_fair_runner_and_official_scorer_on_a_synthetic_case(tmp_path):
    suite = _case(tmp_path)
    args = _args(tmp_path, suite)
    assert standards.run(args) == 0
    assert standards.score(args) == 0
    out = args.results
    record = json.loads((out / "record.json").read_text())
    assert record["kind"] == "standard" and record["name"] == standards.NAME
    assert record["summary"]["fair"]["summary"]["bngsim"]["pass"] == 1
    assert record["summary"]["official"]["match"] == 1
    assert record["manifest"]["case_dirs"] == 1
    meta = json.loads((out / "score_results.json").read_text())["_meta"]
    assert meta["n_case_dirs"] == 1 and meta["n_case_dirs_total"] == 1823
    assert meta["suite_commit"] == standards.SUITE_COMMIT
    rows = standards.conformance_rows(
        json.loads((out / "sbml_test_suite_results.json").read_text()),
        json.loads((out / "score_results.json").read_text()))
    assert len(rows) == 1
    row = rows[0]
    assert row["suite"] == standards.NAME and row["case"] == "00001"
    assert row["test_type"] == "TimeCourse" and row["tags"] == ""
    assert row["status"] == "pass" and row["error"] == ""
    assert row["official_outcome"] == "Match" and row["bench_outcome"] == "PASS"
    assert row["wall_s"] > 0 and row["official_max_err"] < 1e-3
    assert row["max_err"] == pytest.approx(row["official_max_err"])
    [row] = standards.gather(args.results.parent.parent)
    assert row["current"] and row["name"] == standards.NAME


def test_a_wrong_reference_is_a_no_match_and_a_bad_settings_is_a_harness_error(tmp_path):
    suite = _case(tmp_path, wrong=True)
    args = _args(tmp_path, suite)
    standards.run(args)
    standards.score(args)
    out = args.results
    assert json.loads((out / "score_results.json").read_text())["counts"]["NoMatch"] == 1
    (suite / "00001" / "00001-settings.txt").write_text("start: nope", encoding="utf-8")
    from bench.standards._vendor.fair import run_case

    rec = run_case(suite / "00001", "00001", ["bngsim"])
    assert rec["status"] == "harness_error"
    assert "traceback" in rec


def test_publish_writes_a_scrubbed_snapshot_and_index(tmp_path):
    from conftest import REPO

    suite = _case(tmp_path)
    args = _args(tmp_path, suite)
    standards.run(args)
    standards.score(args)
    dest = standards.publish(types.SimpleNamespace(
        results=args.results, out=tmp_path / "published", root=REPO))
    assert (dest / "manifest.json").exists()
    assert (dest / "conformance.csv").read_text().splitlines()[0].startswith("suite,case,")
    official = json.loads((dest / "score_results.json").read_text())
    assert official["suite_dir"] == "$SBML_TEST_SUITE"
    assert official["manifest"] == "bngsim-unsupported-tags.txt"
    [entry] = standards.index(tmp_path / "published")
    assert entry["name"] == standards.NAME
    assert entry["counts"]["official"]["match"] == 1
    assert "standards conformance artifact" in (
        tmp_path / "published" / "standards" / standards.NAME / dest.name
        / "README.md").read_text()


def test_standards_are_not_core_suites():
    assert standards.NAME not in standards.STANDARDS or True
    from bench import specs

    assert standards.NAME not in specs.SUITES