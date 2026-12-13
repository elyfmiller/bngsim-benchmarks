## rr-sbml: BNGsim vs libRoadRunner: ODE on BioModels SBML

9 of 9 models have a correctness result: PASS 9.
Timed where both agreed: 9 models.
- other/bngsim warm solve, geometric mean 0.45 (95% CI 0.251-0.805; 9 models)
- other/bngsim pre-simulation, geometric mean 0.146 (95% CI 0.11-0.194; 9 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | timing |
|---|---:|---|---:|---:|---:|---:|---|
| biomd0000000235 | 622 | PASS | 11.72 | 0.1434 | 4.799 | 0.3633 | PASS |
| biomd0000000255 | 504 | PASS | 29.79 | 0.09485 | 4.987 | 0.09663 | PASS |
| biomd0000000469 | 786 | PASS | 59.01 | 0.1837 | 6.142 | 0.04452 | PASS |
| biomd0000000470 | 786 | PASS | 57.99 | 0.1515 | 6.075 | 0.04305 | PASS |
| biomd0000000471 | 657 | PASS | 50.25 | 0.1304 | 4.754 | 0.02579 | PASS |
| biomd0000000472 | 657 | PASS | 38.09 | 0.1118 | 5.126 | 0.02544 | PASS |
| biomd0000000473 | 713 | PASS | 38.71 | 0.1313 | 5.167 | 0.028 | PASS |
| biomd0000000496 | 295 | PASS | 33.12 | 0.1495 | 5.013 | 0.07934 | PASS |
| biomd0000000497 | 295 | PASS | 32.27 | 0.1683 | 5.097 | 0.1397 | PASS |

Structure not shown on 9 of 9 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

