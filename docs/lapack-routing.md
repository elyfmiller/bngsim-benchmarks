# KLU vs built-in and BLAS/LAPACK dense: routing evidence

This is the benchmark evidence for lanl/bngsim-benchmarks#167. It asks a narrow
question: when should BNGsim use KLU, when is the optimized BLAS/LAPACK dense
factorization worth using, and is a missing LAPACK backend the reason BNGsim
trails libRoadRunner on the large BioModels?

## Builds, variants, and method

Two builds are kept strictly separate:

| build | provenance | KLU | LAPACK dense |
|---|---|---|---|
| PyPI wheel | bngsim 0.19.0, build `a8bc81b4e217` | yes | **no** (`lapack_dense: false`) |
| benchmark build | v0.19.0 source plus `BENCHMARK_BUILD.md`, commit `1e6b59e88440` | yes | **yes**, conda-forge OpenBLAS |

The benchmark build uses the conda-forge C/C++ toolchain and OpenBLAS. Its results
are in their own `published/sweeps/.../bngsim-0.19.0-1e6b59e88440/` sections; they
are never substituted for wheel rows. The wheel cannot take the fill-routed
LAPACK path at all, so a wheel-vs-benchmark-build difference on a high-fill model
is a real capability difference, not a re-labelled wheel result.

The settings sweep now has three explicit linear-solver alternatives:

| variant | what it asks for |
|---|---|
| `klu` | `force_sparse_linear_solver=True` |
| `dense` | `force_dense_linear_solver=True`; the built-in unblocked LU |
| `lapack_dense` | `force_dense_linear_solver=True` plus `BNGSIM_LAPACK_DENSE=1`; unavailable, not silently aliased to `dense`, on a build without the backend |

The records distinguish the actual paths. `dense` reports `linear_solver: dense`
and zero BLAS factorizations; `lapack_dense` reports `LAPACK-dense` and nonzero
`n_dense_blas_factorizations` once the adaptive gate opens; `klu` reports `KLU`.

Two details of BNGsim's LAPACK implementation matter for reading the tables:

- `BNGSIM_LAPACK_DENSE=1` selects an *adaptive* dense solver: the first five
  factorizations use the built-in LU, and only a run that keeps refactoring with
  `N >= 256` switches to BLAS `dgetrf`. A short or small solve can therefore be
  labelled `LAPACK-dense` while doing no BLAS factorization.
- The automatic LU-fill router is separate. For a model with
  `256 <= N <= 5000`, Jacobian density below 0.10, a complete analytical
  Jacobian, and estimated LU fill at least 0.10, a LAPACK-enabled build routes
  to `make_fill_routed_dense_linear_solver`, which uses BLAS from the first
  factorization (no count gate and no minimum-N gate). The PyPI wheel cannot
  take this route because `lapack_dense_available()` is false.

![KLU vs built-in and BLAS/LAPACK dense](../published/sweeps/figures/lapack-routing.svg)

All final timings below are on an exclusive Intel Xeon E5-2695 v4 node, one
timing job at a time, with the sweep's interleaved round-robin protocol. The
settings harness is version 2: a variant's environment stays applied on every
warm run, not only while it is built and first run. This matters because
`BNGSIM_LAPACK_DENSE` is read again on warm re-entry. With that environment
accidentally dropped, `BIOMD0000000255` produced a spurious 3x-peak
non-reproducibility in the LAPACK variant; with the environment held for the
whole variant, cold and warm runs agree to 0.0 and the same model is
reproducible. The earlier anomaly was a harness bug, not a LAPACK numerical
failure.

## Large sparse BioModels: KLU wins; LAPACK is not the missing piece

The nine BioModels with 256–5000 species and a sparse Jacobian are the models
where the `rr-sbml` gap appeared. Their Jacobian densities are 0.0028–0.052 and
estimated LU fills are 0.0045–0.090, below the fill router's 0.10 threshold, so
the automatic choice is KLU on both builds.

| model | species | Jacobian density | LU fill | steps | KLU (s) | built-in dense (s) | LAPACK dense (s) | LAPACK / built-in |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| biomd0000000235 | 686 | 0.00275 | 0.00449 | 845 | 0.139 | 0.738 | 1.73 | 2.34 |
| biomd0000000255 | 504 | 0.0175 | 0.0308 | 168 | 0.0923 | 0.104 | 0.211 | 2.02 |
| biomd0000000469 | 786 | 0.0132 | 0.0225 | 6 | 0.18 | 0.257 | 0.256 | 0.994 |
| biomd0000000470 | 786 | 0.0132 | 0.0225 | 6 | 0.148 | 0.232 | 0.228 | 0.979 |
| biomd0000000471 | 657 | 0.0154 | 0.0298 | 6 | 0.131 | 0.176 | 0.176 | 0.997 |
| biomd0000000472 | 657 | 0.0154 | 0.0298 | 6 | 0.112 | 0.156 | 0.158 | 1.01 |
| biomd0000000473 | 713 | 0.0132 | 0.0264 | 8 | 0.138 | 0.187 | 0.191 | 1.02 |
| biomd0000000496 | 295 | 0.0524 | 0.0895 | 155 | 0.15 | 0.182 | 0.177 | 0.973 |
| biomd0000000497 | 295 | 0.0524 | 0.0895 | 308 | 0.171 | 0.219 | 0.214 | 0.977 |

KLU is the fastest of the three solver choices on every one of these models.
On BIOMD0000000469–473 and 496–497 the two dense paths are within a few percent
of each other. On BIOMD0000000235 and BIOMD0000000255, however, forced LAPACK is
about 2.0–2.3x slower than the built-in dense LU. That is not just BLAS call
overhead: the custom built-in solver recognizes rows held alone or in zero-only
components and avoids factoring them, while a full `dgetrf` factors the whole
dense matrix. On a sparse-structured system the optimized dense factorization
can therefore be worse than the built-in one, and both are much worse than KLU.
The LAPACK-build default is also the KLU path here, so its `rr-sbml` times are
comparable to the wheel's, not evidence of a wheel/LAPACK mix-up.

The remaining RoadRunner gap is output handling. BNGsim's default records every
observable and every function at every output row; RoadRunner is asked for the
selected state-species columns. At two output rows BNGsim is faster than
RoadRunner on all nine models, while at the protocol's 1001 rows it is slower on
the seven largest. The upstream measurements and release request are on
lanl/bngsim#2164; benchmark adoption is tracked in
lanl/bngsim-benchmarks#170. Solver routing cannot fix that output-bound gap.
From bngsim 0.20.0 on, the harness asks BNGsim for its species alone
(`run(record="species")`, ode timing check 4); the measurements below predate that.

| model | BNGsim default (s) | RoadRunner (s) | RoadRunner / BNGsim |
|---|---:|---:|---:|
| biomd0000000235 | 0.143 | 0.363 | 2.53 |
| biomd0000000255 | 0.0949 | 0.0966 | 1.02 |
| biomd0000000469 | 0.184 | 0.0445 | 0.242 |
| biomd0000000470 | 0.152 | 0.043 | 0.284 |
| biomd0000000471 | 0.13 | 0.0258 | 0.198 |
| biomd0000000472 | 0.112 | 0.0254 | 0.228 |
| biomd0000000473 | 0.131 | 0.028 | 0.213 |
| biomd0000000496 | 0.149 | 0.0793 | 0.531 |
| biomd0000000497 | 0.168 | 0.14 | 0.83 |

RoadRunner is doing real work in these comparisons. Its trajectories on
BIOMD0000000469 and BIOMD0000000471 agree with both COPASI and AMICI to at most
2.9e-12 maximum absolute difference over all 1001 rows and every compared
species. Repeated `resetAll()` + `simulate()` calls reproduce; a no-reset call
continues from the live state; and changing the output grid changes the rows
returned.

## High-LU-fill BNGL networks: this is where dense LAPACK earns its place

The `bngl-ode` corpus has the models the fill router was written for. The
seven high-fill members below have 257–1281 species, Jacobian density
0.022–0.092, and estimated LU fill 0.17–0.36. On the LAPACK build the automatic
choice is fill-routed dense LAPACK; on the wheel the same automatic choice
remains KLU because no BLAS backend is linked. `models_n_smallest` is included
as a small dense control (10 species, density 0.56): it is outside the fill
router's size window and stays on the built-in dense path.

| model | species | Jacobian density | LU fill | default solver | default (s) | KLU (s) | built-in dense (s) | LAPACK dense (s) | default speedup vs KLU |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| bngl_models.my_models.ode.basal_receptor_signaling | 355 | 0.0623 | 0.363 | LAPACK-dense | 0.172 | 0.366 | 0.532 | 0.202 | 2.13 |
| rulehub.tutorials.nativetutorials.fceriviz.fceri_viz | 257 | 0.0918 | 0.352 | LAPACK-dense | 0.0772 | 0.197 | 0.188 | 0.0869 | 2.55 |
| bngl_models.my_models.ode.mtorc1_assembly_v3 | 330 | 0.046 | 0.264 | LAPACK-dense | 0.187 | 0.167 | 0.548 | 0.211 | 0.895 |
| bngl_models.my_models.ode.igf1r_model_v1 | 589 | 0.0217 | 0.176 | LAPACK-dense | 0.42 | 0.496 | 1.29 | 0.507 | 1.18 |
| rulehub.published.baruabcr2012.baruabcr_2012 | 1122 | 0.0249 | 0.233 | LAPACK-dense | 2.38 | 2.68 | 9.88 | 3.11 | 1.12 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | 0.0227 | 0.223 | LAPACK-dense | 4.55 | 14.4 | 28.8 | 5.7 | 3.16 |
| bngl_models.my_models.ode.models_n | 624 | 0.0233 | 0.232 | LAPACK-dense | 0.437 | 0.715 | 2.05 | 0.6 | 1.64 |
| bngl_models.my_models.ode.models_n_smallest | 10 | 0.56 | 0.66 | dense | 0.00166 | 0.00157 | 0.00158 | 0.00162 | 0.949 |

The factorization counters show the two LAPACK paths directly. On the high-fill
models the automatic route's BLAS factorization count equals its Jacobian
evaluation count (BLAS from the first factorization), while forced
`lapack_dense` has exactly five fewer (the adaptive gate). Both report
`linear_solver: LAPACK-dense`, so a coarse `same_as_default` flag can read true
even though the gate differs; the BLAS counts and the times are the meaningful
distinction.

This is where BLAS/LAPACK can earn its place, but the table is not a blanket
endorsement of the fill threshold. Automatic LAPACK is 1.1–3.2x faster than KLU
on six of the seven high-fill models, yet on `mtorc1_assembly_v3` KLU is about 10% faster
than automatic LAPACK despite an estimated fill of 0.264. The fill estimate is a
routing heuristic, not a proof of which factor will win; a high-fill model still
benefits from a direct KLU-vs-LAPACK measurement. Forced built-in dense is not a
substitute for the optimized factor on the large models, and forced adaptive
`lapack_dense` is not identical to the automatic fill route: the automatic route
takes BLAS from the first factorization, while the forced variant pays the
first-five-factor built-in gate and is usually slower.

The same E5 node type also has the wheel's published settings rows. That permits
a direct, explicitly cross-build comparison: on the high-fill models wheel auto
is KLU and benchmark-build auto is fill-routed LAPACK; the small dense control
is built-in dense on both builds.

| model | wheel auto (s) | LAPACK-build auto (s) | wheel / LAPACK-build |
|---|---:|---:|---:|
| bngl_models.my_models.ode.basal_receptor_signaling | 0.366 | 0.172 | 2.12 |
| rulehub.tutorials.nativetutorials.fceriviz.fceri_viz | 0.193 | 0.0772 | 2.5 |
| bngl_models.my_models.ode.mtorc1_assembly_v3 | 0.171 | 0.187 | 0.915 |
| bngl_models.my_models.ode.igf1r_model_v1 | 0.487 | 0.42 | 1.16 |
| rulehub.published.baruabcr2012.baruabcr_2012 | 2.69 | 2.38 | 1.13 |
| rulehub.published.fcerifyn.fceri_fyn | 14.4 | 4.55 | 3.16 |
| bngl_models.my_models.ode.models_n | 0.705 | 0.437 | 1.61 |
| bngl_models.my_models.ode.models_n_smallest | 0.00145 | 0.00166 | 0.875 |

## Routing recommendation

1. **Keep automatic routing as the default.** It reaches the fill-routed LAPACK
   solver on a capable build and captures the large high-fill wins. Treat its
   fill threshold as a heuristic, not a guarantee: `mtorc1_assembly_v3` is a
   measured case where KLU remains faster.
2. **Use KLU for sparse, low-fill Jacobians.** On the nine large sparse
   BioModels it beats both dense alternatives, by 1.1–5.3x over built-in dense.
   Do not force LAPACK merely because a model is large.
3. **Use BLAS/LAPACK dense when measurement shows the factorization is the
   bottleneck.** The favorable regime is large N, a complete analytical
   Jacobian, and enough refactorizations to amortize a blocked `dgetrf` (the
   adaptive gate uses more than five), often with high LU fill. Compare against
   KLU on the model at hand rather than inferring the winner from N or density
   alone. Prefer the automatic fill route to forcing the adaptive variant: the
   latter spends its first five factorizations in the built-in LU.
4. **Keep the built-in dense LU for small, short, or sparse-structured dense
   solves.** Below 256 species, or with only a handful of factorizations, BLAS
   call overhead and the adaptive gate mean there is no reliable end-to-end win.
   The built-in solver's row shortcuts can also beat a full `dgetrf` where many
   rows are decoupled or zero-only, as BIOMD0000000235 and BIOMD0000000255 show.
5. **Do not read the `rr-sbml` output-size gap as a solver-routing result.**
   Fix the output path first (lanl/bngsim#2164, lanl/bngsim-benchmarks#170),
   then re-measure the large sparse models.

## Data

- `published/sweeps/settings-ode-sbml/bngsim-0.19.0-1e6b59e88440/` — targeted
  sparse-BioModel settings rows (partial pilot).
- `published/sweeps/settings-ode-net/bngsim-0.19.0-1e6b59e88440/` — targeted
  high-fill BNGL settings rows (partial pilot).
- `published/sweeps/rr-sbml/bngsim-0.19.0-1e6b59e88440/` — targeted large
  BioModel BNGsim-vs-RoadRunner rows (partial pilot).
- lanl/bngsim-benchmarks#167 — LAPACK evaluation and provisioning.
- lanl/bngsim-benchmarks#170 — adopt output-selective runs and explain the
  remaining output-grid cost.
- lanl/bngsim#2331 — ship a LAPACK backend in the official wheels.
- lanl/bngsim#2164 — output recording fix and the benchmark evidence for it.
