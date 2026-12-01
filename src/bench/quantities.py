"""What each timed engine computes, so a summary compares only engines that do the same
work (issue #61).

A timing row's ``quantity`` says it. Most capabilities time engines that all compute what
BNGsim does: a trajectory, an ensemble, a steady state (``solve``). The sensitivity
capability times different things side by side:

- ``sensitivities``: forward sensitivities over every parameter (BNGsim's two correctors,
  AMICI forward, COPASI's sensitivity task);
- ``fd_gradient_central``: the same derivatives by central finite differences, derived
  from a plain solve's time (2N plain solves for N parameters), not measured end to end;
- ``llh_gradient``: the gradient of a log-likelihood (BNGsim's from its forward
  sensitivities, AMICI's adjoint): a smaller quantity than the full sensitivity matrix;
- ``plain_solve``: one solve with no derivatives, the unit of a finite-difference gradient.

Dividing one of these by another measures nothing, so ``timing.csv`` names each row's
quantity and a published summary compares, and derives speedups between, only rows of
quantities that compute the same derivatives (``comparable``).
"""
from __future__ import annotations

from . import specs

SOLVE = "solve"
SENSITIVITIES = "sensitivities"
FD_GRADIENT_CENTRAL = "fd_gradient_central"
LLH_GRADIENT = "llh_gradient"
PLAIN_SOLVE = "plain_solve"

# The derived central-FD row of each reference's plain solve, named after the correctness
# reference that differentiates by central differences on that engine: ``fd_roadrunner``
# in sens-sbml, ``run_network_fd`` in sens-net (the two issue #61 names). BNGsim's own
# plain solve (``bngsim_ode``) gets none.
FD_ROWS = {"roadrunner": "fd_roadrunner", "run_network": "run_network_fd"}

# The sensitivity capability's timed engines (tests/test_quantities.py keeps this in
# step with capabilities.sens's CONFIGURATIONS, PLAIN and GRADIENT).
_SENS = {
    "bngsim": SENSITIVITIES, "bngsim_simultaneous": SENSITIVITIES,
    "amici": SENSITIVITIES, "copasi": SENSITIVITIES,
    "bngsim_gradient": LLH_GRADIENT, "amici_adjoint": LLH_GRADIENT,
    "bngsim_ode": PLAIN_SOLVE, "roadrunner": PLAIN_SOLVE, "run_network": PLAIN_SOLVE,
    **{fd: FD_GRADIENT_CENTRAL for fd in FD_ROWS.values()},
}

# Quantities compared with each other in one table, with derived speedups: those that
# compute the same derivatives. A quantity not listed is comparable only with itself.
_COMPARABLE = {
    SENSITIVITIES: (SENSITIVITIES, FD_GRADIENT_CENTRAL),
    FD_GRADIENT_CENTRAL: (SENSITIVITIES, FD_GRADIENT_CENTRAL),
}

# A table of its own for each quantity that is not BNGsim's, in this order, with the
# title and the sentence that says what it holds.
SEPARATE = {
    LLH_GRADIENT: ("Gradient of a log-likelihood",
                   "A different quantity from the table above: the gradient of one "
                   "log-likelihood, not the full sensitivity matrix. AMICI's adjoint "
                   "computes it with one backward solve. BNGsim has no adjoint; where it "
                   "is timed here (`bngsim_gradient`), it computes the gradient from its "
                   "forward sensitivities."),
    PLAIN_SOLVE: ("One plain solve, the unit of a finite-difference gradient",
                  "No derivatives: one solve of the model, not comparable with the rows "
                  "above. A central finite-difference gradient over N parameters costs "
                  "2N of them."),
}


def capability_of(suite: str) -> str:
    return specs.SUITES[suite][0]


def quantity(capability: str, engine: str) -> str:
    """What ``engine`` computes in a timing job of ``capability``."""
    if capability != "sens":
        return SOLVE
    try:
        return _SENS[engine]
    except KeyError:
        raise ValueError(f"no quantity for the sensitivity engine {engine!r}: add it to "
                         "bench.quantities") from None


def comparable(q: str) -> tuple[str, ...]:
    """The quantities compared with ``q`` in one table."""
    return _COMPARABLE.get(q, (q,))
