"""The fit-net application suite: specs, job generation, staging, the PyBNF
child protocol, objective agreement, result parsers, and (integration) a real
fixed-point comparison on the smallest job."""

from __future__ import annotations

import json
import os
import types
from pathlib import Path

import numpy as np
import pytest

from bench import specs
from bench.capabilities import fit
from bench.jobs import Job

SHA = "a" * 64


def _fit_protocol(**over):
    p = {
        "job": "pybnf-jobs/X/y", "conf": "m.conf", "model": "m.bngl",
        "files": {"m.conf": SHA, "m.bngl": SHA, "d.exp": "b" * 64},
        "points": {"path": "points/x.json", "sha256": "c" * 64},
        "optimizer": "de", "budget": {"max_iterations": 2, "population_size": 3},
        "parallel_count": 4, "seed": 1, "fixed_iterations": True,
    }
    p.update(over)
    return p


def _fit_spec(spec_data, **over):
    spec_data = dict(spec_data)
    spec_data.update(layer="application", capabilities=["fit"],
                     verification={"kind": "author_file", "evidence": "x"},
                     source={**spec_data["source"],
                             "path": "pybnf-jobs/X/y/m.bngl", "sha256": SHA},
                     protocol={"fit": _fit_protocol(**over)}, suites={"fit-net": 1})
    return spec_data


def test_fit_protocol_validates(spec_data, write_spec):
    p = specs.load(write_spec(_fit_spec(spec_data)))
    assert p.layer == "application" and p.capabilities == ("fit",)
    assert specs.source_files(p)[0]["path"] == "pybnf-jobs/X/y/m.bngl"
    assert {f["path"] for f in specs.source_files(p)} == {
        "pybnf-jobs/X/y/m.bngl", "pybnf-jobs/X/y/m.conf", "pybnf-jobs/X/y/d.exp"}


@pytest.mark.parametrize("change, message", [
    ({"files": {"m.conf": SHA}}, "must include model"),
    ({"points": {"path": "../x", "sha256": "c" * 64}}, "relative path"),
    ({"budget": {"max_iterations": 0, "population_size": 2}}, "max_iterations"),
    ({"parallel_count": 0}, "parallel_count"),
    ({"unknown": 1}, "unknown key 'unknown'"),
])
def test_bad_fit_protocols_are_refused(spec_data, write_spec, change, message):
    with pytest.raises(specs.SpecError, match=message):
        specs.load(write_spec(_fit_spec(spec_data, **change)))


def test_fit_suite_members_are_application_not_core(spec_data, write_spec):
    d = _fit_spec(spec_data)
    d["layer"] = "core"
    with pytest.raises(specs.SpecError, match="only an application problem"):
        specs.load(write_spec(d))


def test_the_committed_fit_suite_has_ten_jobs_and_four_jobs_each(monkeypatch):
    from conftest import REPO

    monkeypatch.setattr(fit.env, "pybnf_fingerprint", lambda: {
        "pybnf": "1.8.2", "bngsim": "0.19.0",
        "bngsim_build": "a8bc81b4e217", "roadrunner": "2.11.0"})
    problems = specs.load_all(REPO / "problems")
    members = specs.suite_members(problems)["fit-net"]
    assert [p.suites["fit-net"] for p in members] == list(range(1, 11))
    assert all(p.layer == "application" for p in members)
    jobs = [j for p in members for j in fit.jobs(p)]
    assert len(jobs) == 40
    for p in members:
        js = fit.jobs(p)
        assert [j.setting for j in js] == [
            "fixed-points", "fixed-points", "end-to-end", "end-to-end"]
        assert [j.kind for j in js] == ["correctness", "timing", "timing", "timing"]
        assert js[0].definition["pybnf"] == {
            "pybnf": "1.8.2", "bngsim": "0.19.0",
            "bngsim_build": "a8bc81b4e217", "roadrunner": "2.11.0"}
        assert "reference_versions" not in js[0].definition
        assert js[2].whole_node and js[3].whole_node
        assert js[2].requires == js[0].id and js[3].requires == js[0].id
        assert js[2].requires_outcomes == js[3].requires_outcomes == ("PASS",)
        assert {js[2].definition["backend"], js[3].definition["backend"]} == {
            "bngsim", "bionetgen"}


def test_the_committed_fixed_point_tables_match_their_pins():
    from conftest import REPO

    problems = [p for p in specs.load_all(REPO / "problems")
                if "fit" in p.capabilities]
    assert len(problems) == 10
    for p in problems:
        names, points = fit._points(p)
        assert len(points) == 21, p.id
        assert names and len(points[0]["values"]) == len(names), p.id
        assert points[0]["id"] == "published", p.id
        assert all(len(point["values"]) == len(names) for point in points), p.id
        assert all(np.isfinite(point["values"]).all() for point in points), p.id
    lin = json.loads((REPO / "problems" / "points"
                      / "fit_nyc_multiphase_lin2021.json").read_text())
    assert "multiplicative" in lin["sampling"]["rule"]
    assert "stiff phase-switch" in lin["sampling"]["reason"]
    assert lin["points"][0]["values"][-1] == 10.27


def test_conf_rewrite_changes_only_backend_output_workers_seed_and_stop(tmp_path):
    conf = tmp_path / "m.conf"
    conf.write_text("""output_dir = output
bngl_backend = bngsim
max_iterations = 30
population_size = 10
refine = 1
verbosity = 2
random_seed = 7
""")
    problem = types.SimpleNamespace(protocol_for=lambda cap: _fit_protocol(
        budget={"max_iterations": 30, "population_size": 10, "refine": 1}))
    out = fit._write_conf(problem, tmp_path, "bionetgen")
    text = out.read_text()
    assert "bngl_backend = bionetgen" in text
    assert f"output_dir = {tmp_path / 'output'}" in text
    assert "parallel_count = 4" in text
    assert "random_seed = 1" in text
    assert "stop_tolerance = 0" in text
    assert "verbosity = 0" in text
    assert "max_iterations = 30" in text and "population_size = 10" in text
    assert "refine = 1" in text


def test_sorted_params_and_information_criteria_are_parsed(tmp_path):
    sorted_params = tmp_path / "sorted_params_final.txt"
    sorted_params.write_text(
        "#\tSimulation\tObj\tdp3\n"
        "\tgen0ind4\t0.012565009567853865\t0.009618397591575291\n"
        "\tgen0ind0\t0.1164\t0.0210\n")
    best = fit.parse_sorted_params(sorted_params)
    assert best == {"objective": 0.012565009567853865,
                    "parameters": {"dp3": 0.009618397591575291},
                    "simulation": "gen0ind4"}
    ic = tmp_path / "information_criteria.txt"
    ic.write_text("# comment\nk\t1\nlog_likelihood\t-7.364073275\nAIC\t16.72814655\n")
    assert fit.parse_information_criteria(ic) == {
        "k": 1.0, "log_likelihood": -7.364073275, "AIC": 16.72814655}


def test_fixed_point_agreement_and_rescore():
    a = np.array([1.0, 2.0, 3.0])
    assert fit._agreement(a, a.copy())["passed"]
    near = a * (1 + 1e-7)
    assert fit._agreement(a, near)["passed"]
    far = a.copy()
    far[1] = 2.1
    assert not fit._agreement(a, far)["passed"]
    bad = a.copy()
    bad[0] = np.nan
    assert not fit._agreement(a, bad)["passed"]
    job = Job("fit", "p", "bngsim-vs-bionetgen", "fixed-points", "correctness")
    rec = fit.rescore(job, {}, {"bngsim": a, "bionetgen": near})
    assert rec["outcome"] == "PASS" and rec["verdicts"]["bionetgen"]["passed"]


def test_report_fields_are_json():
    assert fit.report_fields("correctness", {"points": [1, 2], "parameters": {"n": 2}})
    assert fit.report_fields("timing", {"backend": "bngsim", "final_objective": 1.0})
    json.dumps(fit.report_fields("timing", {"points": [1], "per_evaluation": {}}))


def _require_pybnf():
    from bench import env

    ident = env.pybnf_identity()
    if ident.get("error"):
        pytest.skip(f"PyBNF is not provisioned: {ident['error']}")
    bngsim = env.bngsim_identity()
    if (ident.get("bngsim") != bngsim.get("version")
            or ident.get("bngsim_build") != bngsim.get("build_commit")):
        pytest.skip("PyBNF's bngsim build is not this checkout's")


def _cache_dir():
    from conftest import REPO

    return Path(os.environ.get("BENCH_CACHE") or (REPO / ".cache"))


@pytest.mark.integration
def test_fixed_point_correctness_on_the_smallest_real_job(tmp_path):
    from conftest import REPO

    if not os.environ.get("BNGPATH"):
        pytest.skip("BNGPATH is not set")
    _require_pybnf()
    cache = _cache_dir()
    problem = next(p for p in specs.load_all(REPO / "problems")
                   if p.id == "fit_ppatf2_phospho_kirsch2020")
    job = fit.jobs(problem)[0]
    rec = fit.run_correctness(job, problem, {"workdir": str(tmp_path), "cache_dir": cache})
    assert rec["outcome"] == "PASS", rec
    assert rec["verdicts"]["bionetgen"]["passed"]
    assert rec["measurements"]["sessions"]["bngsim"]["models"] == ["BngsimModel"]
    assert rec["measurements"]["sessions"]["bionetgen"]["models"] == ["NetModel"]
    assert len(rec["measurements"]["points"]) == 21


@pytest.mark.integration
def test_a_tiny_end_to_end_fit_on_both_backends(tmp_path):
    from conftest import REPO

    if not os.environ.get("BNGPATH"):
        pytest.skip("BNGPATH is not set")
    _require_pybnf()
    cache = _cache_dir()
    problem = next(p for p in specs.load_all(REPO / "problems")
                   if p.id == "fit_ppatf2_phospho_kirsch2020")
    proto = dict(problem.protocol_for("fit"))
    proto["budget"] = {"max_iterations": 1, "population_size": 5, "refine": 0}
    tiny = types.SimpleNamespace(
        id=problem.id, source=problem.source, path=problem.path,
        protocol_for=lambda cap: proto)
    for backend in fit.BACKENDS:
        job = Job("fit", problem.id, backend, "end-to-end", "timing",
                  definition={"backend": backend}, timeout_seconds=600)
        rec = fit.run_end_to_end(job, tiny, {"workdir": str(tmp_path / backend),
                                             "cache_dir": cache})
        assert rec["outcome"] == "PASS", rec
        assert np.isfinite(rec["measurements"]["final_objective"])
        assert rec["measurements"]["best_parameters"]