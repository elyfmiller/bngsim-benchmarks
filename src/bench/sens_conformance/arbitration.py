"""Finite-difference arbitration for a fixture whose analytic tensors disagree.

For each parameter column, each engine's analytic sensitivity is compared with a
central finite difference of *its own* model. If the two finite differences
disagree, the models respond differently and no sensitivity method can reconcile
them; otherwise the engine whose analytic column departs from its own difference
is the one at fault. A finite difference is a coarse instrument, so a verdict is
issued only where the references are decisive; ``inconclusive`` is a reported
outcome, not a coin flip.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from . import xval

REL_STEP = 1e-4
ABS_STEP = 1e-6
FD_RTOL = 1e-10
FD_ATOL = 1e-12
FD_TOL = 5e-2
DECISIVE_RATIO = 10.0
GATE = 1e-3


def _reldev(ref: np.ndarray, other: np.ndarray, *, solver_atol: float) -> float | None:
    """Max relative deviation of ``other`` from ``ref`` on ``xval``'s terms."""
    peak = float(np.max(np.abs(ref))) if ref.size else 0.0
    gate = max(xval.SIGNAL_FRAC * peak, xval.SIGNAL_ATOL_MULT * solver_atol)
    signal = np.abs(ref) >= gate
    if not signal.any():
        return None
    rel = np.abs(other - ref) / np.maximum(
        np.maximum(np.abs(other), np.abs(ref)), np.finfo(float).tiny)
    return float(np.max(rel[signal]))


def verdict_for_column(sx_b, sx_a, fd_b, fd_a, *, solver_atol: float,
                       gate: float = GATE) -> dict[str, Any]:
    """Attribute one parameter column's disagreement, or decline to."""
    out = {
        "analytic_gap": _reldev(sx_b, sx_a, solver_atol=solver_atol),
        "fd_gap": _reldev(fd_b, fd_a, solver_atol=solver_atol),
        "bngsim_vs_own_fd": _reldev(fd_b, sx_b, solver_atol=solver_atol),
        "amici_vs_own_fd": _reldev(fd_a, sx_a, solver_atol=solver_atol),
        "bngsim_peak": float(np.max(np.abs(sx_b))),
        "amici_peak": float(np.max(np.abs(sx_a))),
        "fd_bngsim_peak": float(np.max(np.abs(fd_b))),
        "fd_amici_peak": float(np.max(np.abs(fd_a))),
    }
    gap = out["analytic_gap"]
    if gap is None:
        out["verdict"] = "no_signal"
        return out
    if gap <= gate:
        out["verdict"] = "agree"
        return out
    b_peak, a_peak = out["fd_bngsim_peak"], out["fd_amici_peak"]
    lost = None
    if a_peak == 0.0 and b_peak > 0.0:
        lost = "amici"
    elif b_peak == 0.0 and a_peak > 0.0:
        lost = "bngsim"
    if lost is not None:
        out["verdict"] = "dependence_lost"
        out["dependence_lost_by"] = lost
        return out
    b_dev, a_dev = out["bngsim_vs_own_fd"], out["amici_vs_own_fd"]
    if b_dev is None or a_dev is None:
        out["verdict"] = "fd_inconclusive"
        return out
    if b_dev > max(gate, DECISIVE_RATIO * a_dev):
        out["verdict"] = "bngsim"
    elif a_dev > max(gate, DECISIVE_RATIO * b_dev):
        out["verdict"] = "amici"
    elif b_dev <= FD_TOL and a_dev <= FD_TOL and (out["fd_gap"] or 0.0) > FD_TOL:
        out["verdict"] = "models_differ"
    else:
        out["verdict"] = "inconclusive"
    return out


def arbitrate(fixture_id: str, sx_b: np.ndarray, sx_a: np.ndarray,
              fd_b: np.ndarray, fd_a: np.ndarray, param_ids: list[str], *,
              solver_atol: float, gate: float = GATE,
              reported_gap: float | None = None) -> dict[str, Any]:
    """The per-column arbitration record for one fixture."""
    columns = {p: verdict_for_column(sx_b[:, :, j], sx_a[:, :, j],
                                     fd_b[:, :, j], fd_a[:, :, j],
                                     solver_atol=solver_atol, gate=gate)
               for j, p in enumerate(param_ids)}
    settled = ("agree", "no_signal")
    blamed = [p for p, c in columns.items() if c["verdict"] not in settled]
    verdicts = {c["verdict"] for p, c in columns.items() if p in blamed}
    lost_by = {c.get("dependence_lost_by") for c in columns.values()} - {None}
    return {
        "id": fixture_id,
        "status": "ok",
        "rel_step": REL_STEP,
        "fd_rtol": FD_RTOL,
        "fd_atol": FD_ATOL,
        "fd_tol": FD_TOL,
        "n_params": len(param_ids),
        "n_columns_disagreeing": len(blamed),
        "disagreeing_params": blamed,
        "verdicts": sorted(verdicts),
        "dependence_lost_by": sorted(lost_by),
        "columns": columns,
        "reported_gap": reported_gap,
    }


__all__ = ["REL_STEP", "ABS_STEP", "FD_RTOL", "FD_ATOL", "FD_TOL",
           "DECISIVE_RATIO", "GATE", "verdict_for_column", "arbitrate"]