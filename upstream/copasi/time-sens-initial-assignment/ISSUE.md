# Time-Course Sensitivities leave out a parameter's effect through a parameter set by an initial assignment: k = k1 + k2 gives dA/dk1 = 0

When a rate law uses a parameter whose value comes from an initial assignment, for example k = k1 + k2, the Time-Course Sensitivities task returns zero for the sensitivity to k1 and k2 through k. The same goes for a species that no reaction changes whose initial amount comes from an initial assignment. A parameter's direct effect on a rate, and its effect through an initial assignment on the initial amount of a species that reactions change, come out right. COPASI's own Time-Course task does respond to a change in k1 through k: on the published model below, central finite differences of it give the sensitivity that the task misses.

COPASI 4.49.312 and 4.48.311 (python-copasi from PyPI), Python 3.12, Linux x86_64. This is the COPASI API alone, without BASICO.

Steps: A two-reaction model, A -> with rate k*A and B -> with rate k1*B, with k1 = 0.3, k2 = 0.2 and the initial assignment k = k1 + k2. Run the Time-Course Sensitivities task (LSODA Sensitivities, rtol 1e-8, atol 1e-10) for the concentrations of A and B with respect to the initial values of k1 and k2, over 0 to 2 in 2 steps. The script below sets the task up through the API.

Expected: A(t) = 10 exp(-(k1 + k2) t), so dA/dk1 = dA/dk2 = -t A(t): -6.0653 at t = 1 and -7.3576 at t = 2.

Observed:

```
part 1: k = k1 + k2 (initial assignment), A' = -k A, B' = -k1 B
  t = 1: dA/dk1 = 0 (exact -6.06531), dA/dk2 = 0 (exact -6.06531), dB/dk1 = -5.92655 (exact -5.92655)
  t = 2: dA/dk1 = 0 (exact -7.35759), dA/dk2 = 0 (exact -7.35759), dB/dk1 = -8.78099 (exact -8.78099)
```

dB/dk1, where k1 is used directly, is exact. The same happens through a species that no reaction changes: with E = 3*E0 by an initial assignment and B -> at rate k1*E*B, the task gives dB/dE0 = 0, where the exact value is -1.19015 at t = 1 (part 1b of the script). An initial assignment into a species that reactions do change (B = 2*B0) gives the right dB/dB0.

A published model shows it too. In Jaruszewicz-Blonska et al. 2023 (a reduced NF-kB model), the decay of active IKK has the rate constant _rateLaw2 = k_deg + k_3, set by an initial assignment, and k_3 appears nowhere else. Over 0 to 43200 in 144 steps (rtol 1e-8, atol 1e-10), the task returns 0 for d[IKK(st~a)]/dk_3 at every time, where central differences of COPASI's own Time-Course task, with k_3 changed by 0.1% and updateInitialValues called, give -84.47 at t = 600. The same holds for NF-kB (-93.14 at t = 8700). The SBML file is included with the script.

<!-- include repro.py -->

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Layer: COPASI core. repro.py uses python-copasi's API only (CDataModel.importSBMLFromString, the
"Time-Course Sensitivities" task with LSODA Sensitivities, a CDataHandler), no BASICO, as our adapter
(src/bench/capabilities/sens.py CopasiSens) drives the task. GitHub issues are disabled on copasi/COPASI;
COPASI's tracker is tracker.copasi.org (Bugzilla; searching and filing need a login).
Model file: nfkb_reduced_onoff_jaruszewiczblonska2023.xml is the SBML bngsim 0.18.0 exports from the .net
BioNetGen 2.9.5 generates from wshlavacek/BNGL-Models@7d6d366 pybnf-jobs/Jaruszewicz-Blonska-2023/
reduced_onoff/reduced_onoff.bngl (the job's input; the published job used BioNetGen 2.9.3 / bngsim 0.17.2).
Rows: sens-net Jaruszewicz-Blonska 2023 auto (k_3 only through _rateLaw2 = k_deg + k_3; k_deg 0.745 off:
its direct part is right), Erickson 2019 fitted (d1, d2, kcr, d1prime, d2prime feed a1prime/a2prime by
initial assignment), Salazar-Cavazos 2020 fitted (kdephos*_0, ratio_kpkd_* feed k*phos*_pre), screening
Rohrs 2018 (see status.json).
Verified 2026-12-04 on COPASI 4.48.311 (pinned; BASICO 0.92 env) and 4.49.312 (latest; BASICO 0.93 venv):
REPRODUCED on both, identical numbers.
Searched for duplicates, 2026-12-04: gh search issues --repo copasi/basico "sensitivities" | "time course
sensitivities" | "initial assignment sensitivity" | "initial expression": none related (#42, #12 are about
the steady-state Sensitivities task's settings). tracker.copasi.org: not searched (login required); the
user should search "Time-Course Sensitivities" / "initial assignment" there before filing.
-->
