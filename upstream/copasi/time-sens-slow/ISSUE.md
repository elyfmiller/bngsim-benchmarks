# Time-Course Sensitivities cost hundreds of plain time courses for one parameter, and the ratio grows with the network's size: 8 s against 0.03 s on a 200-species cycle

The Time-Course Sensitivities task (LSODA Sensitivities) takes far longer than the Time-Course task on the same model, even for a single parameter, and the gap widens as the network grows. On a cycle of n first-order reactions, the sensitivities of every species to one rate constant cost 21 plain time courses at n = 25 and 251 at n = 200. On a published network of 75 species and 618 reactions, they take 34 s, against 0.13 s for the time course.

COPASI 4.49.312 and 4.48.311 (python-copasi from PyPI), Python 3.12, Linux x86_64 (Xeon E5-2660 v3). This is the COPASI API alone, without BASICO.

Steps: build a cycle S0 -> S1 -> ... -> S(n-1) -> S0 with mass-action rates k_i*S_i, S0(0) = 10. Run the Time-Course task over 0 to 100 in 100 steps at rtol = atol = 1e-8, then the Time-Course Sensitivities task with the same settings, with the initial value of k0 as the one parameter and every species' concentration as a target. The script below does this for n = 25, 50, 100 and 200, and then for the published network, whose SBML file is included.

Observed (COPASI 4.49.312):

```
part 1: a cycle of n first-order reactions, 0-100 in 100 steps, rtol = atol = 1e-8, sensitivities of every species to k0
  n =  25: Time-Course 0.0026 s, Time-Course Sensitivities 0.055 s (21 times)
  n =  50: Time-Course 0.0054 s, Time-Course Sensitivities 0.271 s (50 times)
  n = 100: Time-Course 0.0133 s, Time-Course Sensitivities 1.283 s (97 times)
  n = 200: Time-Course 0.0311 s, Time-Course Sensitivities 7.817 s (251 times)
part 2: Salazar-Cavazos 2020, 75 species, 618 reactions, 0-300 in 300 steps, rtol = atol = 1e-8, sensitivities to GRB2_total_0
  Time-Course 0.134 s, Time-Course Sensitivities 33.80 s (253 times)
```

Each doubling of n multiplies the time course's cost by 2.1 to 2.5 and the sensitivities' cost by 4.7 to 6.1. On the cycle, four parameters cost about the same as one (8.5 s against 8.4 s at n = 200, COPASI 4.48.311). On the published network, three parameters take 61 s and one takes 27 s.

Expected: a forward sensitivity run with one parameter costs a small multiple of the time course. For comparison, on the published network AMICI 1.1.0's forward sensitivities to all 24 of its independent parameters took 0.69 s in our benchmark. There, COPASI did not finish the 24-parameter run in 30 minutes, and three other networks of 73 to 356 species also ran out of time.

<!-- include repro.py -->

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Layer: COPASI core (Time-Course Sensitivities task). repro.py uses python-copasi's API only, no BASICO,
as our adapter (src/bench/capabilities/sens.py CopasiSens) drives the task.
Rows (all sens-net auto, COPASI timeout, "stopped in: first solve"): Salazar-Cavazos 2020 (75 species, 618
reactions, 24 params, 1800 s budget), Barua 2007 (149 species, 1032 reactions, 22 params, 1800 s), Lang 2024
(73 species, 332 reactions, 158 params, 1800 s), Blinov 2006 (356 species, 3749 reactions, 43 params, 3600 s).
Measured here (scratch kits-copasi/run/sensrun): Barua 2007, one parameter at a time, 290-476 s each against
0.6 s for the time course; Salazar-Cavazos 2020 fitted (6 params) took 98 s in the published job (AMICI
0.58 s, BNGsim 0.19 s); the 24-parameter auto run: AMICI 0.69 s, BNGsim 0.28 s, run_network central FD 10 s.
Model file: multisite_egfr_phosphorylation_salazarcavazos2020.xml.gz is the SBML bngsim 0.18.0 exports from
the .net BioNetGen 2.9.5 generates from the pinned BNGL (wshlavacek/BNGL-Models@7d6d366
models/multisite_egfr_phosphorylation_salazarcavazos2020/...), gzipped (published job: BNG 2.9.3 /
bngsim 0.17.2). The issue's numbers come from COPASI 4.49.312; 4.48.311 gives the same (part 1: 9-278
times; part 2: 32.1 s, 244 times).
Searched for duplicates, 2026-12-04: gh search issues --repo copasi/basico "sensitivities" | "time course
sensitivities": nothing about speed. tracker.copasi.org: not searched (login required); the user should
search "Time-Course Sensitivities" / "slow" there before filing.
-->
