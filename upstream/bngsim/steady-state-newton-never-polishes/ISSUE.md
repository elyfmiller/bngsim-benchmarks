# steady_state(method="newton") never accepts a Newton polish on Curien 2009 and integrates every point to the end, about 50x slower than libRoadRunner's NLEQ2 from the initial state

On the aspartate-metabolism model of Curien et al. 2009 (BIOMD0000000212, 31 species), `steady_state(method="newton")` reports `method_used="integration"` at every point of a 20-point dose scan, takes as many CVODE steps and as long as `method="integration"`, and reports `n_unstable_roots_rejected = 0`. libRoadRunner's NLEQ2, started from the same initial states with no presimulation, reaches the same steady states (to 1.4e-9) in 1.6 ms for the 20 points, against 0.11 s.

bngsim 0.18.0 (PyPI), libRoadRunner 2.11.0, Python 3.12, Linux x86_64 (Xeon E5-2650 v4).

## Repro

The scan is V_AA_RS from 0.15 to 2 in 20 points, each from the model's initial state, with rtol 1e-8, atol 1e-10, max_time 1e8 and the default tol and criterion:

```python
model = bngsim.Model.from_sbml("BIOMD0000000212_url.xml")
sim = bngsim.Simulator(model, method="ode")
for v in np.linspace(0.15, 2.0, 20):
    model.set_param("V_AA_RS", float(v))
    model.reset()
    r = sim.steady_state(method="newton", max_time=1e8, rtol=1e-8, atol=1e-10)
```

The whole script, which downloads the model from a pinned BioModels mirror commit and checks its sha256:

<!-- include repro.py -->

```
bngsim 0.18.0
libRoadRunner 2.11.0
Linux x86_64, Intel(R) Xeon(R) CPU E5-2650 v4 @ 2.20GHz
method="integration": 0.1118 s for 20 points, median 506 steps
method="newton":      0.1107 s for 20 points, median 488 steps, method_used ['integration'], n_unstable_roots_rejected 0
KINSOL from a run to t (V_AA_RS = 0.15):
  t =      0: residual there 4.1e-01; KINSOL 35 iterations, converged False, smallest species -5.23e+06, largest difference from the root 1.4e+04 (Ile)
  t =      1: residual there 2.7e-01; KINSOL 25 iterations, converged False, smallest species -5.02e+06, largest difference from the root 1.4e+04 (Ile)
  t =     10: residual there 2.1e-01; KINSOL 25 iterations, converged False, smallest species -5.04e+06, largest difference from the root 1.4e+04 (Ile)
  t =    100: residual there 9.8e-02; KINSOL 25 iterations, converged False, smallest species -5.02e+06, largest difference from the root 1.4e+04 (Ile)
  t =   1000: residual there 3.1e-02; KINSOL 200 iterations, converged True, smallest species 0, largest difference from the root 5.1e-13 (Thr)
  t =  10000: residual there 1.6e-02; KINSOL 201 iterations, converged True, smallest species 0, largest difference from the root 5.1e-13 (Thr)
libRoadRunner NLEQ2 from the initial state: 0.0016 s for 20 points; largest relative difference from bngsim's integration: 1.4e-09
REPRODUCED: method="newton" integrates at every point (0.111 s), 67x libRoadRunner's NLEQ2 (0.0016 s)
```

The KINSOL lines are `steady_state_batch(newton_burst=False)` from the initial state and from the state of a run to `t`. From the initial state and from runs to t = 1, 10 and 100, the polish walks Ile to about -5e6 and fails. From a run to t = 1000, where the residual is still 3.1e-2, it reaches the root integration returns, but only at its 200-iteration cap; started at that root itself, it also takes 200 iterations. In `src/steady_state.cpp` at v0.18.0 the polish calls `KINSol` with `KIN_NONE` (no line search), and under the default criterion it sets the function-norm tolerance to `DBL_MIN` (line 2438), so it can stop only on the 1e-15 scaled step or at 200 iterations, and `KIN_MAXITER_REACHED` counts as not converged unless the criterion is `"residual"` (line 2508).

Across our benchmark's 10 steady-state SBML models (bngsim 0.17.2), `method="newton"` reported `method_used="integration"` on 6 and was never more than 7% faster than `method="integration"`.

## Expected

The comment above the two-tier solver in `src/steady_state.cpp` says a unique-root model confirms on the first pair of bursts, which is the speedup the solver is for. Here Newton converges from the state a run reaches by t = 1000, where the residual is still 3.1e-2, a factor of 13 below the start's, so `method="newton"` should accept the polish there and finish well ahead of integration. A damped Newton step (KINSOL's line search, as NLEQ2 damps its steps) would also let the polish start from the initial state or the first burst. And when every polish is dropped, the result could say why.

Related: #28 (closed; made `"integration"` the default because the two-tier solve cost more), #27 (closed; Newton from the initial condition found spurious roots), #2132 (open; `"newton"` fails after the same march where `"integration"` converges).

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Source: published/ss-sbml/bngsim-0.17.2-932ea5e13396/timing.csv (sim_median_seconds of bngsim = method "newton",
bngsim_integration, roadrunner) and each newton job's correctness.json (measurements.bngsim.methods_used):
  baker2013 newton 0.0090 / integ 0.0090 / rr 0.0050 (newton); wilhelm2009 0.0096 / 0.0092 / rr crash (integration);
  tyson2003 0.0095 / 0.0095 / rr 1.16 (newton); markevich ordered 0.0152 / 0.0149 / rr 1.07 (integration);
  palani2011 0.0183 / 0.0178 / rr crash (integration); chickarmane2006 0.0224 / 0.0224 / rr 1.61 (integration);
  markevich random 0.0627 / 0.0493 / rr 6.40 (integration, newton); blasi2016 0.0013 / 0.0014 / rr 0.0001 (newton);
  curien2009 0.0663 / 0.0690 / rr 0.0022 (integration); ralser2007 0.3312 / 0.3334 / rr 0.1290 (integration).
  (rr there is NLEQ2 with presimulation allowed, the benchmark's setting; with presimulation it is SLOWER than bngsim
  on 4 of the 10, so the issue is about Curien, where Newton never takes over, not a general rr-vs-bngsim claim.)
Verified on bngsim 0.18.0 with repro.py (one compute node, both engines in one process). Also checked on 0.18.0:
Ralser 2007, Palani 2011 and Wilhelm 2009 report method_used "integration" at every point too, and
criterion="residual" does not change that on any of the four. KINSOL from the integration root: Curien 200
iterations; Ralser 7, Palani 2, Wilhelm 1, Baker 0 (where "newton" is used), so the 200-iteration cap alone does not
explain the other three.
Searched for duplicates, 2026-12-04: gh search issues --repo lanl/bngsim "KIN_NONE" | "line search steady state" |
"NLEQ2" | "steady_state newton falls back to integration" | "method_used integration" | "steady state slower than
roadrunner" | "Newton polish" | "seed-stable": no duplicate. Related: #28, #27 (closed), #2132, #1730 (open; KINSOL
runs its iterations out in steady_state_batch(newton_burst=False)). #27/#28/#2132 bodies do not mention line search
or damping.
-->
