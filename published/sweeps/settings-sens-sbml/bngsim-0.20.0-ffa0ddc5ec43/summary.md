## settings-sens-sbml: BNGsim's sensitivity corrector against its default on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 111, DIFF 6, EXCEPTION 29, PASS 804, TIMEOUT 1, UNSUPPORTED 41.
Timed: 809.

### sensitivity_corrector

BNGsim's default against simultaneous: timed on 803 models; it is the fastest on 403 and the fastest or within 10% of it on 798 (99%). On 6 more timed models no alternative was timed in a configuration of its own; they are left out.
- `simultaneous`: timed on 803; time over the default's, geometric mean 1.01 (95% CI 1.01-1.01); **changed the answer on 6**; failed on 71.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000661 | 7 | simultaneous | 0.781 |
| biomd0000000386 | 6 | simultaneous | 0.797 |
| biomd0000000564 | 19 | simultaneous | 0.853 |
| biomd0000000172 | 25 | simultaneous | 0.88 |
| biomd0000000886 | 5 | simultaneous | 0.903 |

Structure not shown on 34 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

