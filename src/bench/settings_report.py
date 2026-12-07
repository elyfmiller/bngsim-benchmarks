"""The settings sweeps' reports: is each BNGsim default the right one?

    reports/sweeps/<sweep>.json, <sweep>.csv    every model's row, every variant's cells
    reports/sweeps/<sweep>.<setting>.csv        per setting: the default's time and each
                                                alternative's ratio to it
    reports/sweeps/summary.md                   per setting: how often the default is the
                                                fastest or within 10% of it, and where not

A row is one model of a settings sweep (``bench.capabilities.bngsim_settings``): the
correctness outcome (does any alternative change the answer?), and per variant its
status (``ok``, ``disagrees``, ``failed``, ``unavailable``), whether it left BNGsim's
choice as it was (``same_as_default``), its disagreement with the default, and its
absolute times -- pre-sim, first solve, warm solve with its CI -- with what it ran
(backend, linear solver, Jacobian) and its step count. A ratio is an alternative's
warm solve over the default's on the same model in the same interleave, a derived
view. An alternative that ran the default's own configuration on a model (``exprtk``
where the default interprets, ``dense`` where it solves dense) keeps its ratio in the
rows, but a setting's summary leaves it out of that alternative's geometric mean and
of the race for fastest there, and counts it apart ("ran as the default on N"): the
ratio of a configuration to itself is noise. The network-free method's setting is
read from the ``rm-nfsim`` sweep's rows: ``nf_exact`` against the default
``nf_reject``, per trajectory.
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np

from .jobs import CORRECTNESS, TIMING
from .results import _changed, freshness_key, key_parts, read_result, unmet_requirement

DEFAULT = "default"
# Within this factor of the fastest variant, the default counts as right.
WITHIN = 1.10
VARIANT_FIELDS = ("status", "same_as_default", "max_err", "presim_s", "first_solve_s",
                  "solve_s", "solve_ci_low", "solve_ci_high", "backend", "linear_solver",
                  "jacobian", "n_steps")
# The network-free method's setting: rm-nfsim's two BNGsim engines, the default first.
NF_SETTING = ("network_free_method", "nf_reject", ("nf_exact",))


def _variants(sw) -> tuple[list[str], dict[str, list[str]]]:
    from .capabilities import bngsim_settings as bs

    vs = list(bs.variants(sw.pair))
    return vs, bs.settings_of(sw.pair)


def columns(sw) -> list[str]:
    vs, settings = _variants(sw)
    from .sweep_report import STOP_COLUMNS, structure_cell_columns

    out = ["model", "class", "species", "reactions", *structure_cell_columns(sw),
           "outcome", "finding", "timing", "counted", *STOP_COLUMNS]
    for v in vs:
        out += [f"{v}_{f}" for f in VARIANT_FIELDS]
    out += [f"ratio_{v}" for v in vs if v != DEFAULT]
    return out + ["current", "correctness_wall_s", "timing_wall_s"]


def _max_err(verdict: dict[str, Any] | None) -> Any:
    if not verdict:
        return None
    if "max_err_over_peak" in verdict:
        return verdict.get("max_err_over_peak")
    s = (verdict.get("sensitivity") or {}).get("worst") or {}
    return s.get("error")


def row(sw, job_c, job_t, results_dir, fps, by_id, problem) -> dict[str, Any]:
    from .publish import solver_columns
    from .sweep_report import stop_cells, structure_cells

    vs, _ = _variants(sw)
    crec = read_result(results_dir, job_c)
    trec = read_result(results_dir, job_t) if job_t is not None else None
    unmet = unmet_requirement(job_t, results_dir, fps, by_id) if job_t is not None else None
    shown = trec if (unmet is None and trec is not None) else None
    m = (crec or {}).get("measurements") or {}
    # The record's network where it has a count (pair_sens records no reactions),
    # else the corpus's.
    net = {**(problem.size or {}), **(m.get("network") or {})}
    checked = (crec or {}).get("variants") or {}
    tm = (shown or {}).get("measurements") or {}
    times = tm.get("times") or {}
    out: dict[str, Any] = {
        "model": problem.id, "class": problem.verification.get("class"),
        "species": net.get("species"), "reactions": net.get("reactions"),
        "outcome": (crec or {}).get("outcome", "missing"),
        "finding": _finding(crec),
        **structure_cells(sw, problem, results_dir, fps[CORRECTNESS]),
        "timing": ("withheld: " + unmet[1]) if unmet else (
            "missing" if trec is None else trec.get("outcome")),
        **stop_cells(shown),
    }
    for v in vs:
        c = checked.get(v) or {}
        cfg = (tm.get("variants") or {}).get(v) or c.get("config") or {}
        t = times.get(v) or {}
        solver = solver_columns(cfg, "bngsim")
        stats = cfg.get("solver_stats") if isinstance(cfg.get("solver_stats"), dict) else {}
        status = c.get("status")
        if status == "ok" and shown is not None and v not in times:
            status = "not timed"
        out.update({
            f"{v}_status": status,
            f"{v}_same_as_default": c.get("same_as_default"),
            f"{v}_max_err": _max_err(c.get("verdict")),
            f"{v}_presim_s": ((tm.get("presim") or {}).get(v) or {}).get("total_seconds"),
            f"{v}_first_solve_s": ((tm.get("first_solve") or {}).get(v) or {}).get("seconds"),
            f"{v}_solve_s": t.get("median_seconds"),
            f"{v}_solve_ci_low": t.get("ci_low"), f"{v}_solve_ci_high": t.get("ci_high"),
            f"{v}_backend": solver["backend"], f"{v}_linear_solver": solver["linear_solver"],
            f"{v}_jacobian": solver["jacobian"], f"{v}_n_steps": stats.get("n_steps"),
        })
    current = bool(crec and crec.get("key") == freshness_key(job_c, fps[CORRECTNESS]))
    if shown is not None:
        timing_current = shown.get("key") == freshness_key(job_t, fps[TIMING])
        current = current and timing_current
        if not timing_current:
            changed = _changed(shown.get("key_parts"), key_parts(job_t, fps[TIMING]))
            out["timing"] = (f"{out['timing']} (not current: {', '.join(changed)} changed; "
                             "not counted)")
    # As in the pairwise sweeps (sweep_report.row): a timing that is not current
    # measured what the harness no longer does, and is shown but not counted.
    out["counted"] = bool(shown is not None and current and shown.get("outcome") == "PASS"
                          and out.get(f"{DEFAULT}_solve_s"))
    base = out.get(f"{DEFAULT}_solve_s")
    for v in vs:
        if v != DEFAULT:
            a = out.get(f"{v}_solve_s")
            out[f"ratio_{v}"] = (a / base) if (out["counted"] and a and base) else None
    out.update({"current": current, "correctness_wall_s": (crec or {}).get("wall_seconds"),
                "timing_wall_s": (trec or {}).get("wall_seconds")})
    return out


def _finding(rec: dict[str, Any] | None) -> str:
    if rec is None:
        return "missing"
    out = rec.get("outcome", "?")
    parts = []
    if rec.get("disagree"):
        parts.append("disagrees with the default: " + ", ".join(rec["disagree"]))
    if rec.get("failed"):
        parts.append("failed: " + ", ".join(rec["failed"]))
    if rec.get("bngsim_error"):
        parts.append(f"the default failed: {str(rec['bngsim_error'])[:160]}")
    if rec.get("error"):
        parts.append(str(rec["error"])[:160])
    return f"{out} ({'; '.join(parts)})" if parts else out


def rows_for(name: str, load, args, fps) -> tuple[list[dict[str, Any]], list[Any], list[Any]]:
    from . import sweeps

    sw = sweeps.SWEEPS[name]
    args.names = [name]
    probs, js = load(args)
    by_id = {j.id: j for j in js}
    pmap = {p.id: p for p in probs}
    timing_of = {j.requires: j for j in js if j.kind == TIMING}
    rows, crecs, trecs = [], [], []
    for j in js:
        if j.kind != CORRECTNESS:
            continue
        t = timing_of.get(j.id)
        r = row(sw, j, t, args.results, fps, by_id, pmap[j.problem])
        rows.append(r)
        crec = read_result(args.results, j)
        if crec is not None:
            crecs.append(crec)
        trec = read_result(args.results, t) if t is not None else None
        # Every timing a row shows, counted or not (sweep_report.rows_for).
        if trec is not None and unmet_requirement(t, args.results, fps, by_id) is None:
            trecs.append(trec)
    return rows, crecs, trecs


# --------------------------------------------------------------------------- #
# Per setting
# --------------------------------------------------------------------------- #
def setting_rows(rows: list[dict[str, Any]], default: str, alternatives: list[str],
                 *, unit: str = "") -> list[dict[str, Any]]:
    """One setting's table: per model where the default was timed, its time and each
    alternative's ratio to it (with the alternative's status where it has none), and
    whether the default is the fastest of them or within ``WITHIN`` of the fastest. An
    alternative that ran the default's own configuration there (``same_as_default``)
    is shown and does not compete: it is the default, timed again. A model where no
    alternative was timed in a configuration of its own is ``contested`` False: there
    was nothing to compare the default with, and the summary counts it apart."""
    out = []
    for r in rows:
        base = r.get(f"{default}_solve_s")
        if not r.get("counted") or not base:
            continue
        d: dict[str, Any] = {"model": r["model"], "species": r.get("species"),
                             "reactions": r.get("reactions"),
                             f"default_{default}_solve_s{unit}": base}
        best, best_name, contested = base, default, False
        for a in alternatives:
            ratio = r.get(f"ratio_{a}")
            d[f"{a}_ratio"] = ratio
            d[f"{a}_status"] = r.get(f"{a}_status")
            d[f"{a}_same_as_default"] = r.get(f"{a}_same_as_default")
            if ratio is None or r.get(f"{a}_same_as_default"):
                continue
            contested = True
            if ratio * base < best:
                best, best_name = ratio * base, a
        d["contested"] = contested
        d["fastest"] = best_name
        d["default_within_10pct"] = bool(base <= WITHIN * best)
        out.append(d)
    return out


def _geomean_ci(values: list[float]) -> tuple[float, float, float] | None:
    r = np.log([x for x in values if x and x > 0])
    if r.size == 0:
        return None
    mu = float(r.mean())
    sd = float(r.std(ddof=1)) if r.size > 1 else 0.0
    half = 1.96 * sd / math.sqrt(r.size) if r.size > 1 else 0.0
    return math.exp(mu), math.exp(mu - half), math.exp(mu + half)


def render_setting(setting: str, default: str, alternatives: list[str],
                   table: list[dict[str, Any]], rows: list[dict[str, Any]]) -> list[str]:
    # The default's record is over the models an alternative was timed against it on;
    # a model where none was (each ran as the default, failed or disagreed) is no win.
    contested = [t for t in table if t.get("contested", True)]
    n, apart = len(contested), len(table) - len(contested)
    right = sum(t["default_within_10pct"] for t in contested)
    fastest = sum(t["fastest"] == default for t in contested)
    shown = "BNGsim's default" if default == DEFAULT else f"the default, {default},"
    unavailable = [a for a in alternatives
                   if any(r.get(f"{a}_status") == "unavailable" for r in rows)
                   and not any(r.get(f"{a}_status") not in (None, "unavailable") for r in rows)]
    if alternatives and len(unavailable) == len(alternatives):
        return [f"### {setting}", "",
                f"{', '.join(alternatives)}: not available in this bngsim build, so no "
                "comparison (the variants are recorded as unavailable).", ""]
    out = [f"### {setting}", "",
           f"{shown[0].upper() + shown[1:]} against {', '.join(alternatives)}: timed on {n} "
           f"model{'' if n == 1 else 's'}; it is the fastest on {fastest} and the fastest or "
           "within 10% of it on "
           f"{right} ({(100.0 * right / n):.0f}%)." if n else
           f"{shown[0].upper() + shown[1:]} against {', '.join(alternatives)}: no model timed "
           "yet."]
    if apart:
        out[-1] += (f" On {apart} more timed {'model' if apart == 1 else 'models'} no "
                    "alternative was timed in a configuration of its own; "
                    f"{'it is' if apart == 1 else 'they are'} left out.")
    for a in alternatives:
        # Only where it ran a configuration of its own: on a model where it ran the
        # default's, its ratio is the default's time over itself.
        ratios = [t[f"{a}_ratio"] for t in table
                  if t.get(f"{a}_ratio") and not t.get(f"{a}_same_as_default")]
        g = _geomean_ci(ratios)
        diffs = sum(r.get(f"{a}_status") == "disagrees" for r in rows)
        failed = sum(r.get(f"{a}_status") == "failed" for r in rows)
        # The timed models it was left out of, so the two counts add up.
        same = sum(bool(t.get(f"{a}_ratio") and t.get(f"{a}_same_as_default")) for t in table)
        bits = [f"timed on {len(ratios)}" + (" where it is not the default's configuration"
                                              if same else "")]
        if g and len(ratios) > 1:
            bits.append(f"time over the default's, geometric mean {g[0]:.3g} "
                        f"(95% CI {g[1]:.3g}-{g[2]:.3g})")
        elif g:  # one model: a ratio, with no interval to give
            bits.append(f"time over the default's {g[0]:.3g}, on 1 model")
        if same:
            bits.append(f"ran as the default on {same} (left out)")
        if diffs:
            bits.append(f"**changed the answer on {diffs}**")
        if failed:
            bits.append(f"failed on {failed}")
        if a in unavailable:
            bits.append("not available in this bngsim build")
        out.append(f"- `{a}`: " + "; ".join(bits) + ".")
    worse = sorted((t for t in table if not t["default_within_10pct"]),
                   key=lambda t: t[t["fastest"] + "_ratio"])
    if worse:
        out += ["", "Where the default is not within 10% of the fastest:", "",
                "| model | species | fastest | its time over the default's |",
                "|---|---:|---|---:|"]
        for t in worse:
            out.append(f"| {t['model']} | {t.get('species') or ''} | {t['fastest']} | "
                       f"{t[t['fastest'] + '_ratio']:.3g} |")
    return out + [""]


def nf_method_rows(rm_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The network-free method's setting from rm-nfsim's rows: per model where both
    BNGsim engines were timed, the default's (nf_reject) time per trajectory and
    nf_exact's ratio to it."""
    out = []
    for r in rm_rows:
        base, alt = r.get("nf_reject_solve_s"), r.get("nf_exact_solve_s")
        if not r.get("counted") or not base or not alt:
            continue
        ratio = alt / base
        out.append({"model": r["model"], "species": r.get("species"),
                    "reactions": r.get("reactions"),
                    "default_nf_reject_solve_s_per_trajectory": base,
                    "nf_exact_ratio": ratio, "nf_exact_status": "ok",
                    "nf_exact_same_as_default": False, "contested": True,
                    "fastest": "nf_exact" if ratio < 1 else "nf_reject",
                    "default_within_10pct": bool(base <= WITHIN * min(base, alt))})
    return out


def report(sw, rows: list[dict[str, Any]], out_dir: Path) -> list[str]:
    """The sweep's per-setting CSVs in ``out_dir`` and its summary lines."""
    _, settings = _variants(sw)
    ran = [r for r in rows if r["outcome"] != "missing"]
    tally = Counter(r["outcome"] for r in ran)
    lines = [f"## {sw.name}: {sw.title}", "",
             f"{len(ran)} of {len(rows)} models have a correctness result: "
             + (", ".join(f"{k} {v}" for k, v in sorted(tally.items())) or "none") + ".",
             f"Timed: {sum(bool(r['counted']) for r in ran)}.", ""]
    for setting, alts in settings.items():
        table = setting_rows(rows, DEFAULT, alts)
        _write_csv(out_dir / f"{sw.name}.{setting}.csv", table)
        lines += render_setting(setting, DEFAULT, alts, table, rows)
    return lines


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields: list[str] = []
    for r in rows:
        fields += [k for k in r if k not in fields]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields or ["model"])
        w.writeheader()
        w.writerows(rows)
