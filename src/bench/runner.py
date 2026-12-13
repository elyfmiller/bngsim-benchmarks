"""Run jobs: serially, or as a pool of worker processes on one node.

Correctness jobs run first, at ``workers`` concurrency. Timing jobs run after,
at ``timing_workers`` concurrency (1 unless a node-sharing check has shown that
more do not disturb the ratios), and only for problems whose correctness job
passed on this build.

A deadline (``until``) bounds the run, for allocations with a wall-time limit:
a job is not started unless its estimated cost fits before the deadline less a
safety margin, and a job still running when the deadline arrives is stopped
without a result, so the next run picks it up. Finished jobs are never lost:
each one wrote its own result file.

Memory bounds a phase's workers as well as cores (``bench.memory``): a job starts
beside others only when the peaks expected of the jobs running and its own fit the
node's memory budget and the node has that much available now, and each capability's
(each sweep's) correctness jobs are spread among the others' (``mixed``). A job a node out of
memory broke (a harness failure) runs again once, alone, after the other jobs of its
phase, and is never recorded as the model's outcome.
"""

from __future__ import annotations

import dataclasses
import os
import signal
import subprocess
import sys
import time
from collections.abc import Callable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .jobs import CORRECTNESS, TIMING, Job
from .results import freshness_key, key_parts, status, write_result


@dataclass(frozen=True)
class Launch:
    returncode: int | None
    timed_out: bool
    seconds: float
    output: str = ""
    # The harness source as the worker was launched (env.read_harness_source),
    # which a TIMEOUT record names: the worker that ran the job writes nothing.
    harness_source: dict[str, Any] | None = None


@dataclass
class RunConfig:
    problems_dir: Path
    results_dir: Path
    cache_dir: Path
    workers: int = 1
    timing_workers: int = 1
    until: float | None = None  # epoch seconds
    margin_seconds: float = 60.0
    limit: int | None = None  # launch at most this many jobs
    force: bool = False
    python: str = sys.executable
    quiet: bool = False
    # The jobs are a sweep's (bench.sweeps) and problems_dir is the sweeps root.
    sweeps: bool = False
    # The memory the jobs running at once may take, by their expected peaks: None, the
    # node's (``memory.node_memory``) times ``memory.MEMORY_FRACTION``; 0, no limit.
    memory_bytes: float | None = None
    # Each job's expected peak (job id to bytes; ``--peaks``), where its own earlier
    # record does not give one.
    peaks: dict[str, float] = field(default_factory=dict)
    # The job runs alone, again after a harness failure (the worker's --alone).
    alone: bool = False


@dataclass
class RunSummary:
    launched: list[str] = field(default_factory=list)
    outcomes: dict[str, str] = field(default_factory=dict)
    deferred: list[str] = field(default_factory=list)  # did not fit before the deadline
    cut: list[str] = field(default_factory=list)  # stopped at the deadline, no result
    skipped: dict[str, str] = field(default_factory=dict)  # fresh / blocked / waiting
    failed: dict[str, str] = field(default_factory=dict)  # worker crashed, no result
    # Jobs a harness failure broke (the node out of memory), each run again alone: why.
    harness: dict[str, str] = field(default_factory=dict)
    done: int = 0  # jobs finished, for progress


Launcher = Callable[[Job, float, "int | None", RunConfig], Launch]

# The longest single wait on a worker. poll() takes its wait in milliseconds as a C int,
# so a wait above 2,147,483 s raises OverflowError; a longer timeout is waited in pieces.
MAX_WAIT_SECONDS = 2_000_000.0


def subprocess_launcher(job: Job, timeout: float, cpu: int | None, cfg: RunConfig) -> Launch:
    """Run ``job`` in a fresh worker process; kill its whole process group on timeout."""
    cmd = [
        cfg.python, "-m", "bench.worker", "--job", job.id,
        "--problems", str(cfg.problems_dir), "--results", str(cfg.results_dir),
        "--cache", str(cfg.cache_dir), "--subprocess-timeout", str(job.timeout_seconds),
    ]
    if job.part is not None:
        cmd += ["--part", job.part]
    if cfg.sweeps:
        cmd.append("--sweeps")
    if cfg.alone:
        cmd.append("--alone")
    if job.whole_node:
        cmd.append("--whole-node")
    from . import env as bench_env

    source = bench_env.read_harness_source()
    env = dict(os.environ)
    if job.whole_node:
        # A sharding timing measures the whole node's parallel speed: an
        # inherited pin would put every shard on one core.
        env.pop("BENCH_CPU", None)
    elif cpu is not None:
        env["BENCH_CPU"] = str(cpu)
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env,
        start_new_session=True,
    )
    deadline = t0 + max(timeout, 0.0)
    while True:
        left = max(deadline - time.perf_counter(), 0.0)
        try:
            out, _ = proc.communicate(timeout=min(left, MAX_WAIT_SECONDS))
            return Launch(proc.returncode, False, time.perf_counter() - t0, out or "", source)
        except subprocess.TimeoutExpired:
            if time.perf_counter() < deadline:
                continue
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except OSError:
                proc.kill()
            out, _ = proc.communicate()
            return Launch(None, True, time.perf_counter() - t0, out or "", source)


def _cpu_slots(n: int) -> list[int | None]:
    if hasattr(os, "sched_getaffinity"):
        cpus = sorted(os.sched_getaffinity(0))
        if len(cpus) >= n:
            return cpus[:n]
    return [None] * n


def _timeout_record(job: Job, fp: dict[str, Any], launch: Launch) -> dict[str, Any]:
    from . import env

    return {
        "schema": 1,
        "job_id": job.id,
        "capability": job.capability,
        "problem": job.problem,
        "engines": job.engines,
        "setting": job.setting,
        "kind": job.kind,
        "outcome": "TIMEOUT",
        "error": f"stopped after {job.timeout_seconds:g} s",
        "key": freshness_key(job, fp),
        "key_parts": key_parts(job, fp),
        # The code the stopped worker was launched on, not this runner's.
        "environment": {**env.environment(), "harness_source": (
            launch.harness_source if launch.harness_source is not None
            else env.read_harness_source())},
        "wall_seconds": launch.seconds,
        # Where the job was when it was stopped: the worker's last progress lines.
        "output_tail": _tail(launch.output),
    }


def _tail(output: str, n: int = 20) -> list[str]:
    return [ln[:400] for ln in (output or "").strip().splitlines()[-n:]]


@dataclass
class Memory:
    """How much memory a phase's jobs may hold at once, and what each is expected to
    take (``bench.memory``)."""
    budget: float | None  # bytes the expected peaks of the running jobs may sum to
    floor: float | None  # bytes left available when a job starts beside others
    expect: Callable[[Job], float]
    available: Callable[[], float | None]

    def admit(self, pending: list[Job], held: float, running: int, scan: int = 200,
              window: float | None = None) -> int | None:
        """The index in ``pending`` of the job to start now beside ``running`` jobs that
        are expected to hold ``held`` bytes, or None to wait for one to end. Alone, the
        first job always starts. Otherwise the first job starts if it fits (the budget,
        and the memory available now less the floor). If it does not, a later one
        starts where it fits beside the room the first one needs, so a heavy job is not
        passed over for good; or where it fits now and is planned to end within
        ``window`` (when the first running job is planned to end), before the first job
        could start anyway."""
        if self.budget is None or not running or not pending:
            return 0 if pending else None
        room = self.budget - held
        now = self.available()

        def fits(n: float, beside: float = 0.0) -> bool:
            return n + beside <= room and (
                now is None or self.floor is None or now - n - beside >= self.floor)

        head = self.expect(pending[0])
        if fits(head):
            return 0
        for i in range(1, min(len(pending), scan)):
            n = self.expect(pending[i])
            if fits(n, head) or (window is not None and pending[i].est_seconds <= window
                                 and fits(n)):
                return i
        return None


def phase_memory(cfg: RunConfig) -> Memory:
    """``Memory`` for ``cfg``: its budget (``memory_bytes``, else the node's), and each
    job's expected peak from its own earlier record, else ``peaks``, else the default
    (the larger of the record's and ``peaks``' where both give one)."""
    from . import memory
    from .results import read_result

    node = memory.node_memory()
    if cfg.memory_bytes is None:
        budget = memory.MEMORY_FRACTION * node if node else None
    else:
        budget = float(cfg.memory_bytes) if cfg.memory_bytes > 0 else None
    cache: dict[str, float] = {}

    def expect(job: Job) -> float:
        if job.task_id not in cache:
            if job.part is not None:
                # A part is planned from its own stored part, never from its job's record
                # or history, which the run that scores the job wrote.
                own = memory.expected_peak(_part_record(cfg.results_dir, job))
                given = None
            else:
                try:
                    own = memory.expected_peak(read_result(cfg.results_dir, job))
                except Exception:  # noqa: BLE001 - an unreadable record plans nothing
                    own = None
                given = cfg.peaks.get(job.id)
            known = [v for v in (own, given) if v]
            cache[job.task_id] = max(known) if known else memory.DEFAULT_PEAK_BYTES
        return cache[job.task_id]

    return Memory(budget=budget, floor=memory.FLOOR_FRACTION * node if node else None,
                  expect=expect, available=memory.available)


def _part_record(results_dir: Path, job: Job) -> dict[str, Any] | None:
    import json

    from .results import parts_dir

    try:
        return json.loads((parts_dir(results_dir, job) / f"{job.part}.json")
                          .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _run_phase(
    jobs: list[Job],
    workers: int,
    cfg: RunConfig,
    fingerprints: dict[str, dict[str, Any]],
    summary: RunSummary,
    launcher: Launcher,
    clock: Callable[[], float],
    total: int,
    mem: Memory | None = None,
    rerun: bool = False,
) -> None:
    from . import memory

    # A whole-node job (a sharding timing) runs with no other job beside it and
    # with the node's cores. Split it out of a mixed phase; a lone one proceeds
    # here, and ``subprocess_launcher`` gives it the whole node.
    whole = [j for j in jobs if j.whole_node]
    if whole and len(jobs) > 1:
        normal = [j for j in jobs if not j.whole_node]
        if normal:
            _run_phase(normal, workers, cfg, fingerprints, summary, launcher, clock,
                       total, mem, rerun)
        for job in whole:
            _run_phase([job], 1, cfg, fingerprints, summary, launcher, clock, total,
                       mem, rerun)
        return

    pending = list(jobs)
    slots = _cpu_slots(workers)
    free = list(slots)
    running: dict[Future, tuple[Job, float, int | None]] = {}
    held: dict[Future, float] = {}
    ends: dict[Future, float] = {}  # when each running job is planned to end
    mem = mem or phase_memory(cfg)
    waited: set[str] = set()
    again: list[Job] = []  # broken by a harness failure: run again, alone, after the phase
    if workers == 1 and not cfg.alone:
        # One worker: each job runs with no other beside it, so what it meets is its own.
        cfg = dataclasses.replace(cfg, alone=True)
    in_a_row = 0  # harness failures in a row, alone

    def log(msg: str) -> None:
        if not cfg.quiet:
            print(msg, flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        while pending or running:
            while pending and free:
                if cfg.limit is not None and len(summary.launched) >= cfg.limit:
                    pending.clear()
                    break
                if cfg.until is not None:
                    # A job that would overrun the deadline is set aside first, so it
                    # holds no memory back from the jobs that can still run.
                    remaining = cfg.until - clock() - cfg.margin_seconds
                    while pending and remaining < pending[0].est_seconds:
                        summary.deferred.append(pending.pop(0).task_id)
                    if not pending:
                        break
                window = (min(ends.values()) - clock()) if ends else None
                i = mem.admit(pending, sum(held.values()), len(running), window=window)
                if i is None:
                    head = pending[0]
                    if head.id not in waited:
                        waited.add(head.id)
                        log(f"memory: {head.task_id} (expected {memory.gib(mem.expect(head))}) "
                            f"waits for room: {len(running)} jobs running expect "
                            f"{memory.gib(sum(held.values()))} of {memory.gib(mem.budget)}, "
                            f"{memory.gib(mem.available())} available")
                    break
                job = pending.pop(i)
                timeout = job.timeout_seconds
                if cfg.until is not None:
                    remaining = cfg.until - clock() - cfg.margin_seconds
                    if remaining < job.est_seconds:
                        summary.deferred.append(job.task_id)
                        continue
                    timeout = min(timeout, remaining)
                cpu = free.pop(0)
                summary.launched.append(job.task_id)
                fut = pool.submit(launcher, job, timeout, cpu, cfg)
                running[fut] = (job, timeout, cpu)
                held[fut] = mem.expect(job)
                ends[fut] = clock() + job.est_seconds
            if not running:
                break
            done, _ = wait(list(running), return_when=FIRST_COMPLETED)
            from .results import read_result

            for fut in done:
                job, timeout, cpu = running.pop(fut)
                held.pop(fut, None)
                ends.pop(fut, None)
                free.append(cpu)
                summary.done += 1
                n = summary.done
                of = total + len(summary.harness)  # with the jobs that run again
                try:
                    launch = fut.result()
                except Exception as exc:  # noqa: BLE001
                    summary.failed[job.id] = f"launcher error: {exc}"
                    log(f"[{n}/{of}] LAUNCH-ERROR {job.id}: {exc}")
                    continue
                if launch.timed_out and job.part is not None:
                    # A part keeps no record of its own: the next run runs it again.
                    summary.cut.append(job.task_id)
                    log(f"[{n}/{of}] CUT {job.task_id} ({launch.seconds:.1f}s)")
                    continue
                broke = _harness(launch)
                if broke and not cfg.alone:
                    summary.harness[job.task_id] = broke
                    again.append(job)
                    log(f"[{n}/{of}] HARNESS-FAILURE {job.task_id} ({launch.seconds:.1f}s): "
                        f"{broke}; it runs again, alone, after this phase")
                    continue
                if broke:  # alone too: a worker that cannot run here at all
                    in_a_row += 1
                    summary.failed[job.task_id] = f"harness failure, again when run alone: {broke}"
                    log(f"[{n}/{of}] HARNESS-FAILED {job.task_id}: {summary.failed[job.task_id]}")
                    if rerun and in_a_row >= ALONE_IN_A_ROW and pending:
                        # Not memory, then, but the environment: the rest would fail alike.
                        for j in pending:
                            summary.failed[j.task_id] = (f"not run again: {in_a_row} jobs in a "
                                                         f"row failed alone too ({broke})")
                        log(f"{len(pending)} jobs not run again: {in_a_row} in a row failed "
                            "alone too, so the environment is broken, not the node's memory full")
                        pending.clear()
                    continue
                in_a_row = 0
                if job.part is not None:
                    if launch.returncode != 0:
                        tail = launch.output.strip().splitlines()[-5:]
                        summary.failed[job.task_id] = (f"worker exit {launch.returncode}: "
                                                       + " | ".join(tail))
                        log(f"[{n}/{of}] PART-FAILED {job.task_id}: "
                            f"{summary.failed[job.task_id]}")
                    else:
                        summary.outcomes[job.task_id] = "PART_STORED"
                        log(f"[{n}/{of}] PART_STORED      {job.task_id} ({launch.seconds:.1f}s)")
                    continue
                if launch.timed_out:
                    if timeout < job.timeout_seconds:
                        summary.cut.append(job.id)
                        last = _tail(launch.output, 1)
                        log(f"[{n}/{of}] CUT (deadline) {job.id}"
                            + (f" -- last: {last[0]}" if last else ""))
                    else:
                        write_result(
                            cfg.results_dir, job,
                            _timeout_record(job, fingerprints[job.kind], launch),
                        )
                        summary.outcomes[job.id] = "TIMEOUT"
                        last = _tail(launch.output, 1)
                        log(f"[{n}/{of}] TIMEOUT {job.id} ({launch.seconds:.1f}s)"
                            + (f" -- last: {last[0]}" if last else ""))
                    continue
                rec = read_result(cfg.results_dir, job)
                if launch.returncode != 0 or rec is None:
                    tail = launch.output.strip().splitlines()[-5:]
                    summary.failed[job.id] = f"worker exit {launch.returncode}: " + " | ".join(tail)
                    log(f"[{n}/{of}] WORKER-FAILED {job.id}: {summary.failed[job.id]}")
                    continue
                summary.outcomes[job.id] = rec.get("outcome", "?")
                log(f"[{n}/{of}] {rec.get('outcome', '?'):<16} {job.id} ({launch.seconds:.1f}s)")
    if again:
        # One at a time, so each has the node's memory to itself: what it records then
        # is its own, a memory error included.
        log(f"running {len(again)} jobs again, one at a time, after a harness failure")
        _run_phase(again, 1, dataclasses.replace(cfg, alone=True), fingerprints, summary,
                   launcher, clock, total, mem, rerun=True)


# Jobs in a row that fail alone too before the rest of a phase's reruns are given up: a
# whole environment that cannot load its libraries is not a node out of memory.
ALONE_IN_A_ROW = 3


def _harness(launch: Launch) -> str | None:
    """Why a worker's job met a harness failure, or None: the worker said so (it wrote no
    record, ``memory.HARNESS_EXIT``), or it died with an out-of-memory signature in its
    output (before its job began, or in it), or the kernel killed it (SIGKILL, which
    the runner sends only at a timeout, so the kernel's out-of-memory killer)."""
    from . import memory

    if launch.timed_out or launch.returncode in (0, None):
        return None
    if launch.returncode == -signal.SIGKILL:
        return "killed by SIGKILL, not at its timeout: the kernel's out-of-memory killer"
    return memory.harness_failure(launch.output) or (
        "the worker reported a harness failure"
        if launch.returncode == memory.HARNESS_EXIT else None)



def mixed(jobs: list[Job]) -> list[Job]:
    """``jobs`` with each capability's (each sweep's) spread evenly over the whole list,
    each in its own order from a point of its own. A task lists a sweep's jobs together,
    and alike jobs often need alike memory (one sweep's AMICI builds, its sensitivities
    of large models): run side by side, dozens of them can fill a node's memory, where
    spread among the others' they rarely meet. Each capability starts at its own point
    of the list (the g-th of G at g/G of it, wrapping around), so the sweeps of one
    corpus, whose models come in one order, do not run one model's jobs side by side."""
    groups: dict[str, list[Job]] = {}
    for j in jobs:
        groups.setdefault(j.capability, []).append(j)
    count = len(groups)
    keyed = [(((i + 0.5) / len(js) + g / count) % 1.0, g, i, j)
             for g, js in enumerate(groups.values()) for i, j in enumerate(js)]
    return [k[3] for k in sorted(keyed, key=lambda k: k[:3])]


def run(
    jobs: list[Job],
    cfg: RunConfig,
    *,
    fingerprints: dict[str, dict[str, Any]] | None = None,
    launcher: Launcher = subprocess_launcher,
    clock: Callable[[], float] = time.time,
) -> RunSummary:
    if fingerprints is None:
        from .results import fingerprints_now

        fingerprints = fingerprints_now()
    by_id = {j.id: j.whole() for j in jobs}
    summary = RunSummary()
    # A DIFF a reviewed attribution puts on the reference lets its timing run.
    from . import attribution

    notes = attribution.beside(cfg.problems_dir)

    def todo(kind: str) -> list[Job]:
        out = []
        for j in jobs:
            if j.kind != kind or j.part is not None:
                continue
            st = status(j, cfg.results_dir, fingerprints, by_id, attributions=notes)
            if st.state in ("missing", "stale") or (cfg.force and st.state == "fresh"):
                out.append(j)
            else:
                summary.skipped[j.id] = st.state
        return out

    # Parts of split jobs (Job.parts) run first; a part already stored under the
    # job's current key is not run again. Then each split job whose every part is
    # stored -- by this run or by another task's -- runs itself, which scores the
    # stored parts; the run that stores a job's last part is the one that sees
    # that, so a split job is scored once its parts are all in.
    from .results import part_fresh

    parts = [j for j in jobs if j.part is not None]
    for j in parts:
        if not cfg.force and part_fresh(cfg.results_dir, j, j.part, fingerprints[j.kind]):
            summary.skipped[j.task_id] = "fresh"
    todo_parts = [j for j in parts if j.task_id not in summary.skipped]
    whole: dict[str, Job] = {}
    for j in parts:
        whole.setdefault(j.id, j.whole())
    first = mixed(todo(CORRECTNESS))
    total = len(todo_parts) + len(first) + len(whole) + sum(1 for j in jobs if j.kind == TIMING)
    # The parts start first: each is the longest piece of a job too long to run whole.
    _run_phase(todo_parts + first, cfg.workers, cfg, fingerprints, summary, launcher, clock,
               total)
    scoring = []
    for jid, j in whole.items():
        done = all(part_fresh(cfg.results_dir, j, p, fingerprints[j.kind]) for p in j.parts)
        st = status(j, cfg.results_dir, fingerprints, by_id, attributions=notes)
        if st.state == "fresh" and not cfg.force:
            summary.skipped[jid] = "fresh"
        elif done:
            # What is left to do is the scoring: plan it as that.
            scoring.append(dataclasses.replace(j, est_seconds=j.remainder_seconds))
        else:
            summary.skipped[jid] = "waiting for its parts"
    _run_phase(scoring, cfg.workers, cfg, fingerprints, summary, launcher, clock, total)
    # Timing jobs are judged after the correctness phase: a correctness job that
    # just passed unblocks its timing job in the same run.
    for jid in [j.id for j in jobs if j.kind == TIMING]:
        summary.skipped.pop(jid, None)
    second = todo(TIMING)
    _run_phase(second, cfg.timing_workers, cfg, fingerprints, summary, launcher, clock, total)
    return summary
