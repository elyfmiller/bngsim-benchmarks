# AMICI_IMPORT_NPROCS > 1 builds a different model: the import pool's workers don't have the Pow derivative patch

`_monkeypatch_sympy` sets `_custom_pow_eval_derivative` as `sympy.Pow._eval_derivative` in the importing process only ([sympy_utils.py#L175-L187](https://github.com/AMICI-dev/AMICI/blob/06c9c48f2af5e66bb1429c90bd421d42c7471661/python/sdist/amici/_symbolic/sympy_utils.py#L175-L187)). The import pool's workers come from a forkserver (spawn on Windows) and never get it ([#L104](https://github.com/AMICI-dev/AMICI/blob/06c9c48f2af5e66bb1429c90bd421d42c7471661/python/sdist/amici/_symbolic/sympy_utils.py#L104)). So with `AMICI_IMPORT_NPROCS` > 1, every derivative that `smart_jacobian` sends to the pool uses sympy's own rule. For `d/dx (x/K)**h` that is `h*(x/K)**h/x`, which is NaN at x = 0, instead of `h*(x/K)**(h - 1)/K`. A model built in parallel can then fail where the same model built serially runs.

The script below shows both: the workers lack the patch, and a model built in parallel fails. First, with the patch active, it asks each pool worker whether `sp.Pow._eval_derivative is _custom_pow_eval_derivative` (both say False) and takes the same Jacobian with `smart_jacobian` at `AMICI_IMPORT_NPROCS=1` and at 2. Then it builds a small SBML model both ways: x starts at 0 and decays, so it stays at 0, and z1..z8 are each made at rate 1 and removed at rate `(x/K)**h * z_i`, with parameters K = 1 and h = 2. So z_i(t) = t. The model's `dwdx` has 17 entries, enough for `smart_jacobian` to use the pool (16 or more). The serial build gives z1 = t. In the parallel build, 8 of the 17 entries of `dwdx.cpp` divide by `x_`, the Jacobian has NaN entries at x = 0, and the simulation fails at t = 0 with status -4:

```
amici 1.2.0 (git 06c9c48)
1. patch active in the importing process: True | in the pool's workers: [False, False]
   d/dx (x/K)**h, AMICI_IMPORT_NPROCS=1: h*(x/K)**(h - 1)/K
   d/dx (x/K)**h, AMICI_IMPORT_NPROCS=2: h*(x/K)**h/x
   at x = 0, K = 1, h = 2: 0.0 nan
2. z1 at t = [0.0, 1.0, 2.0]: expected [0.0, 1.0, 2.0]
   AMICI_IMPORT_NPROCS=1: status 0; z1 = [0.0, 1.0, 2.0]
   AMICI_IMPORT_NPROCS=2: status -4; z1 = [0.0, nan, nan]
   dwdx.cpp differs in 8 of 17 entries, e.g.:
     AMICI_IMPORT_NPROCS=1: dflux_remove_z1_dx_ = h_*z1_*std::pow(x_/K_, h_ - 1)/K_;
     AMICI_IMPORT_NPROCS=2: dflux_remove_z1_dx_ = h_*z1_*std::pow(x_/K_, h_)/x_;
REPRODUCED: the pool's workers lack the Pow-derivative patch ([False, False]); built with AMICI_IMPORT_NPROCS=2 the model fails (status -4), with AMICI_IMPORT_NPROCS=1 it gives z1 = t (status 0)
```

AMICI logs `AMICI encountered a NaN value for J[1] (1 z1, 0 x)` ten times, then `[cvodes:cvHandleFailure:CONV_FAILURE] At t = 0 and h = 5.6843418860808e-21, the corrector convergence test failed repeatedly or with |h| = hmin.`

I first saw this on a 22-species, 31-reaction network (a BioNetGen model exported to SBML). Built with `AMICI_IMPORT_NPROCS=8`, three entries of its `dwdw.cpp` divide by an assignment-rule quantity that starts at 0, and its simulation fails with status -4. The serial build runs (status 0). With sensitivities, `dwdp.cpp` and `dydp.cpp` differ too. Two other models (9 species and 14 reactions; 7 species and 17 reactions) give byte-identical sources and extensions either way.

AMICI's own test for the patch (BIOMD0000000529, from #1029) fails the same way. On `main`, `AMICI_IMPORT_NPROCS=2 pytest python/tests/test_sbml_import.py::test_sympy_exp_monkeypatch` fails with `assert -42 == 0` (test_sbml_import.py:1604): AMICI reports a NaN in `dwdp[11] (1 NS, 1 n3)` at t = 0, and the sensitivity right-hand side fails at the first call. With `AMICI_IMPORT_NPROCS=1` it passes. Running that test at `AMICI_IMPORT_NPROCS=2` as well would catch this.

Setting the patch in the workers fixes it. With the pool made as `Pool(n_procs, initializer=f)`, where `f` sets `sp.Pow._eval_derivative = _custom_pow_eval_derivative`, both workers report the patch, the model above builds the same `dwdx.cpp` at `AMICI_IMPORT_NPROCS=2` as at 1 and simulates with status 0, and `test_sympy_exp_monkeypatch` passes at `AMICI_IMPORT_NPROCS=2`. That change would go in `_get_pool`, the one place the pool is made.

<!-- include repro.py -->

Linux x86_64, Python 3.12, sympy 1.14.0. The output above is from `main` at 06c9c48, built from source (its version still reads 1.2.0). AMICI 1.2.0 from PyPI, and 1.2.0 with #3566, #3615 and #3627 applied, give the same output.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
No ledger row: found by the harness's own check in lanl/bngsim-benchmarks #124 (merged 2026-12-06), after which the
harness imports every AMICI model serially (docs/BUILD_NOTES.md). That check built three models from the store of
compiled models at AMICI_IMPORT_NPROCS=1 and 8 (AMICI 1.2.0 + backports, 8 CPUs): SBML sha256 27c2d9c34d0c (.net
export, 9 species, 14 reactions) and 62ee33dc57fa (Chitnis 2008, BioModels, 7 species, 17 reactions) byte-identical
sources and extensions; 050ab237a848 (.net export, 22 species, 31 reactions) dwdw.cpp differs in 3 entries, status 0
serial and -4 parallel; with sensitivities dwdp.cpp and dydp.cpp differ too (lanl/bngsim-benchmarks #124).
Main has the same worker code: sympy_utils.py at 06c9c48 differs from 1.2.0 + backports only in code the pool does not
touch (free_symbols_recursive, smart_jacobian's sparsity loop, exact_condition_root); _get_mp_context, _get_pool,
_monkeypatch_sympy and _jacobian_element are the same. Before #3232 (merged 2026-09-01) each call made a fresh spawn
pool (#3232's diff), whose workers started without the patch too.
Verified 2026-12-06 on compute nodes, repro.py REPRODUCED with the same output on: AMICI 1.2.0 + backports
(v1.2.0-bench.2, f9f0dfe; the bench env, `tools/upstream_kits.py verify`); main 06c9c48 (still main on 2026-12-06),
built from git into a throwaway venv on top of the bench env; and stock amici==1.2.0 installed from requirements.txt
into a clean venv. The output block is main's.
test_sympy_exp_monkeypatch (BIOMD0000000529, md5 c6e0b298397485b93d7acfab80b21fd4: the model of #1029; the patch
and the test came with #1320), run with pytest from main's python/tests against the main venv: passed at
AMICI_IMPORT_NPROCS=1, failed at 2 (assert -42 == 0 at test_sbml_import.py:1604; NaN in dwdp[11] (1 NS, 1 n3) at t = 0,
FIRST_SRHSFUNC_ERR). The same steps on 1.2.0 + backports: status 0 at 1, -42 at 2.
The fix was checked without changing AMICI: in the importing process, sympy_utils._pool was set to Pool(2,
initializer=<sets the patch>) before the builds. On 1.2.0 + backports, repro.py's model: workers [True, True], dwdx.cpp
identical, status 0, z1 = t. On main: test_sympy_exp_monkeypatch passed at AMICI_IMPORT_NPROCS=2.
Searched for duplicates, 2026-12-06: gh search issues --repo AMICI-dev/AMICI "AMICI_IMPORT_NPROCS" | "NPROCS" |
"monkeypatch" | "_custom_pow_eval_derivative" | "Pow derivative" | "derivative power" | "parallel import" | "parallel" |
"multiprocessing sympy" | "forkserver" | "removable singularity" | "division by zero derivative" | "infinite
derivative" | "zoo" | "dwdw": no issue about it (closest: #1739, closed 2022, "Model import: parallelize computation of
derivatives"; #883, open, "Parallelize model import"; #2791, closed, ComplexInfinity). gh search prs --repo
AMICI-dev/AMICI "AMICI_IMPORT_NPROCS" | "monkeypatch" | "_custom_pow_eval_derivative" | "Pow derivative" | "forkserver" |
"worker pool" | "parallel import" | "pool": #1320 (merged 2020, "Monkeypatch sympy pow derivative", the patch), #1740
(merged 2022, parallel derivatives), #1778 (merged 2022, parallel simplification), #1965 (docs), #3232 (merged
2026-09-01, "Speed up parallel model import", the reused forkserver pool); no open PR touches it.
-->
