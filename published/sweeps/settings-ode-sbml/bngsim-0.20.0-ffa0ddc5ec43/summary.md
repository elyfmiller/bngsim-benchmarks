## settings-ode-sbml: BNGsim's ODE settings against its defaults on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 26, DIFF 5, EXCEPTION 19, PASS 942.
Timed: 947.

### backend

BNGsim's default against exprtk, cc, mir: timed on 947 models; it is the fastest on 906 and the fastest or within 10% of it on 946 (100%).
- `exprtk`: timed on 946; time over the default's, geometric mean 1.7 (95% CI 1.67-1.72); **changed the answer on 1**; failed on 19.
- `cc`: timed on 0 where it is not the default's configuration; ran as the default on 947 (left out); failed on 19.
- `mir`: timed on 947; time over the default's, geometric mean 1.06 (95% CI 1.06-1.07); failed on 19.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000823 | 16 | mir | 0.905 |

### linear_solver

BNGsim's default against dense, lapack_dense, klu: timed on 943 models; it is the fastest on 657 and the fastest or within 10% of it on 884 (94%). On 4 more timed models no alternative was timed in a configuration of its own; they are left out.
- `dense`: timed on 304 where it is not the default's configuration; time over the default's, geometric mean 1.37 (95% CI 1.32-1.41); ran as the default on 643 (left out); failed on 19.
- `lapack_dense`: timed on 0; not available in this bngsim build.
- `klu`: timed on 639 where it is not the default's configuration; time over the default's, geometric mean 1 (95% CI 0.992-1.01); ran as the default on 304 (left out); **changed the answer on 4**; failed on 19.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000711 | 11 | klu | 0.482 |
| biomd0000000873 | 42 | klu | 0.714 |
| biomd0000000475 | 23 | klu | 0.735 |
| biomd0000000466 | 34 | klu | 0.744 |
| biomd0000000583 | 23 | klu | 0.757 |
| biomd0000000739 | 24 | klu | 0.766 |
| biomd0000000358 | 12 | klu | 0.779 |
| biomd0000000823 | 16 | klu | 0.783 |
| biomd0000001000 | 23 | klu | 0.795 |
| biomd0000000954 | 25 | klu | 0.799 |
| biomd0000000183 | 67 | klu | 0.804 |
| biomd0000000091 | 16 | klu | 0.805 |
| biomd0000000143 | 20 | klu | 0.815 |
| biomd0000000038 | 17 | klu | 0.816 |
| biomd0000000163 | 16 | klu | 0.82 |
| biomd0000000704 | 17 | klu | 0.822 |
| biomd0000000389 | 22 | klu | 0.829 |
| biomd0000000315 | 20 | klu | 0.829 |
| biomd0000000030 | 18 | klu | 0.836 |
| biomd0000000934 | 16 | klu | 0.837 |
| biomd0000000265 | 23 | klu | 0.84 |
| biomd0000001002 | 23 | klu | 0.844 |
| biomd0000000545 | 14 | klu | 0.845 |
| biomd0000000028 | 16 | klu | 0.848 |
| biomd0000001003 | 23 | klu | 0.849 |
| biomd0000000347 | 26 | klu | 0.85 |
| biomd0000000365 | 30 | klu | 0.852 |
| biomd0000000479 | 28 | klu | 0.854 |
| biomd0000000011 | 22 | klu | 0.855 |
| biomd0000001001 | 23 | klu | 0.858 |
| biomd0000001055 | 19 | klu | 0.869 |
| biomd0000000456 | 11 | dense | 0.87 |
| biomd0000000861 | 26 | klu | 0.872 |
| biomd0000000010 | 8 | klu | 0.875 |
| biomd0000000042 | 15 | klu | 0.877 |
| biomd0000000676 | 15 | klu | 0.881 |
| biomd0000000810 | 14 | klu | 0.881 |
| biomd0000000411 | 10 | klu | 0.884 |
| biomd0000000647 | 11 | klu | 0.888 |
| biomd0000000734 | 23 | klu | 0.888 |
| biomd0000000035 | 10 | klu | 0.889 |
| biomd0000001017 | 13 | klu | 0.891 |
| biomd0000000794 | 17 | klu | 0.892 |
| biomd0000000786 | 16 | klu | 0.893 |
| biomd0000000848 | 9 | klu | 0.893 |
| biomd0000000446 | 27 | klu | 0.894 |
| biomd0000000294 | 11 | klu | 0.894 |
| biomd0000000192 | 13 | klu | 0.895 |
| biomd0000000385 | 6 | klu | 0.896 |
| biomd0000000110 | 15 | klu | 0.898 |
| biomd0000001004 | 10 | klu | 0.902 |
| biomd0000000206 | 9 | klu | 0.902 |
| biomd0000000048 | 23 | klu | 0.903 |
| biomd0000000738 | 12 | klu | 0.904 |
| biomd0000000736 | 12 | klu | 0.904 |
| biomd0000000013 | 27 | klu | 0.904 |
| biomd0000000952 | 15 | klu | 0.905 |
| biomd0000000169 | 11 | klu | 0.906 |
| biomd0000000336 | 18 | klu | 0.908 |

### jacobian

BNGsim's default against fd: timed on 929 models; it is the fastest on 697 and the fastest or within 10% of it on 922 (99%). On 18 more timed models no alternative was timed in a configuration of its own; they are left out.
- `fd`: timed on 929 where it is not the default's configuration; time over the default's, geometric mean 1.1 (95% CI 1.08-1.11); ran as the default on 13 (left out); **changed the answer on 5**; failed on 19.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000711 | 11 | fd | 0.525 |
| biomd0000000891 | 3 | fd | 0.877 |
| biomd0000000774 | 2 | fd | 0.888 |
| biomd0000000365 | 30 | fd | 0.889 |
| biomd0000000877 | 4 | fd | 0.891 |
| biomd0000000358 | 12 | fd | 0.906 |
| biomd0000000609 | 5 | fd | 0.907 |

### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

Structure not shown on 34 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

