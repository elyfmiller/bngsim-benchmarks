"""The sweeps of BNGsim against BioNetGen's own simulators: run_network (ODE and exact
SSA) and standalone NFsim (docs/sweeps.md)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from bench import sweeps

REPO = Path(__file__).resolve().parents[1]


def _corpus(tmp_path: Path, name: str, models: list[dict]) -> Path:
    root = tmp_path / "sweeps"
    (root / "corpora").mkdir(parents=True, exist_ok=True)
    (root / "corpora" / f"{name}.json").write_text(json.dumps(
        {"corpus": name, "schema": 1, "models": models, "excluded": []}), encoding="utf-8")
    return root


def _bngl_entry(i: int, **protocol) -> dict:
    return {"id": f"m{i}", "model": f"fast/m{i}.bngl",
            "source": {"repo": "lanl/bngsim", "commit": "a" * 40, "path": f"m{i}.bngl",
                       "sha256": f"{i:064x}", "format": "bngl"},
            "class": "example", "protocol": {"netgen": "generate_network()", **protocol},
            "size": {"species": 3, "reactions": 4}}


def _isolated(name, fn):
    try:
        traj, config = fn(lambda s: None)
    except RuntimeError as exc:
        return {"error": str(exc), "seconds": 0.0}
    return {"trajectory": traj, "config": config, "seconds": 0.0}


# --------------------------------------------------------------------------- #
# bngsim-runnetwork: the ODE pair with run_network as the other engine
# --------------------------------------------------------------------------- #
def test_bngsim_runnetwork_jobs_name_run_network_and_its_version(tmp_path):
    sw = sweeps.SWEEPS["bngsim-runnetwork"]
    assert (sw.corpus, sw.kind, sw.pair) == ("bngl-ode", "ode", "run_network")
    root = _corpus(tmp_path, "bngl-ode", [_bngl_entry(1, t_start=0.0, t_end=1.0, n_steps=10)])
    _, js = sweeps.jobs(sw, root)
    c, t = js
    assert c.id == "bngsim-runnetwork/m1/bngsim-vs-run_network/auto/correctness"
    assert "run_network" in c.definition["reference_versions"]
    assert c.definition["arbitration"]["arbiters"] == ["roadrunner", "copasi"]
    assert t.requires == c.id and t.requires_outcomes == ("PASS",)


def test_run_network_is_not_asked_to_cap_its_step(monkeypatch, tmp_path):
    from bench.capabilities import ode, pair_ode

    off = np.ones((3, 1))
    calls = []
    monkeypatch.setattr(ode, "_cold_bngsim", lambda prep: (lambda stage: (off, {})))

    def cold_ref(name, prep, out, timeout):
        calls.append((name, prep["proto"].get("max_step")))
        return lambda stage: (2 * off, {})
    monkeypatch.setattr(ode, "_cold_reference", cold_ref)

    class Judge:
        def verdict(self, a, b):
            return {"passed": bool(np.allclose(a, b))}

        def agree(self, a, b):
            return None if a is None or b is None else bool(np.allclose(a, b))

    prep = {"format": "bngl", "proto": {"t_start": 0.0, "t_end": 1.0, "n_steps": 2,
                                        "rtol": 1e-9, "atol": 1e-12}}
    sw = sweeps.SWEEPS["bngsim-runnetwork"]
    a, _ = pair_ode.arbitrate(prep, off, 2 * off, sw, _isolated, tmp_path, 1.0, Judge())
    checks = {c["check"]: c for c in a["checks"]}
    assert checks["capped step"]["votes"] == []
    assert "not run" in checks["capped step"]["evidence"]
    assert all(step is None for name, step in calls if name == "run_network")
    # Both arbiters side with BNGsim's answer... here they side with neither (2x off).
    assert "third engine roadrunner" in checks and "third engine copasi" in checks


def test_run_network_has_no_presim_apart_from_its_solve():
    from bench.capabilities import pair_ode

    pre = pair_ode._presim("run_network", {"command": []})
    assert pre["total_seconds"] is None and "inside every solve" in pre["role"]
    assert pair_ode._presim("roadrunner", {"load_seconds": 0.5})["total_seconds"] == 0.5


# --------------------------------------------------------------------------- #
# bngsim-nfsim: BNGsim's NFsim against standalone NFsim
# --------------------------------------------------------------------------- #
def _nf_entry(i: int) -> dict:
    e = _bngl_entry(i)
    e["protocol"] = {"actions": 'simulate({method=>"nf",t_end=>10,n_steps=>20})'}
    e["tier"] = "fast"
    return e


def test_bngsim_nfsim_jobs_put_bngsims_nfsim_against_standalone_nfsim(tmp_path):
    sw = sweeps.SWEEPS["bngsim-nfsim"]
    assert sweeps.SWEEPS["rm-nfsim"].timing_names == ("nf_exact", "nf_reject")
    assert sw.timing_names == ("nf_reject", "nfsim")
    root = _corpus(tmp_path, "bngl-nf", [_nf_entry(1)])
    _, (c, t) = sweeps.jobs(sw, root)
    assert c.id == "bngsim-nfsim/m1/nf_reject-vs-nfsim/auto/correctness"
    assert c.definition["pair"] == ["nf_reject", "nfsim"]
    assert c.definition["setting"]["sessions"] == {"nf_reject": "NfsimSession"}
    assert "nfsim" in c.definition["reference_versions"]
    assert c.definition["arbitration"]["cross_checks"] == ["nf_exact"]
    # rm-nfsim's jobs keep their ids.
    _, (rc, _) = sweeps.jobs(sweeps.SWEEPS["rm-nfsim"], root)
    assert rc.id == "rm-nfsim/m1/nf_exact-vs-nf_reject/auto/correctness"
    assert "reference_versions" not in rc.definition


def _nf_prep():
    return {"nf": SimpleNamespace(phases=[SimpleNamespace(duration=1.0, n_points=3, sets=[])]),
            "names": ["A"], "text": "", "info": {}}


def test_bngsim_nfsim_arbitration_lets_rm_driver_vote_and_not_nf_exact(monkeypatch, tmp_path):
    from bench.capabilities import nf, pair_nf
    from bench.specs import Problem

    rng = np.random.default_rng(7)
    n = 200

    def ens(lam):
        return rng.poisson(lam, size=(n, 3, 1)).astype(float)
    # BNGsim's NFsim is off (20); standalone NFsim, rm_driver and nf_exact agree (10).
    stacks = {"nf_reject": ens(20.0), "nfsim": ens(10.0)}
    monkeypatch.setattr(nf, "_cold_bngsim", lambda name, prep, k, seed:
                        (lambda stage: (ens(20.0 if name == "nf_reject" else 10.0), {})))
    monkeypatch.setattr(nf, "_cold_reference", lambda name, prep, k, seed, w, t:
                        (lambda stage: (ens(10.0), {})))
    monkeypatch.setattr(nf, "_unsupported", lambda name, prep: None)
    problem = Problem(id="m", layer="breadth", title="m", source={}, publications=(),
                      verification={}, capabilities=("bngsim-nfsim",),
                      protocol={"bngsim-nfsim": {"replicates": n}})
    sw = sweeps.SWEEPS["bngsim-nfsim"]
    a, arrays = pair_nf.arbitrate(problem, _nf_prep(), stacks, sw, _isolated, tmp_path, 1.0,
                                  n, 1)
    checks = {c["check"]: c for c in a["checks"]}
    assert checks["third engine rulemonkey"]["votes"] == ["nf_reject"]
    assert checks["cross-check nf_exact"]["votes"] == []
    assert "vs_nf_reject" in checks["third engine rulemonkey"]
    assert "vs_nfsim" in checks["third engine rulemonkey"]
    assert a["status"] == "attributed" and a["wrong"] == "nf_reject"
    assert "fresh_nf_reject" in arrays and "fresh_nfsim" in arrays


def test_a_network_free_refusal_is_unsupported_in_both_sweeps(monkeypatch, tmp_path):
    from bench.capabilities import nf, pair_nf
    from bench.specs import Problem

    monkeypatch.setattr(nf, "_prepare", lambda p, ctx: {
        **_nf_prep(), "proto": {"replicates": 4, "seed": 1}})
    monkeypatch.setattr(nf, "_cold_bngsim", lambda name, prep, k, seed: (
        lambda stage: (_ for _ in ()).throw(RuntimeError(
            "UNSUPPORTED: RuleMonkeySession cannot set a parameter between steps"))))
    monkeypatch.setattr(nf, "_cold_reference", lambda name, prep, k, seed, w, t:
                        (lambda stage: (np.zeros((4, 3, 1)), {})))
    monkeypatch.setattr(nf, "_unsupported", lambda name, prep: None)
    monkeypatch.setattr(pair_nf, "run_isolated", lambda fn, budget, w: _isolated("x", fn))
    for name in ("rm-nfsim", "bngsim-nfsim"):
        problem = Problem(id="m", layer="breadth", title="m", source={}, publications=(),
                          verification={}, capabilities=(name,),
                          protocol={name: {"replicates": 4}})
        job = SimpleNamespace(kind="correctness")
        rec = pair_nf.run_correctness(job, problem, {"workdir": str(tmp_path),
                                                     "subprocess_timeout": 10.0},
                                      sweeps.SWEEPS[name])
        assert rec["outcome"] == "UNSUPPORTED", (name, rec)


def test_bngsim_nfsim_rows_time_two_engines_per_trajectory():
    from bench import sweep_report

    sw = sweeps.SWEEPS["bngsim-nfsim"]
    assert sweep_report.timed(sw) == (("nf_reject", "nf_reject"), ("nfsim", "nfsim"))
    assert sweep_report.ratios(sw) == (("nfsim", "nf_reject"),)
    assert "ratio_nfsim_over_nf_reject" in sweep_report.columns(sw)


# --------------------------------------------------------------------------- #
# bngsim-runnetwork-ssa: exact SSA on the subset
# --------------------------------------------------------------------------- #
def _ssa_entry(i: int) -> dict:
    e = _bngl_entry(i, t_end=10.0, n_steps=20, replicates=100, timing_replicates=20)
    e["size"] = {"species": 3, "reactions": 4, "ssa_events": 500, "ssa_ms_run_network": 12.0}
    return e


def test_ssa_sweep_jobs_and_rows(tmp_path):
    from bench import sweep_report

    sw = sweeps.SWEEPS["bngsim-runnetwork-ssa"]
    assert (sw.corpus, sw.kind, sw.pair) == ("bngl-ssa", "ssa", "run_network")
    assert "structure-bngl-ssa" in sweeps.STRUCTURE
    root = _corpus(tmp_path, "bngl-ssa", [_ssa_entry(1)])
    probs, (c, t) = sweeps.jobs(sw, root)
    assert c.id == "bngsim-runnetwork-ssa/m1/bngsim-vs-run_network/auto/correctness"
    assert c.definition["protocol"]["seed"] == sweeps.SSA_SEED
    assert c.definition["model_preparation"]  # whole counts, for every engine
    assert c.definition["verdict"]["alpha"] == 1e-3
    assert t.requires == c.id and t.requires_outcomes == ("PASS",)
    assert c.est_seconds > 20 and t.est_seconds > 40
    assert sweep_report.timed(sw) == (("bngsim", "bngsim"), ("run_network", "other"))
    assert sweep_report.ratios(sw) == (("other", "bngsim"),)
    # The structure columns are read from the model's structure-bngl-ssa job.
    rec_dir = tmp_path / "r"
    from bench.results import freshness_key, result_path

    (sjob,) = sweeps.jobs(sweeps.SWEEPS["structure-bngl-ssa"], root)[1]
    assert sjob.id == sweeps.structure_job_id("bngl-ssa", "m1")
    fp = {"x": 1}
    path = result_path(rec_dir, sjob)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"outcome": "PASS", "key": freshness_key(sjob, fp),
                                "measurements": {"structure": {"conservation_laws": 2}}}),
                    encoding="utf-8")
    cells = sweep_report.structure_cells(sw, probs[0], rec_dir, fp)
    assert cells["structure_conservation_laws"] == 2


def test_ssa_arbitration_votes_and_skips_what_does_not_apply(monkeypatch, tmp_path):
    from bench.capabilities import pair_ssa, ssa

    rng = np.random.default_rng(11)
    n = 200

    def ens(lam):
        return rng.poisson(lam, size=(n, 3, 1)).astype(float)
    stacks = {"bngsim": ens(10.0), "run_network": ens(20.0)}
    monkeypatch.setattr(ssa, "_cold_bngsim", lambda prep, k, seed: (lambda stage: (ens(10.0), {})))
    # run_network is off on fresh seeds too; COPASI agrees with BNGsim; libRoadRunner
    # does not apply (a repeated reactant).
    monkeypatch.setattr(ssa, "_cold_reference", lambda name, prep, k, seed, w, t: (
        lambda stage: (ens(20.0 if name == "run_network" else 10.0), {})))
    monkeypatch.setattr(ssa, "_unsupported", lambda name, prep:
                        "UNSUPPORTED: A + A" if name == "roadrunner" else None)
    prep = {"proto": {"t_end": 2.0, "n_steps": 2, "seed": 1}, "species_names": ["A"],
            "network": None, "info": {"netfile_error": "unreadable"}}
    a, arrays = pair_ssa.arbitrate(prep, stacks, sweeps.SWEEPS["bngsim-runnetwork-ssa"],
                                   _isolated, tmp_path, 1.0, n, 1)
    checks = {c["check"]: c for c in a["checks"]}
    assert checks["fresh draw"]["votes"] == []
    assert checks["third engine copasi"]["votes"] == ["run_network"]
    assert checks["third engine roadrunner"]["votes"] == []
    assert checks["exact moments"]["votes"] == []
    assert "not applicable" in checks["exact moments"]["evidence"]
    assert a["status"] == "attributed" and a["wrong"] == "run_network"
    assert "arbiter_copasi" in arrays and "fresh_bngsim" in arrays


def _subset_tool():
    spec = importlib.util.spec_from_file_location("build_ssa_subset",
                                                  REPO / "tools" / "build_ssa_subset.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_ssa_subset_rule_and_ensemble_sizes():
    tool = _subset_tool()
    base = [_bngl_entry(i, t_start=0.0, t_end=5.0, n_steps=500) for i in range(1, 5)]
    corpus = {"built_from": {"repo": "lanl/bngsim"}, "models": base}
    probes = {
        "m1": {"id": "m1", "network": {"species": 3, "reactions": 4},
               "probe": {"seconds": 0.01, "events": 200, "bionetgen": "2.9.5"}},
        "m2": {"id": "m2", "network": {"species": 3, "reactions": 4},
               "probe": {"seconds": 2.0, "events": 900_000, "bionetgen": "2.9.5"}},
        "m3": {"id": "m3", "reason": "5000000 events in one trajectory, more than 1000000",
               "probe": {"seconds": 3.0, "events": 5_000_000}},
        "m4": {"id": "m4", "reason": "its time course starts at t = 1, not 0"},
    }
    doc = tool.build(corpus, probes)
    assert doc["corpus"] == "bngl-ssa" and doc["n_models"] == 2
    m1, m2 = doc["models"]
    assert m1["protocol"]["n_steps"] == tool.MAX_INTERVALS  # 500 output intervals capped
    assert (m1["protocol"]["replicates"], m1["protocol"]["timing_replicates"]) == (1000, 100)
    assert (m2["protocol"]["replicates"], m2["protocol"]["timing_replicates"]) == (100, 5)
    assert m1["size"]["ssa_events"] == 200 and m1["size"]["ssa_ms_run_network"] == 10.0
    assert [e["id"] for e in doc["excluded"]] == ["m3", "m4"]
    assert doc["rule"]["max_events"] == tool.MAX_EVENTS


def test_the_committed_ssa_subset_keeps_to_its_rule():
    doc = sweeps.load_corpus(REPO / "sweeps", "bngl-ssa")
    ode_doc = sweeps.load_corpus(REPO / "sweeps", "bngl-ode")
    ode = {m["id"]: m for m in ode_doc["models"]}
    rule = doc["rule"]
    assert doc["n_models"] == len(doc["models"])
    ids = [m["id"] for m in doc["models"]] + [e["id"] for e in doc["excluded"]]
    assert len(ids) == len(set(ids)) and set(ode) <= set(ids)
    # bng_parity's own exact-SSA track joins at the pin bngl-ode reads.
    assert doc["built_from"]["ssa_track"]["commit"] == ode_doc["built_from"]["commit"]
    for m in doc["models"]:
        if m.get("track") == "ssa":
            assert m["id"] not in ode and m["source"]["repo"] == "lanl/bngsim"
            assert m["source"]["commit"] == ode_doc["built_from"]["commit"]
        else:
            src = ode[m["id"]]
            assert m["source"] == src["source"]
            assert m["protocol"]["netgen"] == src["protocol"]["netgen"]
        assert 1 <= m["probe"]["events"] <= rule["max_events"]
        assert m["probe"]["seconds"] <= rule["probe_seconds"]
        assert m["size"]["species"] <= rule["max_species"]
        assert m["protocol"]["n_steps"] <= rule["max_intervals"]
    assert all(e.get("reason") for e in doc["excluded"])


@pytest.mark.parametrize("name", ["bngsim-runnetwork", "bngsim-runnetwork-ssa", "bngsim-nfsim"])
def test_the_new_sweeps_are_pairwise_and_have_reports(name):
    from bench import sweep_report

    assert name in sweeps.PAIRWISE
    sw = sweeps.SWEEPS[name]
    cols = sweep_report.columns(sw)
    assert "counted" in cols and any(c.startswith("ratio_") for c in cols)


def test_a_timing_whose_other_engine_failed_is_not_counted(tmp_path):
    from bench import sweep_report
    from bench.results import freshness_key, key_parts, result_path

    sw = sweeps.SWEEPS["bngsim-runnetwork"]
    root = _corpus(tmp_path, "bngl-ode", [_bngl_entry(1, t_start=0.0, t_end=1.0, n_steps=10)])
    probs, (c, t) = sweeps.jobs(sw, root)
    results = tmp_path / "r"
    fps = {"correctness": {"bngsim": "x"}, "timing": {"bngsim": "x", "node_type": "n"}}

    def write(job, outcome, **extra):
        path = result_path(results, job)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"job": job.id, "kind": job.kind, "outcome": outcome,
                                    "key": freshness_key(job, fps[job.kind]),
                                    "key_parts": key_parts(job, fps[job.kind]), **extra}))
    times = {"bngsim": {"median_seconds": 0.5, "ci_low": 0.4, "ci_high": 0.6}}
    write(c, "PASS")
    write(t, "PASS", run_network_error="RuntimeError: run_network produced no .cdat",
          measurements={"times": times})
    r = sweep_report.row(sw, c, t, results, fps, {c.id: c, t.id: t}, probs[0])
    assert r["bngsim_solve_s"] == 0.5 and r["other_solve_s"] is None
    assert not r["counted"] and r["ratio_other_over_bngsim"] is None
    # The row says which engine was not timed, and why.
    assert r["timing"] == ("PASS (run_network not timed: "
                           "RuntimeError: run_network produced no .cdat)")
    write(t, "PASS", measurements={"times": {**times, "run_network": {
        "median_seconds": 1.0, "ci_low": 0.9, "ci_high": 1.1}}})
    r = sweep_report.row(sw, c, t, results, fps, {c.id: c, t.id: t}, probs[0])
    assert r["counted"] and r["ratio_other_over_bngsim"] == pytest.approx(2.0)
    assert r["timing"] == "PASS"


# --------------------------------------------------------------------------- #
# A fresh process per solve (run_network, standalone NFsim): how a ratio against it
# is labeled
# --------------------------------------------------------------------------- #
def test_a_ratio_against_a_fresh_process_is_not_called_a_warm_solve():
    from bench import sweep_report as sr

    S = sweeps.SWEEPS
    assert sr.ratio_label(S["rr-net"], "other", "bngsim") == "warm solve"
    assert sr.ratio_label(S["rm-nfsim"], "nf_reject", "nf_exact") == "warm solve"
    assert sr.ratio_label(S["bngsim-runnetwork"], "other", "bngsim") == (
        "per solve, run_network a fresh process each (start-up included)")
    assert sr.ratio_label(S["bngsim-runnetwork-ssa"], "other", "bngsim") == (
        "per trajectory, run_network a fresh process each (start-up included)")
    assert sr.ratio_label(S["bngsim-nfsim"], "nfsim", "nf_reject") == (
        "per trajectory, nfsim a fresh process each (start-up included)")
    assert sr.ratio_label(S["rm-nfsim"], "nfsim", "nf_exact").startswith("per trajectory, nfsim")


def _nf_row(i: int, **cells) -> dict:
    return {"model": f"m{i}", "species": 3, "outcome": "PASS", "compared": "ensembles",
            "finding": "PASS", "timing": "PASS", "attribution": "", "attributed_wrong": "",
            "refuted_by": "", "reviewed_attribution": None, "counted": True, **cells}


def test_the_summary_leads_with_the_own_solve_against_a_fresh_process():
    from bench import sweep_report as sr

    rows = [_nf_row(i, ratio_nfsim_over_nf_reject=8.0, nfsim_own_solve_s=1.2,
                    nf_reject_own_solve_s=1.0, ratio_nf_reject_over_nf_exact=1.0,
                    nf_exact_own_solve_s=1.5, ratio_nfsim_over_nf_exact=8.0)
            for i in range(3)]
    lines = sr.render(sweeps.SWEEPS["bngsim-nfsim"], rows)
    ratio = [ln for ln in lines if ln.startswith("- nfsim/nf_reject")]
    assert ratio[0].startswith("- nfsim/nf_reject own solve per trajectory")
    assert ratio[1].startswith("- nfsim/nf_reject per trajectory, nfsim a fresh process each")
    assert not any("warm solve" in ln for ln in ratio)
    # Between BNGsim's two in-process methods the warm solve still leads.
    lines = sr.render(sweeps.SWEEPS["rm-nfsim"], rows)
    ratio = [ln for ln in lines if ln.startswith("- nf_reject/nf_exact")]
    assert ratio[0].startswith("- nf_reject/nf_exact warm solve")
    assert ratio[1].startswith("- nf_reject/nf_exact own solve")
    ratio = [ln for ln in lines if ln.startswith("- nfsim/nf_exact")]
    assert ratio[0].startswith("- nfsim/nf_exact own solve")

