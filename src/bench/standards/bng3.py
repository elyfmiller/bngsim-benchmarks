"""BioNetGen 3's native SBML reader as a fair-runner adapter (issue #221).

The fair runner is vendored and hash-pinned, so the adapter lives here and is
registered into it at run time; the vendored files are untouched. It implements
the same two-value contract as the other engines and calls the same grading
kernel, so BNG3 is graded through the identical path.

BNG3's ``SimResult`` reports species as amounts (both ``S`` and ``S_amt`` are the
amount) and a compartment's trajectory as ``<compartment>_amt``. The adapter
converts species to concentration with the compartment trajectory; the shared
kernel then applies the suite's amount/concentration convention exactly as it
does for every other engine.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from ._vendor._grading import SOLVER_ATOL, SOLVER_RTOL, grade


class BNG3Series:
    """The fair kernel's ``species_conc`` / ``entity_value`` over a SimResult."""

    def __init__(self, model, result, n_points: int, ent: dict[str, Any]):
        self.n_points = n_points
        self.obs = result.observables
        self.funcs = result.functions
        self.ent = ent
        self.params = {p.name: float(p.value) for p in model.parameters}
        self.comps = {c.name: float(c.volume) for c in model.compartments}

    def _volume(self, comp: str):
        # A compartment's trajectory is exposed as <comp>_amt.
        for key in (f"{comp}_amt", comp):
            if key in self.obs:
                return np.asarray(self.obs[key], dtype=float)
            if key in self.funcs:
                return np.asarray(self.funcs[key], dtype=float)
        if comp in self.comps:
            return np.full(self.n_points, self.comps[comp])
        return None

    def species_conc(self, sbml_id: str):
        # BNG3 reports amount; divide by the compartment volume trajectory.
        amount = None
        for key in (sbml_id, f"{sbml_id}_amt"):
            if key in self.obs:
                amount = np.asarray(self.obs[key], dtype=float)
                break
        if amount is None and sbml_id in self.funcs:
            amount = np.asarray(self.funcs[sbml_id], dtype=float)
        if amount is None:
            return None
        comp = (self.ent.get("species_comp") or {}).get(sbml_id)
        volume = self._volume(comp) if comp else None
        if volume is None:
            return amount
        return amount / volume

    def entity_value(self, sbml_id: str):
        if sbml_id in self.obs:
            return np.asarray(self.obs[sbml_id], dtype=float)
        if sbml_id in self.funcs:
            return np.asarray(self.funcs[sbml_id], dtype=float)
        if sbml_id in self.comps or f"{sbml_id}_amt" in self.obs:
            return self._volume(sbml_id)
        if sbml_id in self.params:
            return np.full(self.n_points, self.params[sbml_id])
        return None


def run_bng3(case_id, sbml_path, settings, exp_data, ent) -> dict[str, Any]:
    """Load with BNG3's native SBML reader, integrate, and grade."""
    from .. import env

    bionetgen = env.import_bng3()
    try:
        model = bionetgen.from_sbml(str(sbml_path))
    except Exception as exc:  # noqa: BLE001 - a load failure is a result
        return {"status": "load_fail", "error": f"{type(exc).__name__}: {exc}"[:200],
                "max_err": 0.0}
    n_points = settings["steps"] + 1
    try:
        result = model.simulate(
            method="ode", backend="native",
            t_start=settings["start"],
            t_end=settings["start"] + settings["duration"],
            n_steps=settings["steps"], rtol=SOLVER_RTOL, atol=SOLVER_ATOL)
    except Exception as exc:  # noqa: BLE001 - a simulation failure is a result
        return {"status": "sim_fail", "error": f"{type(exc).__name__}: {exc}"[:200],
                "max_err": 0.0}
    if len(result.time) != n_points:
        return {"status": "shape_mismatch",
                "error": f"BNG3 returned {len(result.time)} points, expected {n_points}",
                "max_err": 0.0}
    # Grading errors are harness errors, not engine failures: let them propagate
    # to the fair runner's crash isolation so a bug here cannot look like a
    # model BNG3 could not simulate.
    return grade(settings, exp_data, BNG3Series(model, result, n_points, ent), ent)


def register(fair) -> None:
    """Add BNG3 to the vendored fair runner in memory (the file stays pinned)."""
    fair.ADAPTERS["bng3"] = run_bng3
    if "bng3" not in fair.ALL_ENGINES:
        fair.ALL_ENGINES.append("bng3")


__all__ = ["BNG3Series", "run_bng3", "register"]