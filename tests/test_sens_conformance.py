"""The AMICI sensitivity edge set: analytic oracles, fixture capture, the
cross-engine metric and finite-difference arbitration. The full 13-case run is
an integration command (`bench sens-conformance run`), not a unit test."""

from __future__ import annotations

import numpy as np
import pytest

from bench import sens_conformance
from bench.sens_conformance import arbitration, fixtures, oracles, xval
from bench.sens_conformance.engines import amici_oracle, bngsim_oracle


def test_current_key_tracks_selection_and_environment(monkeypatch):
    monkeypatch.setattr(sens_conformance.env, "bngsim_identity",
                        lambda: {"version": "0.20.0", "build_commit": "abc"})
    monkeypatch.setattr(sens_conformance.env, "amici_identity",
                        lambda: {"version": "1.3.0"})
    selection = {"kind": "all", "case": ""}
    record = {"selection": selection,
              "key": sens_conformance._key(
                  bngsim=sens_conformance.env.bngsim_identity(),
                  amici=sens_conformance.env.amici_identity(),
                  fixture_source=fixtures.FIXTURE_SOURCE, selection=selection)}
    assert sens_conformance.current(record)
    assert not sens_conformance.current({**record, "key": "stale"})
    assert not sens_conformance.current({
        **record, "selection": {"kind": "oracle", "case": ""}})


def test_membership_and_order():
    assert [c.id for c in oracles.CASES] == [
        "ic_only", "ic_nested", "ic_const_assignment", "ic_and_rate",
        "scale_spread", "conserved_total"]
    assert [f.id for f in fixtures.FIXTURES] == [
        "dirac", "events", "jakstat_adjoint", "nested_events", "neuron",
        "robertson", "steadystate"]
    assert all(f.module.endswith("_py") for f in fixtures.FIXTURES)


def test_the_fixture_source_is_the_installed_amici_file():
    import amici
    from pathlib import Path

    info = fixtures.source_info()
    path = Path(amici.__file__).parent / "testing" / "models.py"
    assert info["installed_sha256"] == fixtures.FIXTURE_SOURCE["sha256"]
    assert path.read_bytes()


def test_the_oracle_sbml_carries_the_assignment_construct(tmp_path):
    case = oracles.CASES_BY_ID["ic_const_assignment"]
    sbml = oracles.oracle_sbml(case, tmp_path)
    import libsbml

    model = libsbml.readSBMLFromFile(str(sbml)).getModel()
    assert model.getInitialAssignmentBySymbol("X0") is not None
    # Idempotent: running it again keeps the assignment.
    oracles._require_assignments(sbml, case.assigned)
    assert model.getInitialAssignmentBySymbol("X0") is not None


def test_an_oracle_scores_in_the_engines_parameter_order():
    case = oracles.CASES_BY_ID["ic_only"]
    t = np.linspace(0, case.t_end, case.n_points)
    k, x0 = case.param_values["k"], case.param_values["X0"]
    truth = np.zeros((len(t), 1, 2))
    truth[:, 0, 0] = np.exp(-k * t)
    truth[:, 0, 1] = -t * x0 * np.exp(-k * t)
    # Reverse the engine's parameter order and use AMICI's alias for k.
    got = {"sx": truth[:, :, ::-1], "t": t, "species": ["X()"],
           "params": ["amici_k", "X0"]}
    scored = oracles.score(case, got)
    assert scored["passes"] and scored["max_rel_dev"] == 0.0


def test_xval_gates_on_the_bngsim_tensors_signal_cells():
    b_x = np.ones((3, 1))
    a_x = np.ones((3, 1))
    b_sx = np.zeros((3, 1, 2))
    a_sx = np.zeros((3, 1, 2))
    b_sx[:, 0, 0] = [1.0, 2.0, 3.0]
    a_sx[:, 0, 0] = [1.0, 2.0, 3.0]
    # A numerical-zero cell with a huge relative difference is not signal.
    b_sx[0, 0, 1] = 1e-12
    a_sx[0, 0, 1] = -1e-12
    out = xval.compare(b_x, b_sx, a_x, a_sx, solver_atol=1e-8)
    assert out["sens_max_relerr_signal"] == 0.0
    assert out["n_signal_cells"] == 3


def test_arbitration_branches():
    one = np.array([[1.0], [2.0]])
    two = np.array([[1.0], [3.0]])
    zero = np.zeros((2, 1))
    v = arbitration.verdict_for_column
    assert v(one, one, one, one, solver_atol=1e-8)["verdict"] == "agree"
    assert v(zero, zero, zero, zero, solver_atol=1e-8)["verdict"] == "no_signal"
    lost = v(one, zero, one, zero, solver_atol=1e-8)
    assert lost["verdict"] == "dependence_lost" and lost["dependence_lost_by"] == "amici"
    blamed = v(np.array([[1.0], [100.0]]), two, one, two, solver_atol=1e-8)
    assert blamed["verdict"] == "bngsim"
    differ = v(one, two, one, two, solver_atol=1e-8)
    assert differ["verdict"] == "models_differ"
    inconclusive = v(one, two, one * 1.1, two * 1.1, solver_atol=1e-8)
    assert inconclusive["verdict"] == "inconclusive"


def test_the_arbitration_record_lists_only_unsettled_columns():
    one = np.array([[1.0], [2.0]])
    two = np.array([[1.0], [3.0]])
    rec = arbitration.arbitrate("f", one[:, :, None], two[:, :, None],
                                one[:, :, None], two[:, :, None], ["p"],
                                solver_atol=1e-8)
    assert rec["status"] == "ok"
    assert rec["n_columns_disagreeing"] == 1
    assert rec["disagreeing_params"] == ["p"]
    assert rec["verdicts"] == ["models_differ"]


@pytest.mark.integration
@pytest.mark.parametrize("cid", ["ic_only", "ic_const_assignment"])
def test_the_oracle_cases_run_on_both_engines(tmp_path, cid):
    pytest.importorskip("amici")
    case = oracles.CASES_BY_ID[cid]
    net = tmp_path / f"{cid}.net"
    net.write_text(case.net, encoding="utf-8")
    sbml = oracles.oracle_sbml(case, tmp_path)
    b = bngsim_oracle(case, net, runs=1, warmup=0)
    a = amici_oracle(case, sbml, runs=1, warmup=0)
    assert oracles.score(case, b)["passes"]
    assert oracles.score(case, a)["passes"]