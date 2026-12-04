# steadyState() returns a state that is not a steady state, with no error, when the compartment is small

With a compartment of size 1e-9 or smaller, `steadyState()` (NLEQ2, the default) returns a state that is not a steady state of the model and raises no error. The steady-state concentrations do not depend on the compartment size, and with the size set to 1 the same call finds the right state. The value `steadyState()` returns is the rate of the one unbalanced reaction at the returned state, in amount per time, so a small compartment makes it tiny.

libRoadRunner 2.11.0 (PyPI), Python 3.12, Linux x86_64.

## Repro

The script below solves a single phosphorylation cycle (E1 phosphorylates KKK, E2 dephosphorylates it, mass action through the two enzyme complexes, rate laws in concentration times the compartment size) at four compartment sizes, and then BIOMD0000000009 (Huang and Ferrell 1996), whose compartment has size 4e-12, at E1 = 1.12884e-5. Each result is compared with a time course from the same initial state to t = 1e6. It uses the settings we use: `conservedMoietyAnalysis = True`, `allow_presimulation = True`, CVODE at rtol 1e-8 and atol 1e-10, and the solver's other defaults.

<!-- include repro.py -->

```
libRoadRunner 2.11.0

1. one phosphorylation cycle; [P_KKK] at steady state
   size      1: steadyState() returned 4.23e-15, [P_KKK] = 0.000107819; time course to t = 1e6: 0.000107819
   size   1e-6: steadyState() returned 1.62e-15, [P_KKK] = 0.000107824; time course to t = 1e6: 0.000107819
   size   1e-9: steadyState() returned 4.88e-13, [P_KKK] = 0.00167655; time course to t = 1e6: 0.000107819   <-- wrong
   size  4e-12: steadyState() returned 3.59e-15, [P_KKK] = 0.00299027; time course to t = 1e6: 0.000107819   <-- wrong

2. BIOMD0000000009 (compartment size 4e-12), E1 = 1.12884e-5
   as published: steadyState() returned 1.34e-16, [K] = 1.2, [PP_K] = 1.75536e-18; time course to t = 1e6: [K] = 0.00355332, [PP_K] = 0.953155   <-- wrong
   compartment size 1: steadyState() returned 5.15e-14, [K] = 0.00355332, [PP_K] = 0.953155; time course to t = 1e6: [K] = 0.00355332, [PP_K] = 0.953155
```

At size 4e-12 the cycle comes back with nearly all KKK phosphorylated, where the steady state has 3.6% phosphorylated. The returned 3.59e-15 is the dephosphorylation flux there, 4e-12 × 1000 × 3e-4 × 0.003, with nothing to balance it. On BIOMD0000000009 the call returns the initial state, where the only flux, E1 binding KKK, is 4e-12 × 1000 × 1.13e-5 × 0.003 = 1.35e-16. On BIOMD0000000009, turning presimulation or moiety analysis off gives the same result. On the cycle at size 4e-12, NLEQ1 returns the same state as NLEQ2, and `newton` and `newton_linesearch` return [P_KKK] = 0.

## Expected

The steady state, the one the time course reaches: [P_KKK] = 1.078e-4 for the cycle at any size, and [K] = 0.00355, [PP_K] = 0.953 for BIOMD0000000009. If the solver cannot find it, an error, as when NLEQ2 fails to converge.

In our benchmark, which scans E1 from 1e-6 to 1e-2 on BIOMD0000000009, the steady states from BioNetGen's run_network, COPASI and AMICI agree with long time courses at every point.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Ledger row: screening:ss-sbml:mapk_cascade_ultrasensitivity_huang1996:newton:roadrunner:wrong answer
(found 2026-11-25 screening ss-sbml, bngsim 0.17.2, at point 5, E1 = 1.12884e-5: "K has a net rate 1 of its gross flux").
Settings: our adapter src/bench/capabilities/steady_sbml.py RoadRunnerSteadySBML (conservedMoietyAnalysis True,
allow_presimulation True, integrator rtol/atol from the protocol: 1e-8 / 1e-10; init([E1]) then reset()).
Verified 2026-12-04 on libroadrunner 2.11.0 (latest on PyPI), Linux x86_64, Python 3.12 (scratch kits-rr-bng/run/).
Searched for duplicates, 2026-12-04: gh search issues --repo sys-bio/roadrunner "steady state small compartment" |
"steadyState compartment volume" | "steady state tolerance amount" | "NLEQ2 wrong steady state" | "steadyState not a
steady state" | "steady state small concentrations" | "steady state scaling" | "NLEQ tolerance": none;
"steady state" | "steadyState" | "NLEQ" | "NLEQ2": no match. Closest: #801 (open; tolerance setting for the newton
solver seems to do nothing), #1226 (open; different steady state on M1), #1245 (open; species order prevents
convergence), #787 (closed; getSteadyStateValues should raise).
-->
