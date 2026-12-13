## settings-sens-sbml: BNGsim's sensitivity corrector against its default on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 111, DIFF 6, EXCEPTION 35, PASS 800, TIMEOUT 1, UNSUPPORTED 39.
Timed: 804.

### sensitivity_corrector

BNGsim's default against simultaneous: timed on 798 models; it is the fastest on 445 and the fastest or within 10% of it on 791 (99%). On 6 more timed models no alternative was timed in a configuration of its own; they are left out.
- `simultaneous`: timed on 798; time over the default's, geometric mean 1.01 (95% CI 1.01-1.02); **changed the answer on 6**; failed on 74.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000661 | 7 | simultaneous | 0.793 |
| biomd0000000564 | 19 | simultaneous | 0.852 |
| biomd0000000205 | 194 | simultaneous | 0.873 |
| biomd0000000167 | 9 | simultaneous | 0.892 |
| biomd0000000886 | 5 | simultaneous | 0.903 |
| biomd0000000295 | 5 | simultaneous | 0.906 |
| biomd0000000059 | 6 | simultaneous | 0.907 |

Structure not shown on 34 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

