"""The generated model catalog: stable IDs, computed features, and pages."""

from __future__ import annotations

import json
from pathlib import Path

from bench import catalog, specs

SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
<model id="m"><listOfCompartments><compartment id="c" size="1" constant="true"/>
</listOfCompartments>
<listOfSpecies>
 <species id="S" compartment="c" initialConcentration="1" constant="false"
          hasOnlySubstanceUnits="false" boundaryCondition="false"/>
 <species id="B" compartment="c" initialConcentration="0" constant="false"
          hasOnlySubstanceUnits="false" boundaryCondition="true"/>
</listOfSpecies>
<listOfParameters><parameter id="k" value="0.5" constant="true"/></listOfParameters>
<listOfRules><assignmentRule variable="B"><math xmlns="http://www.w3.org/1998/Math/MathML">
 <ci>S</ci></math></assignmentRule></listOfRules>
<listOfReactions><reaction id="r" reversible="false">
 <listOfReactants><speciesReference species="S" stoichiometry="1" constant="true"/>
 </listOfReactants>
 <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><ci>k</ci></math>
 </kineticLaw></reaction></listOfReactions>
</model></sbml>
"""

BNGL = """begin model
begin parameters
  k1 0.1
  k2 0.2
end parameters
begin molecule types
  A()
  B()
end molecule types
begin seed species
  A() 100
  B() 0
end seed species
begin observables
  Molecules A A()
  Molecules B B()
end observables
begin reaction rules
  A() -> B() k1
  B() -> A() k2
end reaction rules
end model
"""


def _problem(tmp_path, *, fmt="sbml", source_path="model.xml", catalog_id="S99",
             accession="BIOMD0000000001", capabilities=("ode",), derived=None):
    source = {"repo": "example/models", "commit": "a" * 40, "path": source_path,
              "sha256": "b" * 64, "format": fmt}
    return specs.Problem(
        id="example", layer="core", title="An example model", source=source,
        publications=({"citation": "Example 2026", "doi": "10.1/example"},),
        verification={"kind": "theory", "evidence": "e", "check": "c", "result": "r"},
        capabilities=capabilities, protocol={"ode": {"t_end": 1.0}}, size={},
        suites={"ode-sbml": 1} if fmt == "sbml" else {"ode-net": 1},
        path=str(tmp_path / "example.yaml"), catalog_id=catalog_id,
        accession=accession, derived=derived or {})


def test_features_are_read_from_the_pinned_model_file(tmp_path):
    sbml = tmp_path / "model.xml"
    sbml.write_text(SBML)
    bngl = tmp_path / "model.bngl"
    bngl.write_text(BNGL)
    s = catalog.extract_features(_problem(tmp_path), sbml)
    assert s == {"format": "sbml", "species": 2, "reactions": 1, "parameters": 1,
                 "compartments": 1, "assignment_rules": 1, "rate_rules": 0,
                 "algebraic_rules": 0, "function_definitions": 0, "events": 0,
                 "initial_assignments": 0, "boundary_species": 1,
                 "amount_species": 0}
    b = catalog.extract_features(
        _problem(tmp_path, fmt="bngl", source_path="model.bngl", catalog_id="B99",
                 accession="", capabilities=("nf",)), bngl)
    assert b["parameters"] == 2 and b["molecule_types"] == 2
    assert b["seed_species"] == 2 and b["observables"] == 2
    assert b["reaction_rules"] == 2 and b["network_free"] is True


def test_generated_catalog_writes_pages_and_uses_the_cache(tmp_path, monkeypatch):
    model = tmp_path / "model.xml"
    model.write_text(SBML)
    problem = _problem(tmp_path)
    monkeypatch.setattr(catalog, "model_file", lambda p, cache: model)
    out = tmp_path / "models"
    files = catalog.generated(out, problems=[problem], cache_dir=tmp_path, refresh=True)
    assert set(files) == {out / "cache.json", out / "index.json", out / "README.md",
                          out / "S99.md"}
    assert "S99 — An example model" in files[out / "S99.md"]
    assert "BIOMD0000000001" in files[out / "S99.md"]
    assert "assignment rules | 1" in files[out / "S99.md"]
    assert "ode-sbml" in files[out / "S99.md"]
    # A derived spec reading the same file shares the model page.
    derived = _problem(tmp_path, fmt="sbml", source_path="model.xml",
                       catalog_id="S99", derived={"format": "antimony"})
    files = catalog.generated(out, problems=[problem, derived], cache_dir=tmp_path,
                              refresh=True)
    assert len([p for p in files if p.name == "S99.md"]) == 1
    assert "antimony" in files[out / "S99.md"]
    catalog.write(files)
    (out / "S98.md").write_text("stale")
    catalog.write(files)
    assert not (out / "S98.md").exists()
    assert catalog.differing(files) == []
    # The committed cache makes an offline regeneration identical.
    offline = catalog.generated(out, problems=[problem, derived], cache_dir=tmp_path,
                                offline=True)
    assert offline == files


def test_catalog_ids_belong_to_one_source(tmp_path):
    a = _problem(tmp_path, catalog_id="S01")
    b = _problem(tmp_path, catalog_id="S01", source_path="other.xml")
    assert specs.check_catalog_ids([a]) == []
    assert "two different sources" in specs.check_catalog_ids([a, b])[0]
    same = _problem(tmp_path, catalog_id="S01", derived={"format": "antimony"})
    assert specs.check_catalog_ids([a, same]) == []


def test_the_committed_catalog_is_what_the_specs_generate():
    from conftest import REPO

    problems = specs.load_all(REPO / "problems")
    files = catalog.generated(REPO / "models", problems=problems,
                              cache_dir=REPO / ".cache", offline=True)
    assert catalog.differing(files) == []
    core = [p for p in problems if p.layer == "core"]
    assert len({p.catalog_id for p in core}) == len({
        catalog.source_key(p) for p in core})
    assert all(p.catalog_id for p in core)


def test_models_index_check_command_uses_the_committed_cache():
    from conftest import REPO
    from bench import cli

    assert cli.main(["models", "index", "--check", "--offline",
                     "--problems", str(REPO / "problems"),
                     "--out", str(REPO / "models"),
                     "--cache", str(REPO / ".cache")]) == 0
