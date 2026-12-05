# The stochastic direct method fires an event when a trigger's threshold is a whole number and the count steps off it on the false side

With the direct method, an event with trigger X > 5 fires when X goes from 5 to 4. The trigger is false at both values (it turned false at 6 -> 5), so nothing should fire. X < 2 fires when X goes from 2 to 3. X == 3 fires about six times in a run where X passes 3 once. A threshold that is not a whole number (X > 5.5, the same trigger for whole counts) works. Molecule counts are whole numbers, so any count threshold in a model is a whole number, and its events fire when they should not.

COPASI 4.49.312 (python-copasi from PyPI), Python 3.12, Linux x86_64. This is the COPASI API alone, without BASICO.

## Repro

Four one-reaction SBML Level 3 models, with amounts in items in a compartment of size 1. Each event adds 1 to Y (initialValue true, persistent true, no delay), so Y counts how often it fired. The script runs each 1000 times with the Time-Course task and the direct method, 0 to 40 in 400 steps, with a seed for each run. Then it runs a published model, BIOMD0000000087, 50 times as published and 50 times with every trigger threshold moved by one half.

<!-- include repro.py -->

```
COPASI 4.49.312+ (Source)

1. events counted in Y over 0-40, 1000 runs each
   X = 10, X -> at 0.1 X; X > 5: mean count 1.000 (exact 0), max 1; in 948 runs Y first changes in the output step where X goes 5 -> 4
   X = 10, X -> at 0.1 X; X > 5.5: mean count 0.000 (exact 0), max 0
   X = 0, -> X at 1; X == 3: mean count 6.322 (exact 1), max 36; in 895 runs Y first changes in the output step where X goes 2 -> 3
   X = 0, -> X at 1; X < 2: mean count 1.000 (exact 0), max 1; in 895 runs Y first changes in the output step where X goes 2 -> 3

2. BIOMD0000000087: budscar at t = 43200, 50 runs
   triggers rewritten: 9 of 9
   as published: budscar(43200) = 13.08 +- 0.10
   thresholds moved by one half: budscar(43200) = 7.72 +- 0.06
   an independent exact simulation (2e4 runs): 7.77; the curators' Fig. 5 shows 8 divisions
REPRODUCED: X = 10, X -> at 0.1 X; X > 5: 1.00 events, exact 0; X = 0, -> X at 1; X == 3: 6.32 events, exact 1; X = 0, -> X at 1; X < 2: 1.00 events, exact 0
```

In each case the spurious firing comes right after the count sits exactly on the threshold, where the root of the trigger is zero, and then moves to the false side. A count that crosses a threshold properly (X > 5 with X going 5 -> 6) fires once, as it should.

## Expected

An event fires only when its trigger goes from false to true: never for X > 5 while X decays from 10, never for X < 2 while X grows from 0, and once for X == 3 while X grows past 3.

BIOMD0000000087 (Proctor et al. 2007) drives the cell cycle with events on molecule counts: G1cyclin > 100 sets G1CdkA = 1, Rad17Utelo == 0 sets recovery = 0, and so on. COPASI fires them when the counts step back off their thresholds. Over 4000 runs to t = 43200, COPASI gives 13.1 cell divisions (budscar), where an exact simulation written for this check gives 7.77, and so do libRoadRunner's gillespie (7.77) and BNGsim's SSA (7.76). The curators' figure shows 8. In COPASI, G1CdkA stays at 1 after the G1 -> S step in 85% of runs, which the other three engines do not show. With every threshold moved by one half, which leaves every trigger the same for whole counts, COPASI agrees with the exact simulation over 2000 runs on all 53 species at every output time (a permutation test on means and variances gives p = 0.59).

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Layer: COPASI core (the stochastic direct method's event handling); repro.py uses python-copasi's API only
(CDataModel.importSBMLFromString, the Time-Course task with Method_directMethod, the time series), no BASICO.
Our adapter (src/bench/capabilities/ssa.py CopasiSSA) loads through BASICO and then drives the same task the
same way (quantity unit #, Max Internal Steps 2^31-1, Use Random Seed, one run per trajectory).
Ledger row (after the 0.19.0 snapshot is published): ssa-sbml telomere_uncapping_checkpoint_proctor2007 auto
copasi, DIFF (attributed). bench run 2026-12-05 (bngsim 0.19.0, harness d0a299e): COPASI vs BNGsim p 0.0005,
z_max 86.4, 2990 mean and 1266 variance cells flagged. Evidence: docs/evidence/ssa_sbml_events.md
(exact_ssa.py: COPASI vs the independent SSA DIFF z_max 150.6; proctor2007_checks.py: COPASI with half-integer
thresholds vs the independent SSA PASS p 0.59, vs BNGsim p 0.49).
Not in this issue (seen on the way, not in any benchmark row): with no reaction able to fire before it, a
time-triggered event (time > 100) never fires under the direct method (ssa_sbml_events.py, "time event, b = 0":
COPASI 0, exact 100); with a slow clock reaction (b = 0.01) it fires on time.
Verified 2026-12-05 on COPASI 4.49.312 (the bench environment's python-copasi), Linux x86_64, Python 3.12.
Searched for duplicates, 2026-12-05: gh search issues --repo copasi/basico "event stochastic" | "direct method
event" | "event trigger" | "stochastic": #30 (closed; "Conditional Stochastic Events": triggers written in
concentration, answered by setting the quantity unit to # and the volume to 1, not this), #87 (closed; root
states not exposed in Python). GitHub issues are disabled on copasi/COPASI; tracker.copasi.org not searched
(login required): search "direct method event" / "stochastic event trigger" there before filing.
-->
