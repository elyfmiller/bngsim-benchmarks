# Winter 2017: the SED-ML caps the step, and the harness did not pass the cap

ode-sbml's Winter 2017 (BIOMD0000000627, brain energy metabolism) sits at steady state until
a stimulus its assignment rules switch on in time: `f_CBF_dyn`, a logistic rise centred at
t = 199, from t ≈ 197. The model's SED-ML
([BIOMD0000000627.sedml](https://github.com/sys-bio/temp-biomodels/blob/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000627/BIOMD0000000627.sedml)
at the pinned commit) runs it 0-400, output from 100, 1000 steps, with rtol 1e-6, at most
10000 internal steps per output interval (KISAO:0000415) and **an internal step of at most 1
(KISAO:0000467, Max Internal Step Size)**. Until 2026-12-04 the harness took the time course
and rtol from the SED-ML but not the step cap. Uncapped, libRoadRunner 2.11.0 was 0.13 of
`species_24`'s peak off BNGsim and COPASI 4.48.311's LSODA 1.0 of GLU's (it steps over the
whole 40 s stimulus), and the correctness job read DIFF. The DIFF was our harness's, not
libRoadRunner's or COPASI's: run as the SED-ML says, both agree with BNGsim (below).

[winter2017_maxstep.py](winter2017_maxstep.py) runs BNGsim and libRoadRunner at that protocol,
libRoadRunner's CVODE with its `maximum_time_step` at 0 (no cap, its default), 0.5 and 0.05:

    pixi run python docs/evidence/winter2017_maxstep.py

Its output (2026-12-04, bngsim 0.18.0, libRoadRunner 2.11.0, Intel Xeon Gold 6152, Linux),
`species_24` around the stimulus, then each run's worst error against BNGsim as a fraction
of each species' peak:

| t | bngsim | rr max step 0 | rr max step 0.5 | rr max step 0.05 |
|--:|--:|--:|--:|--:|
| 197.5 | 2.20827 | 2.20849 | 2.20827 | 2.20827 |
| 197.8 | 2.20764 | 2.20849 | 2.20764 | 2.20762 |
| 198.1 | 2.20518 | 2.20849 | 2.2052 | 2.20519 |
| 198.4 | 2.19596 | 2.20849 | 2.19596 | 2.19593 |
| 198.7 | 2.16508 | 2.20849 | 2.16506 | 2.16506 |
| 199.0 | 2.09197 | 2.20849 | 2.09196 | 2.09197 |
| 199.3 | 2.00066 | 2.20849 | 2.00067 | 2.00067 |
| 199.6 | 1.94346 | 2.20849 | 1.94343 | 1.94342 |
| 199.9 | 1.92075 | 2.20849 | 1.92076 | 1.92076 |
| 200.2 | 1.91384 | 1.99795 | 1.91384 | 1.91384 |
| 200.5 | 1.91319 | 1.92588 | 1.91319 | 1.91319 |
| 200.8 | 1.91516 | 1.91679 | 1.91516 | 1.91516 |
| 201.1 | 1.91837 | 1.91834 | 1.91837 | 1.91837 |
| 201.4 | 1.92223 | 1.92199 | 1.92223 | 1.92223 |

| run | max error / peak against BNGsim |
|---|--:|
| rr max step 0 | 0.13 |
| rr max step 0.5 | 2.8e-05 |
| rr max step 0.05 | 2.4e-05 |

Uncapped, libRoadRunner holds `species_24` at 2.20849 until t = 199.9, where BNGsim's falls
from t ≈ 198, and catches up by t ≈ 201: its error estimate is zero at the steady state, so
its step grows past the onset. With its step capped at 0.5 or 0.05 it follows BNGsim from
t ≈ 198 and agrees with it to 2.8e-5 and 2.4e-5 of a species' peak. Tightening rtol to
1e-10 does not change the uncapped run, and COPASI's LSODA, capped at 0.1, agrees with BNGsim
to 3.2e-6 ([core_suites.md at the commit that held Winter
2017](https://github.com/lanl/bngsim-benchmarks/blob/616cca6eb9f78eaa139de92bffbf3265896a51a4/docs/core_suites.md#L169-L178)).
BNGsim agrees with every capped run without a cap of its own.

## With the SED-ML's settings (ode SBML harness version 3)

The harness now passes each SED-ML algorithm parameter an engine can apply
(docs/core_suites.md, "SED-ML algorithm parameters"): the step cap to BNGsim
(`Simulator.run(max_step=)`), libRoadRunner (`maximum_time_step`), COPASI's LSODA (`Max
Internal Step Size`) and AMICI (`set_max_step_size`); run_network has no option to cap its
step, so it is not run on this model (recorded as unsupported, with that reason). The step
count goes to BNGsim, libRoadRunner and COPASI, which count per output interval as the SED-ML
does; AMICI's count is over the whole run, so it is recorded as not applied. AMICI 1.2.0 with
the backported fixes imports the model (1.1.0 did not, AMICI-dev/AMICI#3620); its state for
each of the 60 compared species (all `hasOnlySubstanceUnits`) is the amount, which the
harness reads as the concentration every other engine reports.

`bench run` of the correctness job on 2026-12-04 (bngsim 0.18.0, x86 compute node), each
reference's worst disagreement with BNGsim as a fraction of a species' peak:

| reference | result | max error / peak |
|---|---|--:|
| libRoadRunner 2.11.0 | agrees | 2.9e-05 |
| COPASI 4.49.312 (BASICO 0.93) | agrees | 3.1e-05 |
| AMICI 1.2.0 + backported fixes | agrees | 2.8e-05 |
| run_network | not run: cannot cap its step | |
