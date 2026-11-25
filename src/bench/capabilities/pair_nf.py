"""The network-free sweep's pair: BNGsim's RuleMonkey against its NFsim.

The ``rm-nfsim`` sweep (``bench.sweeps``) compares BNGsim's two network-free engines on the
BNG-XML BNG2.pl writes from each model -- ``nf_exact``, the embedded RuleMonkey
(``RuleMonkeySession``), and ``nf_reject``, the embedded NFsim (``NfsimSession``) --
as the BNGsim paper's NFsim-versus-RuleMonkey comparison does, reusing the ``nf``
capability's engines, seeds and verdict. The protocol is the model's representative
network-free ``simulate`` run from the seed species (``tools/build_sweep_corpora.py``).
In this sweep's records the ``bngsim`` side of the outcome vocabulary is ``nf_exact``
and the other engine ``nf_reject``: EXCEPTION means BNGsim's RuleMonkey failed,
REFERENCE_FAILED its NFsim.

**Correctness.** Each engine draws ``replicates`` trajectories in its own fork, from
its own seed block (``nf.seed_for``); the parity finding is the SSA capability's
two-sample permutation max-T test on per-cell means and variances of the model's
observables (false-alarm rate ``alpha`` = 1e-3), with bngsim's parity_core ensemble
verdict recorded beside it.

**Arbitration** of a DIFF (``bench.arbitration``): a fresh draw of both ensembles
from new seeds (a disagreement that does not recur is a false alarm of the test);
standalone NFsim through BNG2.pl (BioNetGen's NFsim 1.14.3 today; the release run's
2.0.1 once it is wired) -- the same code lineage as ``nf_reject``; standalone
RuleMonkey's ``rm_driver`` -- the same lineage as ``nf_exact``; and, where the
model's network is finite (it carries a ``generate_network``), exact SSA on it by
run_network, the one arbiter independent of both. Each is compared with each side by
the same test; its record names its lineage.

**Timing.** ``nf_exact`` and ``nf_reject`` interleaved round-robin, an ensemble of
``timing_replicates`` trajectories per repetition, each session built once, cold
(BNG2.pl's ``writeXML`` and the session's XML read are the pre-simulation cost);
standalone NFsim and ``rm_driver`` are timed beside them where a trial trajectory
costs at most ``STANDALONE_TRIAL_SECONDS`` ("where cheap"), as fresh processes whose
start-up is inside their time.
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import numpy as np

from .. import arbitration as attr
from .. import stochastic
from ..jobs import CORRECTNESS, TIMING, Job
from ..specs import Problem
from ..timing import absolute_time_stats, round_robin_interleaved
from . import nf
from ._common import correctness_timeouts, generate_network, network_size, outcome, progress, \
    reproducibility, run_isolated, threads

HARNESS_VERSION = "1"
SYSTEM, OTHER = "nf_exact", "nf_reject"
TIMING_PROTOCOL = dict(nf.TIMING_PROTOCOL)
VERDICT = dict(nf.VERDICT)
FRESH_SEED_OFFSET = 500_000
STANDALONE_TRIAL_SECONDS = 2.0
LINEAGE = {"nfsim": "same code lineage as nf_reject (NFsim)",
           "rulemonkey": "same code lineage as nf_exact (RuleMonkey)",
           "run_network": "exact SSA on the generated network: independent of both"}
REPRO_TOL = nf.REPRO_TOL
# The standalone engines timed beside the pair where cheap: the nf capability's
# references of those names (BNG2.pl's NFsim -- 2.0.1 once the nf capability wires
# it -- and rm_driver).
STANDALONE = ("nfsim", "rulemonkey")
# Planning only: seconds per trajectory by lanl/bngsim's cost tier of the model.
TIER_TRAJECTORY_SECONDS = {"original": 0.05, "fast": 0.05, "slow": 0.5, "glacial": 5.0}


def _tag(msg: str) -> None:
    progress("pair_nf", msg)


def protocol(problem: Problem) -> dict[str, Any]:
    p = dict(problem.protocol[problem.capabilities[0]])
    p.setdefault("seed", nf.DEFAULT_SEED)
    p.setdefault("timing_replicates", nf.DEFAULT_TIMING_REPLICATES)
    return p


def _nf_problem(problem: Problem) -> Problem:
    """The problem as the nf capability reads it: its protocol under ``nf``, without
    the arbiters' network generation (built only when a DIFF needs it)."""
    p = {k: v for k, v in protocol(problem).items() if k != "netgen"}
    return Problem(id=problem.id, layer=problem.layer, title=problem.title,
                   source=problem.source, publications=(), verification={},
                   capabilities=("nf",), protocol={"nf": p}, size=problem.size)


def jobs(problem: Problem, sweep) -> list[Job]:
    if problem.source.get("format") != "bngl":
        return []
    from .. import env
    from ..sweeps import SWEEP_HARNESS_VERSION

    proto = protocol(problem)
    rm = env.rulemonkey_identity()
    base = {
        "harness": f"pair_nf/{HARNESS_VERSION}/nf/{nf.HARNESS_VERSION}",
        "sweep": {"name": sweep.name, "harness": SWEEP_HARNESS_VERSION},
        "source_sha256": problem.source["sha256"],
        "protocol": proto,
        "pair": [SYSTEM, OTHER],
        "setting": {"sessions": {SYSTEM: nf.SESSION[SYSTEM], OTHER: nf.SESSION[OTHER]}},
    }
    est_c, est_t = planning_seconds(problem)
    correctness = Job(
        sweep.name, problem.id, f"{SYSTEM}-vs-{OTHER}", "auto", CORRECTNESS,
        definition={**base, "verdict": VERDICT,
                    "arbitration": {"version": attr.ATTRIBUTION_VERSION,
                                    "arbiters": list(sweep.arbiters),
                                    "fresh_seed_offset": FRESH_SEED_OFFSET,
                                    "arbiter_versions": {"rulemonkey": rm.get("version")}}},
        est_seconds=est_c, timeout_seconds=max(1800.0, 4.0 * est_c, 8 * _budget({})),
    )
    timing = Job(
        sweep.name, problem.id, f"{SYSTEM}-vs-{OTHER}", "auto", TIMING,
        definition={**base, "timing": TIMING_PROTOCOL, "timing_check": nf.REPRO_CHECK_VERSION,
                    "standalone_trial_seconds": STANDALONE_TRIAL_SECONDS},
        est_seconds=est_t, timeout_seconds=max(1800.0, 4.0 * est_t), requires=correctness.id,
    )
    return [correctness, timing]


def planning_seconds(problem: Problem) -> tuple[float, float]:
    """A tier's typical cost (lanl/bngsim's tiers order models by cost), planning only."""
    reps = int(protocol(problem)["replicates"])
    per = TIER_TRAJECTORY_SECONDS.get(problem.verification.get("tier", ""), 0.5)
    correctness = 20.0 + 2 * reps * per
    return correctness, 30.0 + 40 * per


def _budget(ctx: dict[str, Any]) -> float:
    from ..sweeps import ENGINE_BUDGET_SECONDS

    return float(ctx.get("engine_budget_seconds") or ENGINE_BUDGET_SECONDS)


def _verdict(a: np.ndarray, b: np.ndarray, seed: int, k: int, prep: dict[str, Any]
             ) -> dict[str, Any]:
    v = stochastic.two_sample_verdict(
        a, b, alpha=VERDICT["alpha"], permutations=VERDICT["permutations"],
        stop_exceedances=VERDICT["stop_exceedances"],
        seed=int(np.random.SeedSequence([int(seed), int(k), 11]).generate_state(1)[0]),
        times=nf.times(prep["nf"]), species=prep["names"])
    if "reason" not in v:
        v["parity_core"] = stochastic.parity_core_verdict(a, b)
    return v


def _short(v: dict[str, Any]) -> dict[str, Any]:
    return {k: v.get(k) for k in ("passed", "p_value", "z_max", "replicates", "reason")
            if k in v}


def run_correctness(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    try:
        prep = nf._prepare(_nf_problem(problem), ctx)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"[:1000]}
    proto, info = prep["proto"], prep["info"]
    workdir = Path(ctx["workdir"])
    budget = _budget(ctx)
    info["engine_budget_seconds"] = budget
    timeout = min(float(ctx["subprocess_timeout"]), budget)
    n, seed = int(proto["replicates"]), int(proto["seed"])

    def isolated(name: str, fn) -> dict[str, Any]:
        _tag(f"{name}: start (budget {budget:g} s; {threads()} threads)")
        out = run_isolated(fn, budget, workdir / "isolated" / name.replace(" ", "_"))
        _tag(f"{name}: {out.get('error') or 'done'} after {out['seconds']:.1f} s")
        return out

    rec: dict[str, Any] = {}
    stacks: dict[str, np.ndarray] = {}
    configs: dict[str, Any] = {}
    for name in (SYSTEM, OTHER):
        out = isolated(name, nf._cold_bngsim(name, prep, n, nf.seed_for(name, seed)))
        if "error" in out:
            rec[f"{name}_error"] = out["error"]
        else:
            stacks[name], configs[name] = out["trajectory"], out["config"]
    info["engines"] = configs
    verdicts: dict[str, Any] = {}
    if len(stacks) == 2:
        verdicts[OTHER] = _verdict(stacks[SYSTEM], stacks[OTHER], seed, 0, prep)
    passed = None if not verdicts else bool(verdicts[OTHER].get("passed"))
    result = outcome(rec.get(f"{SYSTEM}_error"),
                     {OTHER: rec[f"{OTHER}_error"]} if f"{OTHER}_error" in rec else {}, 1, passed)
    if result == "EXCEPTION" and str(rec.get(f"{SYSTEM}_error", "")).startswith("TIMEOUT"):
        result = "TIMEOUT"
    rec.update({"outcome": result, "measurements": info})
    if verdicts:
        rec["verdicts"] = verdicts
    if result == "DIFF":
        rec["attribution"], extra = arbitrate(problem, prep, stacks, sweep, isolated, workdir,
                                              timeout, n, seed)
        stacks.update(extra)
    rec["_trajectories"] = {"time": nf.times(prep["nf"]),
                            "species": np.asarray(prep["names"], dtype=str),
                            **{k: np.asarray(v, dtype=np.float64) for k, v in stacks.items()}}
    return rec


def arbitrate(problem: Problem, prep: dict[str, Any], stacks: dict[str, np.ndarray], sweep,
              isolated, workdir: Path, timeout: float, n: int, seed: int):
    checks: list[dict[str, Any]] = []
    arrays: dict[str, np.ndarray] = {}
    # A fresh draw of both ensembles.
    fresh = {}
    for name in (SYSTEM, OTHER):
        out = isolated(f"fresh {name}", nf._cold_bngsim(
            name, prep, n, nf.seed_for(name, seed) + FRESH_SEED_OFFSET))
        if "error" not in out:
            fresh[name] = out["trajectory"]
            arrays[f"fresh_{name}"] = out["trajectory"]
    if len(fresh) == 2:
        v = _verdict(fresh[SYSTEM], fresh[OTHER], seed, 1, prep)
        checks.append(attr.check(
            "fresh draw", [] if not v.get("passed") else [attr.NEITHER],
            "the disagreement recurs on new seeds" if not v.get("passed") else
            "the disagreement does not recur on new seeds", verdict=_short(v)))
    else:
        checks.append(attr.check("fresh draw", [], "a fresh ensemble did not complete"))
    # Third engines.
    for name in sweep.arbiters:
        label = f"third engine {name}"
        if name == "run_network":
            netgen = protocol(problem).get("netgen")
            if not netgen:
                checks.append(attr.check(label, [], "no finite network: the model names no "
                                         "generate_network"))
                continue
            try:
                pre = "".join(s.render() + "\n" for s in prep["nf"].phases[0].sets)
                net, secs = generate_network(prep["text"], pre + netgen, workdir / "netgen",
                                             timeout=timeout)
                prep["net"] = net
                prep["info"]["ssa_netgen_seconds"] = secs
                prep["info"]["network"] = network_size(net)
            except Exception as exc:  # noqa: BLE001
                checks.append(attr.check(label, [], f"network generation failed: {exc}"[:300]))
                continue
        reason = nf._unsupported(name, prep)
        if reason:
            checks.append(attr.check(label, [], reason[:300]))
            continue
        out = isolated(f"arbiter {name}", nf._cold_reference(
            name, prep, n, nf.seed_for(name, seed), workdir / f"arb_{name}", timeout))
        if "error" in out:
            checks.append(attr.check(label, [], f"{name} failed: {out['error']}"[:300]))
            continue
        t = out["trajectory"]
        arrays[f"arbiter_{name}"] = t
        vs = _verdict(stacks[SYSTEM], t, seed, 10 + len(checks), prep)
        vo = _verdict(stacks[OTHER], t, seed, 20 + len(checks), prep)
        c = attr.third_engine(name, vs.get("passed"), vo.get("passed"), OTHER, system=SYSTEM)
        c.update(lineage=LINEAGE.get(name), vs_nf_exact=_short(vs), vs_nf_reject=_short(vo))
        checks.append(c)
    return attr.combine(checks), arrays


def run_timing(job: Job, problem: Problem, ctx: dict[str, Any], sweep) -> dict[str, Any]:
    try:
        prep = nf._prepare(_nf_problem(problem), ctx)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"[:1000]}
    proto, info = prep["proto"], prep["info"]
    workdir = Path(ctx["workdir"])
    timeout = float(ctx["subprocess_timeout"])
    k, seed = int(proto["timing_replicates"]), int(proto["seed"])
    info["timing_replicates"] = k
    engines: dict[str, Any] = {}
    anchors: dict[str, np.ndarray] = {}
    presim: dict[str, Any] = {}
    rec: dict[str, Any] = {}
    # An engine out of its budget in the correctness job would only be so again here,
    # in-process and unbounded: record it and time the others.
    timed_out = correctness_timeouts(job, ctx, [OTHER])
    for name in (SYSTEM, OTHER):
        if name in timed_out:
            rec[f"{name}_error"] = (f"TIMEOUT in the correctness job, so not timed "
                                    f"({timed_out[name]})")
            continue
        t0 = time.perf_counter()
        eng = nf.BngsimNF(name, prep["xml"], prep["nf"], prep["names"])
        build = time.perf_counter() - t0
        anchors[name] = nf._summary(eng.ensemble(k, nf.seed_for(name, seed)))
        engines[name] = eng
        presim[name] = {"xml_seconds": info.get("xml_seconds"), "session_seconds": build,
                        "total_seconds": float(info.get("xml_seconds") or 0.0) + build}
    limit = float(job.definition.get("standalone_trial_seconds", STANDALONE_TRIAL_SECONDS))
    for name in STANDALONE:
        reason = nf._unsupported(name, prep)
        if reason:
            rec[f"{name}_skipped"] = reason[:300]
            continue
        try:
            eng = nf._build_reference(name, prep, workdir, timeout=timeout)
            t0 = time.perf_counter()
            eng.ensemble(1, nf.seed_for(name, seed))
            trial = time.perf_counter() - t0
            if trial > limit:
                rec[f"{name}_skipped"] = (f"not cheap: a trial trajectory took {trial:.2f} s "
                                          f"(more than {limit:g} s)")
                continue
            engines[name] = eng
            presim[name] = {"role": "fresh subprocess per trajectory (start-up inside)"}
        except Exception as exc:  # noqa: BLE001
            rec[f"{name}_error"] = f"{type(exc).__name__}: {exc}"[:400]
    _tag(f"interleaved timing of {', '.join(engines)}, {k} trajectories per ensemble")
    runs = {name: (lambda e=eng, s=nf.seed_for(name, seed): e.ensemble(k, s))
            for name, eng in engines.items()}
    reps = round_robin_interleaved(runs, captures={n: nf._summary for n in runs},
                                   **job.definition["timing"])
    outputs = {n: reps["engines"][n].pop("outputs") for n in runs}
    repro = {}
    for name in runs:
        if name in anchors:
            repro[name] = reproducibility(anchors[name], outputs[name], REPRO_TOL)
        else:
            repro[name] = reproducibility(outputs[name][0], outputs[name][1:], REPRO_TOL)
    times_ = absolute_time_stats({n: reps["engines"][n]["seconds"] for n in runs})
    per_traj = {n: {key: t[key] / k for key in ("median_seconds", "ci_low", "ci_high")}
                for n, t in times_.items()}
    rec.update({
        "outcome": "PASS" if all(r["passed"] for r in repro.values()) else "NOT_REPRODUCIBLE",
        "measurements": {**info, "engines": {n: e.config() for n, e in engines.items()},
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
