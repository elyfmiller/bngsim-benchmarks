# gillespie fires an event whose trigger is already true at t = 0, depending on how the previous run ended

With the `gillespie` integrator, an event whose trigger is true at t = 0 (initialValue = true) fires at the first reaction. That should not happen: the trigger was true before t = 0 and has not changed. Also, `resetAll()` does not reset the integrator's record of each trigger's last value. A run therefore fires such an event, or does not, depending on how the run before it ended. Two runs with the same seed and the same species path can end with different results. The default integrator (cvode) does not fire the event.

libRoadRunner 2.11.0 (PyPI), Python 3.12, Linux x86_64.

## Repro

A one-reaction model: 0 -> X at rate 1 from X = 0, and an event that sets Y = 1 when X <= 1 (initialValue true, persistent true). The trigger is true from t = 0 and turns false at X = 2. X never decreases, so the event never fires and Y stays 0. The script runs it under gillespie the way we run an ensemble: one RoadRunner, with `resetAll()` and a new seed before each run. It also runs it with a new RoadRunner for each run, with cvode, and as a few runs in a row. Then it runs a published model, BIOMD0000000087, 1000 times.

<!-- include repro.py -->

```
libRoadRunner 2.11.0

1. 0 -> X, event X <= 1 sets Y = 1 (true from t = 0): Y should stay 0
   one RoadRunner, 1000 runs: Y = 1 at t = 20 in 1.000 of runs
   a new RoadRunner for each of 200 runs: Y = 1 in 1.000 of runs
   default integrator (cvode), X made at rate 1 continuously: Y(20) = 0
   run after run on one RoadRunner:
     to t = 20, seed 2: X = 18, Y = 1
     to t = 1, seed 3: X = 1, Y = 1 (it ends with X <= 1, the trigger true)
     to t = 20, seed 2 again: X = 18, Y = 0

2. BIOMD0000000087: recovery at t = 432, by how the run before ended
   run before ended with ssDNAremoval's trigger true , SphaseRecoveryCompleted's true :  245 runs, recovery(432) = 1 in 0.098
   run before ended with ssDNAremoval's trigger false, SphaseRecoveryCompleted's true :  613 runs, recovery(432) = 1 in 0.995
   run before ended with ssDNAremoval's trigger false, SphaseRecoveryCompleted's false:  141 runs, recovery(432) = 1 in 0.454
   first run: recovery(432) = 1
   an independent exact simulation that does not fire either event at t = 0 (2e4 trajectories) has recovery(432) = 1 in 0.065 of runs
REPRODUCED: an event true at t = 0 fires at the first reaction (Y = 1 in 1.000 of runs, exact 0), and whether it fires depends on the run before (BIOMD0000000087: recovery(432) = 1 in 0.995 after a run that ended with the trigger false, 0.065 exact)
```

Seed 2 gives the same X path both times, X = 18 at t = 20. The first time, after a run that ended with X > 1, Y = 1. The second time, after a run that ended with X = 1, Y = 0. In `GillespieIntegrator`, `previousEventStatus` is set to all false in `initializeFromModel()` and is updated only after a reaction. `restart()` does not reset it, and neither does `resetAll()`. At a run's first reaction, any trigger that is true now and was false at the end of the previous run (or that has been "false" since loading) is taken as a false-to-true transition, so the event fires.

## Expected

An event whose trigger has initialValue = true and is true at t = 0 does not fire until its trigger turns false and then true again. This is what cvode does. With initialValue = false it fires at t = 0. Either way a run does not depend on the run before it. For an SBML Level 2 file, libsbml reads every trigger as initialValue = true.

BIOMD0000000087 (Proctor et al. 2007, SBML Level 2) has two events whose triggers are true at t = 0. ssDNAremoval sets recovery = 1, and SphaseRecoveryCompleted sets recovery = 0. Over 4000 runs, libRoadRunner's recovery at t = 432 is 1 in 71.8% of runs. BNGsim's SSA gives 6.4%, and an exact simulation written for this check gives 6.5% (2e4 runs). The 927 libRoadRunner runs that came after a run ending with ssDNAremoval's trigger true agree with that exact simulation: a permutation test on the mean and variance of all 53 species at every output time gives p = 0.95. The other 3073 runs do not (p < 0.001).

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Ledger row (after the 0.19.0 snapshot is published): ssa-sbml telomere_uncapping_checkpoint_proctor2007 auto
roadrunner, DIFF (attributed). bench run 2026-12-05 (bngsim 0.19.0, harness d0a299e): rr vs BNGsim p 0.0005,
z_max 59.9, five flagged cells, all recovery at t <= 2160. Evidence: docs/evidence/ssa_sbml_events.md
(proctor2007_checks.py: rr's 927 "clean" trajectories vs the independent SSA PASS p 0.95, vs BNGsim p 0.69; the
other 3073 DIFF z_max 114.5).
Settings: our adapter src/bench/capabilities/ssa_sbml.py RoadRunnerSSASBML (gillespie, variable_step_size False,
resetAll() and a seed per trajectory on one RoadRunner, simulate(0, 43200, 101)).
Source read: GillespieIntegrator.cpp at v2.11.0 (initializeFromModel sets eventStatus/previousEventStatus to
false; restart() calls testRootsAtInitialTime() with the current triggers as the previous ones, which fires
nothing, and leaves previousEventStatus as it was; integrate() compares against previousEventStatus after each
reaction).
Verified 2026-12-05 on libroadrunner 2.11.0 (latest on PyPI), Linux x86_64, Python 3.12.
Searched for duplicates, 2026-12-05: gh search issues --repo sys-bio/roadrunner "gillespie" (40 results),
"gillespie reset", "gillespie trigger", "reset event status", "initialValue", "previousEventStatus": none about
gillespie event state. Closest: #857 (open; events that fire at t0 with non-zero start times, cvode), #1460
(closed; an event fires at the end of a variable-step simulate, cvode).
-->
