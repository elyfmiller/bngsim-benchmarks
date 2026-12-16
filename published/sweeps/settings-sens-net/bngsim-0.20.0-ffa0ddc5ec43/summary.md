## settings-sens-net: BNGsim's sensitivity corrector against its default on BNG .net networks

585 of 585 models have a correctness result: BAD_TEST 21, DIFF 4, EXCEPTION 2, PASS 539, TIMEOUT 1, UNSUPPORTED 18.
Timed: 543.

### sensitivity_corrector

BNGsim's default against simultaneous: timed on 539 models; it is the fastest on 229 and the fastest or within 10% of it on 535 (99%). On 4 more timed models no alternative was timed in a configuration of its own; they are left out.
- `simultaneous`: timed on 539; time over the default's, geometric mean 1.01 (95% CI 1.01-1.02); **changed the answer on 4**; failed on 21.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulehub.examples.ml.mlsvm.ml_svm | 3 | simultaneous | 0.762 |
| bngl_models.my_models.ode.egfr_net_6 | 356 | simultaneous | 0.894 |
| bngl_models.my_models.ode.before_bunching | 593 | simultaneous | 0.904 |
| rulehub.tutorials.nativetutorials.abcscan.abc_scan | 3 | simultaneous | 0.908 |

Structure not shown on 22 of 585 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

