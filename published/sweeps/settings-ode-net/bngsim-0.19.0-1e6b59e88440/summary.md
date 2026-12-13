## settings-ode-net: BNGsim's ODE settings against its defaults on BNG .net networks

8 of 8 models have a correctness result: PASS 8.
Timed: 8.

### backend

BNGsim's default against exprtk, cc, mir: timed on 8 models; it is the fastest on 7 and the fastest or within 10% of it on 7 (88%).
- `exprtk`: timed on 7 where it is not the default's configuration; time over the default's, geometric mean 1.14 (95% CI 1.08-1.2); ran as the default on 1 (left out).
- `cc`: timed on 1 where it is not the default's configuration; time over the default's 0.783, on 1 model; ran as the default on 7 (left out).
- `mir`: timed on 0; not available in this bngsim build.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| bngl_models.my_models.ode.models_n_smallest | 10 | cc | 0.783 |

### linear_solver

BNGsim's default against dense, lapack_dense, klu: timed on 8 models; it is the fastest on 6 and the fastest or within 10% of it on 7 (88%).
- `dense`: timed on 7 where it is not the default's configuration; time over the default's, geometric mean 3.63 (95% CI 2.85-4.64); ran as the default on 1 (left out).
- `lapack_dense`: timed on 1 where it is not the default's configuration; time over the default's 0.974, on 1 model; ran as the default on 7 (left out).
- `klu`: timed on 8; time over the default's, geometric mean 1.54 (95% CI 1.11-2.14).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| bngl_models.my_models.ode.mtorc1_assembly_v3 | 330 | klu | 0.895 |

### jacobian

BNGsim's default against fd: timed on 8 models; it is the fastest on 8 and the fastest or within 10% of it on 8 (100%).
- `fd`: timed on 8; time over the default's, geometric mean 3.12 (95% CI 2.17-4.49).

### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

Structure not shown on 8 of 8 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

