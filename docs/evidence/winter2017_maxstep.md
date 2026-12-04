# Winter 2017: libRoadRunner steps over the stimulus

ode-sbml's Winter 2017 (BIOMD0000000627, brain energy metabolism) sits at steady state until
a stimulus its assignment rules switch on in time: `f_CBF_dyn`, a logistic rise centred at
t = 199, from t ≈ 197. At the suite's protocol (the SED-ML's: 0-400, output from 100, 1000
steps, rtol 1e-6, atol 1e-9) libRoadRunner 2.11.0 is 0.13 of `species_24`'s peak off BNGsim,
and the correctness job reads DIFF.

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
The disagreement is libRoadRunner's step size, not BNGsim.
