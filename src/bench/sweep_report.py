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
        for key in ("sensitivity", "trajectory"):
            sv = v.get(key) or {}
            if sv.get("worst"):
                cells.append(f"{name} {key}: {sv['worst']}")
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
    current = bool(crec and crec.get("key") == freshness_key(job_c, fps[CORRECTNESS]))
    if shown is not None:
        current = current and shown.get("key") == freshness_key(job_t, fps[TIMING])
    return {
        "model": problem.id, "class": problem.verification.get("class"),
        "species": net.get("species"), "reactions": net.get("reactions"),
        "outcome": (crec or {}).get("outcome", "missing"), "finding": _finding(crec),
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
    timed = [r for r in ran if r["ratio_other_over_bngsim"]]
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
CORRECTNESS_CPUS_PER_NODE = 36  # a scaling node: one worker per physical core
TIMING_WORKERS_PER_NODE = (1, 22)  # one per node (today), one per core of one socket (§9.2)


def cost(names: list[str], args) -> str:
    """Node-hours for each full sweep: the measured mean wall time per model of each
    job kind, times the corpus size, over the workers a node runs."""
    from . import sweeps
    from .sweep_cli import load

    lines = ["| sweep | corpus | measured (corr/timing) | mean corr s | p95 corr s | "
             "mean timing s | corr node-h (36/node) | timing node-h (1/node) | "
             "timing node-h (22/node) |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    total = [0.0, 0.0, 0.0]
    sample = getattr(args, "sample", None)
    for name in names:
        sw = sweeps.SWEEPS[name]
        n_corpus = len(sweeps.load_corpus(args.root, sw.corpus)["models"])
        args.names, args.sample = [name], sample
        _, js = load(args)
        cw = [r.get("wall_seconds") for j in js if j.kind == CORRECTNESS
              for r in [read_result(args.results, j)] if r and r.get("wall_seconds")]
        tw = [r.get("wall_seconds") for j in js if j.kind == TIMING
              for r in [read_result(args.results, j)] if r and r.get("wall_seconds")]
        if not cw:
            lines.append(f"| {name} | {n_corpus} | 0/0 | | | | | | |")
            continue
        mc = float(np.mean(cw))
        mt = float(np.mean(tw)) if tw else float("nan")
        c_nh = mc * n_corpus / 3600 / CORRECTNESS_CPUS_PER_NODE
        t1 = mt * n_corpus / 3600 / TIMING_WORKERS_PER_NODE[0]
        t22 = mt * n_corpus / 3600 / TIMING_WORKERS_PER_NODE[1]
        total = [total[0] + c_nh, total[1] + (t1 if tw else 0), total[2] + (t22 if tw else 0)]
        lines.append(f"| {name} | {n_corpus} | {len(cw)}/{len(tw)} | {mc:.1f} | "
                     f"{float(np.percentile(cw, 95)):.1f} | {mt:.1f} | {c_nh:.1f} | "
                     f"{t1:.1f} | {t22:.1f} |")
    lines.append(f"| total | | | | | | {total[0]:.1f} | {total[1]:.1f} | {total[2]:.1f} |")
    return "\n".join(lines)
