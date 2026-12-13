"""Cross-engine agreement metric for the sensitivity conformance cases.

The tensor spans many orders of magnitude, so an unfiltered relative error is
dominated by cells that are numerical zero in both engines. The reported gate is
a true relative error over cells that clear two bars: a fraction ``SIGNAL_FRAC``
of the BNGsim tensor's peak, and ``SIGNAL_ATOL_MULT`` times the solver's absolute
tolerance. The unfiltered statistics are always reported alongside, never
dropped. Ported from the paper harness that defined the edge-case comparison;
this is deliberately not ``bench.sensitivity``'s semi-scaled column metric.
"""

from __future__ import annotations

import numpy as np

SIGNAL_FRAC = 1e-4
SIGNAL_ATOL_MULT = 1e3


def pick_labeling(ref_names: list[str], candidates: list[list[str]]) -> list[str] | None:
    """The first candidate labeling that contains every reference name."""
    for cand in candidates:
        if cand and all(n in cand for n in ref_names):
            return cand
    return None


def _true_relerr(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return np.abs(a - b) / np.maximum(np.maximum(np.abs(a), np.abs(b)), np.finfo(float).tiny)


def compare(b_x: np.ndarray, b_sx: np.ndarray, a_x: np.ndarray, a_sx: np.ndarray, *,
            traj_atol: float = 1.0, sens_atol: float = 1e-6,
            sens_atol_rel: float = 1e-9, solver_atol: float = 1e-8) -> dict:
    """Agreement statistics for already index-aligned ``(state, dy/dp)`` arrays.

    ``b_*`` is BNGsim, ``a_*`` the other engine. ``solver_atol`` sets the floor
    below which the gated statistic stops asking for agreement.
    """
    nt = min(b_x.shape[0], a_x.shape[0])
    a_x, a_sx, b_x, b_sx = a_x[:nt], a_sx[:nt], b_x[:nt], b_sx[:nt]
    x_rel = np.abs(a_x - b_x) / np.maximum(np.maximum(np.abs(a_x), np.abs(b_x)), traj_atol)
    peak = float(np.max(np.abs(b_sx))) if b_sx.size else 0.0
    denom = np.maximum(np.maximum(np.abs(a_sx), np.abs(b_sx)),
                       max(sens_atol, sens_atol_rel * peak))
    s_rel = np.abs(a_sx - b_sx) / denom
    sens_gate = max(SIGNAL_FRAC * peak, SIGNAL_ATOL_MULT * solver_atol)
    signal = np.abs(b_sx) >= sens_gate
    s_rel_true = _true_relerr(a_sx, b_sx)
    x_peak = float(np.max(np.abs(b_x))) if b_x.size else 0.0
    x_gate = max(SIGNAL_FRAC * x_peak, SIGNAL_ATOL_MULT * solver_atol)
    x_signal = np.abs(b_x) >= x_gate
    x_rel_true = _true_relerr(a_x, b_x)
    return {
        "ok": True,
        "n_time": int(nt),
        "traj_median_relerr": float(np.median(x_rel)),
        "traj_p95_relerr": float(np.percentile(x_rel, 95)),
        "traj_max_relerr": float(np.max(x_rel)),
        "traj_max_relerr_signal": (float(np.max(x_rel_true[x_signal]))
                                   if x_signal.any() else None),
        "sens_median_relerr": float(np.median(s_rel)),
        "sens_p95_relerr": float(np.percentile(s_rel, 95)),
        "sens_max_relerr": float(np.max(s_rel)),
        "sens_max_relerr_signal": (float(np.max(s_rel_true[signal]))
                                   if signal.any() else None),
        "sens_p95_relerr_signal": (float(np.percentile(s_rel_true[signal], 95))
                                   if signal.any() else None),
        "signal_frac": SIGNAL_FRAC,
        "signal_atol_mult": SIGNAL_ATOL_MULT,
        "sens_signal_gate": sens_gate,
        "traj_signal_gate": x_gate,
        "n_signal_cells": int(signal.sum()),
        "n_cells": int(s_rel.size),
        "sens_peak_abs": peak,
    }


__all__ = ["SIGNAL_FRAC", "SIGNAL_ATOL_MULT", "pick_labeling", "compare"]