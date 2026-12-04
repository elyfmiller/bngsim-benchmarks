# Comment on #3508: an SBML Level 2 model loses its first dose to point 1, still on main after #3565

A published model hits point 1 of this issue, and it still does on `main` at 06c9c48, after #3565. BIOMD0000000474 (Smith and Shanley 2013, the events file for their Figure 3A) doses insulin with an event whose trigger is `time > 0`, from t0 = 0: `Ins` should be 500000 from just after 0 until the event at `time > 15` sets it back to 0. AMICI keeps `Ins` at 0 over that window, so the first dose is lost. The second dose, at `time >= 2785`, does fire. libRoadRunner 2.11.0 gives both doses.

The smallest case I have is a Level 2 Version 4 model with `dX/dt = Ins` and two events, `time > 0` sets `Ins = 1` and `time > 1` sets `Ins = 0`, so X(2) = 1. AMICI gives X = 0 at every output time; libRoadRunner gives [0, 0.5, 1, 1] at t = [0, 0.5, 1, 2].

```
amici 1.2.0
minimal model: status 0; X at t = [0.0, 0.5, 1.0, 2.0]: [0.0, 0.0, 0.0, 0.0] (expected [0, 0.5, 1, 1])
BIOMD0000000474: status 0; Ins at t = 5.61: 0
BIOMD0000000474: status 0; Ins at t = 14.025: 0
BIOMD0000000474: status 0; Ins at t = 2799.39: 500000
```

<!-- include repro.py -->

Linux x86_64, Python 3.12: AMICI 1.2.0 with #3566, #3615 and #3627 applied, and `main` at 06c9c48, both built from source.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Post as a COMMENT on https://github.com/AMICI-dev/AMICI/issues/3508 (open, matthiaskoenig, 2026-11-04), not a new issue:
`gh issue comment 3508 -R AMICI-dev/AMICI --body-file -`.
Ledger row: published:ode-sbml:insulin_signalling_oxidative_stress_smith2013:auto:amici:DIFF (attributed) (AMICI 1.1.0).
Event semantics checked first: the file is SBML L2V4 (no initialValue); event_1 trigger `time > 0` assigns Ins = 500000,
event_3 `time > 15` assigns 0, event_2 `time >= 2785` assigns 500000, event_4 `time > 2800` assigns 0. The trigger is
false at t0 (0 > 0) and true right after, so per SBML the event fires right after t0, whatever the initial value.
#3508 point 1 describes exactly this (initialValue true: never fires). #3565 (merged 2026-11-23, "Fix time conditions at
their threshold at the initial time") does not fix it: verified on main 06c9c48 (2026-12-04) built into a throwaway target.
Verified 2026-12-04 on a compute node: repro.py on AMICI 1.2.0 + backports (v1.2.0-bench.2, f9f0dfe3) and on main 06c9c48:
REPRODUCED on both. libRoadRunner 2.11.0 on the minimal model: [0, 0.5, 1, 1].
Searched for duplicates, 2026-12-04: gh search issues --repo AMICI-dev/AMICI "initialValue" | "event t0" |
"initial time event" | "event triggered at initial time" | "event at t0 not fired": #3508 (open; this case, point 1),
#3515 (closed by #3565; piecewise conditions at t0), #2707 (point 2 of #3508), #2908 (closed; initialValue=false roots).
-->
