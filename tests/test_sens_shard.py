"""BNGsim parameter sharding: the shard plan, job generation and validation, the
whole-node scheduling exception, and a real stitched tensor on a tiny network."""

from __future__ import annotations

import types
from pathlib import Path

import numpy as np
import pytest
from test_netfile import BINDING

from bench import netfile, specs
from bench.jobs import Job
from bench.capabilities import sens, sens_shard


def test_shard_plan_deduplicates_actual_bngsim_configurations():
    assert sens_shard.shard_plan(13) == [
        {"requested_workers": [1], "chunk_size": 13, "n_chunks": 1, "n_workers": 1},
        {"requested_workers": [2], "chunk_size": 7, "n_chunks": 2, "n_workers": 2},
        {"requested_workers": [3], "chunk_size": 5, "n_chunks": 3, "n_workers": 3},
        {"requested_workers": [4], "chunk_size": 4, "n_chunks": 4, "n_workers": 4},
        {"requested_workers": [5, 6], "chunk_size": 3, "n_chunks": 5, "n_workers": 5},
    ]
    assert [p["n_chunks"] for p in sens_shard.shard_plan(11)] == [1, 2, 3, 4, 6]
    assert [p["n_chunks"] for p in sens_shard.shard_plan(6)] == [1, 2, 3, 6]
    assert [p["n_chunks"] for p in sens_shard.shard_plan(24)] == [1, 2, 3, 4, 5, 6]
    assert len(sens_shard.shard_plan(158)) == 6
    with pytest.raises(ValueError, match="at least one parameter"):
        sens_shard.shard_plan(0)


def test_only_the_six_single_phase_sens_net_members_are_sharded():
    from conftest import REPO

    problems = specs.load_all(REPO / "problems")
    sharded = {p.id for p in problems if "sens_shard" in p.capabilities}
    assert sharded == {
        "nfkb_reduced_onoff_jaruszewiczblonska2023",
        "igf1r_ligand_binding_erickson2019",
        "multisite_egfr_phosphorylation_salazarcavazos2020",
        "shp2_regulation_and_function_barua2007",
        "cell_cycle_oscillator_lang2024",
        "combinatorial_egfr_signaling_blinov2006",
    }
    for p in problems:
        if "sens_shard" in p.capabilities:
            assert "sens" in p.capabilities
            assert not p.protocol_for("sens").get("phases")


def test_jobs_are_correctness_and_whole_node_timing_per_setting(spec_data, write_spec):
    spec_data["capabilities"] = ["sens", "sens_shard"]
    spec_data["protocol"] = {"sens": {
        "netgen": "generate_network({overwrite=>1})", "t_end": 10, "n_steps": 5,
        "rtol": 1e-8, "atol": 1e-8, "parameters": "independent",
        "fitted": ["k1", "k2"]}, "sens_shard": {}}
    problem = specs.load(write_spec(spec_data))
    jobs = sens_shard.jobs(problem)
    assert [j.id for j in jobs] == [
        "sens_shard/toy_model/bngsim-shard/auto/correctness",
        "sens_shard/toy_model/bngsim-shard/auto/timing",
        "sens_shard/toy_model/bngsim-shard/fitted/correctness",
        "sens_shard/toy_model/bngsim-shard/fitted/timing",
    ]
    for correctness, timing in ((jobs[0], jobs[1]), (jobs[2], jobs[3])):
        assert not correctness.whole_node
        assert timing.whole_node
        assert timing.requires == correctness.id
        assert timing.requires_outcomes == ("PASS",)
        assert correctness.definition["shard"]["serial_reference"] == "coupled"
        assert correctness.definition["protocol"] == sens.protocol(
            problem, correctness.setting)
        assert "verdict" in correctness.definition
        assert "verdict" not in timing.definition


def test_sharding_protocol_is_validated(spec_data, write_spec):
    spec_data["capabilities"] = ["sens", "sens_shard"]
    spec_data["protocol"] = {"sens": {
        "netgen": "generate_network({overwrite=>1})", "t_end": 10, "n_steps": 5,
        "rtol": 1e-8, "atol": 1e-8, "parameters": "independent"},
        "sens_shard": {"max_shards": 4}}
    assert specs.load(write_spec(spec_data)).protocol["sens_shard"] == {"max_shards": 4}
    spec_data["protocol"]["sens_shard"] = {"max_shards": 0}
    with pytest.raises(specs.SpecError, match="max_shards"):
        specs.load(write_spec(spec_data))
    spec_data["protocol"]["sens_shard"] = {"phases": []}
    with pytest.raises(specs.SpecError, match="unknown key 'phases'"):
        specs.load(write_spec(spec_data))


def test_sharding_needs_sens_and_a_single_phase_protocol(spec_data, write_spec):
    spec_data["capabilities"] = ["sens_shard"]
    spec_data["protocol"] = {"sens_shard": {}}
    with pytest.raises(specs.SpecError, match="needs sens"):
        specs.load(write_spec(spec_data))
    spec_data["capabilities"] = ["sens", "sens_shard"]
    spec_data["protocol"] = {"sens": {
        "netgen": "generate_network({overwrite=>1})", "rtol": 1e-8, "atol": 1e-8,
        "parameters": "independent",
        "phases": [{"duration": 1, "n_steps": 2}]}, "sens_shard": {}}
    with pytest.raises(specs.SpecError, match="multi-phase"):
        specs.load(write_spec(spec_data))


def _prep(tmp_path):
    net = tmp_path / "binding.net"
    net.write_text(BINDING, encoding="utf-8")
    structure = netfile.read_structure(net)
    params = ["kf", "kr"]
    proto = {"t_end": 10.0, "n_steps": 10, "rtol": 1e-8, "atol": 1e-8,
             "parameters": params}
    observables, weights = structure.observable_weights()
    return {"net": net, "proto": proto, "params": params,
            "values": np.array([structure.literal(p) for p in params]),
            "scales": sens.parameter_scales(structure, params),
            "observables": observables, "weights": weights,
            "schedule": sens._plain_schedule(proto),
            "species_names": structure.species,
            "info": {"parameters": {"n": len(params), "names": params}}}


@pytest.mark.integration
def test_a_real_stitched_tensor_matches_the_coupled_solve(tmp_path):
    pytest.importorskip("bngsim")
    prep = _prep(tmp_path)
    serial_engine, serial = sens_shard._serial(prep)
    for point in sens_shard.shard_plan(len(prep["params"])):
        engine, got = sens_shard._shard(prep, point)
        verdict = sens_shard._verdict(prep, got, serial)
        assert verdict["passed"], (point, verdict)
        assert verdict["trajectory_max_err_over_peak"] <= sens_shard.REPRO_TOL


@pytest.mark.integration
def test_correctness_and_timing_run_on_a_tiny_network(tmp_path, monkeypatch):
    pytest.importorskip("bngsim")
    prep = _prep(tmp_path)
    monkeypatch.setattr(sens_shard, "_prepare", lambda problem, ctx, setting: prep)
    job = types.SimpleNamespace(setting="auto", kind="correctness")
    rec = sens_shard.run_correctness(job, None, {"workdir": str(tmp_path), "engine_budget_seconds": 120})
    assert rec["outcome"] == "PASS", rec
    assert set(rec["verdicts"]) == {"shard_1", "shard_2"}
    timing_job = types.SimpleNamespace(
        setting="auto", kind="timing",
        definition={"timing": {"warmup_rounds": 0, "min_rounds": 2, "max_rounds": 2,
                               "budget_seconds": 1.0}})
    rec = sens_shard.run_timing(timing_job, None, {"workdir": str(tmp_path),
                                                   "engine_budget_seconds": 120})
    assert rec["outcome"] == "PASS", rec
    m = rec["measurements"]
    assert set(m["times"]) == {"serial", "base", "shard_1", "shard_2"}
    assert all(v["cpu_median_seconds"] >= 0 for v in m["times"].values())
    assert m["serial_coupled_s"] > 0 and m["base_solve_s"] > 0
    assert all(r["passed"] for r in m["reproducibility"].values())


def test_whole_node_jobs_are_not_pinned_and_run_alone(monkeypatch, tmp_path):
    from bench import runner

    seen = []

    def fake_launcher(job, timeout, cpu, cfg):
        seen.append((job.id, cpu, cfg))
        return runner.Launch(0, False, 0.01, "")

    jobs = [
        Job(sens_shard.CAPABILITY, "p", sens_shard.ENGINES, "auto",
                       sens_shard.TIMING, whole_node=True),
        Job(sens_shard.CAPABILITY, "q", sens_shard.ENGINES, "auto",
                       sens_shard.TIMING),
    ]
    cfg = runner.RunConfig(problems_dir=tmp_path, results_dir=tmp_path / "r",
                           cache_dir=tmp_path, quiet=True)
    runner._run_phase(jobs, 2, cfg, {"timing": {}}, runner.RunSummary(),
                      fake_launcher, lambda: 0.0, 2)
    assert [j[0] for j in seen] == [
        "sens_shard/q/bngsim-shard/auto/timing",
        "sens_shard/p/bngsim-shard/auto/timing",
    ]
    assert seen[1][0].endswith("/p/bngsim-shard/auto/timing")
    # The launcher, not the slot list, is what removes the pin for a whole-node
    # job (test_subprocess_launcher_removes_an_inherited_pin_for_whole_node).


def test_subprocess_launcher_removes_an_inherited_pin_for_whole_node(
        monkeypatch, tmp_path):
    from bench import runner

    captured = {}

    class Proc:
        pid = 12345
        returncode = 0

        def communicate(self, input=None, timeout=None):
            return ("", "")

        def kill(self):
            pass

        def poll(self):
            return 0

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def popen(cmd, **kwargs):
        captured["cmd"] = cmd
        if "env" in kwargs:
            captured["env"] = kwargs["env"]
        proc = Proc()
        proc.args = cmd
        return proc

    monkeypatch.setattr(runner.subprocess, "Popen", popen)
    monkeypatch.setenv("BENCH_CPU", "3")
    job = Job(sens_shard.CAPABILITY, "p", sens_shard.ENGINES, "auto",
                         sens_shard.TIMING, whole_node=True)
    cfg = runner.RunConfig(problems_dir=tmp_path, results_dir=tmp_path,
                           cache_dir=tmp_path)
    runner.subprocess_launcher(job, 1.0, 3, cfg)
    assert "--whole-node" in captured["cmd"]
    assert "BENCH_CPU" not in captured["env"]

    ordinary = Job(sens_shard.CAPABILITY, "p", sens_shard.ENGINES, "auto",
                              sens_shard.TIMING)
    runner.subprocess_launcher(ordinary, 1.0, 3, cfg)
    assert captured["env"]["BENCH_CPU"] == "3"