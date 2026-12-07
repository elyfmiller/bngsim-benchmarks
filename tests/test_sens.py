"""The sens capability's own logic, with fake engines (no simulator): job generation
and planning, protocol validation, choosing the parameters, the finite-difference
reference, and how per-engine results become verdicts and an outcome in the
correctness and timing jobs -- including the attribution of a disagreement to the
reference that two other engines refute."""

from __future__ import annotations

import json
import re
import sys
import types
from pathlib import Path

import numpy as np
import pytest

from bench import netfile, specs
from bench.capabilities import ode, sens

PROTOCOL = {"netgen": "generate_network({overwrite=>1})", "t_end": 10, "n_steps": 20,
            "rtol": 1e-8, "atol": 1e-8, "parameters": "rate_constants"}


@pytest.fixture
def sens_spec(spec_data):
    spec_data["capabilities"] = ["sens"]
    spec_data["protocol"] = {"sens": dict(PROTOCOL)}
    return spec_data


# --------------------------------------------------------------------------- #
# Specs, jobs and planning
# --------------------------------------------------------------------------- #
def test_engines_id_names_bngsim_against_every_reference():
    assert sens.engines_id() == "bngsim-vs-amici-run_network_fd-copasi"


def test_registry_emits_one_correctness_and_one_timing_job(sens_spec, write_spec):
    problem = specs.load(write_spec(sens_spec))
    correctness, timing = sens.jobs(problem)
    assert (correctness.kind, timing.kind) == ("correctness", "timing")
    assert timing.requires == correctness.id
    assert correctness.id == f"sens/toy_model/{sens.engines_id()}/auto/correctness"
    proto = correctness.definition["protocol"]
    # Defaults are part of the definition, so changing one restales the results.
    assert proto["parameters"] == "rate_constants"
    assert sens.settings(problem) == ["auto"]
    assert (proto["fd_step"], proto["fd_rtol"], proto["fd_atol"]) == (1e-3, 1e-10, 1e-12)
    assert correctness.definition["verdict"] == sens.VERDICT and "verdict" not in timing.definition
    assert timing.definition["timing"] == sens.TIMING_PROTOCOL
    assert correctness.definition["setting"]["configurations"] == sens.CONFIGURATIONS
    budget = sens.engine_budget_seconds(problem)
    assert correctness.timeout_seconds >= (len(sens.REFERENCE_ENGINES)
                                           + len(sens.CONFIGURATIONS)) * budget


def test_reference_versions_key_only_this_capability(sens_spec, write_spec, monkeypatch):
    monkeypatch.setattr(sens.env, "amici_identity", lambda: {"version": "1.1.0"})
    monkeypatch.setattr(sens.env, "copasi_identity", lambda: {"version": "4.48.311"})
    correctness, _ = sens.jobs(specs.load(write_spec(sens_spec)))
    assert correctness.definition["reference_versions"] == {"amici": "1.1.0", "copasi": "4.48.311"}


def test_a_net_source_gets_no_jobs(sens_spec, write_spec):
    sens_spec["source"]["format"] = "net"
    assert sens.jobs(specs.load(write_spec(sens_spec))) == []


def test_an_sbml_source_is_a_petab_problem_not_a_net_protocol(sens_spec, write_spec):
    # The SBML path (tests/test_sens_sbml.py) takes its protocol from PEtab tables.
    sens_spec["source"]["format"] = "sbml"
    with pytest.raises(specs.SpecError, match="PEtab problem"):
        specs.load(write_spec(sens_spec))


def test_a_spec_can_carry_ode_and_sens_and_the_ode_jobs_do_not_change(spec_data, write_spec):
    ode_only = specs.load(write_spec(spec_data))
    spec_data["capabilities"] = ["ode", "sens"]
    spec_data["protocol"]["sens"] = dict(PROTOCOL)
    both = specs.load(write_spec(spec_data))
    assert [j.canonical() for j in ode.jobs(ode_only)] == [j.canonical() for j in ode.jobs(both)]
    assert len(sens.jobs(both)) == 2


@pytest.mark.parametrize("change, message", [
    ({"t_end": 0}, "t_end: must be a positive number"),
    ({"t_start": 5}, "unknown key 't_start'"),
    ({"n_steps": 0}, "n_steps"),
    ({"rtol": -1}, "rtol: must be a positive number"),
    ({"parameters": "all"}, "parameters: one of independent, rate_constants, fitted"),
    ({"parameters": "fitted"}, "fitted: required with parameters: fitted"),
    ({"fitted": []}, "fitted: a non-empty list"),
    ({"parameter_scales": {"Stim": 0}}, "parameter_scales.Stim: must be a positive number"),
    ({"parameters": []}, "non-empty list"),
    ({"parameters": ["k1", "k1"]}, "listed twice"),
    ({"parameters": ["k-1"]}, "not parameter names"),
    ({"fd_step": 0.5}, "fd_step: a relative step"),
    ({"fd_rtol": 1e-6}, "fd_rtol: must not be looser than rtol"),
    ({"fd_atol": 1e-6}, "fd_atol: must not be looser than atol"),
    ({"phases": []}, "phases: a non-empty list of phases"),
    ({"phases": [{"duration": 5}]}, "no phase is measured"),
    ({"phases": [{"duration": 0, "n_steps": 4}]}, "phases[0].duration: a positive time"),
    ({"phases": [{"duration": 5, "n_steps": 0}]}, "phases[0].n_steps: an integer"),
    ({"phases": [{"duration": 5, "n_steps": 4, "t_end": 9}]}, "phases[0]: unknown key 't_end'"),
    ({"phases": [{"steady_state": True, "n_steps": 4}]}, "a steady-state phase is not supported"),
    ({"phases": [{"duration": 9, "set": {"Stim": "off"}}, {"duration": 5, "n_steps": 4}]},
     "phases[0].set.Stim: must be a finite number"),
    ({"phases": [{"duration": 9, "reset": {}}, {"duration": 5, "n_steps": 4}]},
     "phases[0].reset: a non-empty mapping"),
    ({"phases": [{"duration": 9, "reset": {"S()": "2 * S0"}}, {"duration": 5, "n_steps": 4}]},
     "phases[0].reset.S(): a finite number or an expression"),
    ({"phases": [{"duration": 9, "reset": {"1abc": 2}}, {"duration": 5, "n_steps": 4}]},
     "'1abc' is not a species name"),
    ({"phases": [{"duration": 5, "n_steps": 4}], "t_end": 10},
     "t_end: the phases give the grid"),
    ({"netgen": "simulate({})"}, "netgen"),
])
def test_invalid_sens_protocol_is_refused_with_its_name(sens_spec, write_spec, change, message):
    sens_spec["protocol"]["sens"].update(change)
    with pytest.raises(specs.SpecError, match=re.escape(message)):
        specs.load(write_spec(sens_spec))


def test_the_parameters_must_be_named_a_convention_per_problem(sens_spec, write_spec):
    del sens_spec["protocol"]["sens"]["parameters"]
    with pytest.raises(specs.SpecError, match="missing 'parameters'"):
        specs.load(write_spec(sens_spec))


def test_a_fitted_set_beside_another_convention_is_a_setting_of_its_own(sens_spec, write_spec):
    sens_spec["protocol"]["sens"].update(parameters="independent", fitted=["k1", "k2"])
    problem = specs.load(write_spec(sens_spec))
    assert sens.settings(problem) == ["auto", "fitted"]
    jobs = sens.jobs(problem)
    assert [(j.setting, j.kind) for j in jobs] == [
        ("auto", "correctness"), ("auto", "timing"),
        ("fitted", "correctness"), ("fitted", "timing")]
    auto, fitted = jobs[0], jobs[2]
    assert auto.definition["protocol"]["parameters"] == "independent"
    assert fitted.definition["protocol"]["parameters"] == "fitted"
    assert fitted.id.endswith("/fitted/correctness") and jobs[3].requires == fitted.id
    assert sens.parameter_count(problem, "fitted") == 2
    assert sens.convention(fitted.definition["protocol"]) == "fitted"
    assert sens.convention(auto.definition["protocol"]) == "independent"
    # A problem whose convention is its fitted set has that one setting only.
    sens_spec["protocol"]["sens"]["parameters"] = "fitted"
    assert sens.settings(specs.load(write_spec(sens_spec))) == ["auto"]


def test_an_explicit_parameter_list_is_accepted_and_sizes_the_plan(sens_spec, write_spec):
    sens_spec["protocol"]["sens"]["parameters"] = ["k1", "k2", "k3"]
    problem = specs.load(write_spec(sens_spec))
    assert problem.protocol_for("sens")["parameters"] == ["k1", "k2", "k3"]
    assert sens.parameter_count(problem) == 3


def test_planning_grows_with_the_network_and_the_parameters(sens_spec, write_spec):
    small = specs.load(write_spec(sens_spec))
    sens_spec["size"] = {"species": 1000, "reactions": 15000, "sens_parameters": 40}
    big = specs.load(write_spec(sens_spec))
    (c_small, t_small), (c_big, t_big) = sens.planning_seconds(small), sens.planning_seconds(big)
    assert c_big > 10 * c_small and t_big > t_small > 0
    # AMICI's compile is what grows: on a 15000-reaction network, past the budget's cap.
    assert sens.engine_seconds(big)["amici"] > sens.ENGINE_BUDGET_CAP_SECONDS
    assert sens.engine_budget_seconds(small) == sens.MIN_TIMEOUT_SECONDS
    assert sens.engine_budget_seconds(big) == sens.ENGINE_BUDGET_CAP_SECONDS


def test_the_former_pilots_load_and_declare_what_they_test():
    from conftest import REPO

    problems = {p.id: p for p in specs.load_all(REPO / "problems")}
    igf1r = problems["igf1r_ligand_binding_erickson2019"]
    atf2 = problems["atf2_phosphoswitch_kirsch2020"]
    assert igf1r.suites == {"sens-net": 2} and atf2.suites == {"sens-net": 3}
    assert "sens" in igf1r.capabilities and "sens" in atf2.capabilities
    # Fitted sets below 10: every independent parameter, the fitted set as a setting.
    for p in (igf1r, atf2):
        assert p.protocol_for("sens")["parameters"] == "independent"
        assert sens.settings(p) == ["auto", "fitted"] and len(sens.jobs(p)) == 4
    assert igf1r.protocol_for("sens")["parameter_scales"] == {"IGF1_cold_conc": 7e-12}
    # atf2 equilibrates at basal activity, then stimulates (D3b).
    assert atf2.protocol_for("sens")["phases"] == [
        {"duration": 20000, "set": {"Stim": 0}},
        {"duration": 2466, "n_steps": 18, "set": {"Stim": 1}}]


# --------------------------------------------------------------------------- #
# Choosing the parameters
# --------------------------------------------------------------------------- #
NET = """begin parameters
    1 NA        6.022e23  # Constant
    2 V         1e-12  # Constant
    3 kon_M     1e6  # Constant
    4 kon       kon_M/(NA*V)  # ConstantExpression
    5 koff      0.1  # Constant
    6 L_conc    1e-9  # Constant
    7 L0        L_conc*NA*V  # ConstantExpression
    8 Stim      0  # Constant
    9 kstim     2  # Constant
   10 vol       2.5  # Constant
   11 kvol      vol*koff  # ConstantExpression
end parameters
begin compartments
    1 C  3  vol
end compartments
begin species
    1 L() L0
    2 R() 1000
    3 L.R() 0
end species
begin reactions
    1 1,2 3 kon #bind
    2 3 1,2 koff #unbind
    3 3 2 f1 #f
    4 3 0 kvol #v
end reactions
begin functions
    1 f1() Stim*kstim
end functions
"""


ZERO = "zero value: no relative step (give it a parameter_scales entry)"


def test_rate_constants_are_the_literals_some_rate_reads_less_zeros_and_sizes():
    params, excluded = sens.select_parameters(netfile.structure(NET), "rate_constants")
    assert params == ["NA", "V", "kon_M", "koff", "kstim"]
    assert excluded == {"Stim": ZERO, "vol": "sizes a compartment"}


def test_independent_adds_the_parameters_that_reach_only_an_initial_amount():
    params, _ = sens.select_parameters(netfile.structure(NET), "independent")
    assert params == ["NA", "V", "kon_M", "koff", "L_conc", "kstim"]


def test_the_fitted_convention_differentiates_the_fitted_set():
    st = netfile.structure(NET)
    params, _ = sens.select_parameters(st, "fitted", fitted=["kstim", "koff"])
    assert params == ["koff", "kstim"]
    with pytest.raises(ValueError, match="no fitted set"):
        sens.select_parameters(st, "fitted")


def test_a_zero_valued_parameter_with_a_scale_is_differentiated_on_that_scale():
    st = netfile.structure(NET)
    params, excluded = sens.select_parameters(st, "rate_constants", scales={"Stim": 1.0})
    assert "Stim" in params and "Stim" not in excluded
    np.testing.assert_array_equal(sens.parameter_scales(st, ["koff", "Stim"], {"Stim": 1.0}),
                                  [0.1, 1.0])
    with pytest.raises(ValueError, match="parameter_scales: derived"):
        sens.select_parameters(st, "rate_constants", scales={"kon": 1.0})


def test_an_explicit_list_is_kept_in_network_order_and_checked():
    st = netfile.structure(NET)
    params, excluded = sens.select_parameters(st, ["koff", "L_conc", "Stim"])
    assert params == ["koff", "L_conc"] and "Stim" in excluded
    with pytest.raises(ValueError, match="not parameters of the network: nope"):
        sens.select_parameters(st, ["koff", "nope"])
    with pytest.raises(ValueError, match="derived .*: kon"):
        sens.select_parameters(st, ["kon"])


def test_a_fixed_species_in_a_compartment_passes_the_species_check(sens_spec, write_spec,
                                                                    monkeypatch, tmp_path):
    # BNGsim names @cell::$D(r) as @cell::D(r); the .net's structure must read it the
    # same way, or _prepare refuses the network (five bngl-ode models did).
    from test_netfile import CLAMPED

    net = tmp_path / "model.net"
    net.write_text(CLAMPED)
    names = ["@cell::R(d)", "@cell::D(r)", "@cell::D(r!1).R(d!1)"]
    monkeypatch.setattr(sens, "prepare_network", lambda problem, ctx, netgen: {
        "net": net, "sbml": None, "species_names": list(names), "name_to_id": {},
        "info": {"network": {"species": 3, "reactions": 2}}})
    problem = specs.load(write_spec(sens_spec))
    prep = sens._prepare(problem, {"workdir": str(tmp_path)})
    assert prep["structure"].species == names
    assert prep["params"] == ["kon", "koff"]
    # A name BNGsim gives with its $ (as it does after a species' name or label) is
    # the same species.
    names[1] = "@cell::$D(r)"
    assert sens._prepare(problem, {"workdir": str(tmp_path)})["structure"].species[1] \
        == "@cell::D(r)"


def test_a_reset_names_a_fixed_species_with_or_without_its_dollar():
    from test_netfile import CLAMPED

    st = netfile.structure(CLAMPED)
    for name in ("@cell::$D(r)", "@cell::D(r)"):
        proto = {"phases": [{"duration": 1.0, "n_steps": 1},
                            {"duration": 1.0, "n_steps": 1, "reset": {name: 3.0}}]}
        sched = sens.schedule(st, proto)
        assert sched["phases"][1]["resets"] == [(1, "3.0")]


# --------------------------------------------------------------------------- #
# The finite-difference reference
# --------------------------------------------------------------------------- #
def test_run_network_command_carries_the_fd_tolerances(monkeypatch):
    monkeypatch.setattr(sens.env, "run_network_bin", lambda: Path("/bng/bin/run_network"))
    monkeypatch.setattr(sens.env, "run_network_launch", lambda: [])
    cmd = sens.run_network_command(Path("m.net"), {"t_end": 600, "n_steps": 300}, Path("o/fd"),
                                   rtol=1e-10, atol=1e-12)
    assert cmd == ["/bng/bin/run_network", "-o", "o/fd", "-p", "cvode", "-a", "1e-12", "-r",
                   "1e-10", "--cdat", "1", "--fdat", "0", "-g", "m.net", "m.net", "2.0", "300"]


DECAY_NET = """begin parameters
    1 k   0.3  # Constant
    2 A0  100  # Constant
end parameters
begin species
    1 A() A0
    2 B() 0
end species
begin reactions
    1 1 2 k #decay
end reactions
"""


def test_fd_reference_differentiates_the_network_it_is_given(monkeypatch, tmp_path):
    """run_network stood in for by the closed-form solution of the network text it is
    handed: the quotients must be the derivative, and their two-step estimate small."""
    proto = {**PROTOCOL, "fd_step": 1e-3, "fd_rtol": 1e-10, "fd_atol": 1e-12}
    t = sens.times(proto)
    seen = []

    def solve(self, text):
        st = netfile.structure(text)
        k, a0 = st.literal("k"), st.literal("A0")
        seen.append((k, a0))
        e = np.exp(-k * t)
        return np.stack([a0 * e, a0 * (1 - e)], axis=1)

    monkeypatch.setattr(sens.FdRunNetwork, "_solve", solve)
    net = tmp_path / "m.net"
    net.write_text(DECAY_NET)
    fd = sens.FdRunNetwork(net, proto, ["k", "A0"], np.array([0.3, 100.0]),
                           np.array([0.3, 100.0]), tmp_path / "fd", timeout=10)
    (fine, coarse), X = sens.unpack(fd.run(), 2)
    assert len(seen) == 4 * 2 + 1 and seen[0] == (0.3, 100.0)
    assert (0.3 * (1 + 5e-4), 100.0) in seen and (0.3, 100.0 * (1 - 1e-3)) in seen
    e = np.exp(-0.3 * t)
    np.testing.assert_allclose(fine[:, 0, 0], -t * 100 * e, rtol=1e-6, atol=1e-9)
    np.testing.assert_allclose(fine[:, 1, 1], 1 - e, rtol=1e-9, atol=1e-12)
    np.testing.assert_allclose(X[:, 0], 100 * e)
    assert np.max(np.abs(fine - coarse)) < 1e-4


# --------------------------------------------------------------------------- #
# Correctness and timing, with fake engines
# --------------------------------------------------------------------------- #
# The fake network: A -> B at rate k, A(0) = A0, observable total = A + B; the
# parameters are k and A0. Every fake engine returns the exact sensitivities, unless
# told to be off.
K, A0 = 0.3, 100.0
SPECIES = ["A()", "B()"]
PARAMS = ["k", "A0"]


def _exact(t, shift=None):
    e = np.exp(-K * t)
    X = np.stack([A0 * e, A0 * (1 - e)], axis=1)
    S = np.zeros((t.size, 2, 2))
    S[:, 0, 0], S[:, 1, 0] = -t * A0 * e, t * A0 * e
    S[:, 0, 1], S[:, 1, 1] = e, 1 - e
    if shift:  # (species, parameter, relative error)
        i, k, rel = shift
        S[:, i, k] *= 1 + rel
    return S, X


# What the jobs read of a job in these tests: its setting (and, for timing, below).
JOB = types.SimpleNamespace(setting="auto", requires=None)


def _prep():
    proto = sens.protocol(types.SimpleNamespace(protocol_for=lambda c: dict(PROTOCOL)))
    return {"net": Path("m.net"), "sbml": Path("m.xml"), "proto": proto, "info": {"network": {}},
            "species_names": SPECIES, "name_to_id": {"A()": "A", "B()": "B"},
            "params": PARAMS, "values": np.array([K, A0]), "scales": np.array([K, A0]),
            "observables": ["total"], "weights": np.array([[1.0, 1.0]]),
            "schedule": sens._plain_schedule(proto)}


class _FakeResult(tuple):
    """What a fake engine's run returns: ``(S, X)``, with what a bngsim Result also
    has -- the observables (here one, the total) and the likelihood gradient."""

    @property
    def observables(self):
        return self[1].sum(axis=1, keepdims=True)

    def neg_log_likelihood_gradient(self, data, sigma, *, target):
        assert target == "observables"
        return 0.0, _nllh_gradient(*self, data, sigma)


def _nllh_gradient(S, X, data, sigma):
    """The gradient of a Gaussian negative log-likelihood of the total, A + B."""
    y, Sy = X.sum(axis=1, keepdims=True), S.sum(axis=1, keepdims=True)
    return np.einsum("to,top->p", (y - data) / sigma**2, Sy)


def _fake_bngsim(shift=None, boom=None, simultaneous_shift=None, own_obs_off=False):
    class FakeBngsim:
        def __init__(self, net, proto, params, *, sensitivity_method="staggered",
                     schedule=None):
            if boom and (boom == "all" or sensitivity_method == boom):
                raise RuntimeError(f"bngsim {sensitivity_method} broke")
            self.method, self.t = sensitivity_method, sens.times(proto)
            self.load_seconds = self.codegen_seconds = 0.01

        def run(self):
            s = simultaneous_shift if self.method == "simultaneous" else shift
            return _FakeResult(_exact(self.t, s))

        def tensors(self, raw):
            return raw

        def observable_sensitivities(self, raw):
            S = raw[0].sum(axis=1, keepdims=True)
            return ["total"], S * (1.01 if own_obs_off else 1.0)

        def config(self):
            return {"sensitivity_method": self.method, "codegen_backend": "cc",
                    "load_seconds": 0.01, "codegen_seconds": 0.1}

    return FakeBngsim


def _fake_reference(shift=None, boom=None, sleep=0.0, covered=(True, True), name="ref"):
    class FakeRef:
        INPUT = "sbml"
        NAME = name

        def __init__(self, *args, **kwargs):
            self.t = sens.times(_prep()["proto"])
            self.covered = np.array(covered)

        def run(self):
            if sleep:
                import time
                time.sleep(sleep)
            if boom:
                raise RuntimeError(boom)
            return _exact(self.t, shift)

        def tensors(self, raw):
            S, X = raw
            S = S.copy()
            S[:, :, ~self.covered] = np.nan
            return S, X

        def adjoint_problem(self, data, sigma):
            return data, sigma

        def adjoint_gradient(self, problem):
            return _nllh_gradient(*_exact(self.t, shift), *problem)

        def config(self):
            return {"load_seconds": 0.02, "codegen_seconds": 1.0}

    return FakeRef


def _fake_fd(shift=None, noise=0.0):
    """The FD reference packs D(h/2), D(h) and the state; ``noise`` puts the two
    quotients apart in k's columns (an unresolved finite difference)."""
    class FakeFD:
        INPUT = "net"
        NAME = sens.FD

        def __init__(self, net, proto, params, values, scales, workdir, *, timeout,
                     schedule=None):
            self.t = sens.times(proto)
            self.covered = np.ones(2, bool)

        def run(self):
            S, X = _exact(self.t, shift)
            coarse = S.copy()
            coarse[:, :, 0] *= 1 + noise
            return sens.pack(S, X, coarse)

        def config(self):
            return {"method": "fake central differences"}

    return FakeFD


def _install(monkeypatch, refs, bngsim=None):
    monkeypatch.setattr(sens, "_prepare", lambda problem, ctx, setting: _prep())
    monkeypatch.setattr(sens, "BngsimSens", bngsim or _fake_bngsim())
    monkeypatch.setattr(sens, "REFERENCE_ENGINES", refs)


def _refs(**over):
    refs = {"amici": _fake_reference(name="amici"), sens.FD: _fake_fd(),
            "copasi": _fake_reference(name="copasi")}
    refs.update(over)
    return refs


def _ctx(tmp_path, **kw):
    return {"workdir": str(tmp_path), "subprocess_timeout": 60, "engine_budget_seconds": 60, **kw}


def test_correctness_passes_when_every_engine_agrees(monkeypatch, tmp_path):
    _install(monkeypatch, _refs())
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "PASS", rec
    assert set(rec["verdicts"]) == {"amici", sens.FD, "copasi"}
    for v in rec["verdicts"].values():
        assert v["passed"] and v["max_error"] == 0.0 and v["n_judged"] == v["n_columns"] == 6
    m = rec["measurements"]
    assert m["configurations"]["bngsim_simultaneous"]["passed"]
    assert m["bngsim"]["observables_check"]["passed"]
    assert m["coverage"]["unjudged"] == [] and m["coverage"]["n_columns"] == 6
    # The total does not move with k: a column with nothing to judge.
    assert m["coverage"]["n_significant"] == m["coverage"]["n_judged"] == 5


def test_bngsim_off_in_one_column_is_a_diff_naming_it(monkeypatch, tmp_path):
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(shift=(1, 0, 0.05)))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "DIFF"
    for v in rec["verdicts"].values():
        assert not v["passed"] and "refuted_by" not in v
        # B's k column, and the total's, which BNGsim's error moves off zero.
        assert {tuple(f[:2]) for f in v["failed"]} == {("B()", "k"), ("observable:total", "k")}
        assert v["params_failed"] == ["k"]


def test_a_reference_two_others_contradict_is_refuted_not_a_diff(monkeypatch, tmp_path):
    # COPASI drops a chain-rule term: its k column is zero where the others agree.
    _install(monkeypatch, _refs(copasi=_fake_reference(shift=(0, 0, -1.0), name="copasi")))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "REFERENCE_FAILED"
    v = rec["verdicts"]["copasi"]
    assert not v["passed"] and v["refuted_by"] == ["amici", sens.FD]
    assert rec["verdicts"]["amici"]["passed"] and rec["verdicts"][sens.FD]["passed"]


def test_one_reference_against_bngsim_alone_is_not_enough_to_refute(monkeypatch, tmp_path):
    # With the other two references failed, a disagreement stands as a DIFF.
    _install(monkeypatch, _refs(amici=_fake_reference(boom="compile", name="amici"),
                                **{sens.FD: _fake_fd(shift=(0, 0, 0.1))},
                                copasi=_fake_reference(boom="x", name="copasi")))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "DIFF" and "refuted_by" not in rec["verdicts"][sens.FD]


def test_a_crashing_or_timed_out_reference_is_recorded_and_the_rest_still_judge(
        monkeypatch, tmp_path):
    _install(monkeypatch, _refs(amici=_fake_reference(sleep=300, name="amici"),
                                copasi=_fake_reference(boom="KeyError: 'I'", name="copasi")))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path, engine_budget_seconds=1.0))
    assert rec["outcome"] == "REFERENCE_FAILED"
    assert rec["amici_error"].startswith("TIMEOUT") and "first solve" in rec["amici_error"]
    assert "KeyError" in rec["copasi_error"]
    assert rec["verdicts"][sens.FD]["passed"]


def test_bngsim_failing_is_an_exception_and_with_every_reference_a_bad_test(
        monkeypatch, tmp_path):
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(boom="all"))
    assert sens.run_correctness(JOB, None, _ctx(tmp_path))["outcome"] == "EXCEPTION"
    broken = {name: _fake_reference(boom="no", name=name) for name in ("amici", "copasi")}
    _install(monkeypatch, broken, bngsim=_fake_bngsim(boom="all"))
    assert sens.run_correctness(JOB, None, _ctx(tmp_path))["outcome"] == "BAD_TEST"


def test_a_further_configuration_failing_is_bngsim_failing(monkeypatch, tmp_path):
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(boom="simultaneous"))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "EXCEPTION"
    assert rec["bngsim_error"].startswith("bngsim_simultaneous: RuntimeError")
    assert rec["verdicts"]["amici"]["passed"]  # the default was still judged


def test_configurations_that_disagree_are_a_diff(monkeypatch, tmp_path):
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(simultaneous_shift=(0, 1, 0.01)))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "DIFF"
    assert not rec["measurements"]["configurations"]["bngsim_simultaneous"]["passed"]
    assert all(v["passed"] for v in rec["verdicts"].values())


def test_bngsim_observable_sensitivities_must_match_its_species_ones(monkeypatch, tmp_path):
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(own_obs_off=True))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "DIFF"
    assert not rec["measurements"]["bngsim"]["observables_check"]["passed"]


def test_a_reference_judges_only_the_parameters_it_differentiates(monkeypatch, tmp_path):
    # AMICI cannot differentiate A0 and is wrong in it -- that column is not its to judge.
    _install(monkeypatch, _refs(amici=_fake_reference(covered=(True, False), name="amici",
                                                      shift=(0, 1, 0.5))))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "PASS"
    assert rec["verdicts"]["amici"]["params_judged"] == ["k"]


def test_a_parameter_no_agreeing_reference_judged_is_a_reference_failure(monkeypatch, tmp_path):
    refs = {"amici": _fake_reference(covered=(True, False), name="amici")}
    _install(monkeypatch, refs)
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "REFERENCE_FAILED"
    assert rec["measurements"]["coverage"]["unjudged"] == ["A0"]


def test_finite_differences_judge_only_the_columns_they_resolve(monkeypatch, tmp_path):
    # The two steps disagree by 1% in k's columns: too noisy to judge at 1e-3, so those
    # columns are left to the other references, and a wrong BNGsim there is still caught.
    _install(monkeypatch, {sens.FD: _fake_fd(noise=0.01)})
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    v = rec["verdicts"][sens.FD]
    assert rec["outcome"] == "REFERENCE_FAILED" and v["passed"]
    # A0's three columns, and the total's k column (zero, so its quotients agree).
    assert v["n_judged"] == 4 and rec["measurements"]["coverage"]["unjudged"] == ["k"]


def test_preparation_failure_is_a_bad_test(monkeypatch, tmp_path):
    def boom(problem, ctx, setting):
        raise ValueError("no parameter to differentiate")

    monkeypatch.setattr(sens, "_prepare", boom)
    for run in (sens.run_correctness, sens.run_timing):
        rec = run(JOB, None, _ctx(tmp_path))
        assert rec["outcome"] == "BAD_TEST" and "no parameter" in rec["error"]


@pytest.mark.parametrize("bn_error, ref_errors, verdicts, consistent, unjudged, outcome", [
    (None, {}, {"a": {"passed": True, "n_judged": 4}}, True, [], "PASS"),
    (None, {}, {"a": {"passed": False, "n_judged": 4}}, True, [], "DIFF"),
    # A DIFF is not hidden behind a crashed reference.
    (None, {"b": "x"}, {"a": {"passed": False, "n_judged": 4}}, True, [], "DIFF"),
    (None, {"b": "x"}, {"a": {"passed": True, "n_judged": 4}}, True, [], "REFERENCE_FAILED"),
    (None, {}, {"a": {"passed": False, "n_judged": 4, "refuted_by": ["b"]},
                "b": {"passed": True, "n_judged": 4}}, True, [], "REFERENCE_FAILED"),
    (None, {}, {"a": {"passed": True, "n_judged": 4}}, False, [], "DIFF"),
    (None, {}, {"a": {"passed": True, "n_judged": 4}}, True, ["k"], "REFERENCE_FAILED"),
    (None, {"a": "x", "b": "y"}, {}, True, [], "REFERENCE_FAILED"),
    ("boom", {"a": "x"}, {}, True, [], "EXCEPTION"),
    ("boom", {"a": "x", "b": "y"}, {}, True, [], "BAD_TEST"),
])
def test_outcome_attribution(bn_error, ref_errors, verdicts, consistent, unjudged, outcome):
    assert sens.sens_outcome(bn_error, ref_errors, 2, verdicts, consistent, unjudged) == outcome


def _timing_job(requires=None):
    return types.SimpleNamespace(
        definition={"timing": {"warmup_rounds": 1, "min_rounds": 3, "max_rounds": 3,
                               "budget_seconds": 0.0}},
        requires=requires, setting="auto")


class _Plain:
    """Stands in for sens.BngsimPlain / sens.RunNetworkPlain: a plain solve."""

    def __init__(self, *args, **kwargs):
        self.load_seconds = 0.001

    def run(self):
        return _exact(sens.times(_prep()["proto"]))[1]

    warm = run

    @staticmethod
    def trajectory(values):
        return np.asarray(values)

    def config(self):
        return {"solver": "dense"}


def test_timing_interleaves_every_engine_and_derives_the_fd_baselines(monkeypatch, tmp_path):
    _install(monkeypatch, _refs())
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    m = rec["measurements"]
    assert rec["outcome"] == "PASS"
    # The FD reference is not timed; its cost is derived from the plain solves.
    assert set(m["times"]) == {"bngsim", "bngsim_simultaneous", "bngsim_ode", "run_network",
                               "amici", "copasi", "bngsim_gradient", "amici_adjoint"}
    for name in ("bngsim_ode", "run_network"):
        b, t = m["fd_baselines"][name], m["times"][name]["median_seconds"]
        assert b["forward_seconds"] == pytest.approx(3 * t)
        assert b["central_seconds"] == pytest.approx(4 * t) and b["parameters"] == 2
    assert all(r["passed"] for r in m["reproducibility"].values())
    assert m["engine_roles"]["run_network"] == "fresh subprocess"
    assert "simultaneous corrector" in m["engine_roles"]["bngsim_simultaneous"]
    assert m["configurations"]["bngsim_simultaneous"]["sensitivity_method"] == "simultaneous"


def test_timing_flags_an_engine_whose_rerun_is_not_its_first_run(monkeypatch, tmp_path):
    class Drifting(_fake_reference(name="amici")):
        calls = 0

        def run(self):
            Drifting.calls += 1
            return _exact(self.t, (0, 0, 1e-3 * Drifting.calls))

    _install(monkeypatch, {"amici": Drifting})
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    assert rec["outcome"] == "NOT_REPRODUCIBLE"
    assert not rec["measurements"]["reproducibility"]["amici"]["passed"]


def test_timing_drops_a_crashing_or_timed_out_reference_and_times_the_rest(
        monkeypatch, tmp_path):
    from bench.results import result_path

    corr = "sens/m/x/auto/correctness"
    path = result_path(tmp_path, corr)
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"outcome": "REFERENCE_FAILED",
                                "amici_error": "TIMEOUT: no result within the 3600 s budget"}))
    _install(monkeypatch, _refs(amici=_fake_reference(sleep=300, name="amici"),
                                copasi=_fake_reference(boom="x", name="copasi")))
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(requires=corr), None,
                          _ctx(tmp_path, results_dir=str(tmp_path)))
    assert "amici" not in rec["measurements"]["times"]
    assert "copasi" not in rec["measurements"]["times"]
    assert rec["amici_error"].startswith("TIMEOUT in the correctness job")
    assert rec["copasi_error"].startswith("RuntimeError")
    assert rec["outcome"] == "PASS"


def test_timing_drops_a_reference_or_an_adjoint_that_kills_its_process(monkeypatch, tmp_path):
    # Each trial runs in a forked child first, so a segfault in a reference's trial
    # (COPASI here) or in AMICI's adjoint trial is recorded and only that engine is
    # dropped; without it the worker and every engine's timing would be lost.
    import faulthandler
    import os
    import resource
    import signal

    def segfault():
        faulthandler.disable()  # no traceback
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))  # and no core file
        os.kill(os.getpid(), signal.SIGSEGV)

    class SegfaultRun(_fake_reference(name="copasi")):
        def run(self):
            segfault()

    class SegfaultAdjoint(_fake_reference(name="amici")):
        def adjoint_gradient(self, problem):
            segfault()

    _install(monkeypatch, _refs(amici=SegfaultAdjoint, copasi=SegfaultRun))
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    crashed = f"crashed: killed by signal {int(signal.SIGSEGV)}"
    assert rec["copasi_error"] == crashed and rec["amici_adjoint_error"] == crashed
    assert set(rec["measurements"]["times"]) == {"bngsim", "bngsim_simultaneous", "bngsim_ode",
                                                 "run_network", "amici"}
    assert rec["outcome"] == "PASS"


# --------------------------------------------------------------------------- #
# A two-phase protocol: pre-equilibrate, then stimulate
# --------------------------------------------------------------------------- #
GATED_NET = """begin parameters
    1 k0    0.2  # Constant
    2 k1    0.5  # Constant
    3 A0    10  # Constant
    4 Stim  0  # Constant
end parameters
begin species
    1 A() A0
    2 B() 0
end species
begin reactions
    1 1 2 kA #decay
end reactions
begin functions
    1 kA() k0+Stim*k1
end functions
"""
TP_PHASES = [{"duration": 3.0, "set": {"Stim": 0}},
             {"duration": 4.0, "n_steps": 8, "set": {"Stim": 1}}]
TP_PROTO = {**{k: v for k, v in PROTOCOL.items() if k not in ("t_end", "n_steps")},
            "parameters": "independent", "phases": TP_PHASES}
# The same, with a reset between the equilibration and the stimulus: A := 2*A0 after
# 3 s, then 2 s more at Stim = 0, then the measured 4 s at Stim = 1 (as cSTAR's
# 50000 s, S = 2*S0, 50000 s, then the ligand).
RESET_PHASES = [{"duration": 3.0, "set": {"Stim": 0}},
                {"duration": 2.0, "reset": {"A()": "2*A0"}},
                {"duration": 4.0, "n_steps": 8, "set": {"Stim": 1}}]
RESET_PROTO = {**TP_PROTO, "phases": RESET_PHASES}


def test_a_spec_with_phases_loads_and_its_phases_key_the_jobs(sens_spec, write_spec):
    sens_spec["protocol"]["sens"] = dict(TP_PROTO)
    problem = specs.load(write_spec(sens_spec))
    correctness, _ = sens.jobs(problem)
    assert correctness.definition["protocol"]["phases"] == TP_PHASES
    sens_spec["protocol"]["sens"] = dict(RESET_PROTO)
    assert specs.load(write_spec(sens_spec)).protocol_for("sens")["phases"] == RESET_PHASES


def test_the_phases_run_back_to_back_with_t0_at_the_first_measured_one():
    plan = sens.phase_plan(RESET_PROTO)
    assert [(ph["start"], ph["duration"], ph["n_steps"]) for ph in plan] == [
        (-5.0, 3.0, None), (-2.0, 2.0, None), (0.0, 4.0, 8)]
    np.testing.assert_allclose(sens.times(RESET_PROTO), np.linspace(0.0, 4.0, 9))
    # Two measured phases: each reports its own grid, its start included.
    two = {**TP_PROTO, "phases": [{"duration": 1.0, "n_steps": 2},
                                  {"duration": 2.0, "n_steps": 2, "set": {"Stim": 1}}]}
    np.testing.assert_allclose(sens.times(two), [0.0, 0.5, 1.0, 1.0, 2.0, 3.0])
    # No phases: one measured phase from 0.
    assert sens.phase_plan(PROTOCOL) == [{"start": 0.0, "duration": 10.0, "n_steps": 20,
                                          "set": {}, "reset": {}}]


def test_a_schedule_names_each_phases_values_and_leaves_its_switch_out():
    st = netfile.structure(GATED_NET)
    sched = sens.schedule(st, TP_PROTO)
    assert [ph["values"] for ph in sched["phases"]] == [{"Stim": 0.0}, {"Stim": 1.0}]
    assert sched["switched"] == ["Stim"] and not sched["plain"]
    params, excluded = sens.select_parameters(st, "independent",
                                              switched=set(sched["switched"]),
                                              scales={"Stim": 1.0})
    assert params == ["k0", "k1", "A0"]
    assert excluded == {"Stim": "set by the protocol"}
    assert sens.schedule(st, PROTOCOL)["plain"]
    # A parameter set in one phase stays in force until another sets it.
    held = sens.schedule(st, RESET_PROTO)
    assert [ph["values"] for ph in held["phases"]] == [{"Stim": 0.0}, {"Stim": 0.0},
                                                       {"Stim": 1.0}]
    assert held["phases"][1]["resets"] == [(0, "2*A0")]


@pytest.mark.parametrize("phase, message", [
    ({"set": {"A0": 20}}, "A0 reaches an initial amount"),
    ({"set": {"kA": 1}}, "kA is not a number in the network"),
    ({"set": {"nope": 1}}, "nope is not a number in the network"),
    ({"reset": {"C()": 1.0}}, "a reset of C\\(\\), which is not a species"),
    ({"reset": {"A()": "2*Z0"}}, "reads Z0, which are not parameters"),
])
def test_a_schedule_sets_rate_parameters_and_resets_species_only(phase, message):
    proto = {**TP_PROTO, "phases": [{"duration": 3.0, **phase}, TP_PHASES[1]]}
    with pytest.raises(ValueError, match=message):
        sens.schedule(netfile.structure(GATED_NET), proto)


INERT_NET = GATED_NET.replace("    4 Stim  0  # Constant\n",
                              "    4 Stim  0  # Constant\n    5 I0    0  # Constant\n"
                              ).replace("    2 B() 0\n", "    2 B() 0\n    3 $I() I0\n"
                              ).replace("k0+Stim*k1", "k0+Stim*k1/(1+I0)")


def test_a_set_may_seed_an_inert_species_which_it_leaves_where_it_was():
    st = netfile.structure(INERT_NET)
    assert st.inert() == {2} and st.reacting == {0, 1}
    proto = {**TP_PROTO, "phases": [TP_PHASES[0], {**TP_PHASES[1], "set": {"Stim": 1, "I0": 2}}]}
    sched = sens.schedule(st, proto)
    assert sched["held"] == {"I0": ["I()"]}
    assert sched["phases"][1]["values"] == {"Stim": 1.0, "I0": 2.0}
    # Once I() is read by a rate (through an observable), it is not inert.
    read = INERT_NET.replace("k0+Stim*k1/(1+I0)", "k0+Stim*k1/(1+I0+Itot)") + \
        "begin groups\n    1 Itot  3\nend groups\n"
    with pytest.raises(ValueError, match=r"I0 reaches an initial amount \(of I\(\)\)"):
        sens.schedule(netfile.structure(read), proto)
    # A set that seeds an inert species and reaches no rate does nothing at all.
    idle = INERT_NET.replace("k0+Stim*k1/(1+I0)", "k0+Stim*k1")
    with pytest.raises(ValueError, match="I0 reaches no reaction rate"):
        sens.schedule(netfile.structure(idle), proto)


def test_a_multi_phase_protocol_refuses_a_network_that_reads_the_clock():
    clocked = GATED_NET.replace("k0+Stim*k1", "k0+Stim*k1*time()")
    with pytest.raises(ValueError, match="read the clock"):
        sens.schedule(netfile.structure(clocked), TP_PROTO)
    # One phase from t = 0 is every engine's own clock.
    assert sens.schedule(netfile.structure(clocked), PROTOCOL)["plain"]


def test_a_resets_value_and_gradient_follow_its_expression():
    st = netfile.structure(GATED_NET)
    sched = sens.schedule(st, RESET_PROTO)
    sens.reset_values(GATED_NET, sched, ["k0", "A0"], np.array([0.2, 10.0]))
    [(i, value, grad)] = sched["phases"][1]["reset_values"]
    assert (i, value) == (0, 20.0)
    np.testing.assert_allclose(grad, [0.0, 2.0], atol=1e-8)
    assert sched["phases"][0]["reset_values"] == sched["phases"][2]["reset_values"] == []
    info = sens.phases_info(sched, st.species)
    assert info[1]["resets"] == [{"species": "A()", "expression": "2*A0", "value": 20.0}]
    assert [ph["start"] for ph in info] == [-5.0, -2.0, 0.0]


def test_amici_runs_a_pre_simulation_when_it_can_and_chains_otherwise():
    st = netfile.structure(GATED_NET)
    assert sens.amici_mode(sens.schedule(st, PROTOCOL)) == "single"
    assert sens.amici_mode(sens.schedule(st, TP_PROTO)) == "presimulation"
    assert sens.amici_mode(sens.schedule(st, RESET_PROTO)) == "chained"


class _FakeModel:
    def __init__(self, calls):
        self.calls = calls

    def set_param(self, k, v):
        self.calls.append(("set", k, v))

    def reset(self):
        self.calls.append(("reset",))

    def set_concentration(self, name, v):
        self.calls.append(("conc", name, v))

    def declare_ic_sensitivity(self, d):
        self.calls.append(("ic", d))


# bngsim's refusals to carry sensitivities across a species reset, as each version
# words them: 0.19.0's SimulationError, and the UsageError of later versions
# (bngsim #2194), which refuses the carried run before it starts.
NO_SEED_0_19 = ("Simulation failed: carry_sensitivities=True, but no matching "
                "forward-sensitivity seed from a prior phase is available.")
ROW_UNKNOWN = (
    "carry_sensitivities=True, but the carried dx/d\u03b8 row of 'S()' is not known (NaN), as "
    "set_concentration() leaves the row of a species it writes after a sensitivity run. The "
    "value written is a number: a dose has the row 0, but a value computed from a parameter "
    "or from the carried state, such as an increment, has another, and the write cannot tell "
    "them apart. Use Model.add_concentration() for an increment, which keeps the carried row. "
    "Otherwise give the row after the write, with Model.declare_ic_sensitivity({'S()': {}}) "
    "for a dose, or with the value's derivatives for one computed from a differentiated "
    "parameter.")


class UsageError(ValueError):
    """Stands for bngsim's UsageError (a ValueError), which the refusal now is."""


def _bngsim_protocol(proto, calls, refuse_after_reset=False, refusal=None):
    st = netfile.structure(GATED_NET)
    sched = sens.schedule(st, proto)
    sens.reset_values(GATED_NET, sched, ["k0", "A0"], np.array([0.2, 10.0]))
    refusal = refusal or RuntimeError(NO_SEED_0_19)

    def run(**kw):
        carried = kw.get("carry_sensitivities", False)
        calls.append(("run", kw["t_span"], carried))
        if refuse_after_reset and carried and any(c[0] == "conc" for c in calls):
            raise refusal
        return types.SimpleNamespace(species=np.array([[1.0, 0.0], [0.6, 0.4], [0.5, 0.5]]))

    engine = sens._BngsimProtocol()
    engine.proto, engine.atol, engine.schedule = proto, 1e-8, sched
    engine.params, engine.species_names = ["k0", "A0"], list(st.species)
    engine.model, engine.sim = _FakeModel(calls), types.SimpleNamespace(run=run)
    return engine


def test_bngsim_runs_the_phases_on_one_simulator_carrying_its_sensitivities():
    calls = []
    engine = _bngsim_protocol(TP_PROTO, calls)
    measured = engine._protocol(carry=True)
    assert calls == [("set", "Stim", 0.0), ("reset",), ("run", (-3.0, 0.0), False),
                     ("set", "Stim", 1.0), ("run", (0.0, 4.0), True)]
    assert engine.drift == [pytest.approx(0.2)]  # 0.1 moved over the second half, of 0.5
    assert len(measured.results) == 1
    calls.clear()
    engine._protocol(carry=False)  # a plain solve: the same phases, nothing carried
    assert calls[-1] == ("run", (0.0, 4.0), False)


def test_a_first_phase_reset_is_an_initial_condition_bngsim_is_told_the_derivative_of():
    calls = []
    proto = {**TP_PROTO, "phases": [{**TP_PHASES[0], "reset": {"A()": "2*A0"}}, TP_PHASES[1]]}
    _bngsim_protocol(proto, calls)._protocol(carry=True)
    assert calls[:4] == [("set", "Stim", 0.0), ("reset",), ("conc", "A()", 20.0),
                         ("ic", {"A()": {"k0": 0.0, "A0": pytest.approx(2.0)}})]


@pytest.mark.parametrize("refusal, words", [
    (RuntimeError(NO_SEED_0_19), "no matching"),
    (UsageError(ROW_UNKNOWN), r"row of 'S\(\)' is not known \(NaN\)"),
], ids=["0.19.0", "row-unknown"])
def test_bngsim_refusing_to_carry_across_a_later_reset_is_unsupported_in_its_own_words(
        refusal, words):
    calls = []
    engine = _bngsim_protocol(RESET_PROTO, calls, refuse_after_reset=True, refusal=refusal)
    with pytest.raises(RuntimeError, match=rf"^UNSUPPORTED: .*phase 2 of 3: .*{words}") as err:
        engine._protocol(carry=True)
    assert err.value.__cause__ is refusal
    # Without sensitivities the reset is just a new state.
    calls.clear()
    plain = _bngsim_protocol(RESET_PROTO, calls, refuse_after_reset=True)
    plain._protocol(carry=False)
    assert ("conc", "A()", 20.0) in calls


@pytest.mark.parametrize("error", [
    UsageError("carry_sensitivities=True requires sensitivity_params on the Simulator"),
    RuntimeError("CVODE error: the corrector convergence failed repeatedly"),
    UsageError("the carried dx/dtheta row is not known"),  # neither refusal's words
], ids=["other-usage", "solver", "near-miss"])
def test_any_other_failure_after_a_later_reset_stays_bngsims_failure(error):
    engine = _bngsim_protocol(RESET_PROTO, [], refuse_after_reset=True, refusal=error)
    with pytest.raises(type(error)) as err:
        engine._protocol(carry=True)
    assert err.value is error


def test_the_carry_refusal_is_only_unsupported_where_a_phase_resets_a_species():
    # The same words from a phase with no reset are not the reset bngsim refuses.
    calls = []
    engine = _bngsim_protocol(TP_PROTO, calls)
    refusal = UsageError(ROW_UNKNOWN)

    def run(**kw):
        calls.append(("run", kw["t_span"], kw.get("carry_sensitivities", False)))
        if kw.get("carry_sensitivities"):
            raise refusal
        return types.SimpleNamespace(species=np.array([[1.0, 0.0], [0.6, 0.4], [0.5, 0.5]]))

    engine.sim = types.SimpleNamespace(run=run)
    with pytest.raises(UsageError) as err:
        engine._protocol(carry=True)
    assert err.value is refusal


@pytest.mark.parametrize("text, refused", [
    (NO_SEED_0_19, True),
    (ROW_UNKNOWN, True),
    (ROW_UNKNOWN.replace("'S()'", "'S()', 'R()'"), True),
    ("UsageError: " + ROW_UNKNOWN, True),
    ("carry_sensitivities=True is only supported for method='ode'", False),
    ("the carried dx/dtheta row is not known", False),
])
def test_bngsim_will_not_carry_knows_each_versions_words(text, refused):
    assert sens.bngsim_will_not_carry(text) is refused
    assert sens.bngsim_will_not_carry(UsageError(text)) is refused


def _gated_exact(text, t_end, n_steps):
    """The closed-form solution of GATED_NET as written in ``text`` (its parameters
    and initial amounts), over ``0..t_end``: what run_network would write."""
    net = netfile.parse(text)
    k = net.parameters["k0"] + net.parameters["Stim"] * net.parameters["k1"]
    a0, b0 = net.initial
    t = np.linspace(0.0, t_end, n_steps + 1)
    a = a0 * np.exp(-k * t)
    return np.stack([a, b0 + a0 - a], axis=1)


def _fd(monkeypatch, tmp_path, proto):
    proto = {**proto, **sens.FD_DEFAULTS}
    seen = []

    def process(self, text, t_end, n_steps):
        seen.append((netfile.parse(text).parameters["Stim"], t_end, n_steps))
        return _gated_exact(text, t_end, n_steps)

    monkeypatch.setattr(sens.FdRunNetwork, "_process", process)
    net = tmp_path / "m.net"
    net.write_text(GATED_NET)
    sched = sens.schedule(netfile.structure(GATED_NET), proto)
    fd = sens.FdRunNetwork(net, proto, ["k0", "k1", "A0"], np.array([0.2, 0.5, 10.0]),
                           np.array([0.2, 0.5, 10.0]), tmp_path / "fd", timeout=10,
                           schedule=sched)
    (fine, coarse), X = sens.unpack(fd.run(), 3)
    return fd, seen, fine, X, sens.times(proto)


def test_fd_differentiates_through_both_phases(monkeypatch, tmp_path):
    fd, seen, fine, X, t = _fd(monkeypatch, tmp_path, TP_PROTO)
    # Every protocol solve is two processes: the equilibration (Stim 0, over its
    # duration), then the measured phase (Stim 1) from the state it ended in.
    assert len(seen) == 2 * (4 * 3 + 1)
    assert seen[:2] == [(0.0, 3.0, 2), (1.0, 4.0, 8)]
    a = 10.0 * np.exp(-0.2 * 3.0 - 0.7 * t)
    np.testing.assert_allclose(X[:, 0], a, rtol=1e-12)
    np.testing.assert_allclose(fine[:, 0, 0], -(3.0 + t) * a, rtol=1e-6)   # d/dk0
    np.testing.assert_allclose(fine[:, 0, 1], -t * a, rtol=1e-6, atol=1e-12)  # d/dk1
    np.testing.assert_allclose(fine[:, 0, 2], a / 10.0, rtol=1e-6)          # d/dA0
    assert fd.config()["phases"]["processes_per_solve"] == 2


def test_fd_differentiates_through_a_reset_as_the_closed_form_does(monkeypatch, tmp_path):
    fd, seen, fine, X, t = _fd(monkeypatch, tmp_path, RESET_PROTO)
    assert len(seen) == 3 * (4 * 3 + 1)
    # A := 2*A0 at -2 erases the first phase: A = 2 A0 exp(-2 k0 - (k0 + k1) t).
    a = 20.0 * np.exp(-0.2 * 2.0 - 0.7 * t)
    np.testing.assert_allclose(X[:, 0], a, rtol=1e-12)
    np.testing.assert_allclose(fine[:, 0, 0], -(2.0 + t) * a, rtol=1e-6)   # d/dk0
    np.testing.assert_allclose(fine[:, 0, 1], -t * a, rtol=1e-6, atol=1e-12)  # d/dk1
    np.testing.assert_allclose(fine[:, 0, 2], a / 10.0, rtol=1e-6)          # d/dA0
    # B keeps what the first phase made, A0 (1 - exp(-3 k0)), and gains what A loses.
    b = 10.0 * (1 - np.exp(-0.6)) + 20.0 - a
    np.testing.assert_allclose(X[:, 1], b, rtol=1e-12)
    np.testing.assert_allclose(fine[:, 1, 0], 10.0 * 3.0 * np.exp(-0.6) + (2.0 + t) * a,
                               rtol=1e-6)
    assert fd.config()["phases"]["processes_per_solve"] == 3


def _multi_phase_prep(proto):
    def prep(problem, ctx, setting):
        out = _prep()
        out["schedule"] = sens.schedule(netfile.structure(GATED_NET), proto)
        return out
    return prep


def test_copasi_does_not_apply_to_a_multi_phase_protocol_and_the_rest_still_judge(
        monkeypatch, tmp_path):
    class Copasi(_fake_reference(name="copasi")):
        not_applicable = staticmethod(sens.CopasiSens.not_applicable)

    _install(monkeypatch, _refs(copasi=Copasi))
    monkeypatch.setattr(sens, "_prepare", _multi_phase_prep(TP_PROTO))
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "PASS", rec
    assert set(rec["verdicts"]) == {"amici", sens.FD}
    assert "copasi_error" not in rec and "multi-phase" in rec["not_applicable"]["copasi"]
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    timing = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    assert "copasi" not in timing["measurements"]["times"]
    assert timing["not_applicable"] == rec["not_applicable"]


def test_bngsim_refusing_a_protocol_is_unsupported_and_the_references_are_compared(
        monkeypatch, tmp_path):
    class Refusing(_fake_bngsim()):
        def run(self):
            raise RuntimeError("UNSUPPORTED: bngsim will not carry forward sensitivities "
                               "across the species reset that starts phase 2 of 3: ...")

    _install(monkeypatch, _refs(), bngsim=Refusing)
    rec = sens.run_correctness(JOB, None, _ctx(tmp_path))
    assert rec["outcome"] == "UNSUPPORTED", rec
    assert "UNSUPPORTED" in rec["bngsim_error"] and "verdicts" not in rec
    agree = rec["measurements"]["references_agreement"]
    assert set(agree) == {"amici_vs_run_network_fd", "amici_vs_copasi",
                          "run_network_fd_vs_copasi"}
    assert all(v["passed"] for v in agree.values())
    # Any other bngsim failure stays an EXCEPTION.
    _install(monkeypatch, _refs(), bngsim=_fake_bngsim(boom="all"))
    assert sens.run_correctness(JOB, None, _ctx(tmp_path))["outcome"] == "EXCEPTION"


# --------------------------------------------------------------------------- #
# The adjoint gradient of a log-likelihood, timed beside BNGsim's (D7)
# --------------------------------------------------------------------------- #
def test_the_synthetic_likelihood_has_nonzero_residuals_and_a_noise_scale_everywhere():
    y = np.array([[0.0, 0.0], [2.0, 0.0], [4.0, 0.0]])
    data, sigma = sens.synthetic_likelihood(y, atol=1e-8)
    np.testing.assert_allclose(data, 0.9 * y)
    np.testing.assert_allclose(sigma[:, 0], 0.4)
    np.testing.assert_allclose(sigma[:, 1], 1e-6)  # never moves: 100 atols


def test_gradient_agreement_is_semi_scaled_over_what_amici_differentiates():
    out = sens.gradient_agreement(np.array([1.0, 2.0, 5.0]), np.array([1.0, 2.1, np.nan]),
                                  np.array([1.0, 1.0, 1.0]))
    assert out["n_parameters"] == 2 and out["max_rel_difference"] == pytest.approx(0.1 / 2.0)


def test_timing_times_amicis_adjoint_beside_bngsims_forward_gradient(monkeypatch, tmp_path):
    _install(monkeypatch, _refs())
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    m = rec["measurements"]
    assert rec["outcome"] == "PASS"
    assert {"bngsim_gradient", "amici_adjoint"} <= set(m["times"])
    assert m["reproducibility"]["amici_adjoint"]["passed"]
    assert m["adjoint"]["agreement"]["max_rel_difference"] == pytest.approx(0.0, abs=1e-12)
    assert m["adjoint"]["observables"] == 1
    assert "timing only" in m["engine_roles"]["amici_adjoint"]
    # The fake keeps no AMICI ReturnData, so the adjoint has no counters to record.
    assert m["references"]["amici_adjoint"] == {"shared_build": "amici", "solver_stats": None}


def test_a_failing_adjoint_is_recorded_and_the_rest_still_timed(monkeypatch, tmp_path):
    class NoAdjoint(_fake_reference(name="amici")):
        def adjoint_gradient(self, problem):
            raise RuntimeError("AMICI adjoint simulation failed with status -1")

    _install(monkeypatch, _refs(amici=NoAdjoint))
    monkeypatch.setattr(sens, "BngsimPlain", _Plain)
    monkeypatch.setattr(sens, "RunNetworkPlain", _Plain)
    rec = sens.run_timing(_timing_job(), None, _ctx(tmp_path))
    assert rec["outcome"] == "PASS" and "amici" in rec["measurements"]["times"]
    assert "amici_adjoint" not in rec["measurements"]["times"]
    assert rec["amici_adjoint_error"].startswith("RuntimeError: AMICI adjoint")


def test_the_trajectory_diagnostic_does_not_read_rounding_noise_as_a_disagreement():
    a = np.array([[0.0, 1.0], [0.0, 2.0]])
    b = np.array([[3e-21, 1.0], [-2e-21, 2.002]])
    assert sens.trajectory_error(a, b, atol=1e-8) == pytest.approx(0.002 / 2.002, rel=1e-9)


# --------------------------------------------------------------------------- #
# Real engines on the gated fixture, against its closed form
# --------------------------------------------------------------------------- #
# A model with no observables, run by AMICI with forward sensitivities and an ExpData
# (as this pre-simulation case is), reaches ReturnData::fFIM ->
# get_observable_sigma_sensitivity -> amici_dgemm with M = K = 0 and a leading
# dimension of 0, which macOS's Accelerate rejects by exiting the process ("BLAS
# error: Parameter number 9 passed to cblas_dgemm had an invalid value"); OpenBLAS
# accepts it. AMICI-dev/AMICI#3557 (fixed on AMICI main by #3559, not yet released).
# AMICI's failure, recorded here, not worked around.
_AMICI_NO_OBSERVABLES_MACOS = pytest.mark.xfail(
    sys.platform == "darwin", strict=False,
    reason="AMICI-dev/AMICI#3557: forward sensitivities with an ExpData on a model with no "
           "observables call dgemm with lda=0, which exits the process on macOS Accelerate")


@pytest.mark.integration
@pytest.mark.parametrize("phases, mode", [
    pytest.param(TP_PHASES, "presimulation", marks=_AMICI_NO_OBSERVABLES_MACOS),
    (RESET_PHASES, "chained")])
def test_amici_carries_every_sensitivity_across_the_phases(tmp_path, phases, mode):
    pytest.importorskip("amici")
    pytest.importorskip("bngsim")
    from bench.capabilities._common import export_sbml, run_isolated

    net = tmp_path / "m.net"
    net.write_text(GATED_NET)
    sbml, names, name_to_id = export_sbml(net, tmp_path / "m.xml")
    proto = {**TP_PROTO, "phases": phases, "rtol": 1e-10, "atol": 1e-12}
    params, values = ["k0", "k1", "A0"], np.array([0.2, 0.5, 10.0])
    sched = sens.schedule(netfile.structure(GATED_NET), proto)
    sens.reset_values(GATED_NET, sched, params, values)

    # Built and run in a forked child, as a job runs every engine (run_isolated): an
    # AMICI model left loaded until the test process exits crashes it at exit on macOS.
    def build_and_run(stage):
        engine = sens.AmiciSens(sbml, names, name_to_id, proto, params, schedule=sched)
        S, X = engine.tensors(engine.run())
        return S, {"mode": engine.mode, "X": np.asarray(X).tolist()}

    out = run_isolated(build_and_run, 1800.0, tmp_path / "amici_child")
    assert "error" not in out, out.get("error")
    S, X = out["trajectory"], np.asarray(out["config"]["X"])
    assert out["config"]["mode"] == mode
    t = sens.times(proto)
    if mode == "presimulation":   # A = A0 exp(-3 k0 - (k0 + k1) t)
        a, pre = 10.0 * np.exp(-0.6 - 0.7 * t), 3.0
        dB = np.stack([(3.0 + t) * a, t * a, 1.0 - a / 10.0], axis=1)
    else:                         # A := 2*A0 at -2: A = 2 A0 exp(-2 k0 - (k0 + k1) t)
        a, pre = 20.0 * np.exp(-0.4 - 0.7 * t), 2.0
        # B keeps the first phase's A0 (1 - exp(-3 k0)): its derivatives through the
        # network's initial state, which the chain must carry from the start.
        dB = np.stack([30.0 * np.exp(-0.6) + (2.0 + t) * a, t * a,
                       (1.0 - np.exp(-0.6)) + 2.0 - a / 10.0], axis=1)
    dA = np.stack([-(pre + t) * a, -t * a, a / 10.0], axis=1)
    np.testing.assert_allclose(X[:, 0], a, rtol=1e-7)
    np.testing.assert_allclose(S[:, 0, :], dA, rtol=1e-6, atol=1e-8)
    np.testing.assert_allclose(S[:, 1, :], dB, rtol=1e-6, atol=1e-8)


# --------------------------------------------------------------------------- #
# AMICI's step budget (_common.set_amici_max_steps)
# --------------------------------------------------------------------------- #
class _BudgetModel:
    def __init__(self, t0, ts):
        self._t0, self._ts = t0, list(ts)

    def t0(self):
        return self._t0

    def get_timepoints(self):
        return list(self._ts)

    def create_solver(self):
        return _BudgetSolver()


class _BudgetSolver:
    def __init__(self):
        self.max_steps, self.set = 10000, []

    def set_max_steps(self, n):
        self.max_steps = n
        self.set.append(n)

    def get_max_steps(self):
        return self.max_steps

    def __getattr__(self, name):
        return lambda *a: None


def _amici_sens(proto, t0=0.0, ts=np.linspace(0, 10, 101), status=0):
    from types import SimpleNamespace

    eng = object.__new__(sens.AmiciSens)
    eng.model, eng.proto, eng._runs = _BudgetModel(t0, ts), proto, []
    eng._ss = SimpleNamespace(
        SensitivityOrder=SimpleNamespace(first=1), SensitivityMethod=SimpleNamespace(forward=1),
        run_simulation=lambda m, s, e=None: SimpleNamespace(status=status, t_last=3.5))
    return eng


def test_amici_sens_keeps_its_default_budget_unless_the_protocol_sets_a_step_count():
    proto = {"rtol": 1e-8, "atol": 1e-8}
    assert _amici_sens(proto)._solver(1).set == []
    # A SED-ML's count per output interval, over AMICI's whole run of 100 intervals.
    assert _amici_sens({**proto, "max_steps": 10000})._solver(1).set == [1000000]


def test_amici_sens_says_when_it_used_up_its_default_budget():
    eng = _amici_sens({"rtol": 1e-8, "atol": 1e-8}, status=-1)
    with pytest.raises(RuntimeError, match=r"^AMICI simulation failed with status -1 \(too much "
                       r"work: it used up its step budget for the whole run, AMICI's default "
                       r"of 10000 steps, before t = 3\.5\)$"):
        eng._simulate()
