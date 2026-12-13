"""AMICI-dev/AMICI#3513 (open upstream): AMICI can return a NaN with status success.

An output time within rounding of a previous output time or of an event time comes
back as a row of NaN while ``rdata.status`` is AMICI_SUCCESS. The comparisons cannot
be trusted to catch it (the vendored verdict skips NaN cells, a likelihood check
reads a non-finite reference as "no reference value", a gradient check skips a
non-finite component), so every AMICI adapter checks what AMICI returned and raises
``AmiciNonFiniteOutput``: the job records it as AMICI's failure, never a pass and
never a DIFF of BNGsim. These tests drive each adapter's real code on a stand-in for
AMICI that returns such output. (The whole-job consequence, REFERENCE_FAILED with
the reason in ``amici_error``, is tested in test_ode.py.)
"""

from __future__ import annotations

import sys
import types

import numpy as np
import pytest

from bench.capabilities import _common, sens, sens_sbml, steady, steady_sbml

BUG = r"non-finite output with status success \(AMICI-dev/AMICI#3513\)"


# --------------------------------------------------------------------------- #
# The check itself
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("values", [np.ones((3, 2)), 1.5, [], np.zeros((0, 4)), None])
def test_finite_output_passes(values):
    # None: a field AMICI did not fill (its ReturnData gives an empty one as None) holds
    # no value, so nothing to reject -- np.asarray(None, float) would read as a NaN.
    _common.require_finite_amici("rdata.x", values)


@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_a_non_finite_value_is_amicis_failure_and_names_the_bug(bad):
    x = np.ones((4, 3))
    x[2, 1] = bad
    with pytest.raises(_common.AmiciNonFiniteOutput,
                       match=BUG + r": 1 of 12 values of rdata.x, first at t = 2.0 at point 0$"):
        _common.require_finite_amici("rdata.x", x, times=[0.0, 1.0, 2.0, 3.0],
                                     where=" at point 0")


def test_a_scalar_and_a_sensitivity_tensor_are_checked_alike():
    with pytest.raises(_common.AmiciNonFiniteOutput, match=BUG + r": 1 of 1 values of llh$"):
        _common.require_finite_amici("llh", float("nan"))
    sx = np.zeros((3, 2, 2))  # (time, parameter, state), as AMICI's rdata.sx
    sx[1, 0, 1] = np.nan
    with pytest.raises(_common.AmiciNonFiniteOutput, match=r"first at t = 0.5$"):
        _common.require_finite_amici("rdata.sx", sx, times=[0.0, 0.5, 1.0])


def test_it_is_a_runtime_error_so_every_reference_handler_records_it():
    # The jobs record a reference's RuntimeError (any Exception) as <name>_error.
    assert issubclass(_common.AmiciNonFiniteOutput, RuntimeError)


# --------------------------------------------------------------------------- #
# A stand-in for AMICI's solver and simulation
# --------------------------------------------------------------------------- #
class _Solver:
    """Takes any setting; AMICI's own solver is configured by setters only."""

    def get_max_steps(self):
        return 10000

    def __getattr__(self, name):
        if name.startswith("set_"):
            return lambda *a, **k: None
        raise AttributeError(name)


class _Model:
    def __init__(self):
        self.calls = []

    def create_solver(self):
        return _Solver()

    def __getattr__(self, name):  # set_initial_state, set_t0, ...
        if name.startswith("set_"):
            return lambda *a, **k: self.calls.append((name, a))
        raise AttributeError(name)


def _sundials(rdata):
    """A stand-in for ``amici.sim.sundials``: run_simulation returns ``rdata``."""
    mod = types.ModuleType("amici.sim.sundials")
    mod.run_simulation = lambda model, solver, edata=None: rdata
    mod.SensitivityOrder = types.SimpleNamespace(none="none", first="first")
    mod.SensitivityMethod = types.SimpleNamespace(forward="forward", adjoint="adjoint")
    mod.SensitivityMethod_none = "none"
    mod.LinearMultistepMethod = types.SimpleNamespace(BDF="BDF")
    mod.ExpData = lambda model: types.SimpleNamespace()
    return mod


@pytest.fixture
def amici_returning(monkeypatch):
    """Install a stand-in AMICI whose every simulation returns ``rdata``."""
    def install(rdata):
        mod = _sundials(rdata)
        monkeypatch.setitem(sys.modules, "amici", types.ModuleType("amici"))
        monkeypatch.setitem(sys.modules, "amici.sim", types.ModuleType("amici.sim"))
        monkeypatch.setitem(sys.modules, "amici.sim.sundials", mod)
        return mod
    return install


def _rdata(**kw):
    return types.SimpleNamespace(status=0, posteq_status=[0, 1, 0], **kw)


PROTO = {"rtol": 1e-8, "atol": 1e-10}


# --------------------------------------------------------------------------- #
# steady and steady_sbml: AMICI's steady state at t = inf
# --------------------------------------------------------------------------- #
def _steady(cls, **extra):
    eng = cls.__new__(cls)
    eng.proto, eng.points, eng.model = PROTO, [{}], _Model()
    eng.setters, eng.idx = {}, [0, 1]
    for k, v in extra.items():
        setattr(eng, k, v)
    return eng


@pytest.mark.parametrize("cls, extra", [
    (steady.AmiciSteady, {}),
    (steady.AmiciNewtonSteady, {}),
    (steady.AmiciNewtonOnlySteady, {}),
    (steady_sbml.AmiciSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonOnlySteadySBML, {"doses": {}, "state_idx": {}}),
])
def test_a_steady_state_with_a_nan_in_any_state_is_amicis_failure(amici_returning, cls, extra):
    # The NaN is in state 2, which no comparison reads (idx = [0, 1]): still a failure.
    amici_returning(_rdata(x=np.array([[1.0, 2.0, np.nan]])))
    with pytest.raises(_common.AmiciNonFiniteOutput, match=BUG + r": .* at point 0$"):
        _steady(cls, **extra).solve_all()


@pytest.mark.parametrize("cls, extra", [
    (steady.AmiciSteady, {}),
    (steady.AmiciNewtonSteady, {}),
    (steady.AmiciNewtonOnlySteady, {}),
    (steady_sbml.AmiciSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonOnlySteadySBML, {"doses": {}, "state_idx": {}}),
])
def test_a_finite_steady_state_is_read(amici_returning, cls, extra):
    amici_returning(_rdata(x=np.array([[1.0, 2.0, 3.0]])))
    np.testing.assert_array_equal(_steady(cls, **extra).solve_all(), [[1.0, 2.0]])


@pytest.mark.parametrize("cls, extra", [
    (steady.AmiciSteady, {}),
    (steady.AmiciNewtonSteady, {}),
    (steady.AmiciNewtonOnlySteady, {}),
    (steady_sbml.AmiciSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonSteadySBML, {"doses": {}, "state_idx": {}}),
    (steady_sbml.AmiciNewtonOnlySteadySBML, {"doses": {}, "state_idx": {}}),
])
def test_a_steady_state_that_used_up_amicis_budget_names_it(amici_returning, cls, extra):
    # AMICI's simulation to a steady state stops at its whole budget with
    # posteq_status -2 and throws: status -99, not -1.
    amici_returning(types.SimpleNamespace(
        status=-99, t_last=4.5, numsteps=np.zeros(1), messages=[],
        posteq_status=np.array([0, -2, 0]), posteq_numsteps=np.array([0, 10000, 0])))
    with pytest.raises(RuntimeError, match=(
            r"^AMICI steady state failed at point 0 with status -99 \(posteq_status "
            r"\[0, -2, 0\]\); too much work: the simulation to a steady state used up its "
            r"step budget, AMICI's default of 10000 steps, at t = 4\.5$")):
        _steady(cls, **extra).solve_all()


# --------------------------------------------------------------------------- #
# sens: AMICI's forward sensitivities and its adjoint gradient
# --------------------------------------------------------------------------- #
def _sens(rdata):
    eng = sens.AmiciSens.__new__(sens.AmiciSens)
    eng._ss = _sundials(rdata)
    eng.model, eng.proto, eng.mode = _Model(), PROTO, "single"
    eng.edata, eng.idx = None, [0, 1]
    eng.params, eng.covered = ["k1", "k2"], np.array([True, False])
    return eng


def _sens_rdata(x_bad=None, sx_bad=None):
    ts = np.array([0.0, 1.0, 1.0 + 2.2e-16])
    x = np.ones((3, 2))
    sx = np.ones((3, 1, 2))  # (time, parameter, state)
    if x_bad:
        x[x_bad] = np.nan
    if sx_bad:
        sx[sx_bad] = np.nan
    return _rdata(ts=ts, x=x, sx=sx, llh=-1.0, sllh=np.array([0.3]))


@pytest.mark.parametrize("bad, what", [({"x_bad": (2, 0)}, "rdata.x"),
                                       ({"sx_bad": (2, 0, 1)}, "rdata.sx")])
def test_forward_sensitivities_with_a_nan_are_amicis_failure(bad, what):
    # The #3513 shape: the output time one ulp after another comes back NaN.
    at = r", first at t = 1.0000000000000002$"
    with pytest.raises(_common.AmiciNonFiniteOutput,
                       match=BUG + rf": 1 of \d+ values of {what}{at}"):
        _sens(_sens_rdata(**bad)).run()


def test_finite_forward_sensitivities_are_read():
    eng = _sens(_sens_rdata())
    S, x = eng.tensors(eng.run())
    assert S.shape == (3, 2, 2) and np.all(np.isnan(S[:, :, 1]))  # k2 is not covered
    np.testing.assert_array_equal(x, np.ones((3, 2)))


@pytest.mark.parametrize("field, value", [("sllh", np.array([np.nan])), ("llh", np.inf)])
def test_an_adjoint_gradient_with_a_nan_is_amicis_failure(field, value):
    # gradient_agreement compares the finite components only, so the adapter rejects it.
    rdata = _sens_rdata()
    setattr(rdata, field, value)
    with pytest.raises(_common.AmiciNonFiniteOutput, match=BUG + rf": 1 of 1 values of {field}"):
        _sens(rdata).adjoint_gradient(edata=None)


def test_a_finite_adjoint_gradient_is_read():
    g = _sens(_sens_rdata()).adjoint_gradient(edata=None)
    np.testing.assert_array_equal(g[:1], [-0.3])
    assert np.isnan(g[1])  # the parameter AMICI does not differentiate


# --------------------------------------------------------------------------- #
# sens_sbml: AMICI's PEtab simulation (states, sensitivities, observables,
# likelihood and its gradient)
# --------------------------------------------------------------------------- #
def _petab(x=None, sx=None, y=None, sy=None, llh=-2.0, sllh=None):
    eng = sens_sbml.AmiciPetab.__new__(sens_sbml.AmiciPetab)
    cond = types.SimpleNamespace(id="c0", times=np.array([0.0, 1.0]), steady_state=False)
    row = types.SimpleNamespace(condition=0, time=1.0, observable="obs")
    eng.prep = {"params": ["k"], "values": np.array([2.0]),
                "petab": types.SimpleNamespace(scales={}, conditions=[cond], rows=[row])}
    eng.idx, eng.covered, eng.pidx, eng.free = [0, 1], np.array([True]), [0], ["k"]
    eng.local, eng.edatas, eng.obs_ids = {0: 0}, [types.SimpleNamespace(plist=[0])], ["obs"]
    rd = types.SimpleNamespace(
        status=0, ts=np.array([0.0, 1.0]), llh=llh,
        x=np.ones((2, 3)) if x is None else x,            # (time, state): 3 states, 2 read
        sx=np.ones((2, 1, 3)) if sx is None else sx,      # (time, parameter, state)
        y=np.ones((2, 1)) if y is None else y,            # (time, observable)
        sy=np.ones((2, 1, 1)) if sy is None else sy)      # (time, parameter, observable)
    res = {"harness_conditions": [0], "rdatas": [rd], "llh": llh,
           "sllh": {"k": 0.1} if sllh is None else sllh}
    return eng, res


def _with_nan(shape, at):
    a = np.ones(shape)
    a[at] = np.nan
    return a


@pytest.mark.parametrize("kw, what", [
    ({"x": _with_nan((2, 3), (1, 2))}, "rdata.x"),     # a state no comparison reads
    ({"sx": _with_nan((2, 1, 3), (1, 0, 0))}, "rdata.sx"),
])
def test_petab_states_or_sensitivities_with_a_nan_are_amicis_failure(kw, what):
    eng, res = _petab(**kw)
    at = r", first at t = 1.0 of condition c0$"
    with pytest.raises(_common.AmiciNonFiniteOutput,
                       match=BUG + rf": 1 of \d+ values of {what}{at}"):
        eng.tensors(res)


@pytest.mark.parametrize("kw, what", [
    ({"y": _with_nan((2, 1), (1, 0))}, "rdata.y"),
    ({"sy": _with_nan((2, 1, 1), (1, 0, 0))}, "rdata.sy"),
])
def test_petab_observables_with_a_nan_at_a_measurement_are_amicis_failure(kw, what):
    eng, res = _petab(**kw)
    with pytest.raises(_common.AmiciNonFiniteOutput, match=BUG + rf": 1 of 1 values of {what}"):
        eng.observables(res)


@pytest.mark.parametrize("kw, where", [
    ({"llh": float("nan")}, "of condition c0"),
    ({"sllh": {"k": float("nan")}}, "of the problem"),
])
def test_a_petab_likelihood_or_gradient_with_a_nan_is_amicis_failure(kw, where):
    # llh_check would read a NaN reference as "no reference value" and gradient_check
    # would skip a NaN component: a silent pass, which the adapter must refuse.
    eng, res = _petab(**kw)
    with pytest.raises(_common.AmiciNonFiniteOutput, match=BUG + rf": .* {where}$"):
        eng._require_finite_likelihood(res)


def test_finite_petab_output_is_read():
    eng, res = _petab()
    eng._require_finite_likelihood(res)
    X, S = eng.tensors(res)
    assert X[0].shape == (2, 2) and S[0].shape == (2, 2, 1)
    y, sy = eng.observables(res)
    assert y.tolist() == [1.0] and sy.tolist() == [[1.0]]
