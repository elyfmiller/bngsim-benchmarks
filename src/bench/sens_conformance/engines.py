"""Engine adapters for the sensitivity conformance cases.

The two sides are run in separate forked children under a wall budget, so an
AMICI compile or a BNGsim refusal is that engine's result. AMICI is always run
first for a fixture: its free-parameter list is authoritative, and BNGsim is
handed the same list. Finite differences are computed in the same child as the
analytic tensor, from the same compiled model, so arbitration never mixes runs.
"""

from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import numpy as np

from .. import amici_cache
from ..capabilities.ode import import_amici_module, sbml2amici
from ..capabilities.pair_sens import bngsim_refused
from . import fixtures as fx
from . import oracles as oc

MAX_STEPS = 100_000
WARMUP = 1
RUNS = 3


def _median(times: list[float], warmup: int) -> float:
    import statistics

    return float(statistics.median(times[warmup:]))


# ── analytic-oracle cases ────────────────────────────────────────────────────
def bngsim_oracle(case: oc.Case, net_path: Path, *, rtol: float = oc.RTOL,
                  atol: float = oc.ATOL, runs: int = RUNS,
                  warmup: int = WARMUP) -> dict[str, Any]:
    import bngsim

    model = bngsim.Model.from_net(str(net_path))
    sim = bngsim.Simulator(model, method="ode", sensitivity_params=case.params)
    times, result = [], None
    for _ in range(warmup + runs):
        model.reset()
        t0 = time.perf_counter()
        result = sim.run(t_span=(0.0, case.t_end), n_points=case.n_points,
                         rtol=rtol, atol=atol)
        times.append(time.perf_counter() - t0)
    return {"sx": np.asarray(result.sensitivities, dtype=float),
            "x": np.asarray(result.species, dtype=float),
            "t": np.asarray(result.time, dtype=float),
            "species": [str(s) for s in result.species_names],
            "params": [str(p) for p in result.sensitivity_params],
            "median_s": _median(times, warmup)}


def _amici_oracle_model(case: oc.Case, sbml: Path):
    options = {"generate_sensitivity_code": True}
    # An output directory per case, as each fixture has: the oracles' SBML share one
    # directory of the cache, and AMICI (since 1.3.0) clears an import's output
    # directory first and refuses one that holds another model's files (a shared
    # ``amici_oracle`` an older AMICI filled with every case's package).
    build = amici_cache.build(
        inputs={"sbml": sbml}, sbml=sbml, options=options,
        module=f"bench_sens_conf_{case.id}", outdir=sbml.parent / f"amici_oracle_{case.id}",
        compile=sbml2amici(sbml, options), load=import_amici_module, label=sbml.name)
    return build


def amici_oracle(case: oc.Case, sbml: Path, *, rtol: float = oc.RTOL,
                 atol: float = oc.ATOL, runs: int = RUNS,
                 warmup: int = WARMUP) -> dict[str, Any]:
    from amici.sim import sundials as asun

    build = _amici_oracle_model(case, sbml)
    model = build.loaded.get_model()
    model.set_timepoints(np.linspace(0.0, case.t_end, case.n_points))
    free = list(model.get_free_parameter_ids())
    resolved, missing = [], []
    for want in case.params:
        hit = next((c for c in (want, f"amici_{want}") if c in free), None)
        if hit is None:
            missing.append(want)
        else:
            resolved.append(hit)
    if missing:
        raise RuntimeError(f"AMICI does not expose {missing} for differentiation "
                           f"(free parameters: {free})")
    model.set_parameter_scale(asun.ParameterScaling_none)
    model.set_parameter_list([free.index(p) for p in resolved])
    solver = model.create_solver()
    solver.set_relative_tolerance(rtol)
    solver.set_absolute_tolerance(atol)
    solver.set_sensitivity_order(asun.SensitivityOrder_first)
    solver.set_sensitivity_method(asun.SensitivityMethod_forward)
    solver.set_internal_sensitivity_method(asun.InternalSensitivityMethod_staggered)
    solver.set_max_steps(MAX_STEPS)
    times, rdata = [], None
    for _ in range(warmup + runs):
        t0 = time.perf_counter()
        rdata = asun.run_simulation(model, solver)
        times.append(time.perf_counter() - t0)
    if rdata.status != 0:
        raise RuntimeError(f"AMICI simulation failed with status {rdata.status}")
    sx = np.asarray(rdata.sx, dtype=float)
    if sx.ndim == 3 and sx.shape[1] == len(resolved):
        sx = np.transpose(sx, (0, 2, 1))
    names = [str(n) for n in (model.get_state_names() or model.get_state_ids())]
    return {"sx": sx, "x": np.asarray(rdata.x, dtype=float),
            "t": np.linspace(0.0, case.t_end, case.n_points),
            "species": names, "params": resolved,
            "median_s": _median(times, warmup),
            "build": build.fields()}


# ── AMICI fixture cases ──────────────────────────────────────────────────────
def _fixture_build(fixture: fx.Fixture, sbml: Path):
    options = {"fixture": fixture.id, "importer": fixture.importer,
               "module": fixture.module, "fixture_source_sha256": fx.FIXTURE_SOURCE["sha256"],
               "capture": 1}
    source = Path(fx.__file__).parent / "fixtures.py"
    return amici_cache.build(
        inputs={"sbml": sbml, "fixtures": source}, sbml=sbml, options=options,
        module=fixture.module, outdir=sbml.parent / f"amici_{fixture.id}",
        compile=lambda name, outdir: fx.compile(fixture, outdir, sbml.parent,
                                                load_model=False),
        load=import_amici_module, label=sbml.name)


def _free_param_ids(model) -> list[str]:
    fixed = set(model.get_fixed_parameter_ids())
    return [p for p in model.get_free_parameter_ids() if p not in fixed]


def _amici_fixture_run(fixture: fx.Fixture, sbml: Path, *, rtol: float,
                       atol: float, runs: int, warmup: int,
                       method: str) -> tuple[dict[str, Any], Any, list[str]]:
    from amici.sim import sundials as asun

    build = _fixture_build(fixture, sbml)
    model = build.loaded.get_model()
    param_ids = _free_param_ids(model)
    state_ids = list(model.get_state_ids())
    model.set_timepoints(np.linspace(0, fixture.t_end, fixture.n_points))
    solver = model.create_solver()
    solver.set_relative_tolerance(rtol)
    solver.set_absolute_tolerance(atol)
    solver.set_sensitivity_method(asun.SensitivityMethod_forward)
    solver.set_sensitivity_order(asun.SensitivityOrder_first)
    solver.set_max_steps(MAX_STEPS)
    solver.set_internal_sensitivity_method(
        getattr(asun, f"InternalSensitivityMethod_{method}"))
    times, rdata = [], None
    for _ in range(warmup + runs):
        t0 = time.perf_counter()
        rdata = asun.run_simulation(model, solver)
        times.append(time.perf_counter() - t0)
    if rdata.status != 0:
        raise RuntimeError(f"AMICI simulation failed with status {rdata.status}")
    sx = np.asarray(rdata.sx, dtype=float)
    if sx.ndim == 3 and sx.shape[1] == len(param_ids) and sx.shape[2] == len(state_ids):
        sx = np.transpose(sx, (0, 2, 1))
    out = {"median_s": _median(times, warmup), "x": np.asarray(rdata.x, dtype=float),
           "sx": sx, "state_ids": state_ids, "param_ids": param_ids,
           "build": build.fields()}
    return out, model, param_ids


def amici_fixture(fixture: fx.Fixture, sbml: Path, *, rtol: float = 1e-8,
                  atol: float = 1e-8, runs: int = RUNS, warmup: int = WARMUP,
                  method: str = "staggered", fd_rtol: float = 1e-10,
                  fd_atol: float = 1e-12) -> dict[str, Any]:
    """AMICI's analytic tensor and its own finite differences, from one build."""
    out, model, param_ids = _amici_fixture_run(
        fixture, sbml, rtol=rtol, atol=atol, runs=runs, warmup=warmup, method=method)
    fd = amici_fd(fixture, model, param_ids, rtol=fd_rtol, atol=fd_atol)
    out["fd"] = fd
    return out


def bngsim_fixture(fixture: fx.Fixture, sbml: Path, param_ids: list[str], *,
                   rtol: float = 1e-8, atol: float = 1e-8, runs: int = RUNS,
                   warmup: int = WARMUP, method: str = "staggered",
                   fd_rtol: float = 1e-10, fd_atol: float = 1e-12) -> dict[str, Any]:
    """BNGsim's analytic tensor and its own finite differences, from one model."""
    import bngsim

    model = bngsim.Model.from_sbml(str(sbml))
    known = set(model._core.param_names)
    missing = [p for p in param_ids if p not in known]
    if missing:
        raise RuntimeError(f"parameters absent from the BNGsim model: {missing} "
                           f"(model exposes {len(known)} parameters)")
    t0 = time.perf_counter()
    sim = bngsim.Simulator(model, method="ode", sensitivity_params=param_ids,
                           sensitivity_method=method)
    build_s = time.perf_counter() - t0
    times, result = [], None
    for _ in range(warmup + runs):
        model.reset()
        t0 = time.perf_counter()
        result = sim.run(t_span=(0, fixture.t_end), n_points=fixture.n_points,
                         rtol=rtol, atol=atol, max_steps=MAX_STEPS)
        times.append(time.perf_counter() - t0)
    out = {"median_s": _median(times, warmup), "build_s": build_s,
           "x": np.asarray(result.species, dtype=float),
           "sx": np.asarray(result.sensitivities, dtype=float),
           "state_ids": list(result.species_names),
           "param_ids": list(result.sensitivity_params)}
    out["fd"] = bngsim_fd(fixture, sbml, param_ids, rtol=fd_rtol, atol=fd_atol)
    return out


# ── finite differences, each from its own model ─────────────────────────────
def amici_fd(fixture: fx.Fixture, model, param_ids: list[str], *,
             rtol: float, atol: float) -> np.ndarray:
    from amici.sim import sundials as asun

    model.set_timepoints(np.linspace(0, fixture.t_end, fixture.n_points))
    solver = model.create_solver()
    solver.set_relative_tolerance(rtol)
    solver.set_absolute_tolerance(atol)
    solver.set_sensitivity_order(asun.SensitivityOrder_none)
    solver.set_max_steps(MAX_STEPS)
    all_ids = list(model.get_free_parameter_ids())
    base = np.asarray(model.get_free_parameters(), dtype=float).copy()

    def solve(vec) -> np.ndarray:
        model.set_free_parameters(list(vec))
        rdata = asun.run_simulation(model, solver)
        if rdata.status != 0:
            raise RuntimeError(f"AMICI FD solve failed with status {rdata.status}")
        return np.asarray(rdata.x, dtype=float)

    cols = []
    for pid in param_ids:
        j = all_ids.index(pid)
        h = 1e-4 * abs(base[j]) or 1e-6
        up, dn = base.copy(), base.copy()
        up[j] += h
        dn[j] -= h
        cols.append((solve(up) - solve(dn)) / (2.0 * h))
    model.set_free_parameters(list(base))
    return np.stack(cols, axis=-1)


def bngsim_fd(fixture: fx.Fixture, sbml_path: Path, param_ids: list[str], *,
              rtol: float, atol: float) -> np.ndarray:
    import bngsim

    model = bngsim.Model.from_sbml(str(sbml_path))
    sim = bngsim.Simulator(model, method="ode")
    core = model._core
    param_names = list(core.param_names)
    ic_refs = [(int(s), int(p)) for s, p in core.species_ic_param_refs]
    base = {p: float(model.get_param(p)) for p in param_ids}
    base_state = np.asarray(model.get_state(), dtype=float).copy()

    def solve() -> np.ndarray:
        state = base_state.copy()
        for s_idx, p_idx in ic_refs:
            state[s_idx] = float(model.get_param(param_names[p_idx]))
        model.set_state(state)
        return np.asarray(sim.run(t_span=(0, fixture.t_end),
                                  n_points=fixture.n_points, rtol=rtol, atol=atol,
                                  max_steps=MAX_STEPS).species, dtype=float)

    cols = []
    for p in param_ids:
        h = 1e-4 * abs(base[p]) or 1e-6
        model.set_param(p, base[p] + h)
        up = solve()
        model.set_param(p, base[p] - h)
        dn = solve()
        model.set_param(p, base[p])
        cols.append((up - dn) / (2.0 * h))
    return np.stack(cols, axis=-1)


def refused(error: str | None) -> bool:
    """Whether BNGsim declined the model/protocol in its own words.

    A ``ModelError`` for a construct bngsim will not simulate (a DAE/algebraic
    rule, a DDE) is an UNSUPPORTED result, not a crash; the sensitivity
    refusals are the other half.
    """
    text = str(error or "")
    return bngsim_refused(error) or "ModelError" in text or "cannot faithfully simulate" in text


__all__ = ["MAX_STEPS", "WARMUP", "RUNS", "bngsim_oracle", "amici_oracle",
           "amici_fixture", "bngsim_fixture", "amici_fd", "bngsim_fd", "refused"]