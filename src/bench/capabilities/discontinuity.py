"""bngsim's discontinuity suite as routine, opt-in standards jobs.

One job per case (``opt_in="discontinuity"``, so an ordinary ``bench run``
leaves the 102 cases out; ``bench submit 'discontinuity/'`` runs them). A job
builds its case for AMICI, runs every point on bngsim and AMICI, and judges
each against the suite's exact answer. The per-point rows are the set's real
result and live under ``results/standards/discontinuity/``; the job's own
record is the case's summary, so ``bench submit`` can schedule, resume and
report it like any other job.

The cases are generated into ``problems/standards/`` by
``tools/build_discontinuity_specs.py`` from the vendored suite, as DSMTS's are.
There is no timing job: this is a correctness/conformance set.
"""

from __future__ import annotations

import os
import time
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from typing import Any

from .. import discontinuity as suite
from .. import env
from ..jobs import CORRECTNESS, Job
from ..specs import Problem

CAPABILITY = "discontinuity"
HARNESS_VERSION = "1"
ENGINES = "bngsim-amici"
SETTING = "default"
BIG_BUILDS = frozenset({"many_switches_3000", "many_switches_300"})
#: ``many_switches_3000``'s AMICI build does not fit the usual one-hour build
#: budget (it was killed at that budget on the first cluster run); give it four.
BUILD_BUDGETS = {"many_switches_3000": 4 * 3600.0}
#: Classes that mean the engine did not do what the case requires. AMICI's
#: ``cannot_express`` is not one: a case AMICI cannot be given is a result.
FAILED = frozenset({
    "refused", "answered_where_none_exists", "wrong_warned", "wrong_silent",
    "solver_failure", "crashed", "timeout",
})
#: Classes that say the run itself was not a measurement.
BROKEN = frozenset({"harness_error", "reference_failed"})


def protocol(problem: Problem) -> dict[str, Any]:
    return dict(problem.protocol_for(CAPABILITY))


def _estimate(problem: Problem) -> tuple[float, float]:
    """Planning estimate and per-job timeout for one case.

    The estimate only packs Slurm tasks; the timeout is the hard limit. The two
    largest AMICI builds get the room #220 gave them (a build may use the
    one-hour build budget, and ``many_switches_3000``'s points have a longer
    point budget of their own).
    """
    case = protocol(problem)["case"]
    n = int(problem.size.get("points", 0))
    est = max(120.0, 90.0 + 0.6 * n)
    if case == "many_switches_3000":
        est = max(est, 5 * 3600.0)
    elif case == "many_switches_300":
        est = max(est, 1800.0)
    timeout = max(1800.0, min(8 * 3600.0, 4 * est))
    if case == "many_switches_3000":
        timeout = 8 * 3600.0
    return est, timeout


def jobs(problem: Problem) -> list[Job]:
    if problem.source.get("format") != "python":
        return []
    proto = protocol(problem)
    est, timeout = _estimate(problem)
    definition = {
        "harness": f"{CAPABILITY}/{HARNESS_VERSION}",
        "vendored_harness": suite.HARNESS_VERSION,
        "suite": suite.suite_identity(),
        "case": proto["case"],
        "slice": bool(proto.get("slice", False)),
        # AMICI is not in the global fingerprint; a result that used it is keyed
        # on it here, as the other AMICI-using capabilities do.
        "amici": env.amici_version(),
    }
    return [
        Job(
            CAPABILITY,
            problem.id,
            ENGINES,
            SETTING,
            CORRECTNESS,
            definition=definition,
            est_seconds=est,
            timeout_seconds=timeout,
            opt_in=CAPABILITY,
        )
    ]


def _results_root(ctx: dict[str, Any]) -> Path:
    return Path(ctx["results_dir"]) / "standards" / suite.NAME


def _coverage_entry(cache: Path, case_name: str) -> dict[str, Any]:
    import json

    path = cache / suite.NAME / "coverage" / f"{case_name}.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _rows(results: Path, engine: str, case_name: str) -> list[dict[str, Any]]:
    path = suite.rows_path(results, engine, case_name)
    return suite.read_rows(path) if path.exists() else []


def _class_counts(rows: list[dict[str, Any]]) -> dict[str, int]:
    return dict(Counter(suite.classify(r) for r in rows))


def _outcome(counts: dict[str, dict[str, int]]) -> str:
    classes = set().union(*(set(c) for c in counts.values())) if counts else set()
    if classes & BROKEN:
        return "EXCEPTION"
    if classes & FAILED:
        return "DIFF"
    return "PASS"


def run(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    if job.kind != CORRECTNESS:
        raise ValueError(f"discontinuity has no {job.kind} job")
    proto = protocol(problem)
    case_name = proto["case"]
    use_slice = bool(proto.get("slice", False))
    case = suite.by_name()[case_name]
    cache = Path(ctx["cache_dir"])
    results = _results_root(ctx)
    point_budget = 1800.0 if case_name == "many_switches_3000" else suite.DEFAULT_POINT_BUDGET
    build_budget = BUILD_BUDGETS.get(case_name, suite.DEFAULT_BUILD_BUDGET)
    # One compiler process per AMICI build, as #220 ran it; the two largest get
    # more. The worker has already pinned this job to one CPU.
    os.environ["AMICI_PARALLEL_COMPILE"] = "8" if case_name in BIG_BUILDS else "1"
    started = time.perf_counter()

    suite.prepare(
        SimpleNamespace(case=case_name, family="", shard="", cache=cache,
                        point_budget=point_budget, build_budget=build_budget),
        aggregate=False,
    )
    entry = _coverage_entry(cache, case_name)
    base: dict[str, Any] = {
        "case": case_name,
        "family": case.family,
        "points": len(suite.slice_points(case) if use_slice else suite.points(case)),
        "engines": list(suite.ENGINES),
        "amici_coverage": entry,
    }
    try:
        # fresh: a job's rows must be the rows of this job's key, never a
        # previous build's. A failed job leaves partial rows; the next run of
        # it starts the case over.
        suite.run(SimpleNamespace(
            case=case_name, family="", shard="1/1", engine="both", slice=use_slice,
            cache=cache, results=results, point_budget=point_budget,
            build_budget=build_budget, fresh=True,
        ))
    except Exception as exc:  # noqa: BLE001 - the job records why it has no result
        return {
            "outcome": "EXCEPTION",
            "error": f"{type(exc).__name__}: {exc}"[:1000],
            "measurements": {**base, "elapsed_sec": round(time.perf_counter() - started, 3)},
        }

    rows = {e: _rows(results, e, case_name) for e in suite.ENGINES}
    want = {case.key(p) for p in (suite.slice_points(case) if use_slice else suite.points(case))}
    for engine, got in rows.items():
        keys = [r["key"] for r in got]
        missing, extra = want - set(keys), set(keys) - want
        if len(keys) != len(set(keys)) or missing or extra:
            return {
                "outcome": "EXCEPTION",
                "error": (f"{engine}: {len(keys)} rows, {len(want)} points, "
                          f"{len(want - set(keys))} missing, {len(set(keys) - want)} unknown, "
                          f"{len(keys) - len(set(keys))} twice"),
                "measurements": {**base, "elapsed_sec": round(time.perf_counter() - started, 3)},
            }
    counts = {e: _class_counts(rows[e]) for e in suite.ENGINES}
    outcome = _outcome(counts)
    bngsim_rows = rows["bngsim"]
    known_marked = sum(1 for r in bngsim_rows if r.get("known"))
    known_wrong = sum(1 for r in bngsim_rows
                      if r.get("known") and suite.classify(r) in (FAILED | BROKEN))
    left_out = [r for r in bngsim_rows if r.get("left_out_by_suite")]
    measurements = {
        **base,
        "counts": counts,
        "passed": {e: not (set(counts[e]) & (FAILED | BROKEN)) for e in suite.ENGINES},
        "known_marked": known_marked,
        "known_wrong": known_wrong,
        "left_out_by_suite": {
            "points": len(left_out),
            "counts": _class_counts(left_out),
        },
        "owes_refusal": sum(1 for r in bngsim_rows if r.get("owes_refusal")),
        "elapsed_sec": round(time.perf_counter() - started, 3),
    }
    return {
        "outcome": outcome,
        "measurements": measurements,
        "verdicts": {
            CAPABILITY: {
                "passed": outcome == "PASS",
                "bngsim": measurements["passed"]["bngsim"],
                "amici": measurements["passed"]["amici"],
            }
        },
    }


__all__ = ["CAPABILITY", "HARNESS_VERSION", "jobs", "run"]