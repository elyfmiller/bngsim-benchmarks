"""What each timed engine computes (issue #61)."""
from __future__ import annotations

import pytest

from bench import quantities as Q
from bench import specs
from bench.capabilities import sens


def test_every_timed_sensitivity_engine_has_its_quantity():
    for name in sens.CONFIGURATIONS:
        assert Q.quantity("sens", name) == Q.SENSITIVITIES
    for name in ("amici", "copasi"):
        assert Q.quantity("sens", name) == Q.SENSITIVITIES
    for name in sens.GRADIENT:
        assert Q.quantity("sens", name) == Q.LLH_GRADIENT
    # sens-net's plain solves, and sens-sbml's (bngsim_ode and libRoadRunner)
    for name in (*sens.PLAIN, "roadrunner"):
        assert Q.quantity("sens", name) == Q.PLAIN_SOLVE
    # Each reference's plain solve has a derived central-FD row (the two #61 names);
    # BNGsim's own plain solve has none.
    assert Q.FD_ROWS == {"roadrunner": "fd_roadrunner", "run_network": "run_network_fd"}
    assert set(Q.FD_ROWS) == {*sens.PLAIN, "roadrunner"} - {"bngsim_ode"}
    for fd in Q.FD_ROWS.values():
        assert Q.quantity("sens", fd) == Q.FD_GRADIENT_CENTRAL


def test_an_engine_of_any_other_capability_computes_what_bngsim_does():
    for capability in {c for c, _ in specs.SUITES.values()} - {"sens"}:
        assert Q.quantity(capability, "bngsim") == Q.quantity(capability, "anything") == Q.SOLVE


def test_an_unknown_sensitivity_engine_is_refused_rather_than_guessed():
    with pytest.raises(ValueError, match="no quantity for the sensitivity engine 'new_engine'"):
        Q.quantity("sens", "new_engine")


def test_only_the_same_derivatives_are_compared():
    assert set(Q.comparable(Q.SENSITIVITIES)) == {Q.SENSITIVITIES, Q.FD_GRADIENT_CENTRAL}
    assert Q.comparable(Q.LLH_GRADIENT) == (Q.LLH_GRADIENT,)
    assert Q.comparable(Q.PLAIN_SOLVE) == (Q.PLAIN_SOLVE,)
    assert Q.comparable(Q.SOLVE) == (Q.SOLVE,)
    # Every quantity a summary shows apart from BNGsim's has a title saying what it is.
    assert set(Q.SEPARATE) == {Q.LLH_GRADIENT, Q.PLAIN_SOLVE}
