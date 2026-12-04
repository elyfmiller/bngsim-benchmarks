# Time-Course Sensitivities stop at LSODA's step limit (MXSTEP 10000) for one parameter of a 27-species binding model whose time course takes 5 ms

On a model of IGF1 binding to IGF1R (Erickson et al. 2019; 27 species, 96 mass-action reactions), the Time-Course Sensitivities task fails for the parameter IGF1_cold_conc: after about a minute, LSODA stops at t = 39.7 with "MXSTEP (=10000) steps taken on this call before reaching TOUT". The time course of the same model takes 5 ms, and the sensitivities to the matching hot-label parameter IGF1_hot_conc, or to IGF1_cold_total, finish in 1.4 s and 0.3 s.

COPASI 4.49.312 and 4.48.311 (python-copasi from PyPI), Python 3.12, Linux x86_64. This is the COPASI API alone, without BASICO.

Steps: load the SBML file (included with the script). IGF1_cold_conc (0 in the file) and IGF1_hot_conc (7e-12) set the initial amounts of cold and hot IGF1 through the initial assignments IGF1_cold_total = IGF1_cold_conc*(NA*V_ref) and IGF1_hot_total = IGF1_hot_conc*(NA*V_ref), with NA*V_ref = 1.26e15. Run the Time-Course task over 0 to 14400 in 48 steps at rtol = atol = 1e-8, then the Time-Course Sensitivities task (LSODA Sensitivities) with the same settings, every species' concentration as a target and one parameter at a time.

Observed (COPASI 4.49.312):

```
Time-Course: ok=True, 0.005 s, 49 output times
Time-Course Sensitivities to IGF1_hot_conc (value 7e-12): ok=True, 1.42 s, 49 of 49 output times
Time-Course Sensitivities to IGF1_cold_total (value 0): ok=True, 0.27 s, 49 of 49 output times
Time-Course Sensitivities to IGF1_cold_conc (value 0): ok=False, 64.11 s, 2 of 49 output times
  CTrajectoryMethod (6): Deterministic integration failed: DLSODA-  At current T (=R1), MXSTEP (=I1) steps
  taken on this call before reaching TOUT In above message, I1 = '10000' In above message, R1 = '39.7279'
```

The value 0 is not the cause: with IGF1_cold_conc set to 1e-20 or 7e-12 in the file, the run also stops at the step limit, at t = 8.76 and t = 0.00096. Turning "Integrate Reduced Model" on does not help either (it stops at t = 0.0043).

Expected: the sensitivities to IGF1_cold_conc finish, as those to IGF1_hot_conc do. The hot and cold forms of IGF1 take part in the same reactions with the same rate constants. In our benchmark, AMICI's forward sensitivities and central finite differences from BioNetGen's run_network give these columns, IGF1_cold_conc included, and agree with BNGsim to 4.4e-7 and 5.7e-5.

<!-- include repro.py -->

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Layer: COPASI core (Time-Course Sensitivities task, LSODA Sensitivities). repro.py uses python-copasi's API
only, no BASICO, as our adapter (src/bench/capabilities/sens.py CopasiSens) drives the task. On tracker.copasi.org
(Bugzilla) attach igf1r_ligand_binding_erickson2019.xml (and repro.py).
Row: published sens-net igf1r_ligand_binding_erickson2019 auto, COPASI crash ("time-course sensitivities run
failed"; the recorded message was cut at 300 characters inside the SBML import warnings, so the ledger's
symptom shows only ">WARNING ..."; the real error is the MXSTEP above). The job differentiates 11
parameters at once; one at a time, only IGF1_cold_conc fails (run/sensrun/erickson-perparam.txt: the other
10 take 0.3-1.6 s each). Erickson fitted (7 params, no IGF1_cold_conc) runs and is refuted by the
initial-assignment kit (copasi/time-sens-initial-assignment).
Model file: igf1r_ligand_binding_erickson2019.xml is the SBML bngsim 0.18.0 exports from the .net BioNetGen
2.9.5 generates from wshlavacek/BNGL-Models@7d6d366 models/igf1r_ligand_binding_erickson2019/
igf1r_ligand_binding_erickson2019.bngl (published job: BNG 2.9.3 / bngsim 0.17.2). The 1e-20 / 7e-12 runs
edit IGF1_cold_conc's value in that file (run/sensrun/erickson-cold-*).
The "AMICI and run_network FD agree" sentence: the published Erickson auto job has amici and run_network_fd
verdicts with BNGsim (outcome REFERENCE_FAILED only because COPASI failed).
Searched for duplicates, 2026-12-04: gh search issues --repo copasi/basico "sensitivities" | "time course
sensitivities" | "MXSTEP": nothing related. tracker.copasi.org: not searched (login required).
-->
