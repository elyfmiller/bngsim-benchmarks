"""The sweeps' reports: one row per model per sweep, and the cost of the full sweeps.

    reports/sweeps/<sweep>.json, <sweep>.csv   every model's row
    reports/sweeps/summary.md                  per sweep: outcomes, attributions, times

A row is the sweep's one parity finding for the model -- the outcome, the worst
disagreement and, for a DIFF, its attribution -- beside the pair of absolute timings:
each engine's pre-simulation cost (load, code generation, compile, measured once,
cold) and its warm solve (median with a bootstrap 95% CI). A timing is shown only
beside a current correctness result that lets it run (PASS or REFERENCE_FAILED), as
in the suites (docs/DESIGN.md §6.3); otherwise the row says why it is withheld. The
ratio column is a derived view (the other engine's solve over BNGsim's), never stored.
"""

from __future__ import annotations

import csv
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

from . import arbitration as attr
from .jobs import CORRECTNESS, TIMING
from .results import freshness_key, read_result, unmet_requirement

COLUMNS = ("model", "class", "species", "reactions", "outcome", "finding", "worst",
           "attribution", "attributed_wrong", "bngsim_presim_s", "bngsim_solve_s",
           "bngsim_solve_ci", "other_presim_s", "other_solve_s", "other_solve_ci",
           "ratio_other_over_bngsim", "timing", "current")


def _worst(rec: dict[str, Any]) -> str:
    """The worst disagreement in the record's verdicts, as a short cell."""
    cells = []
    for name, v in (rec.get("verdicts") or {}).items():
        w = ((v.get("species_check") or {}).get("worst") or {})
        if w:
            err = w.get("err_over_peak", w.get("error_over_peak"))
            cells.append(f"{name}: {w.get('species')} {err:.2g}" if isinstance(err, float)
                         else f"{name}: {w.get('species')}")
        tr = (v.get("trajectory") or {}).get("worst") or {}
        if tr:
            cells.append(f"{name} trajectory: {tr.get('species')} {tr.get('err_over_peak', 0):.2g}")
        sw = (v.get("sensitivity") or {}).get("worst") or {}
        if sw:
            err = sw.get("error")
            cells.append(f"{name} sensitivity: d{sw.get('output')}/d{sw.get('parameter')} "
                         + (f"{err:.2g}" if isinstance(err, float) else str(err)))
        if v.get("p_value") is not None:
            cells.append(f"{name}: p={v['p_value']:.3g}")
    return "; ".join(cells)


def _finding(rec: dict[str, Any] | None) -> str:
    if rec is None:
        return "missing"
    out = rec.get("outcome", "?")
    a = rec.get("attribution")
    if a:
        return f"{out}: {attr.label(a)}"
    errs = [k[: -len("_error")] for k in rec if k.endswith("_error") and rec[k]]
    if errs and out != "PASS":
        return f"{out} ({', '.join(errs)}: {str(rec[errs[0] + '_error'])[:120]})"
    return out


def _times(trec: dict[str, Any] | None, name: str) -> tuple[Any, Any, Any]:
    m = (trec or {}).get("measurements") or {}
    t = (m.get("times") or {}).get(name) or {}
    pre = ((m.get("presim") or {}).get(name) or {}).get("total_seconds")
    ci = (f"[{t['ci_low']:.4g}, {t['ci_high']:.4g}]"
          if t.get("ci_low") is not None else "")
    return pre, t.get("median_seconds"), ci


def row(sweep, job_c, job_t, results_dir, fps, by_id, problem) -> dict[str, Any]:
    crec = read_result(results_dir, job_c)
    trec = read_result(results_dir, job_t) if job_t is not None else None
    unmet = (unmet_requirement(job_t, results_dir, fps, by_id) if job_t is not None else None)
    m = (crec or {}).get("measurements") or {}
    net = m.get("network") or problem.size or {}
    timing = ("withheld: " + unmet[1]) if unmet else (
        "missing" if trec is None else trec.get("outcome"))
    shown = trec if (unmet is None and trec is not None) else None
    bp, bs, bci = _times(shown, sweep.timing_names[0])
    op, os_, oci = _times(shown, sweep.timing_names[1])
    a = (crec or {}).get("attribution") or {}
    if sweep.kind == "sens":
        compared = ("trajectories" if ((crec or {}).get("sensitivity") or {}).get("applicable")
                    is False else "trajectories+sensitivities")
    else:
        compared = "ensembles" if sweep.kind == "nf" else "trajectories"
    current = bool(crec and crec.get("key") == freshness_key(job_c, fps[CORRECTNESS]))
    if shown is not None:
        current = current and shown.get("key") == freshness_key(job_t, fps[TIMING])
    return {
        "model": problem.id, "class": problem.verification.get("class"),
        "species": net.get("species"), "reactions": net.get("reactions"),
        "outcome": (crec or {}).get("outcome", "missing"), "compared": compared,
        "finding": _finding(crec),
        "worst": _worst(crec or {}), "attribution": a.get("status", ""),
        "attributed_wrong": a.get("wrong") or "",
        "bngsim_presim_s": bp, "bngsim_solve_s": bs, "bngsim_solve_ci": bci,
        "other_presim_s": op, "other_solve_s": os_, "other_solve_ci": oci,
        "ratio_other_over_bngsim": (os_ / bs) if bs and os_ else None,
        "timing": timing, "current": current,
        "correctness_wall_s": (crec or {}).get("wall_seconds"),
        "timing_wall_s": (trec or {}).get("wall_seconds"),
    }


def _geomean_ci(ratios: list[float]) -> tuple[float, float, float] | None:
    r = np.log([x for x in ratios if x and x > 0])
    if r.size == 0:
        return None
    mu, sd = float(r.mean()), float(r.std(ddof=1)) if r.size > 1 else 0.0
    half = 1.96 * sd / math.sqrt(r.size) if r.size > 1 else 0.0
    return math.exp(mu), math.exp(mu - half), math.exp(mu + half)


def gather(names: list[str], load, args, fps) -> dict[str, list[dict[str, Any]]]:
    from . import sweeps

    out_dir = Path(args.reports)
    out_dir.mkdir(parents=True, exist_ok=True)
    reports: dict[str, list[dict[str, Any]]] = {}
    lines = ["# Sweeps", "",
             "Pairwise parity and timing over whole corpora (docs/sweeps.md). Kept out of the "
             "core suites' tables. Times are absolute seconds on the node each row records; "
             "a ratio is a derived view.", ""]
    for name in names:
        sw = sweeps.SWEEPS[name]
        args.names = [name]
        probs, js = load(args)
        by_id = {j.id: j for j in js}
        pmap = {p.id: p for p in probs}
        rows = []
        for j in js:
            if j.kind != CORRECTNESS:
                continue
            t = next((x for x in js if x.requires == j.id), None)
            rows.append(row(sw, j, t, args.results, fps, by_id, pmap[j.problem]))
        reports[name] = rows
        (out_dir / f"{name}.json").write_text(json.dumps(rows, indent=1, default=str) + "\n",
                                              encoding="utf-8")
        with open(out_dir / f"{name}.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else list(COLUMNS))
            w.writeheader()
            w.writerows(rows)
        lines += render(sw, rows)
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return reports


def render(sw, rows: list[dict[str, Any]]) -> list[str]:
    ran = [r for r in rows if r["outcome"] != "missing"]
    tally = Counter(r["outcome"] for r in ran)
    att = Counter(f"{r['attribution']}{(': ' + r['attributed_wrong']) if r['attributed_wrong'] else ''}"
                  for r in ran if r["outcome"] == "DIFF")
    # A ratio compares like with like: an AMICI sweep's headline is its sensitivity
    # solves, so a model compared on its trajectories alone is left out of it.
    timed = [r for r in ran if r["ratio_other_over_bngsim"]
             and not (sw.kind == "sens" and r.get("compared") == "trajectories")]
    g = _geomean_ci([r["ratio_other_over_bngsim"] for r in timed])
    a, b = sw.timing_names
    out = [f"## {sw.name}: {sw.title}", "",
           f"{len(ran)} of {len(rows)} models have a correctness result: "
           + (", ".join(f"{k} {v}" for k, v in sorted(tally.items())) or "none") + "."]
    if att:
        out.append("DIFF attributions: " + ", ".join(f"{k} {v}" for k, v in sorted(att.items()))
                   + ".")
    if g:
        out.append(f"Timed: {len(timed)}; geometric mean of {b}/{a} solve time "
                   f"{g[0]:.3g} (95% CI {g[1]:.3g}-{g[2]:.3g}).")
    out += ["", f"| model | species | outcome | {a} pre-sim s | {a} solve s | {b} pre-sim s | "
            f"{b} solve s | {b}/{a} | timing |",
            "|---|---:|---|---:|---:|---:|---:|---:|---|"]

    def f(x, spec=".4g"):
        return "" if x is None else format(x, spec)
    for r in rows:
        out.append(f"| {r['model']} | {r['species'] or ''} | {r['finding']} | "
                   f"{f(r['bngsim_presim_s'])} | {f(r['bngsim_solve_s'])} | "
                   f"{f(r['other_presim_s'])} | {f(r['other_solve_s'])} | "
                   f"{f(r['ratio_other_over_bngsim'], '.3g')} | {r['timing']} |")
    return out + [""]


# --------------------------------------------------------------------------- #
# Cost of the full sweeps, from what has been measured
# --------------------------------------------------------------------------- #
CORRECTNESS_CPUS_PER_NODE = 36  # a scaling node: one correctness worker per physical core
TIMING_WORKERS_PER_NODE = (1, 22)  # one per node (today); one per core of a socket (§9.2)
# What a job costs outside its own record's wall time: the worker process's start and
# imports, measured on the pilot (runner-reported minus recorded wall: 1.2 s per
# correctness job, 0.6 s per timing job).
JOB_OVERHEAD_SECONDS = {CORRECTNESS: 1.5, TIMING: 1.0}


def _rank_sum(ranks: list[int], costs: list[float], n: int) -> float:
    """The corpus total of a cost measured at some size ranks: the cost interpolated
    linearly over rank (a pilot's ranks are evenly spaced, ``sweeps.sample``) and
    summed over every rank 0..n-1, so the largest model counts once, not N/20 times."""
    order = np.argsort(ranks)
    r = np.asarray(ranks, float)[order]
    c = np.asarray(costs, float)[order]
    return float(np.interp(np.arange(n), r, c).sum())


def cost(names: list[str], args) -> str:
    """Node-hours for each full sweep, from the pilot's measured wall times: each job
    kind's wall time interpolated over the corpus's size ranks and summed
    (``_rank_sum``), over the workers a node runs."""
    from . import sweeps
    from .sweep_cli import load

    lines = ["| sweep | corpus | measured corr/timing | corr s median (max) | timing s median "
             "(max) | corr CPU-h | corr node-h (36/node) | timing node-h (1/node) | "
             "timing node-h (22/node) |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    total = [0.0, 0.0, 0.0, 0.0]
    sample = getattr(args, "sample", None)
    for name in names:
        sw = sweeps.SWEEPS[name]
        probs = sweeps.problems(sw, args.root)
        ranked = sorted(probs, key=lambda p: (p.size.get("species", 0),
                                              p.size.get("reactions", 0), p.id))
        rank = {p.id: i for i, p in enumerate(ranked)}
        args.names, args.sample = [name], sample
        _, js = load(args)
        walls: dict[str, tuple[list[int], list[float]]] = {CORRECTNESS: ([], []),
                                                           TIMING: ([], [])}
        for j in js:
            r = read_result(args.results, j)
            if r and r.get("wall_seconds") and j.problem in rank:
                walls[j.kind][0].append(rank[j.problem])
                walls[j.kind][1].append(float(r["wall_seconds"]) + JOB_OVERHEAD_SECONDS[j.kind])
        (cr, cw), (tr, tw) = walls[CORRECTNESS], walls[TIMING]
        n = len(probs)
        if not cw:
            lines.append(f"| {name} | {n} | 0/0 | | | | | | |")
            continue
        c_cpu = _rank_sum(cr, cw, n) / 3600
        t_tot = _rank_sum(tr, tw, n) / 3600 if tw else float("nan")
        row = [c_cpu, c_cpu / CORRECTNESS_CPUS_PER_NODE, t_tot / TIMING_WORKERS_PER_NODE[0],
               t_tot / TIMING_WORKERS_PER_NODE[1]]
        total = [a + (b if np.isfinite(b) else 0.0) for a, b in zip(total, row)]
        med = (lambda x: f"{np.median(x):.0f} ({max(x):.0f})" if x else "")
        lines.append(f"| {name} | {n} | {len(cw)}/{len(tw)} | {med(cw)} | {med(tw)} | "
                     + " | ".join(f"{x:.1f}" for x in row) + " |")
    lines.append("| total | | | | | " + " | ".join(f"{x:.1f}" for x in total) + " |")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# A sweep's published section
# --------------------------------------------------------------------------- #
class PublishError(RuntimeError):
    pass


PUBLISHED_COLUMNS = ("model", "class", "species", "reactions", "outcome", "compared", "finding",
                     "attribution", "attributed_wrong", "bngsim_presim_s", "bngsim_solve_s",
                     "bngsim_solve_ci", "other_presim_s", "other_solve_s", "other_solve_ci",
                     "timing")


def publish(name: str, load, args, fps, *, allow_partial: bool = False) -> Path:
    """Write ``published/sweeps/<sweep>/<bngsim version>-<build>/``: the rows (one per
    model), the summary and the provenance -- the corpus pin, the build, the engines'
    versions, the timing node type. Every row's correctness result must be current (a
    pilot passes ``allow_partial`` and the section says how many are), and every
    timing shown must come from one node type and one BNGsim build."""
    import datetime as dt

    from . import env, sweeps

    sw = sweeps.SWEEPS[name]
    args.names = [name]
    probs, js = load(args)
    by_id = {j.id: j for j in js}
    pmap = {p.id: p for p in probs}
    rows, builds, nodes = [], set(), set()
    for j in js:
        if j.kind != CORRECTNESS:
            continue
        t = next((x for x in js if x.requires == j.id), None)
        r = row(sw, j, t, args.results, fps, by_id, pmap[j.problem])
        crec = read_result(args.results, j)
        if crec is not None:
            builds.add(((crec.get("environment") or {}).get("bngsim") or {}).get("build_commit"))
        trec = read_result(args.results, t) if t is not None else None
        if trec is not None and r["bngsim_solve_s"] is not None:
            nodes.add((trec.get("environment") or {}).get("node_type"))
        rows.append(r)
    stale = [r["model"] for r in rows if not r["current"] and r["outcome"] != "missing"]
    missing = [r["model"] for r in rows if r["outcome"] == "missing"]
    doc = sweeps.load_corpus(args.root, sw.corpus)
    sampled = len(rows) < len(doc["models"])
    if (stale or missing or sampled) and not allow_partial:
        raise PublishError(f"{name}: {len(rows)} of the corpus's {len(doc['models'])} models "
                           f"selected, {len(missing)} without a correctness result and "
                           f"{len(stale)} not current (e.g. {(missing + stale)[:3]}); run them, "
                           "or pass --allow-partial for a pilot")
    builds.discard(None)
    if len(builds) > 1 or len(nodes) > 1:
        raise PublishError(f"{name}: results from {len(builds)} builds and {len(nodes)} node "
                           "types; a published section is one build on one node type")
    b = env.bngsim_identity()
    out = Path(args.out) / name / f"bngsim-{b.get('version')}-{str(b.get('build_commit'))[:12]}"
    out.mkdir(parents=True, exist_ok=True)
    shown = [r for r in rows if r["outcome"] != "missing"]
    with open(out / "rows.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(PUBLISHED_COLUMNS), extrasaction="ignore")
        w.writeheader()
        w.writerows(shown)
    prov = {"sweep": name, "title": sw.title, "pair": sw.pair, "arbiters": list(sw.arbiters),
            "corpus": {"name": sw.corpus, "built_from": doc.get("built_from"),
                       "n_models": len(doc["models"]), "n_excluded": len(doc.get("excluded") or [])},
            "rows": len(shown), "partial": bool(missing or stale or sampled),
            "bngsim": {k: b.get(k) for k in ("version", "build_commit")},
            "references": {"roadrunner": env.roadrunner_identity().get("version"),
                           "amici": env.amici_identity().get("version"),
                           "copasi": env.copasi_identity().get("version")},
            "node_type": next(iter(nodes)) if nodes else None,
            "harness": {k: env.harness_source().get(k) for k in ("commit", "dirty")},
            "created": dt.datetime.now(dt.UTC).isoformat(timespec="seconds")}
    (out / "provenance.json").write_text(json.dumps(prov, indent=1) + "\n", encoding="utf-8")
    (out / "summary.md").write_text("\n".join(render(sw, shown)) + "\n", encoding="utf-8")
    return out
