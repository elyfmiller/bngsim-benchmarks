## settings-sens-net: BNGsim's sensitivity corrector against its default on BNG .net networks

585 of 585 models have a correctness result: BAD_TEST 21, DIFF 4, EXCEPTION 3, PASS 538, TIMEOUT 1, UNSUPPORTED 18.
Timed: 542.

### sensitivity_corrector

BNGsim's default against simultaneous: timed on 538 models; it is the fastest on 243 and the fastest or within 10% of it on 534 (99%). On 4 more timed models no alternative was timed in a configuration of its own; they are left out.
- `simultaneous`: timed on 538; time over the default's, geometric mean 1.01 (95% CI 1.01-1.02); **changed the answer on 4**; failed on 22.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| bngl_models.my_models.ode.before_bunching | 593 | simultaneous | 0.84 |
| bngl_models.my_models.ode.test_bw_reset | 3 | simultaneous | 0.873 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | simultaneous | 0.901 |
| bngl_models.my_models.ode.toy-jim | 25 | simultaneous | 0.908 |

Structure not shown on 22 of 585 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

