"""Peak memory in each record, workers bounded by memory as well as cores, and a job a
node out of memory broke run again alone and never recorded as the model's outcome
(issue #126). A fake launcher stands in for the worker process, as in test_runner."""

from __future__ import annotations

import json
import subprocess
import sys
import threading
import time

import pytest

from bench import jobs, memory, results, runner, specs
from bench.jobs import CORRECTNESS, TIMING
from bench.runner import Launch, Memory, RunConfig, run

FPS = {
    CORRECTNESS: {"bngsim": {"build_commit": "abc"}},
    TIMING: {"bngsim": {"build_commit": "abc"}, "node_type": "n"},
}
GIB = float(1 << 30)


def _jobs(tmp_path, spec_data, write_spec, n):
    for i in range(n):
        write_spec(dict(spec_data, id=f"model_{i}"))
    return [j for j in jobs.jobs_for(specs.load_all(tmp_path / "problems"))
            if j.kind == CORRECTNESS]


def _cfg(tmp_path, **kw):
    return RunConfig(problems_dir=tmp_path / "problems", results_dir=tmp_path / "results",
                     cache_dir=tmp_path / "cache", quiet=True, **kw)


def _write(cfg, job, outcome="PASS", **extra):
    f = FPS[job.kind]
    results.write_result(cfg.results_dir, job, {
        "outcome": outcome, "key": results.freshness_key(job, f),
        "key_parts": results.key_parts(job, f), **extra})


# --- the signatures ---------------------------------------------------------------


@pytest.mark.parametrize("text", [
    "ImportError: libstdc++.so.6: failed to map segment from shared object",
    "Importing the numpy C-extensions failed. This error can happen for many reasons",
    "  File \"x\", line 1191, in get_data\nMemoryError",
    "RuntimeError: std::bad_alloc",
    "OSError: [Errno 12] Cannot allocate memory",
    "run_network: error while loading shared libraries: libm.so.6: cannot open",
])
def test_a_node_out_of_memory_is_recognized(text):
    assert memory.harness_failure(f"some output\n{text}\nmore") is not None


def test_a_records_strings_are_read_beside_large_arrays():
    body = {"outcome": "EXCEPTION", "times": [0.1] * 100000,
            "verdicts": {"x": {"passed": True, "values": [[1.0, 2.0]] * 10}},
            "bngsim_error": "RuntimeError: CVODE failed\nMemoryError: std::bad_alloc"}
    assert memory.harness_failure(body) == "MemoryError: std::bad_alloc"
    assert memory.harness_failure({"outcome": "DIFF", "error": "CVODE flag -3"}) is None
    assert memory.harness_failure({"outcome": "PASS"}) is None


def test_peak_memory_counts_the_largest_child():
    subprocess.run([sys.executable, "-c", "b = bytearray(300 << 20); b[::4096] = b'x' * len(b[::4096])"],
                   check=True)
    got = memory.job_memory(scratch_bytes=12345)
    assert got["memory"]["rss_children_bytes"] >= 300 << 20
    assert got["peak_rss_bytes"] >= got["memory"]["rss_children_bytes"]
    assert got["memory"]["scratch_bytes"] == 12345
    rec = {"peak_rss_bytes": 1000, "memory": {"scratch_bytes": 24}}
    assert memory.expected_peak(rec) == 1024.0
    assert memory.expected_peak({"wall_seconds": 3.0}) is None


def test_meminfo_and_the_node_budget(tmp_path, monkeypatch):
    f = tmp_path / "meminfo"
    f.write_text("MemTotal:       131869132 kB\nMemFree: 1 kB\nMemAvailable:    1000 kB\n")
    assert memory.meminfo(str(f)) == {"MemTotal": 131869132 * 1024, "MemAvailable": 1024000}
    assert memory.meminfo(str(tmp_path / "none")) == {}
    monkeypatch.setattr(memory, "meminfo", lambda path="": {"MemTotal": 128 * (1 << 30)})
    monkeypatch.setenv("SLURM_MEM_PER_NODE", str(64 * 1024))  # MB: less than the node's
    assert memory.node_memory() == 64 * GIB
    monkeypatch.delenv("SLURM_MEM_PER_NODE")
    assert memory.node_memory() == 128 * GIB


# --- workers bounded by memory ---------------------------------------------------


class Tracker:
    """A launcher that holds each job ``seconds`` and tracks the expected peaks running."""

    def __init__(self, peaks, seconds=0.05):
        self.peaks, self.seconds = peaks, seconds
        self.live: dict[str, float] = {}
        self.worst = 0.0
        self.order: list[str] = []
        self.beside: dict[str, int] = {}
        self.lock = threading.Lock()

    def __call__(self, job, timeout, cpu, cfg):
        with self.lock:
            self.live[job.id] = self.peaks.get(job.id, memory.DEFAULT_PEAK_BYTES)
            self.worst = max(self.worst, sum(self.live.values()))
            self.order.append(job.id)
            self.beside[job.id] = len(self.live) - 1
        time.sleep(self.seconds)
        _write(cfg, job)
        with self.lock:
            self.live.pop(job.id)
        return Launch(0, False, self.seconds, f"PASS {job.id}\n")


def test_the_running_jobs_expected_peaks_stay_within_the_budget(tmp_path, spec_data,
                                                                write_spec, monkeypatch):
    js = _jobs(tmp_path, spec_data, write_spec, 8)
    heavy = js[2].id
    peaks = {j.id: 2 * GIB for j in js} | {heavy: 7 * GIB}
    monkeypatch.setattr(memory, "available", lambda: None)
    fake = Tracker(peaks)
    s = run(js, _cfg(tmp_path, workers=4, memory_bytes=8 * GIB, peaks=peaks),
            fingerprints=FPS, launcher=fake)
    assert set(s.outcomes.values()) == {"PASS"} and len(s.outcomes) == 8
    assert fake.worst <= 8 * GIB
    # The heavy job ran with no neighbor; the others four at a time at most.
    assert fake.beside[heavy] == 0
    assert max(fake.beside.values()) == 3


def test_a_heavy_job_is_not_passed_over_for_good(tmp_path, spec_data, write_spec,
                                                 monkeypatch):
    # Behind the heavy job, small jobs start only where they leave it room, so it starts
    # as soon as the jobs before it end, not after the whole queue.
    js = _jobs(tmp_path, spec_data, write_spec, 10)
    heavy = js[1].id
    peaks = {j.id: 1 * GIB for j in js} | {heavy: 6 * GIB}
    monkeypatch.setattr(memory, "available", lambda: None)
    fake = Tracker(peaks)
    run(js, _cfg(tmp_path, workers=4, memory_bytes=8 * GIB, peaks=peaks), fingerprints=FPS,
        launcher=fake)
    assert fake.order.index(heavy) <= 3
    assert fake.worst <= 8 * GIB


def test_admission_reads_the_memory_available_now():
    job = lambda i: jobs.Job("ode", f"m{i}", "e", "auto", CORRECTNESS)  # noqa: E731
    pending = [job(i) for i in range(3)]
    avail = {"now": 10 * GIB}
    mem = Memory(budget=100 * GIB, floor=2 * GIB, expect=lambda j: 3 * GIB,
                 available=lambda: avail["now"])
    assert mem.admit(pending, held=3 * GIB, running=1) == 0
    avail["now"] = 4 * GIB  # 4 - 3 leaves less than the floor of 2
    assert mem.admit(pending, held=3 * GIB, running=1) is None
    assert mem.admit(pending, held=0.0, running=0) == 0  # alone, the first always starts
    assert Memory(None, None, lambda j: 1e12, lambda: 0.0).admit(pending, 1e12, 5) == 0


def test_a_jobs_own_earlier_record_gives_its_expected_peak(tmp_path, spec_data, write_spec):
    js = _jobs(tmp_path, spec_data, write_spec, 2)
    cfg = _cfg(tmp_path, peaks={js[1].id: 3 * GIB})
    _write(cfg, js[0], peak_rss_bytes=int(5 * GIB), memory={"scratch_bytes": int(GIB)})
    mem = runner.phase_memory(cfg)
    assert mem.expect(js[0]) == 6 * GIB
    assert mem.expect(js[1]) == 3 * GIB
    assert runner.phase_memory(_cfg(tmp_path, memory_bytes=0)).budget is None
    assert runner.phase_memory(_cfg(tmp_path, memory_bytes=5 * GIB)).budget == 5 * GIB


# --- a harness failure runs again, alone ----------------------------------------------


class Breaking:
    """A launcher whose ``broken`` jobs meet a harness failure ``times`` times: the worker
    reports it (HARNESS_EXIT, no record), or dies before the job (exit 1, its output)."""

    def __init__(self, broken, *, how="record", times=1):
        self.broken, self.how, self.times = dict.fromkeys(broken, times), how, None
        self.calls: list[tuple[str, bool]] = []
        self.lock = threading.Lock()

    def __call__(self, job, timeout, cpu, cfg):
        with self.lock:
            self.calls.append((job.id, cfg.alone))
            left = self.broken.get(job.id, 0)
            if left:
                self.broken[job.id] = left - 1
        if left:
            if self.how == "record":
                return Launch(memory.HARNESS_EXIT, False, 1.0,
                              f"HARNESS-FAILURE {job.id}: MemoryError: std::bad_alloc\n")
            return Launch(1, False, 1.0, "Traceback (most recent call last):\n  ...\n"
                          "Original error was: libstdc++.so.6: failed to map segment from "
                          "shared object\n")
        _write(cfg, job, **({"memory": {"ran_alone": True}} if cfg.alone else {}))
        return Launch(0, False, 1.0, f"PASS {job.id}\n")


@pytest.mark.parametrize("how", ["record", "startup"])
def test_a_harness_failure_runs_again_alone_after_the_phase(tmp_path, spec_data, write_spec,
                                                            how):
    js = _jobs(tmp_path, spec_data, write_spec, 4)
    fake = Breaking([js[1].id], how=how)
    cfg = _cfg(tmp_path, workers=3)
    s = run(js, cfg, fingerprints=FPS, launcher=fake)
    assert s.outcomes == {j.id: "PASS" for j in js} and not s.failed
    assert js[1].id in s.harness
    # Its retry comes after every other job of the phase, alone.
    assert fake.calls[-1] == (js[1].id, True)
    assert [c for c in fake.calls if c[1]] == [(js[1].id, True)]
    rec = results.read_result(cfg.results_dir, js[1])
    assert rec["memory"]["ran_alone"]


def test_a_second_harness_failure_alone_leaves_no_result(tmp_path, spec_data, write_spec):
    js = _jobs(tmp_path, spec_data, write_spec, 2)
    fake = Breaking([js[0].id], how="startup", times=2)
    cfg = _cfg(tmp_path, workers=2)
    s = run(js, cfg, fingerprints=FPS, launcher=fake)
    assert js[0].id not in s.outcomes and results.read_result(cfg.results_dir, js[0]) is None
    assert "harness failure, again when run alone" in s.failed[js[0].id]
    assert [c for c in fake.calls if c[0] == js[0].id] == [(js[0].id, False), (js[0].id, True)]


def test_an_ordinary_worker_crash_is_not_run_again(tmp_path, spec_data, write_spec):
    js = _jobs(tmp_path, spec_data, write_spec, 2)
    calls = []

    def crash(job, timeout, cpu, cfg):
        calls.append(job.id)
        return Launch(1, False, 1.0, "Traceback ... KeyError: 'x'")

    s = run(js, _cfg(tmp_path, workers=2), fingerprints=FPS, launcher=crash)
    assert sorted(calls) == sorted(j.id for j in js) and not s.harness
    assert all(v.startswith("worker exit 1") for v in s.failed.values())


# --- the worker: peak memory recorded; a harness failure recorded only alone ----------


@pytest.fixture
def worker_job(tmp_path, spec_data, write_spec, monkeypatch):
    from bench import env, worker
    from bench.capabilities import CAPABILITIES

    problems = tmp_path / "problems"
    problem = specs.load(write_spec(spec_data, directory=problems))
    job = next(j for j in jobs.jobs_for([problem]) if j.kind == CORRECTNESS)
    body = {"outcome": "PASS"}
    monkeypatch.setattr(CAPABILITIES[job.capability], "run", lambda job, problem, ctx: dict(body))
    monkeypatch.setattr(env, "fingerprint", lambda *, timing: {"bngsim": {"build_commit": "x"}})
    monkeypatch.setattr(env, "environment", lambda: {})
    # Every variable the worker writes is registered here, so it is restored.
    for k, v in {**env.SINGLE_THREAD_ENV, **env.HARNESS_ENV}.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setenv("BNGSIM_CODEGEN_CACHE_DIR", str(tmp_path / "unused"))
    monkeypatch.delenv("BENCH_CPU", raising=False)
    args = ["--job", job.id, "--problems", str(problems), "--results", str(tmp_path / "results"),
            "--cache", str(tmp_path / "cache")]
    from bench import amici_cache

    try:
        yield worker, job, args, body, tmp_path / "results"
    finally:  # the worker configures the AMICI build cache for its process
        amici_cache.timing_build(False)
        amici_cache.configure(None)


def test_a_record_holds_the_jobs_peak_memory_beside_its_wall_time(worker_job):
    worker, job, args, _, res = worker_job
    assert worker.main(args) == 0
    rec = json.loads(results.result_path(res, job).read_text())
    assert rec["peak_rss_bytes"] > 0 and rec["wall_seconds"] > 0
    assert set(rec["memory"]) == {"rss_self_bytes", "rss_children_bytes", "scratch_bytes"}


def test_a_job_the_node_ran_out_of_memory_under_is_not_recorded(worker_job, capsys):
    worker, job, args, body, res = worker_job
    body.update(outcome="EXCEPTION", bngsim_error="MemoryError: std::bad_alloc")
    assert worker.main(args) == memory.HARNESS_EXIT
    assert not results.result_path(res, job).exists()
    assert f"HARNESS-FAILURE {job.id}: MemoryError: std::bad_alloc" in capsys.readouterr().out
    # Alone on the node, what it records is its own.
    assert worker.main([*args, "--alone"]) == 0
    rec = json.loads(results.result_path(res, job).read_text())
    assert rec["outcome"] == "EXCEPTION" and rec["memory"]["ran_alone"] is True


def test_bench_run_takes_peaks_and_a_memory_budget(tmp_path, monkeypatch):
    from bench import cli, sweep_cli

    seen = {}
    monkeypatch.setattr(runner, "run", lambda js, cfg: seen.setdefault("cfg", cfg) and
                        runner.RunSummary())
    peaks = tmp_path / "peaks.json"
    peaks.write_text(json.dumps({"a/correctness": 3e9}))
    monkeypatch.setattr(cli, "_load_jobs", lambda args: [])
    assert cli.main(["run", "--peaks", str(peaks), "--memory-gb", "64",
                     "--problems", str(tmp_path), "--results", str(tmp_path / "r")]) == 0
    assert seen["cfg"].peaks == {"a/correctness": 3e9}
    assert seen["cfg"].memory_bytes == 64 * GIB
    seen.clear()
    assert cli.main(["run", "--problems", str(tmp_path), "--results", str(tmp_path / "r")]) == 0
    assert seen["cfg"].peaks == {} and seen["cfg"].memory_bytes is None
    seen.clear()
    monkeypatch.setattr(sweep_cli, "load", lambda args: ([], []))
    assert cli.main(["sweep", "run", "--memory-gb", "0", "--peaks", str(peaks)]) == 0
    assert seen["cfg"].memory_bytes == 0 and seen["cfg"].peaks == {"a/correctness": 3e9}


def test_a_sweeps_jobs_are_spread_among_the_others():
    # A task lists each sweep's jobs together; run so, 30 of one memory-heavy sweep's
    # jobs ran side by side. Spread, each sweep's share of any stretch is its share of all.
    js = [jobs.Job(cap, f"m{i}", "e", "auto", CORRECTNESS)
          for cap, n in (("settings-sens-sbml", 40), ("structure-biomodels", 40), ("rr-sbml", 8))
          for i in range(n)]
    out = runner.mixed(js)
    assert sorted(j.id for j in out) == sorted(j.id for j in js)
    for w in range(len(out) - 11):
        window = [j.capability for j in out[w:w + 12]]
        assert window.count("settings-sens-sbml") <= 7
        assert window.count("rr-sbml") <= 2
    # Each keeps its own order, and one capability alone is left as it is.
    assert [j.problem for j in out if j.capability == "rr-sbml"] == [f"m{i}" for i in range(8)]
    one = [j for j in js if j.capability == "rr-sbml"]
    assert runner.mixed(one) == one
