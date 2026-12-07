#!/usr/bin/env python3
"""Build the exact-SSA sweep's corpus (``sweeps/corpora/bngl-ssa.json``): the BNGL models
whose generated network is small enough for an exact-SSA ensemble (docs/sweeps.md §2).

    python tools/build_ssa_subset.py --scratch DIR [--bngsim ~/bngsim] [--workers 8]

The candidates are the ``bngl-ode`` models, on their ODE time course, and, with
``--bngsim`` (a lanl/bngsim checkout, read only, at the commit ``bngl-ode`` pins), the
models of bng_parity's stochastic track whose own actions run exact SSA (its jobs
whose methods include ``ssa``; none is in ``bngl-ode``), on the time course of their
own representative SSA ``simulate`` (the longest, as bng_parity picks it) and their
own ``generate_network``.

Run it in the bench environment (BioNetGen fetched): it generates each model's
network with BNG2.pl, rounds its initial counts half up to whole molecules (what
every SSA engine then reads, ``_common.round_counts``), and draws ONE trajectory of
exact SSA from it with BioNetGen's own run_network (``-p ssa``), seed 1, on the
model's time course. The probe is BNGsim-independent, so the subset cannot leave out
a model because BNGsim would have been slow or wrong on it.

**The rule.** A candidate is a member when

1. its time course starts at 0 (the exact-SSA engines' runs start there);
2. its network has at most ``MAX_SPECIES`` species (an ensemble's stored arrays stay
   a few hundred MB);
3. the probe trajectory finishes within ``PROBE_SECONDS`` of wall time, so that an
   ensemble of 100 such trajectories can fit the sweeps' 20-minute engine budget;
4. the probe fires at least one and at most ``MAX_EVENTS`` reaction events
   (run_network's ``TOTAL STEPS``): with none, nothing happens to compare; with
   more, an ensemble is hours of run_network; and
5. its ensemble, ``replicates`` times the probe's seconds, is at most
   ``ENSEMBLE_SHARE`` of the sweeps' per-engine budget: the probe is one
   trajectory, drawn beside 8 others on one node, and a correctness node runs a
   worker per core (basal_egfr_signaling_hela_s3's run_network ensemble took 661 s
   in the bngsim 0.19.0 sweeps, against the 534 s its probe plans), so a member near
   the budget would read as BioNetGen's timeout when the cause is the budget.

Every other model is listed in ``excluded`` with the rule it breaks and the probe's
numbers. Each member's protocol is its ODE time course on at most ``MAX_INTERVALS``
output intervals (the comparison is of distributions on a grid, not of the ODE
output's resolution), with its ensemble sizes set by the probe: ``replicates``
trajectories per engine (1000 where the probe took at most ``CHEAP_SECONDS``, else
100) and ``timing_replicates`` per timed ensemble. The probe's events, seconds and
BioNetGen version are kept in the entry (``probe``), so the subset is reproducible
and its cost visible. The subset is fixed in the manifest, not re-decided per run:
re-run this tool when the ``bngl-ode`` corpus or the BioNetGen pin changes. To
apply a rule change alone to the committed members, edit the manifest by hand, or
pass the probes they were built from (``--probes``: a scratch file of ``{id: {"probe",
"network"} or {"reason"}}``, not committed; one can be written from the manifest's
members' ``probe`` and ``size`` and its excluded entries' ``reason``): probing again
on another node moves every member whose probe time crosses an ensemble-size
threshold (``CHEAP_SECONDS``, 1 s) or a rule's bound, and each move changes that
member's protocol, so its jobs go stale.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

MAX_SPECIES = 2000
PROBE_SECONDS = 10.0
MAX_EVENTS = 1_000_000
MAX_INTERVALS = 100
CHEAP_SECONDS = 0.1
# The share of the sweeps' per-engine budget (sweeps.ENGINE_BUDGET_SECONDS) a member's
# planned ensemble may take (rule 5).
ENSEMBLE_SHARE = 0.5
SEED = 1
_STEPS_RE = re.compile(r"TOTAL STEPS:\s*(\d+)")
_NO_RATE_RE = re.compile(r"^0 reaction\(s\) have nonzero rate", re.MULTILINE)


def _intervals(n_steps: int) -> int:
    """The SSA grid: the ODE time course's own intervals, or ``MAX_INTERVALS`` evenly
    spaced over the same span where it has more."""
    return min(int(n_steps), MAX_INTERVALS)


def ensemble_sizes(probe_seconds: float) -> tuple[int, int]:
    """(replicates, timing_replicates) for a member, from its probe's wall time."""
    if probe_seconds <= CHEAP_SECONDS:
        return 1000, 100
    if probe_seconds <= 1.0:
        return 100, 20
    return 100, 5


def probe(entry: dict, cache_dir: str, scratch: str) -> dict:
    """One model's probe: network generation, whole counts, one run_network SSA
    trajectory. Returns what the manifest records."""
    from bench import env, fetch
    from bench.capabilities import ssa
    from bench.capabilities._common import generate_network, network_size, round_counts

    proto = entry["protocol"]
    out: dict = {"id": entry["id"]}
    if float(proto.get("t_start", 0.0)) != 0.0:
        out["reason"] = f"its time course starts at t = {proto['t_start']:g}, not 0"
        return out
    work = Path(tempfile.mkdtemp(prefix="probe-", dir=scratch))
    try:
        model = fetch.model_file(entry["source"], cache_dir)
        net, netgen_s = generate_network(model.read_text(encoding="utf-8"), proto["netgen"],
                                         work / "netgen", timeout=600.0)
        net, _ = round_counts(net, net.with_name("model.prepared.net"))
        size = network_size(net)
    except Exception as exc:  # noqa: BLE001
        out["reason"] = f"network generation failed: {type(exc).__name__}: {exc}"[:300]
        return out
    out["network"] = size
    if size.get("species", 0) > MAX_SPECIES:
        out["reason"] = f"{size['species']} species, more than {MAX_SPECIES}"
        return out
    grid = {"t_end": float(proto["t_end"]), "n_steps": _intervals(proto["n_steps"])}
    cmd = ssa.run_network_command(net, grid, work / "probe", ssa.seed_for("run_network", SEED))
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, input=ssa.edgepop_replies(net), capture_output=True,
                              text=True, timeout=PROBE_SECONDS, check=False, cwd=work)
    except subprocess.TimeoutExpired:
        out["reason"] = f"one run_network trajectory takes more than {PROBE_SECONDS:g} s"
        out["probe"] = {"seconds": None}
        return out
    seconds = time.perf_counter() - t0
    m = _STEPS_RE.search(proc.stdout or "")
    out["probe"] = {"seconds": round(seconds, 4), "events": int(m.group(1)) if m else None,
                    "bionetgen": env.bionetgen_identity().get("version"),
                    "cpu_model": env.host_identity().get("cpu_model")}
    if proc.returncode != 0 or m is None:
        text = f"{proc.stdout}\n{proc.stderr}"
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        said = next((ln for ln in lines if ln.startswith("Error")), lines[-1] if lines else "")
        how = (f"killed by signal {-proc.returncode}" if proc.returncode < 0
               else f"exit {proc.returncode}")
        # run_network refuses a negative propensity (exact SSA is not defined there), and
        # crashes on a network none of whose reactions has a non-zero rate.
        if _NO_RATE_RE.search(text):
            said = "no reaction has a non-zero rate; " + said
        out["reason"] = f"run_network's probe trajectory failed ({how}): {said[:200]}"
        return out
    events = out["probe"]["events"]
    if events < 1:
        out["reason"] = "no reaction fires in the probe trajectory: nothing to compare"
    elif events > MAX_EVENTS:
        out["reason"] = f"{events} events in one trajectory, more than {MAX_EVENTS}"
    out["netgen_seconds"] = round(netgen_s, 3)
    return out


def ssa_track(checkout: Path, commit: str, have: set[str]) -> tuple[list[dict], list[dict]]:
    """bng_parity's exact-SSA models (methods include ``ssa``) not already candidates,
    as corpus entries on their own SSA time course; and those with none that resolves."""
    sys.path.insert(0, str(ROOT / "tools"))
    import build_sweep_corpora as bsc

    recs = bsc._bng_records(checkout, commit)
    jobs = bsc.show_json(checkout, commit, f"{bsc.BNG}/jobs.json")["jobs"]
    out, skipped = [], []
    for j in jobs:
        if "ssa" not in j["params"]["methods"]:
            continue
        mid = j["model_id"]
        if bsc.bngl_id(mid) in have:
            continue
        rec = recs[mid]
        text = bsc.show(checkout, commit, f"{bsc.BNG}/models/{rec['vendored']}")
        sp = bsc.nf_spec(text, methods=("ssa",))
        if sp is None:
            skipped.append({"model": mid, "id": bsc.bngl_id(mid),
                            "reason": "no exact-SSA simulate action whose t_end resolves"})
            continue
        g = bsc._GEN_NETWORK_RE.search(bsc._strip_comments(text))
        netgen = re.sub(r"\s+", "", g.group(0)) if g else "generate_network({overwrite=>1})"
        out.append({"id": bsc.bngl_id(mid), "model": mid,
                    "source": bsc._bng_source(rec, commit, checkout), "origin": bsc._origin(rec),
                    "class": bsc.provenance_class(mid),
                    "license": (rec.get("license") or {}).get("spdx"),
                    "protocol": {"netgen": netgen, "t_start": float(sp["t_start"]),
                                 "t_end": float(sp["t_end"]), "n_steps": int(sp["n_steps"])},
                    "horizon": "model", "track": "ssa"})
    return out, skipped


def max_ensemble_seconds() -> float:
    """Rule 5's bound on a member's planned ensemble, in seconds."""
    from bench.sweeps import ENGINE_BUDGET_SECONDS

    return ENSEMBLE_SHARE * ENGINE_BUDGET_SECONDS


def build(corpus: dict, probes: dict[str, dict], extra: list[dict] = (),
          skipped: list[dict] = (), track_pin: dict | None = None) -> dict:
    models, excluded = [], list(skipped)
    bound = max_ensemble_seconds()
    for e in [*corpus["models"], *extra]:
        p = probes[e["id"]]
        if "reason" not in p:
            reps = ensemble_sizes(p["probe"]["seconds"])[0]
            planned = reps * p["probe"]["seconds"]
            if planned > bound:
                p = {**p, "reason": f"an ensemble of {reps} trajectories plans {planned:.0f} s, "
                                    f"more than {bound:.0f} s ({ENSEMBLE_SHARE:g} of the "
                                    "per-engine budget)"}
        if "reason" in p:
            excluded.append({"model": e["model"], "id": e["id"], "reason": p["reason"],
                             **({"probe": p["probe"]} if p.get("probe") else {})})
            continue
        reps, timing_reps = ensemble_sizes(p["probe"]["seconds"])
        proto = {"netgen": e["protocol"]["netgen"], "t_end": float(e["protocol"]["t_end"]),
                 "n_steps": _intervals(e["protocol"]["n_steps"]), "replicates": reps,
                 "timing_replicates": timing_reps}
        # The probe's cost, as the ssa capability plans from it (planning only).
        size = {**p["network"], "ssa_events": p["probe"]["events"],
                "ssa_ms_run_network": round(1000.0 * p["probe"]["seconds"], 2)}
        models.append({**{k: v for k, v in e.items() if k not in ("protocol", "size")},
                       "protocol": proto, "size": size, "probe": p["probe"]})
    built = {"corpus": "bngl-ode", "bngl_ode_built_from": corpus["built_from"],
             "tool": "tools/build_ssa_subset.py"}
    if track_pin:
        built["ssa_track"] = track_pin
    return {
        "corpus": "bngl-ssa", "schema": 1,
        "built_from": built,
        "rule": {"max_species": MAX_SPECIES, "probe_seconds": PROBE_SECONDS,
                 "max_events": MAX_EVENTS, "max_ensemble_seconds": bound,
                 "max_intervals": MAX_INTERVALS,
                 "cheap_seconds": CHEAP_SECONDS, "seed": SEED,
                 "probe": "one run_network -p ssa trajectory of the whole-count network"},
        "n_models": len(models), "excluded": excluded, "models": models,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--corpus", type=Path, default=ROOT / "sweeps" / "corpora" / "bngl-ode.json")
    ap.add_argument("--out", type=Path, default=ROOT / "sweeps" / "corpora" / "bngl-ssa.json")
    ap.add_argument("--cache", default=str(ROOT / ".cache"), help="downloads (default: ./.cache)")
    ap.add_argument("--scratch", type=Path, required=True,
                    help="a scratch directory for the networks and probes")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--probes", type=Path, help="write (and reuse) each model's probe here")
    ap.add_argument("--bngsim", type=Path,
                    help="a lanl/bngsim checkout (read only): add bng_parity's exact-SSA track")
    args = ap.parse_args(argv)
    corpus = json.loads(args.corpus.read_text(encoding="utf-8"))
    extra, skipped, track_pin = [], [], None
    if args.bngsim:
        commit = corpus["built_from"]["commit"]
        extra, skipped = ssa_track(args.bngsim, commit, {m["id"] for m in corpus["models"]})
        track_pin = {"repo": "lanl/bngsim", "commit": commit,
                     "files": ["parity_checks/bng_parity/manifest.json",
                               "parity_checks/bng_parity/jobs.json"]}
    args.scratch.mkdir(parents=True, exist_ok=True)
    probes: dict[str, dict] = {}
    if args.probes and args.probes.exists():
        probes = json.loads(args.probes.read_text(encoding="utf-8"))
    todo = [e for e in [*corpus["models"], *extra] if e["id"] not in probes]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {e["id"]: pool.submit(probe, e, args.cache, str(args.scratch)) for e in todo}
        for i, (mid, f) in enumerate(futs.items(), 1):
            probes[mid] = f.result()
            print(f"[{i}/{len(futs)}] {mid}: {probes[mid].get('reason') or probes[mid]['probe']}",
                  flush=True)
            if args.probes and i % 25 == 0:
                args.probes.write_text(json.dumps(probes, indent=1), encoding="utf-8")
    if args.probes:
        args.probes.write_text(json.dumps(probes, indent=1), encoding="utf-8")
    doc = build(corpus, probes, extra, skipped, track_pin)
    sys.path.insert(0, str(ROOT / "tools"))
    from build_sweep_corpora import dump

    args.out.write_text(dump(doc), encoding="utf-8")
    print(f"{doc['n_models']} members, {len(doc['excluded'])} excluded -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
