"""The exact-SSA sweep's pair: BNGsim against BioNetGen's run_network on the same network.

The ``bngsim-runnetwork-ssa`` sweep (``bench.sweeps``) compares BNGsim's exact SSA
(``Simulator(method="ssa")``) with run_network's direct method (``-p ssa``, a fresh
process per trajectory, as BNG2.pl runs ``simulate({method=>"ssa"})``) on every model
of the ``bngl-ssa`` corpus: the ``bngl-ode`` models whose network is small enough for
an ensemble, by a probe of run_network's own (``tools/build_ssa_subset.py``). It
reuses the ``ssa`` capability's engines, network preparation (BNG2.pl's network,
every non-integer initial count rounded half up for every engine), seeds and verdict
unchanged.

**Correctness.** Each engine draws the entry's ``replicates`` trajectories in its own
fork under the sweep's per-engine budget, from its own seed block (``ssa.seed_for``),
on the uniform grid of ``n_steps + 1`` points over ``[0, t_end]``. The parity finding
is the ssa capability's permutation max-T test on per-cell means and variances of
the species (false-alarm rate ``alpha`` = 1e-3), with bngsim's parity_core ensemble
verdict beside it. The outcome follows ``_common.pair_outcome``: PASS, DIFF, EXCEPTION
(BNGsim failed), REFERENCE_FAILED (run_network failed), BAD_TEST (BNGsim failed beside
run_network, not out of time), TIMEOUT (BNGsim ran out of its budget, whatever
run_network did). The ssa
suites refute no reference on a disagreement, and neither does this sweep: a
disagreement stays DIFF, with its attribution.

**Arbitration** of a DIFF (``bench.arbitration``): a fresh draw of both ensembles from
new seeds (a disagreement that does not recur is a false alarm of the test); COPASI's
direct method and libRoadRunner's gillespie on the SBML exported from the same
network (each only where it simulates this network's jump process exactly:
libRoadRunner fires the SBML rate law, wrong on a repeated reactant); and, where every
propensity is at most linear in the state, the network's exact means and variances,
computed by the harness from the ``.net`` with no simulator (``ssa.exact_moments``).
Each is compared with each side by the same test.

**Timing** runs only where the two agreed (PASS): BNGsim and run_network interleaved
round-robin, an ensemble of ``timing_replicates`` trajectories per repetition with the
same seeds every round (so every kept repetition must reproduce the first exactly),
reported per trajectory. BNGsim's load and propensity compile are its pre-sim cost,
its first ensemble timed apart (``first_solve``); run_network reads the ``.net`` inside
every trajectory, so it has no pre-sim apart from its solve.
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import numpy as np

from .. import arbitration as attr
from .. import env
from ..jobs import CORRECTNESS, TIMING, Job
from ..specs import Problem
from ..timing import absolute_time_stats, round_robin_interleaved
from . import ssa
from ._common import COUNT_ROUNDING, correctness_failures, engine_role, first_solves, \
    isolated_trial, pair_outcome, progress, reproducibility, run_isolated, threads

# Bump when this module's computation changes; every result it wrote goes stale.
# 2: a fixed species in a compartment (``@cell::$X``) is read as fixed (bench.netfile),
#    so the exact moments an arbitration compares with hold it at its amount (two
#    bngl-ssa models, whose sources were read as species the reactions consume).
HARNESS_VERSION = "2"
# A timing-only part of the key (as pair_ode's): 2, run_network is timed on its
# processes alone, each trajectory's output read after the timed call, and launched
# from a copy on the job's node-local scratch (``env.run_network_staged``).
FRESH_PROCESS_TIMING = {"run_network": 2}
# A sweep times a model only where its two engines agreed (pair_ode.TIMED_AFTER).
TIMED_AFTER = ("PASS",)
TIMING_PROTOCOL = dict(ssa.TIMING_PROTOCOL)
VERDICT = dict(ssa.VERDICT)
# New seeds for the fresh draw, inside each engine's own block (ssa.SEED_BLOCK apart).
FRESH_SEED_OFFSET = 500_000
REPRO_TOL = ssa.REPRO_TOL
ANALYTIC = "exact_moments"
# What run_network's pre-sim is: none apart from its solve.
NO_PRESIM = ("a fresh run_network process per trajectory: its .net read and set-up are "
             "inside every trajectory's time")
# Fixed relabelling indices of each comparison (never the run order).
COMPARISON = {"pair": 0, "fresh": 1, "copasi": 2, "roadrunner": 4, ANALYTIC: 6}


def _tag(msg: str) -> None:
    progress("pair_ssa", msg)


def protocol(problem: Problem) -> dict[str, Any]:
    p = dict(problem.protocol[problem.capabilities[0]])
    p.setdefault("seed", ssa.DEFAULT_SEED)
    p.setdefault("timing_replicates", ssa.DEFAULT_TIMING_REPLICATES)
    return p


def _ssa_problem(problem: Problem) -> Problem:
    """The problem as the ssa capability reads it: its protocol under ``ssa``."""
    return Problem(id=problem.id, layer=problem.layer, title=problem.title,
                   source=problem.source, publications=(), verification={},
                   capabilities=("ssa",), protocol={"ssa": protocol(problem)},
                   size=problem.size)


def _versions(names) -> dict[str, Any]:
    ids = {"roadrunner": env.roadrunner_identity, "copasi": env.copasi_identity,
           "run_network": env.bionetgen_identity}
    return {n: ids[n]().get("version") for n in sorted(set(names)) if n in ids}


def jobs(problem: Problem, sweep) -> list[Job]:
    if problem.source.get("format") != "bngl":
        return []
    from ..sweeps import SWEEP_HARNESS_VERSION

    proto = protocol(problem)
    base = {
        "harness": f"pair_ssa/{HARNESS_VERSION}/ssa/{ssa.HARNESS_VERSION}",
        "sweep": {"name": sweep.name, "harness": SWEEP_HARNESS_VERSION},
        "source_sha256": problem.source["sha256"],
        "protocol": proto,
        "pair": sweep.pair,
        "setting": {"method": "ssa", "propensities": "auto"},
        "model_preparation": COUNT_ROUNDING,
        "reference_versions": _versions([sweep.pair]),
    }
    est_c, est_t = planning_seconds(problem)
    correctness = Job(
        sweep.name, problem.id, sweep.engines, "auto", CORRECTNESS,
        definition={**base, "verdict": VERDICT,
                    "arbitration": {"version": attr.ATTRIBUTION_VERSION,
                                    "arbiters": list(sweep.arbiters),
                                    "exact_moments": "where every propensity is at most "
                                                     "linear (stochastic.linear_moments)",
                                    "fresh_seed_offset": FRESH_SEED_OFFSET,
                                    "arbiter_versions": _versions(sweep.arbiters)}},
        est_seconds=est_c, timeout_seconds=max(1800.0, 4.0 * est_c, 8 * _budget({})),
    )
    fresh = ({"timed_unit": {sweep.pair: FRESH_PROCESS_TIMING[sweep.pair]}}
             if sweep.pair in FRESH_PROCESS_TIMING else {})
    timing = Job(
        sweep.name, problem.id, sweep.engines, "auto", TIMING,
        definition={**base, "timing": TIMING_PROTOCOL, "timing_check": ssa.REPRO_CHECK_VERSION,
                    **fresh},
        est_seconds=est_t, timeout_seconds=max(1800.0, 4.0 * est_t), requires=correctness.id,
        requires_outcomes=TIMED_AFTER,
    )
    return [correctness, timing]


def planning_seconds(problem: Problem) -> tuple[float, float]:
    """Planning only: the ssa capability's cost per trajectory, from the probe's
    run_network seconds and events (``size.ssa_ms_run_network``, ``size.ssa_events``)."""
    proto = protocol(problem)
    per = ssa.trajectory_seconds(problem)
    n, k = int(proto.get("replicates", 100)), int(proto["timing_replicates"])
    both = per.get("bngsim", 1e-3) + per.get("run_network", 0.01)
    correctness = 20.0 + n * both + ssa.VERDICT_SECONDS
    tp = TIMING_PROTOCOL
    rnd = k * both
    measured = max(tp["min_rounds"] * rnd, min(tp["budget_seconds"] + rnd, tp["max_rounds"] * rnd))
    return correctness, 40.0 + (tp["warmup_rounds"] + 1) * rnd + measured


def _budget(ctx: dict[str, Any]) -> float:
    from ..sweeps import ENGINE_BUDGET_SECONDS

    return float(ctx.get("engine_budget_seconds") or ENGINE_BUDGET_SECONDS)


def _short(v: dict[str, Any]) -> dict[str, Any]:
    return {k: v.get(k) for k in ("passed", "p_value", "z_max", "replicates", "reason")
            if k in v}


# --------------------------------------------------------------------------- #
# Correctness
# --------------------------------------------------------------------------- #
def run_correctness(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    try:
        prep = ssa._prepare(_ssa_problem(problem), ctx)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"[:1000]}
    proto, info = prep["proto"], prep["info"]
    workdir = Path(ctx["workdir"])
    budget = _budget(ctx)
    info["engine_budget_seconds"] = budget
    timeout = min(float(ctx["subprocess_timeout"]), budget)
    n, seed = int(proto["replicates"]), int(proto["seed"])
    pair = sweep.pair

    def isolated(name: str, fn) -> dict[str, Any]:
        _tag(f"{name}: start (budget {budget:g} s; {threads()} threads)")
        out = run_isolated(fn, budget, workdir / "isolated" / name.replace(" ", "_"))
        _tag(f"{name}: {out.get('error') or 'done'} after {out['seconds']:.1f} s")
        return out

    rec: dict[str, Any] = {}
    stacks: dict[str, np.ndarray] = {}
    out = isolated("bngsim", ssa._cold_bngsim(prep, n, ssa.seed_for("bngsim", seed)))
    if "error" in out:
        rec["bngsim_error"] = out["error"]
    else:
        stacks["bngsim"], info["bngsim"] = out["trajectory"], out["config"]
    out = isolated(pair, ssa._cold_reference(pair, prep, n, ssa.seed_for(pair, seed),
                                             workdir / pair / "rn", timeout))
    if "error" in out:
        rec[f"{pair}_error"] = out["error"]
    else:
        stacks[pair] = out["trajectory"]
        info["references"] = {pair: out["config"]}

    verdicts: dict[str, Any] = {}
    if len(stacks) == 2:
        verdicts[pair] = ssa._two_sample(stacks["bngsim"], stacks[pair], COMPARISON["pair"],
                                         prep)
    passed = None if not verdicts else bool(verdicts[pair].get("passed"))
    result = pair_outcome(rec.get("bngsim_error"), rec.get(f"{pair}_error"), passed)
    names = prep["species_names"]
    info["ensembles"] = {k: ssa._final_moments(v, names) for k, v in stacks.items()}
    rec.update({"outcome": result, "measurements": info})
    if verdicts:
        rec["verdicts"] = verdicts
    if result == "DIFF":
        rec["attribution"], extra = arbitrate(prep, stacks, sweep, isolated, workdir, timeout,
                                              n, seed)
        stacks.update(extra)
    rec["_trajectories"] = {"time": ssa.times(proto), "species": np.asarray(names, dtype=str),
                            **{k: np.asarray(v, dtype=np.float64) for k, v in stacks.items()}}
    return rec


def arbitrate(prep: dict[str, Any], stacks: dict[str, np.ndarray], sweep, isolated,
              workdir: Path, timeout: float, n: int, seed: int
              ) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    """The checks of ``bench.arbitration`` on a DIFF, and their ensembles."""
    pair = sweep.pair
    bn, ref = stacks["bngsim"], stacks[pair]
    checks: list[dict[str, Any]] = []
    arrays: dict[str, np.ndarray] = {}
    # A fresh draw of both ensembles.
    fresh = {}
    for name, fn in (
            ("bngsim", ssa._cold_bngsim(prep, n, ssa.seed_for("bngsim", seed) + FRESH_SEED_OFFSET)),
            (pair, ssa._cold_reference(pair, prep, n, ssa.seed_for(pair, seed) + FRESH_SEED_OFFSET,
                                       workdir / f"fresh_{pair}" / "rn", timeout))):
        out = isolated(f"fresh {name}", fn)
        if "error" not in out:
            fresh[name] = arrays[f"fresh_{name}"] = out["trajectory"]
    if len(fresh) == 2:
        v = ssa._two_sample(fresh["bngsim"], fresh[pair], COMPARISON["fresh"], prep)
        checks.append(attr.check(
            "fresh draw", [] if not v.get("passed") else [attr.NEITHER],
            "the disagreement recurs on new seeds" if not v.get("passed") else
            "the disagreement does not recur on new seeds", verdict=_short(v)))
    else:
        checks.append(attr.check("fresh draw", [], "a fresh ensemble did not complete"))
    # Third engines on the exported SBML, where they simulate this jump process.
    for name in sweep.arbiters:
        label = f"third engine {name}"
        reason = ssa._unsupported(name, prep)
        if reason:
            checks.append(attr.check(label, [], reason[:300]))
            continue
        out = isolated(f"arbiter {name}", ssa._cold_reference(
            name, prep, n, ssa.seed_for(name, seed), workdir / f"arb_{name}" / "rn", timeout))
        if "error" in out:
            checks.append(attr.check(label, [], f"{name} failed: {out['error']}"[:300]))
            continue
        t = arrays[f"arbiter_{name}"] = out["trajectory"]
        k = COMPARISON.get(name, 8)
        vb = ssa._two_sample(bn, t, k, prep)
        vo = ssa._two_sample(ref, t, k + 1, prep)
        c = attr.third_engine(name, vb.get("passed"), vo.get("passed"), pair)
        c.update(vs_bngsim=_short(vb), **{f"vs_{pair}": _short(vo)})
        checks.append(c)
    # The exact moments, where the network's propensities are all at most linear.
    label = "exact moments"
    try:
        t_end, n_steps = ssa._grid(prep["proto"])
        if prep.get("network") is None:
            raise RuntimeError("the .net could not be read: "
                               + str(prep["info"].get("netfile_error", "unknown error")))
        from .. import stochastic

        moments = stochastic.linear_moments(prep["network"], t_end, n_steps)
    except Exception as exc:  # noqa: BLE001 - not a first-order network
        checks.append(attr.check(label, [], f"not applicable: {exc}"[:300]))
    else:
        vb = ssa._analytic(bn, moments, prep)
        vo = ssa._analytic(ref, moments, prep)
        c = attr.third_engine(ANALYTIC, vb.get("passed"), vo.get("passed"), pair)
        c.update(check=label, vs_bngsim=_short(vb), **{f"vs_{pair}": _short(vo)})
        checks.append(c)
    return attr.combine(checks), arrays


# --------------------------------------------------------------------------- #
# Timing
# --------------------------------------------------------------------------- #
def timed_ensemble(engine, k: int, seed: int):
    """What a timing job times of an engine's ensemble of ``k``, and the capture of
    its summary after each timed call: run_network's ``k`` processes alone
    (``launch_ensemble``), their output read outside the timed region; any other
    engine's ensemble as it draws it."""
    if hasattr(engine, "launch_ensemble"):
        return (lambda: engine.launch_ensemble(k, seed),
                lambda out: ssa._summary(engine.read_ensemble(out)))
    return (lambda: engine.ensemble(k, seed)), ssa._summary


def run_timing(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    if sweep.pair not in FRESH_PROCESS_TIMING:
        return _run_timing(job, problem, ctx, sweep)
    # run_network is launched from a copy on the job's node-local scratch, and the
    # record says where it ran (as in pair_ode).
    with env.run_network_staged(Path(ctx["workdir"]) / "launch") as where:
        rec = _run_timing(job, problem, ctx, sweep)
    if isinstance(rec.get("measurements"), dict):
        rec["measurements"]["run_network_launch"] = where
    return rec


def _run_timing(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    try:
        prep = ssa._prepare(_ssa_problem(problem), ctx)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"[:1000]}
    proto, info = prep["proto"], prep["info"]
    workdir = Path(ctx["workdir"])
    timeout = float(ctx["subprocess_timeout"])
    k, seed = int(proto["timing_replicates"]), int(proto["seed"])
    info["timing_replicates"] = k
    pair = sweep.pair

    # BNGsim cold: load and propensity compile, then a first ensemble, timed apart,
    # which anchors the warm ones.
    t0 = time.perf_counter()
    bngsim = ssa._build_bngsim(prep)
    t1 = time.perf_counter()
    anchor = ssa._summary(bngsim.ensemble(k, ssa.seed_for("bngsim", seed)))
    first_seconds = {"bngsim": time.perf_counter() - t1}
    info["bngsim_cold_seconds"] = time.perf_counter() - t0
    info["bngsim"] = bngsim.config()
    engines: dict[str, Any] = {"bngsim": bngsim}
    rec: dict[str, Any] = {}
    failed = correctness_failures(job, ctx, [pair])
    if pair in failed:
        rec[f"{pair}_error"] = f"failed in the correctness job, so not timed ({failed[pair][:300]})"
    else:
        def trial():
            eng = ssa._build_reference(pair, prep, out_prefix=workdir / "trial" / pair / "rn",
                                       timeout=timeout)
            eng.ensemble(1, ssa.seed_for(pair, seed))

        err, _ = isolated_trial(trial, _budget(ctx), workdir / "isolated" / pair)
        if err is not None:
            rec[f"{pair}_error"] = err[:400]
        else:
            try:
                other = ssa._build_reference(pair, prep, out_prefix=workdir / pair / "rn",
                                             timeout=timeout)
                engines[pair] = other
                info["references"] = {pair: other.config()}
            except Exception as exc:  # noqa: BLE001
                rec[f"{pair}_error"] = f"{type(exc).__name__}: {exc}"[:400]

    _tag(f"interleaved timing of {', '.join(engines)}, {k} trajectories per ensemble")
    units = {name: timed_ensemble(eng, k, ssa.seed_for(name, seed))
             for name, eng in engines.items()}
    runs = {n: u[0] for n, u in units.items()}
    reps = round_robin_interleaved(runs, captures={n: u[1] for n, u in units.items()},
                                   **job.definition["timing"])
    outputs = {n: reps["engines"][n].pop("outputs") for n in runs}
    repro = {"bngsim": reproducibility(anchor, outputs["bngsim"], REPRO_TOL)}
    if pair in engines:
        repro[pair] = reproducibility(outputs[pair][0], outputs[pair][1:], REPRO_TOL)
    times_ = absolute_time_stats({n: reps["engines"][n]["seconds"] for n in runs})
    per_traj = {n: {key: t[key] / k for key in ("median_seconds", "ci_low", "ci_high")}
                for n, t in times_.items()}
    cfg = info["bngsim"]
    presim = {"bngsim": {"load_seconds": cfg.get("load_seconds"),
                         "codegen_seconds": cfg.get("codegen_seconds"),
                         "total_seconds": float(cfg.get("load_seconds") or 0.0)
                         + float(cfg.get("codegen_seconds") or 0.0)}}
    if pair in engines:
        presim[pair] = {"total_seconds": None, "role": NO_PRESIM}
    roles = {n: engine_role(n) for n in engines}
    rec.update({
        "outcome": "PASS" if all(r["passed"] for r in repro.values()) else "NOT_REPRODUCIBLE",
        "measurements": {**info, "engine_roles": roles,
                         "first_solve": first_solves(first_seconds, reps, roles),
                         "repetitions": reps, "reproducibility": repro, "times": times_,
                         "times_per_trajectory": per_traj, "presim": presim},
    })
    return rec


def run(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    if job.kind == CORRECTNESS:
        return run_correctness(job, problem, ctx, sweep)
    if job.kind == TIMING:
        return run_timing(job, problem, ctx, sweep)
    raise ValueError(f"unknown job kind {job.kind!r}")
