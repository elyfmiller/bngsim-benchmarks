## settings-ode-sbml: BNGsim's ODE settings against its defaults on BioModels SBML

9 of 9 models have a correctness result: PASS 9.
Timed: 9.

### backend

BNGsim's default against exprtk, cc, mir: timed on 9 models; it is the fastest on 9 and the fastest or within 10% of it on 9 (100%).
- `exprtk`: timed on 9; time over the default's, geometric mean 1.22 (95% CI 1.13-1.33).
- `cc`: timed on 0 where it is not the default's configuration; ran as the default on 9 (left out).
- `mir`: timed on 0; not available in this bngsim build.

### linear_solver

BNGsim's default against dense, lapack_dense, klu: timed on 9 models; it is the fastest on 9 and the fastest or within 10% of it on 9 (100%).
- `dense`: timed on 9; time over the default's, geometric mean 1.57 (95% CI 1.16-2.13).
- `lapack_dense`: timed on 9; time over the default's, geometric mean 1.86 (95% CI 1.15-3.01).
- `klu`: timed on 0 where it is not the default's configuration; ran as the default on 9 (left out).

### jacobian

BNGsim's default against fd: timed on 9 models; it is the fastest on 9 and the fastest or within 10% of it on 9 (100%).
- `fd`: timed on 9; time over the default's, geometric mean 1.3 (95% CI 1.19-1.43).

### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

Structure not shown on 9 of 9 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

