# gillespie fires a time-triggered event at its next reaction after the trigger time, and never if no reaction can happen first

With the `gillespie` integrator, an event whose trigger is `time > 100` fires at the first reaction that happens after t = 100, not at t = 100. If no reaction can happen before the event, the event never fires. libRoadRunner warns that time events are "not precise" under gillespie. But the error is not small: it is as large as the wait for the next reaction, which can be any length.

libRoadRunner 2.11.0 (PyPI), Python 3.12, Linux x86_64.

## Repro

A model with two reactions: X is made at rate k*S (k = 1), and a clock reaction 0 -> Z runs at rate b. S starts at 0, and an event sets S = 1 when time > 100. After t = 100, X is a Poisson process with rate 1, so E[X(200)] = 100 whatever b is. The script runs it 1000 times each for b = 0.01 and b = 0, with a new RoadRunner for each run. It then runs a published model, BIOMD0000000862, the way we run it: one RoadRunner, `resetAll()` and a new seed before each run, `variable_step_size` off.

<!-- include repro.py -->

```
libRoadRunner 2.11.0

1. X made at rate k*S after an event sets S = 1 at time > 100; exact E[X(200)] = 100
   (a new RoadRunner for each run here, so that no run depends on the one before)
   b = 0.01: mean X(200) = 37.76 (+- 1.17); runs with X(200) = 0: 0.371; median first output with X > 0: t = 140; if the event fired at the first reaction after t = 100: mean 36.79, X(200) = 0 in 0.368 of runs
   b = 0: mean X(200) = 0.00 (+- 0.00); runs with X(200) = 0: 1.000; median first output with X > 0: t = nan; if the event fired at the first reaction after t = 100: mean 0.00, X(200) = 0 in 1.000 of runs

2. BIOMD0000000862 model 0: TF1_mRNA at t = 3744 (event at time > 3600)
   libRoadRunner gillespie: 132.03 +- 0.18 (4000 trajectories)
   with the event at t = 3600 exactly (an independent exact simulation, 1e5 trajectories): 133.25 +- 0.04
REPRODUCED: b = 0.01: E[X(200)] = 37.8, exact 100; b = 0: E[X(200)] = 0.0, exact 100
```

With b = 0.01 the mean wait from t = 100 to the next clock reaction is 100 s, and the results match what firing at that reaction predicts: 37.8 against 36.8, and X(200) = 0 in 37.1% of runs against e^-1 = 36.8%. With b = 0 nothing can react before the event, so it never fires. In `GillespieIntegrator::integrate`, `getEventTriggers` and `applyEvents` are called only after a reaction fires. When the next reaction would fall past the output time, the call returns there without checking the events.

## Expected

The event fires at t = 100. #216 asked for events under gillespie "at discrete reaction resolution, i.e. no exact timepoints". That is exact for a trigger on species, which can only change at a reaction. A trigger on time alone can be exact too, at no extra cost. Stop the waiting time at the next time-event time, apply the event, and draw a new waiting time from the new propensities. That is exact because the waiting time is memoryless, and E[X(200)] = 100 for any b.

BIOMD0000000862 (Proctor and Smith 2017, model 0) turns a signal on at t = 3600. Over 10^4 runs each, libRoadRunner's TF1_mRNA at t = 3744 is 132.14 +- 0.12. COPASI's direct method gives 133.10 +- 0.11, and BNGsim's SSA gives 133.19 +- 0.11. An exact simulation written for this check, with the event at t = 3600, gives 133.25 +- 0.04 over 10^5 runs.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Ledger row (after the 0.19.0 snapshot is published): ssa-sbml mirna_positive_feedback_osteoarthritis_proctor2017
auto roadrunner, DIFF (attributed). bench run 2026-12-05 (bngsim 0.19.0, harness d0a299e): rr vs BNGsim p 0.0005,
z_max 6.4, one flagged cell (TF1_mRNA mean at t = 3744); COPASI vs BNGsim p 0.43. Evidence:
docs/evidence/ssa_sbml_events.md (exact_ssa.py: rr vs the independent SSA DIFF p 0.0005 z_max 9.17; BNGsim
PASS p 0.14; COPASI PASS p 0.91).
Settings: our adapter src/bench/capabilities/ssa_sbml.py RoadRunnerSSASBML (gillespie, variable_step_size False,
resetAll() and a seed per trajectory, simulate(0, 28800, 101)). Part 1 uses a new RoadRunner per run on purpose:
with one RoadRunner, some runs never fire the event even with b = 0.01 (mean 25-28), because the trigger state
is carried over from the run before (kit roadrunner/gillespie-event-trigger-state).
Source read: GillespieIntegrator.cpp at v2.11.0 (events only after a reaction; `if (!singleStep && t + tau > tf)
return tf;` before any event check).
Verified 2026-12-05 on libroadrunner 2.11.0 (latest on PyPI), Linux x86_64, Python 3.12.
Searched for duplicates, 2026-12-05: gh search issues --repo sys-bio/roadrunner "gillespie" (40 results),
"gillespie event", "gillespie time", "gillespie trigger", "stochastic event", "ssa event": none about time
events under gillespie. Closest: #216 (closed; "Support events in Gillespie stochastic simulations": "Support
events at discrete reaction resolution, i.e. no exact timepoints", the design this is about), #857 (open; t0 events with non-zero start times, cvode), #1358 (closed;
delayed event missed on a coarse grid, cvode).
-->
