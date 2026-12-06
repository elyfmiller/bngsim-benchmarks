"""The settings sweeps (bench.capabilities.bngsim_settings): BNGsim against itself, one
setting changed at a time, every alternative judged against the default's answer and
timed against its time."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from bench import sweeps
from bench.capabilities import bngsim_settings as bs


def _corpus(tmp_path: Path, name: str, models: list[dict]) -> Path:
    root = tmp_path / "sweeps"
    (root / "corpora").mkdir(parents=True, exist_ok=True)
    (root / "corpora" / f"{name}.json").write_text(json.dumps(
        {"corpus": name, "schema": 1, "models": models, "excluded": []}), encoding="utf-8")
    return root


def _entry(i: int) -> dict:
    return {"id": f"biomd{i:010d}", "model": f"BIOMD{i:010d}",
            "source": {"repo": "sys-bio/temp-biomodels", "commit": "a" * 40,
                       "path": f"final/BIOMD{i:010d}/m.xml", "sha256": f"{i:064x}",
                       "format": "sbml"},
            "class": "peer_reviewed", "protocol": {"t_start": 0.0, "t_end": 10.0, "n_steps": 10},
            "size": {"species": 3, "reactions": 4}}


def test_each_ode_setting_changes_one_thing_against_the_default(monkeypatch):
    monkeypatch.setattr(bs, "klu_ordering_option", lambda: None)
    monkeypatch.setattr(bs, "_features", lambda: {"mir": True, "klu": True})
    vs = bs.variants("ode")
    assert list(vs)[0] == bs.DEFAULT and vs[bs.DEFAULT]["setting"] is None
    assert bs.settings_of("ode") == {"backend": ["exprtk", "cc", "mir"],
                                     "linear_solver": ["dense", "klu"], "jacobian": ["fd"],
                                     "klu_ordering": ["klu_amd", "klu_colamd"]}
    assert vs["mir"]["env"] == {"BNGSIM_CODEGEN_JIT": "mir"}
    assert vs["fd"]["sim"] == {"jacobian": "fd"}
    # No ordering option in the build: the variants are named, and unavailable.
    assert "2176" in vs["klu_amd"]["unavailable"]
    monkeypatch.setattr(bs, "klu_ordering_option", lambda: "klu_ordering")
    vs = bs.variants("ode")
    assert vs["klu_colamd"]["sim"] == {"force_sparse_linear_solver": True,
                                       "klu_ordering": "colamd"}
    assert bs.settings_of("sens") == {"sensitivity_corrector": ["simultaneous"]}


def test_a_build_without_mir_marks_that_variant_unavailable(monkeypatch):
    monkeypatch.setattr(bs, "klu_ordering_option", lambda: None)
    monkeypatch.setattr(bs, "_features", lambda: {"mir": False, "klu": True})
    assert "no mir" in bs.variants("ode")["mir"]["unavailable"]


def test_settings_jobs_time_wherever_the_default_ran(tmp_path, monkeypatch):
    monkeypatch.setattr(bs, "klu_ordering_option", lambda: None)
    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    for name in ("settings-ode-sbml", "settings-sens-sbml"):
        _, (c, t) = sweeps.jobs(sweeps.SWEEPS[name], root)
        assert c.id == f"{name}/biomd0000000001/bngsim-settings/auto/correctness"
        assert t.requires == c.id and t.requires_outcomes == bs.TIMED_AFTER
        assert bs.DEFAULT in c.definition["variants"]
        assert c.definition["protocol"]["rtol"] == sweeps.ODE_TOLERANCES["rtol"]
    assert sweeps.SWEEPS["settings-sens-net"].solve == "sens"
    assert set(sweeps.SETTINGS) == {"settings-ode-sbml", "settings-ode-net",
                                    "settings-sens-sbml", "settings-sens-net"}
    assert "settings-ode-sbml" not in sweeps.PAIRWISE


def test_simulator_options_and_environment_are_scoped(monkeypatch):
    import types

    seen = []
    fake = types.SimpleNamespace(Simulator=lambda model, *a, **kw: seen.append(kw) or kw)
    monkeypatch.setitem(__import__("sys").modules, "bngsim", fake)
    with bs.simulator_options(jacobian="fd"), bs.environment({"BENCH_TEST_X": "1"}):
        fake.Simulator("m", method="ode")
        import os

        assert os.environ["BENCH_TEST_X"] == "1"
    fake.Simulator("m", method="ode")
    assert seen == [{"method": "ode", "jacobian": "fd"}, {"method": "ode"}]
    import os

    assert "BENCH_TEST_X" not in os.environ


def test_correctness_names_an_alternative_that_changes_the_answer(monkeypatch, tmp_path):
    from types import SimpleNamespace

    t = np.linspace(0.0, 10.0, 11)
    good = np.stack([np.exp(-t), 1 - np.exp(-t)], axis=1)
    prep = {"format": "sbml", "species_ids": ["A", "B"], "info": {},
            "proto": {"t_start": 0.0, "output_start": 0.0, "t_end": 10.0, "n_steps": 10,
                      "rtol": 1e-9, "atol": 1e-12}}
    monkeypatch.setattr(bs, "prepare", lambda kind, problem, ctx: prep)
    answers = {"default": good, "exprtk": good, "fd": good * 1.2, "dense": None}

    def run_isolated(fn, budget, workdir):
        name = workdir.name
        if answers.get(name) is None:
            return {"error": "TIMEOUT: build", "seconds": 1.0}
        cfg = {"codegen_backend": "exprtk", "linear_solver": "dense", "jacobian": "analytical"}
        return {"trajectory": answers[name], "config": cfg, "seconds": 0.1}
    monkeypatch.setattr(bs, "run_isolated", run_isolated)
    job = SimpleNamespace(definition={"variants": {
        "default": {"setting": None}, "exprtk": {"setting": "backend"},
        "fd": {"setting": "jacobian"}, "dense": {"setting": "linear_solver"},
        "klu_amd": {"setting": "klu_ordering", "unavailable": "no option"}}})
    rec = bs.run_correctness(job, None, {"workdir": tmp_path},
                             SimpleNamespace(pair="ode"))
    assert rec["outcome"] == "DIFF" and rec["disagree"] == ["fd"] and rec["failed"] == ["dense"]
    v = rec["variants"]
    assert v["exprtk"]["status"] == "ok" and v["exprtk"]["same_as_default"] is True
    assert v["fd"]["status"] == "disagrees" and v["klu_amd"]["status"] == "unavailable"
    # The default failing is BNGsim's failure, whatever the alternatives did.
    answers["default"] = None
    rec = bs.run_correctness(job, None, {"workdir": tmp_path}, SimpleNamespace(pair="ode"))
    assert rec["outcome"] == "TIMEOUT"


def test_a_setting_summary_counts_where_the_default_is_right():
    from bench import settings_report as sr

    rows = [
        {"model": "a", "counted": True, "default_solve_s": 1.0, "ratio_cc": 0.5,
         "cc_status": "ok", "ratio_mir": 0.95, "mir_status": "ok"},
        {"model": "b", "counted": True, "default_solve_s": 1.0, "ratio_cc": 0.95,
         "cc_status": "ok", "ratio_mir": None, "mir_status": "disagrees"},
        {"model": "c", "counted": False, "default_solve_s": None},
    ]
    table = sr.setting_rows(rows, "default", ["cc", "mir"])
    assert [t["model"] for t in table] == ["a", "b"]
    assert table[0]["fastest"] == "cc" and not table[0]["default_within_10pct"]
    assert table[1]["fastest"] == "cc" and table[1]["default_within_10pct"]
    lines = "\n".join(sr.render_setting("backend", "default", ["cc", "mir"], table, rows))
    assert "BNGsim's default against cc, mir: timed on 2 models" in lines
    assert "fastest or within 10% of it on 1 (50%)" in lines
    assert "changed the answer on 1" in lines
    assert "| a |" in lines and "| b |" not in lines


def test_the_network_free_method_setting_reads_rm_nfsims_rows():
    from bench import settings_report as sr

    rows = [{"model": "m", "counted": True, "nf_reject_solve_s": 0.2, "nf_exact_solve_s": 0.1},
            {"model": "n", "counted": True, "nf_reject_solve_s": 0.2, "nf_exact_solve_s": 0.3},
            {"model": "o", "counted": False, "nf_reject_solve_s": None}]
    table = sr.nf_method_rows(rows)
    assert [t["nf_exact_ratio"] for t in table] == [pytest.approx(0.5), pytest.approx(1.5)]
    assert [t["default_within_10pct"] for t in table] == [False, True]


def test_a_setting_the_build_cannot_run_says_so_and_counts_nothing():
    from bench import settings_report as sr

    rows = [{"model": "a", "counted": True, "default_solve_s": 1.0, "klu_amd_status":
             "unavailable", "klu_colamd_status": "unavailable"}]
    table = sr.setting_rows(rows, "default", ["klu_amd", "klu_colamd"])
    lines = "\n".join(sr.render_setting("klu_ordering", "default", ["klu_amd", "klu_colamd"],
                                        table, rows))
    assert "not available in this bngsim build, so no comparison" in lines
    assert "fastest" not in lines
# --------------------------------------------------------------------------- #
# Structure
# --------------------------------------------------------------------------- #
def test_stiffness_indicator_leaves_out_the_conservation_laws_zero_modes():
    from bench.capabilities import structure

    J = np.diag([-1000.0, -1.0, 0.0])  # one fast mode, one slow, one conserved
    st = structure.stiffness(J, span=10.0)
    assert st["stiffness_span"] == pytest.approx(1e4)
    assert st["stiffness_ratio"] == pytest.approx(1000.0)
    assert structure.stiffness(np.zeros((2, 2)), 1.0)["stiffness_span"] in (0.0, None)


def test_every_corpus_has_a_structure_job_and_rows_read_it(tmp_path):
    from bench import sweep_report
    from bench.results import freshness_key, key_parts, result_path

    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    sw = sweeps.SWEEPS["structure-biomodels"]
    _, js = sweeps.jobs(sw, root)
    assert [j.id for j in js] == [sweeps.structure_job_id("biomodels", "biomd0000000001")]
    assert all(j.kind == "correctness" for j in js)
    fps = {"correctness": {"x": 1}, "timing": {"x": 1}}
    path = result_path(tmp_path / "r", js[0])
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"outcome": "PASS", "key": freshness_key(js[0], fps["correctness"]),
                                "measurements": {"structure": {
                                    "jacobian_nnz": 7, "jacobian_density": 0.2,
                                    "conservation_laws": 1, "stiffness_span": 3e4}}}),
                    encoding="utf-8")
    probs, _ = sweeps.jobs(sweeps.SWEEPS["rr-sbml"], root)
    cells = sweep_report.structure_cells(sweeps.SWEEPS["rr-sbml"], probs[0], tmp_path / "r",
                                         fps["correctness"])
    assert cells["structure_jacobian_nnz"] == 7 and cells["structure_conservation_laws"] == 1
    assert cells["structure_outcome"] == "PASS"
    assert "structure_stiffness_span" in sweep_report.columns(sweeps.SWEEPS["amici-sbml"])
    assert "structure_reaction_rules" in sweep_report.columns(sweeps.SWEEPS["rm-nfsim"])


def _structure_record(tmp_path, job, key, *, outcome="PASS", build="b1", nnz=7):
    from bench.results import result_path

    path = result_path(tmp_path / "r", job)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "outcome": outcome, "key": key,
        "environment": {"bngsim": {"version": "0.19.0", "build_commit": build}},
        "measurements": {"structure": {"jacobian_nnz": nnz, "conservation_laws": 1}}}),
        encoding="utf-8")


def test_a_rows_structure_comes_only_from_a_current_structure_record(tmp_path):
    """A structure record of another model file or another BNGsim build is not this
    model's structure: its fields stay empty, and the row says why."""
    from bench import sweep_report
    from bench.results import freshness_key

    fp = {"x": 1}
    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    (sjob,) = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], root)[1]
    sw = sweeps.SWEEPS["rr-sbml"]
    probs, _ = sweeps.jobs(sw, root)

    def cells():
        return sweep_report.structure_cells(sw, probs[0], tmp_path / "r", fp)

    assert cells()["structure_outcome"] == "missing"
    assert cells()["structure_jacobian_nnz"] is None
    # Measured by another build (another fingerprint), or for another file of the
    # model (the corpus re-pinned: another sha256 in the job's definition).
    _structure_record(tmp_path, sjob, freshness_key(sjob, {"x": 2}), nnz=999)
    assert cells()["structure_outcome"] == "not current"
    assert cells()["structure_jacobian_nnz"] is None
    entry = _entry(1)
    entry["source"]["sha256"] = "f" * 64
    old_root = _corpus(tmp_path / "old", "biomodels", [entry])
    (old_job,) = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], old_root)[1]
    assert old_job.id == sjob.id
    _structure_record(tmp_path, old_job, freshness_key(old_job, fp), nnz=999)
    assert cells()["structure_outcome"] == "not current"
    assert cells()["structure_jacobian_nnz"] is None
    # The current record: its fields, and its outcome where it did not pass.
    _structure_record(tmp_path, sjob, freshness_key(sjob, fp), nnz=7)
    assert cells()["structure_outcome"] == "PASS" and cells()["structure_jacobian_nnz"] == 7
    _structure_record(tmp_path, sjob, freshness_key(sjob, fp), outcome="BAD_TEST")
    assert cells()["structure_outcome"] == "BAD_TEST"
    assert cells()["structure_jacobian_nnz"] is None
    assert "structure_outcome" in sweep_report.columns(sw)


def test_a_section_refuses_structure_records_of_another_build(tmp_path):
    """The structure a published section shows is part of it: one build, as its own
    records are."""
    import argparse

    from bench import sweep_cli, sweep_report
    from bench.results import freshness_key, result_path

    fp = {"x": 1}
    fps = {"correctness": fp, "timing": fp}
    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    (sjob,) = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], root)[1]
    _, js = sweeps.jobs(sweeps.SWEEPS["rr-sbml"], root)
    c = next(j for j in js if j.kind == "correctness")
    path = result_path(tmp_path / "r", c)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"outcome": "DIFF", "key": freshness_key(c, fp),
                                "environment": {"bngsim": {"version": "0.19.0",
                                                           "build_commit": "b1"}}}),
                    encoding="utf-8")
    args = argparse.Namespace(names=["rr-sbml"], root=root, results=tmp_path / "r",
                              sample=None, match=[], jobs_from=None, out=tmp_path / "pub")
    _structure_record(tmp_path, sjob, freshness_key(sjob, fp), build="b2")
    with pytest.raises(sweep_report.PublishError, match="from 2 builds"):
        sweep_report.publish("rr-sbml", sweep_cli.load, args, fps)
    _structure_record(tmp_path, sjob, freshness_key(sjob, fp), build="b1")
    out = sweep_report.publish("rr-sbml", sweep_cli.load, args, fps)
    prov = json.loads((out / "provenance.json").read_text())
    assert prov["bngsim"]["build_commit"] == "b1" and prov["structure_not_shown"] == 0
    assert "Structure not shown" not in (out / "summary.md").read_text()
    # A structure record that is not current: the section says how many rows lack it.
    _structure_record(tmp_path, sjob, freshness_key(sjob, {"x": 2}), build="b1")
    out = sweep_report.publish("rr-sbml", sweep_cli.load, args, fps)
    assert json.loads((out / "provenance.json").read_text())["structure_not_shown"] == 1
    assert "Structure not shown on 1 of 1 rows" in (out / "summary.md").read_text()


def test_a_structure_sweep_shows_the_models_reaction_count_beside_bngsims(tmp_path):
    """BNGsim counts a reversible SBML reaction twice; the structure rows show that
    count as bngsim_reactions, beside the model's own, which every other row shows."""
    import argparse

    from bench import sweep_cli, sweep_report
    from bench.results import fingerprints_now, freshness_key, result_path

    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    (sjob,) = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], root)[1]
    fp = fingerprints_now()["correctness"]
    path = result_path(tmp_path / "r", sjob)
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"outcome": "PASS", "key": freshness_key(sjob, fp),
                                "measurements": {"structure": {"species": 5, "reactions": 7}}}),
                    encoding="utf-8")
    args = argparse.Namespace(names=["structure-biomodels"], root=root, results=tmp_path / "r",
                              sample=None, match=[], jobs_from=None)
    (r,) = sweep_report.structure_rows("structure-biomodels", sweep_cli.load, args)
    assert (r["reactions"], r["bngsim_reactions"]) == (4, 7)
    # Species likewise (BNGsim counts a rule-set parameter as one).
    assert (r["species"], r["bngsim_species"]) == (3, 5)
    sw = sweeps.SWEEPS["structure-biomodels"]
    assert {"bngsim_species", "bngsim_reactions"} <= set(sweep_report.structure_columns(sw))
    summary = sweep_report.render_structure(sw, [r])
    assert any(ln.startswith("- bngsim_reactions: median 7") for ln in summary)
    assert any(ln.startswith("- bngsim_species: median 5") for ln in summary)


def test_a_rows_counts_fall_back_to_the_corpus_where_its_record_has_none(tmp_path):
    # pair_sens records the network's species but not its reactions: the row keeps the
    # corpus's count instead of leaving it blank.
    from bench import sweep_report
    from bench.results import freshness_key, result_path

    fp = {"x": 1}
    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    sw = sweeps.SWEEPS["amici-sbml"]
    probs, js = sweeps.jobs(sw, root)
    c, t = (next(j for j in js if j.kind == k) for k in ("correctness", "timing"))
    path = result_path(tmp_path / "r", c)
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"outcome": "PASS", "key": freshness_key(c, fp),
                                "measurements": {"network": {"species": 12, "events": 1}}}),
                    encoding="utf-8")
    r = sweep_report.row(sw, c, t, tmp_path / "r", {"correctness": fp, "timing": fp},
                         {c.id: c, t.id: t}, probs[0])
    assert (r["species"], r["reactions"]) == (12, 4)


def test_a_settings_row_shows_a_current_structure_record(tmp_path):
    import argparse

    from bench import settings_report, sweep_cli
    from bench.results import freshness_key

    fp = {"x": 1}
    root = _corpus(tmp_path, "biomodels", [_entry(1)])
    (sjob,) = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], root)[1]
    _structure_record(tmp_path, sjob, freshness_key(sjob, fp), nnz=7)
    args = argparse.Namespace(names=["settings-ode-sbml"], root=root, results=tmp_path / "r",
                              sample=None, match=[], jobs_from=None)
    (r,), _, _ = settings_report.rows_for("settings-ode-sbml", sweep_cli.load, args,
                                          {"correctness": fp, "timing": fp})
    assert r["structure_outcome"] == "PASS" and r["structure_jacobian_nnz"] == 7
    assert (r["species"], r["reactions"]) == (3, 4)  # no record: the corpus's counts
    assert "structure_outcome" in settings_report.columns(sweeps.SWEEPS["settings-ode-sbml"])


def test_a_structure_sweep_publishes_its_section(tmp_path):
    """A structure sweep's rows have no timing: its section says none is timed."""
    import argparse

    from bench import sweep_cli, sweep_report
    from bench.results import fingerprints_now, freshness_key, result_path

    root = _corpus(tmp_path, "biomodels", [_entry(1), _entry(2)])
    _, js = sweeps.jobs(sweeps.SWEEPS["structure-biomodels"], root)
    fp = fingerprints_now()["correctness"]
    for j in js:
        path = result_path(tmp_path / "r", j)
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"outcome": "PASS", "key": freshness_key(j, fp),
                                    "measurements": {"structure": {"jacobian_nnz": 7}}}),
                        encoding="utf-8")
    args = argparse.Namespace(names=["structure-biomodels"], root=root, results=tmp_path / "r",
                              sample=None, match=[], jobs_from=None, out=tmp_path / "pub")
    out = sweep_report.publish("structure-biomodels", sweep_cli.load, args, {"correctness": fp})
    prov = json.loads((out / "provenance.json").read_text(encoding="utf-8"))
    assert prov["rows"] == 2 and prov["timed"] == 0 and not prov["partial"]
    assert (out / "rows.csv").read_text(encoding="utf-8").count("\n") == 3


def test_a_network_free_models_structure_counts_its_xml(tmp_path):
    from bench.capabilities import structure

    xml = tmp_path / "m.xml"
    xml.write_text("""<?xml version="1.0"?>
<sbml xmlns="http://www.sbml.org/sbml/level2/version4"><model id="m">
 <ListOfMoleculeTypes><MoleculeType id="A"/><MoleculeType id="B"/></ListOfMoleculeTypes>
 <ListOfSpecies><Species id="S1"/></ListOfSpecies>
 <ListOfReactionRules><ReactionRule id="R1"/><ReactionRule id="R2"/><ReactionRule id="R3"/>
 </ListOfReactionRules></model></sbml>""", encoding="utf-8")
    assert structure.xml_structure(xml) == {"molecule_types": 2, "reaction_rules": 3,
                                            "seed_species": 1}
