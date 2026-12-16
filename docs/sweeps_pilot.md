# Sweeps: pilot and cost

The sensitivity sweeps were named `amici-sbml`, `amici-net` and `amici-antimony`
when this pilot ran; they are now `amici-sens-*`. The names below use the current
spelling.

The pilot of bngsim 0.19.0 (build `a8bc81b4e217`), run on 2026-12-05 from this
repository's sweeps branch before it merged: 10 models of each sweep (`--sample 10`:
the smallest, the largest and evenly spaced size ranks between), correctness on one
28-core node (8 workers a sweep), timing on whole Intel Xeon E5-2650 v4 nodes
(`Intel(R) Xeon(R) CPU E5-2650 v4 @ 2.20GHz | x86_64 | Linux`), one timing job at a
time, on one pinned core. Its records predate the timing-check version the stored AMICI
builds brought (`sens`/`ode` REPRO_CHECK 3), so a release run times every model again.
It is a pilot: what it shows is that every sweep runs end to end and what the full
sweeps cost, not a result about BNGsim; the full sweeps' rows are what to read for that.

## Outcomes

| Sweep | Models | Outcomes | Timed (both agreed) | Solve-time ratio, geometric mean (95% CI) |
|---|---:|---|---:|---|
| `rr-sbml` | 10 | BAD_TEST 1, PASS 9 | 9 | other/bngsim 0.85 (0.56-1.30) |
| `rr-net` | 10 | PASS 10 | 10 | other/bngsim 1.28 (1.01-1.61) |
| `amici-sens-sbml` | 10 | BAD_TEST 4, PASS 5, REFERENCE_FAILED 1 | 5 | other/bngsim 4.71 (3.58-6.21); other_ode/bngsim_ode 7.04 (4.60-10.77) |
| `amici-sens-net` | 10 | PASS 8, REFERENCE_FAILED 2 | 8 | other/bngsim 2.45 (1.41-4.27); other_ode/bngsim_ode 3.86 (2.64-5.63) |
| `rm-nfsim` | 10 | PASS 9, TIMEOUT 1 | 9 | nf_reject/nf_exact 1.00 (0.67-1.50); nfsim/nf_exact 10.98 (1.65-72.87); nfsim/nf_reject 10.93 (2.33-51.12)<br>own solve (start-up left out): nf_reject/nf_exact 0.69 (0.53-0.89); nfsim/nf_exact 0.91 (0.51-1.62); nfsim/nf_reject 1.32 (0.81-2.14) |

A ratio is the other engine's warm solve over BNGsim's, on the models where both
agreed (geometric mean, 95% CI); above 1, BNGsim is faster. For rm-nfsim the first line
compares wall times per trajectory, which hold standalone NFsim's start-up (a fresh
BNG2.pl process per trajectory), the second each engine's own account of its solve.

What the non-PASS rows are -- none is a wrong answer of BNGsim's:

- `rr-sbml` BIOMD0000000020: BAD_TEST, the SBML holds no species.
- `amici-sens-sbml` BIOMD0000000020: BAD_TEST, as above. BIOMD0000000368: BAD_TEST, every one of
  its 8 species is set by a rate rule, and the sensitivity path compares only species no
  rule sets (the harness's limit; `rr-sbml` compares them and passes). BIOMD0000000794:
  BAD_TEST, its time course starts after 0 and it reads the clock, and the sensitivity
  path starts every course at 0 (the harness's limit; `rr-sbml` passes). BIOMD0000000470
  (786 species): BAD_TEST, both failed: BNGsim's compiled forward-sensitivity
  right-hand side for its 2797 parameters (87.5 MB of C) did not compile within
  bngsim's 600 s code-generation limit, and AMICI refuses the model ("features that are
  currently not supported by the AMICI SBML importer"). BIOMD0000000572 (112
  parameters): REFERENCE_FAILED, AMICI's forward-sensitivity solve stops with status -1
  (too much work) at rtol 1e-9 and atol 1e-12, which BNGsim solved. That was our
  harness's: it left AMICI on its default budget of 10,000 steps for the whole run,
  where the model's SED-ML allows 10,000 per output interval. Given the SED-ML's count
  over its 1000 intervals (as the harness now gives it), AMICI finishes in 15,095 steps
  and the row passes (sensitivities to 3.8e-6; re-run 2026-12-06).
- `amici-sens-net` rassosgdp_v3_copy_fit11: REFERENCE_FAILED, AMICI status -1 (too much work)
  where BNGsim took 1659 steps: AMICI's own default budget of 10,000 steps for the whole
  run, which a `.net` protocol leaves it (given 1,000,000, AMICI finishes in 10,173 steps
  and agrees with BNGsim to 1.7e-8). fceri_fyn (1281 species, 27 parameters): REFERENCE_FAILED,
  AMICI's code generation and compile did not finish within 20 minutes; BNGsim's cold
  forward-sensitivity run took 287 s.
- `rm-nfsim` mtorc1_assembly_v3b: TIMEOUT, BNGsim's `nf_exact` did not draw its 100
  trajectories within 20 minutes (`nf_reject` did): a cost finding for BNGsim's RuleMonkey.

No sampled model gave a DIFF, so no arbitration ran in the pilot; the unit tests run
each sweep's arbitration and refutation on synthetic results.

What the pilot shows about cost, for the full sweeps to measure properly:

- BNGsim's pre-sim on SBML is mostly the derivation of its analytical Jacobian: 1.3-2.6 s
  on models of 4 to 45 species, where libRoadRunner loads them in 0.1-0.4 s; on
  BIOMD0000000470 a 52 s C compile and 6.7 s of Jacobian. On a `.net` BNGsim loads in
  milliseconds, and libRoadRunner's SBML load takes 0.1-0.5 s (233 s on fceri_fyn,
  against BNGsim's 87 s compile; warm, BNGsim 15.5 s and libRoadRunner 31.4 s).
- AMICI's code generation and compile took 29-40 s on every small model. The store of
  compiled AMICI models now reuses it: a second correctness job of BIOMD0000000553 took
  3 s instead of 23 s, and a release run's timing jobs import the build their
  correctness jobs made.
- Standalone NFsim's wall time per trajectory is mostly BNG2.pl's start-up (0.53 s a
  trajectory on dn2015b's Michaelis-Menten model, of which NFsim reports 0.002 s of
  simulation), so the own-solve ratios are the ones that compare the solvers: on the
  sample, `nf_reject` 0.69 of `nf_exact`'s time and NFsim 1.32 of `nf_reject`'s.
- rm-nfsim's timing is the costliest per model: three engines, at least five rounds of
  five trajectories each, and the slow models take seconds a trajectory (model_zap's
  and e6's timing jobs took 21 and 19 minutes).

## Per model

**`rr-sbml`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other |
|---|---:|---|---|---|
| biomd0000000020 |  | BAD_TEST |  |  |
| biomd0000000553 | 3 | PASS | 0.0464 / 0.00152 | 0.118 / 0.00308 |
| biomd0000000317 | 4 | PASS | 1.37 / 0.00454 | 0.14 / 0.00426 |
| biomd0000000921 | 5 | PASS | 0.0732 / 0.00446 | 0.128 / 0.00403 |
| biomd0000000368 | 8 | PASS | 0.0454 / 0.00183 | 0.095 / 0.0034 |
| biomd0000000263 | 11 | PASS | 2.58 / 0.0024 | 0.202 / 0.00326 |
| biomd0000000794 | 17 | PASS | 0.189 / 0.00958 | 0.284 / 0.00628 |
| biomd0000000572 | 26 | PASS | 0.192 / 0.0383 | 0.296 / 0.0222 |
| biomd0000000640 | 45 | PASS | 1.71 / 0.011 | 0.371 / 0.00565 |
| biomd0000000470 | 786 | PASS | 62.6 / 0.161 | 6.51 / 0.0461 |

**`rr-net`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other |
|---|---:|---|---|---|
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | PASS | 0.00233 / 0.00103 | 0.272 / 0.00263 |
| bngl_models.my_models.ode.localfunc_2 | 3 | PASS | 0.000803 / 0.000794 | 0.113 / 0.000946 |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | PASS | 0.000981 / 0.00171 | 0.145 / 0.00177 |
| bngl_models.my_models.ode.bp_dct | 6 | PASS | 0.00689 / 0.000823 | 0.104 / 0.00137 |
| bngl_models.my_models.ode.length | 8 | PASS | 0.000798 / 0.000457 | 0.146 / 0.000524 |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | PASS | 0.00181 / 0.00132 | 0.253 / 0.00147 |
| bngl_models.my_models.ode.eff_val_v4 | 15 | PASS | 0.00556 / 0.00226 | 0.237 / 0.00185 |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | PASS | 0.00229 / 0.00644 | 0.466 / 0.00494 |
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | PASS | 0.0321 / 0.0232 | 2.04 / 0.0312 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | PASS | 86.6 / 15.5 | 233 / 31.4 |

**`amici-sens-sbml`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other | bngsim_ode |
|---|---:|---|---|---|---|
| biomd0000000020 |  | BAD_TEST |  |  |  |
| biomd0000000553 | 3 | PASS | 1.8 / 0.00561 | 23.1 / 0.028 | 0.0295 / 0.00156 |
| biomd0000000317 | 4 | PASS | 1.92 / 0.0141 | 33.6 / 0.0485 | 0.0445 / 0.00387 |
| biomd0000000921 | 5 | PASS | 2.42 / 0.0409 | 25.3 / 0.161 | 0.047 / 0.00365 |
| biomd0000000368 | 8 | BAD_TEST |  |  |  |
| biomd0000000263 | 11 | PASS | 5.79 / 0.0223 | 39.1 / 0.174 | 0.0743 / 0.002 |
| biomd0000000794 | 17 | BAD_TEST |  |  |  |
| biomd0000000572 | 26 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1) |  |  |  |
| biomd0000000640 | 45 | PASS | 2.83 / 0.341 | 30.5 / 1.5 | 0.134 / 0.00846 |
| biomd0000000470 | 786 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |

**`amici-sens-net`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other | bngsim_ode |
|---|---:|---|---|---|---|
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | PASS | 2.07 / 0.00267 | 39.3 / 0.0288 | 0.00174 / 0.00117 |
| bngl_models.my_models.ode.localfunc_2 | 3 | PASS | 1.52 / 0.00163 | 29 / 0.005 | 0.00182 / 0.000458 |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | PASS | 1.52 / 0.0143 | 30.2 / 0.0392 | 0.00132 / 0.00166 |
| bngl_models.my_models.ode.bp_dct | 6 | PASS | 2.32 / 0.0295 | 32.1 / 0.0221 | 0.00377 / 0.000658 |
| bngl_models.my_models.ode.length | 8 | PASS | 1.4 / 0.000999 | 30 / 0.00413 | 0.00152 / 0.000443 |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | PASS | 2.26 / 0.0329 | 29.4 / 0.0637 | 0.00367 / 0.0011 |
| bngl_models.my_models.ode.eff_val_v4 | 15 | PASS | 2.7 / 0.041 | 30.9 / 0.076 | 0.00658 / 0.00188 |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1) |  |  |  |
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | PASS | 17.5 / 1.27 | 37.8 / 1.63 | 0.0237 / 0.0245 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |

**`rm-nfsim`** (pre-sim s / warm solve s/trajectory; withheld where the two did not agree)

| model | species | finding | nf_exact | nf_reject | nfsim |
|---|---:|---|---|---|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 1.39 / 0.00298 | 1.32 / 0.00504 |  / 0.525 |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | PASS | 0.525 / 0.00174 | 0.525 / 0.00297 |  / 0.545 |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.532 / 1.39 | 0.537 / 0.62 |  / 0.784 |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |
| rulehub.published.modelzap.model_zap |  | PASS | 2.46 / 18.9 | 2.65 / 8.47 |  / 8.95 |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.587 / 12.7 | 0.602 / 11 |  / 9.71 |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.479 / 0.271 | 0.475 / 0.153 |  / 0.417 |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.479 / 0.00117 | 0.482 / 0.0026 |  / 0.538 |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.483 / 0.00755 | 0.485 / 0.00923 |  / 0.547 |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.427 / 0.104 | 0.427 / 0.141 |  / 0.418 |

## Cost of the full sweeps

`bench sweep cost --sample 10`: each job kind's measured wall time interpolated over
its corpus's size ranks and summed (the largest model counts once, not a hundred
times), with each job's worker start-up, over 36 correctness workers a node and one
timing job a node:

| sweep | corpus | measured corr/timing | corr s median (max) | timing s median (max) | corr CPU-h | corr node-h (36/node) | timing node-h (1/node) |
|---|---:|---:|---:|---:|---:|---:|---:|
| rr-sbml | 992 | 10/9 | 3 (76) | 4 (84) | 1.9 | 0.1 | 2.3 |
| rr-net | 585 | 10/10 | 3 (404) | 3 (942) | 4.2 | 0.1 | 9.3 |
| amici-sens-sbml | 992 | 10/5 | 27 (1592) | 41 (82) | 30.7 | 0.9 | 14.9 |
| amici-sens-net | 585 | 10/8 | 30 (1517) | 39 (125) | 19.0 | 0.5 | 9.4 |
| rm-nfsim | 227 | 10/9 | 21 (2179) | 80 (1239) | 29.7 | 0.8 | 25.3 |
| total | | | | | 85.5 | 2.4 | 61.2 |

The planning estimate of a launch (`tools/sweeps_run.py estimate`, the jobs' own
estimates, every timing job planned as if its correctness had passed), for comparison:

| sweep | kind | jobs | tasks | est node-h | longest task h | too long |
|---|---|---:|---:|---:|---:|---:|
| rr-sbml | correctness | 992 | 1 | 0.1 | 0.1 | 0 |
| rr-sbml | timing | 992 | 2 | 9.83 | 5.83 | 0 |
| rr-net | correctness | 585 | 1 | 1.17 | 1.17 | 0 |
| rr-net | timing | 585 | 2 | 10.54 | 5.83 | 0 |
| amici-sens-sbml | correctness | 992 | 1 | 0.37 | 0.37 | 0 |
| amici-sens-sbml | timing | 992 | 6 | 31.34 | 5.83 | 0 |
| amici-sens-net | correctness | 585 | 1 | 3.55 | 3.55 | 0 |
| amici-sens-net | timing | 585 | 6 | 30.82 | 5.83 | 0 |
| rm-nfsim | correctness | 227 | 1 | 0.2 | 0.2 | 0 |
| rm-nfsim | timing | 227 | 2 | 11.02 | 5.83 | 0 |

Correctness is cheap: a few node-hours for the whole corpus, run anywhere. Timing
dominates, because each timing job has a node to itself: tens of node-hours, a few
hours of wall time on a partition of a dozen nodes of one CPU model. The interpolation
undercounts where the pilot could not time the largest models (a model whose engines
did not agree, or ran out of their budget, is not timed): the full timing of the
largest networks is the least certain part.

## The settings sweeps

The settings sweeps' pilot ran the same way: 10 models of each, bngsim 0.19.0, the same
timing node type. The per-setting lines below are the report as it was then: each
alternative's geometric mean and the "fastest" counts include the models where the
alternative ran the default's own configuration ("ran as the default on N"), whose
ratio is noise around 1. The report now leaves those out (lanl/bngsim-benchmarks#105),
so a release run's numbers are not comparable with these where N is not 0. Every alternative of every setting agreed with the default's answer
on every sampled model where both ran: no setting changed an answer. The rows that are
not PASS are BNGsim's and the harness's: on BIOMD0000000470 (786 species, 2797
parameters) BNGsim's compiled forward-sensitivity right-hand side did not compile
within its 600 s limit under either corrector (EXCEPTION), and BIOMD0000000020, 368 and
794 are BAD_TEST for the reasons the AMICI sweep gives.

What it shows, on the sample: the compiled backends beat BNGsim's default on most models
below 256 species, where the default interprets (`cc` 0.75-0.76 of the default's warm
solve, `mir` 0.77-0.81; the default within 10% of the fastest on 2 of the 9 or 10 timed
models of each corpus), and on the one network above 256 species, fceri_fyn (1281
species), where the default compiles, the interpreter was 0.87 of the compiled default,
a forced dense solver 1.98 and finite differences 1.59. The linear solver's automatic
choice, the analytical Jacobian and the staggered corrector were the fastest or within
10% of it on 89-100% of the models; the simultaneous corrector was 0.90 of the staggered
one on fceri_fyn's 27-parameter sensitivity solve.

### settings-ode-sbml: BNGsim's ODE settings against its defaults on BioModels SBML

10 of 10 models have a correctness result: BAD_TEST 1, PASS 9.
Timed: 9.

#### backend

BNGsim's default against exprtk, cc, mir: timed on 9 models; it is the fastest on 0 and the fastest or within 10% of it on 2 (22%).
- `exprtk`: timed on 9; time over the default's, geometric mean 1.02 (95% CI 0.99-1.05); ran as the default on 8.
- `cc`: timed on 9; time over the default's, geometric mean 0.756 (95% CI 0.642-0.89); ran as the default on 1.
- `mir`: timed on 9; time over the default's, geometric mean 0.773 (95% CI 0.663-0.902).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000572 | 26 | cc | 0.495 |
| biomd0000000921 | 5 | cc | 0.539 |
| biomd0000000368 | 8 | cc | 0.656 |
| biomd0000000553 | 3 | cc | 0.778 |
| biomd0000000794 | 17 | cc | 0.779 |
| biomd0000000640 | 45 | mir | 0.864 |
| biomd0000000317 | 4 | mir | 0.9 |

#### linear_solver

BNGsim's default against dense, klu: timed on 9 models; it is the fastest on 2 and the fastest or within 10% of it on 8 (89%).
- `dense`: timed on 9; time over the default's, geometric mean 1.1 (95% CI 0.933-1.3); ran as the default on 8.
- `klu`: timed on 9; time over the default's, geometric mean 1.01 (95% CI 0.958-1.06); ran as the default on 1.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| biomd0000000640 | 45 | klu | 0.87 |

#### jacobian

BNGsim's default against fd: timed on 9 models; it is the fastest on 9 and the fastest or within 10% of it on 9 (100%).
- `fd`: timed on 9; time over the default's, geometric mean 1.14 (95% CI 1.03-1.25).

#### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

### settings-ode-net: BNGsim's ODE settings against its defaults on BNG .net networks

10 of 10 models have a correctness result: PASS 10.
Timed: 10.

#### backend

BNGsim's default against exprtk, cc, mir: timed on 10 models; it is the fastest on 0 and the fastest or within 10% of it on 2 (20%).
- `exprtk`: timed on 10; time over the default's, geometric mean 0.964 (95% CI 0.939-0.99); ran as the default on 9.
- `cc`: timed on 10; time over the default's, geometric mean 0.746 (95% CI 0.645-0.862); ran as the default on 1.
- `mir`: timed on 10; time over the default's, geometric mean 0.807 (95% CI 0.713-0.914).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | cc | 0.513 |
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | cc | 0.569 |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | cc | 0.612 |
| bngl_models.my_models.ode.eff_val_v4 | 15 | cc | 0.66 |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | cc | 0.756 |
| bngl_models.my_models.ode.bp_dct | 6 | cc | 0.767 |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | cc | 0.87 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | exprtk | 0.87 |

#### linear_solver

BNGsim's default against dense, klu: timed on 10 models; it is the fastest on 4 and the fastest or within 10% of it on 9 (90%).
- `dense`: timed on 10; time over the default's, geometric mean 1.09 (95% CI 0.955-1.25); ran as the default on 9.
- `klu`: timed on 10; time over the default's, geometric mean 1.04 (95% CI 0.932-1.16); ran as the default on 1.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| bngl_models.my_models.ode.eff_val_v4 | 15 | klu | 0.895 |

#### jacobian

BNGsim's default against fd: timed on 10 models; it is the fastest on 7 and the fastest or within 10% of it on 10 (100%).
- `fd`: timed on 10; time over the default's, geometric mean 1.15 (95% CI 0.991-1.33).

#### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

### settings-sens-sbml: BNGsim's sensitivity corrector against its default on BioModels SBML

10 of 10 models have a correctness result: BAD_TEST 3, EXCEPTION 1, PASS 6.
Timed: 6.

#### sensitivity_corrector

BNGsim's default against simultaneous: timed on 6 models; it is the fastest on 4 and the fastest or within 10% of it on 6 (100%).
- `simultaneous`: timed on 6; time over the default's, geometric mean 1.03 (95% CI 0.953-1.12); failed on 1.

### settings-sens-net: BNGsim's sensitivity corrector against its default on BNG .net networks

10 of 10 models have a correctness result: PASS 10.
Timed: 10.

#### sensitivity_corrector

BNGsim's default against simultaneous: timed on 10 models; it is the fastest on 5 and the fastest or within 10% of it on 9 (90%).
- `simultaneous`: timed on 10; time over the default's, geometric mean 1.03 (95% CI 0.969-1.09).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulehub.published.fcerifyn.fceri_fyn | 1281 | simultaneous | 0.902 |

Cost of the full settings sweeps, measured as above (`bench sweep cost --sample 10`):

| sweep | corpus | measured corr/timing | corr s median (max) | timing s median (max) | corr CPU-h | corr node-h (36/node) | timing node-h (1/node) |
|---|---:|---:|---:|---:|---:|---:|---:|
| settings-ode-sbml | 992 | 10/9 | 6 (155) | 5 (166) | 3.9 | 0.1 | 3.8 |
| settings-ode-net | 585 | 10/10 | 4 (250) | 3 (1048) | 3.4 | 0.1 | 10.6 |
| settings-sens-sbml | 992 | 10/6 | 4 (1358) | 6 (164) | 23.0 | 0.6 | 9.3 |
| settings-sens-net | 585 | 10/10 | 5 (339) | 6 (898) | 4.1 | 0.1 | 10.5 |
| total | | | | | 34.4 | 1.0 | 34.2 |

The planning estimate (`tools/sweeps_run.py estimate`):

| sweep | kind | jobs | tasks | est node-h | longest task h | too long |
|---|---|---:|---:|---:|---:|---:|
| settings-ode-sbml | correctness | 992 | 1 | 0.34 | 0.34 | 0 |
| settings-ode-sbml | timing | 992 | 5 | 28.12 | 5.83 | 0 |
| settings-ode-net | correctness | 585 | 1 | 5.19 | 5.19 | 0 |
| settings-ode-net | timing | 583 | 7 | 37.84 | 5.83 | 2 |
| settings-sens-sbml | correctness | 992 | 1 | 0.31 | 0.31 | 0 |
| settings-sens-sbml | timing | 992 | 5 | 25.46 | 5.82 | 0 |
| settings-sens-net | correctness | 585 | 1 | 4.61 | 4.61 | 0 |
| settings-sens-net | timing | 583 | 6 | 33.9 | 5.83 | 2 |

## The structure sweeps

Each corpus model's structure, computed once (`--sample 10` of each corpus; one 28-core
node, 8 workers). Every job took seconds (fceri_fyn's 1281-species eigenvalues, the
largest, 30 s); BIOMD0000000020, with no species, is BAD_TEST. The spread over the
sample, for a sense of the fields:

### structure-biomodels: Each biomodels model's structure (size, Jacobian sparsity, conservation laws, stiffness at t0)

9 of 10 models measured.
- species: median 11 (5-95%: 3.8-490; 9 models)
- reactions: median 13 (5-95%: 5.2-302; 9 models)
- jacobian_nnz: median 29 (5-95%: 5.6-4.99e+03; 9 models)
- jacobian_density: median 0.315 (5-95%: 0.033-0.538; 9 models)
- lu_fill_estimate: median 0.36 (5-95%: 0.0516-0.741; 9 models)
- conservation_laws: median 2 (5-95%: 0-9.8; 9 models)
- stiffness_span: median 2.49e+03 (5-95%: 7.93-8.82e+06; 9 models)
- stiffness_ratio: median 8.51e+05 (5-95%: 1-7.62e+08; 9 models)

### structure-bngl-ode: Each bngl-ode model's structure (size, Jacobian sparsity, conservation laws, stiffness at t0)

10 of 10 models measured.
- species: median 9 (5-95%: 1.9-734; 10 models)
- reactions: median 10 (5-95%: 1.45-8.58e+03; 10 models)
- jacobian_nnz: median 30 (5-95%: 1.8-2.19e+04; 10 models)
- jacobian_density: median 0.382 (5-95%: 0.0102-0.824; 10 models)
- lu_fill_estimate: median 0.509 (5-95%: 0.204-0.944; 10 models)
- conservation_laws: median 4 (5-95%: 0.45-6; 10 models)
- stiffness_span: median 447 (5-95%: 0.225-3.46e+06; 10 models)
- stiffness_ratio: median 65.2 (5-95%: 5.2-7.99e+05; 9 models)

### structure-bngl-nf: Each bngl-nf model's structure (size, Jacobian sparsity, conservation laws, stiffness at t0)

10 of 10 models measured.
- species: median 2 (5-95%: 1.1-297; 3 models)
- reactions: median 4 (5-95%: 1.3-2.27e+03; 3 models)
- molecule_types: median 2 (5-95%: 1-6.55; 10 models)
- reaction_rules: median 4 (5-95%: 1.45-155; 10 models)
- seed_species: median 2 (5-95%: 1-6.65; 10 models)
- jacobian_nnz: median 4 (5-95%: 1.3-4.5e+03; 3 models)
- jacobian_density: median 1 (5-95%: 0.141-1; 3 models)
- lu_fill_estimate: median 1 (5-95%: 0.338-1; 3 models)
- conservation_laws: median 0 (5-95%: 0-3.6; 3 models)
- stiffness_span: median 1.78e+04 (5-95%: 1.79e+03-4e+05; 3 models)
- stiffness_ratio: median 1 (5-95%: 1-4.19e+05; 3 models)

Cost of the full structure sweeps (`bench sweep cost --sample 10`): 1.8 CPU-hours for
all 1804 models, a few minutes of one correctness node; no timing.

## The Antimony sweeps

`rr-antimony`, `amici-sens-antimony` and `structure-ssys` were piloted the same way, after
the others: 10 of ssys's 117 models each (`--sample 10`), bngsim 0.19.0, correctness on
one 28-core node (8 workers), timing on one whole Intel Xeon E5-2650 v4 node, one
timing job at a time, on one pinned core. Every ssys model is small (1 to 11
variables), so the sample spans the corpus.

| Sweep | Models | Outcomes | Timed (both agreed) | Solve-time ratio, geometric mean (95% CI) |
|---|---:|---|---:|---|
| `rr-antimony` | 10 | EXCEPTION 1, PASS 9 | 9 | other/bngsim 1.48 (1.29-1.68) |
| `amici-sens-antimony` | 10 | EXCEPTION 1, PASS 9 | 7 | other/bngsim 3.23 (2.59-4.03); other_ode/bngsim_ode 5.19 (4.15-6.50) |

For `amici-sens-antimony` the ratios are over the 7 models with a sensitivity set: 3 of the
sample have no parameter to differentiate (their numbers are written into the
equations, or set by an assignment rule) and are compared, and timed, on their
trajectories alone, BNGsim against AMICI. Over the corpus, 40 of the 117 have none.

The one non-PASS row is BNGsim's: m16_normal_dens integrates a variable named `t`, and
BNGsim 0.19.0 reports it as `_ant_t` (the renaming of a reserved word lanl/bngsim#2157
describes for `null`, `nan` and `time`), so the harness, which compares every engine by
SBML id, finds no BNGsim column for `t`: EXCEPTION in both sweeps. Eight of the 117
files have such a variable. The 51 files whose variables are undeclared (SBML
parameters with rate rules) ran with them declared species, as docs/sweeps.md §2
says; m01_exp_decay and s1987_e3_duffing are two of them, and pass.

What the pilot shows about cost: BNGsim's pre-sim is 0.04-0.11 s on most of these
models (libRoadRunner's 0.06-0.24 s), but about 0.9 s on three: on s1987_e3_duffing and
v1993_blue_sky, whose right-hand sides read the clock (`sin(c*time)`), it is the
derivation of the analytical Jacobian (0.92 and 0.83 s); on a2017_gompertz_recasting it
is the read itself (0.84 s, its Jacobian 0.08 s). Warm, BNGsim is faster on every
sampled model. AMICI's code generation and compile took 16-23 s a model (the store of compiled
models then serves the timing job), against BNGsim's 0.9-2.8 s to load and generate its
forward-sensitivity code.

**`rr-antimony`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other |
|---|---:|---|---|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 0.0362 / 0.00072 | 0.0956 / 0.0014 |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS | 0.917 / 0.000844 | 0.0647 / 0.00156 |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS | 0.958 / 0.00244 | 0.122 / 0.00304 |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 0.872 / 0.00217 | 0.132 / 0.0026 |
| ssys.test_models1.m18_goodwin | 3 | PASS | 0.0417 / 0.0013 | 0.137 / 0.00179 |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 0.0435 / 0.000803 | 0.119 / 0.00137 |
| ssys.test_models4.xiong2018 | 3 | PASS | 0.0435 / 0.00103 | 0.128 / 0.00176 |
| ssys.test_models4.de_young1992 | 4 | PASS | 0.0677 / 0.00166 | 0.139 / 0.00187 |
| ssys.test_models1.m23_mwc | 11 | PASS | 0.111 / 0.00144 | 0.238 / 0.00196 |

**`amici-sens-antimony`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other | bngsim_ode |
|---|---:|---|---|---|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 2.76 / 0.0017 | 16.2 / 0.00537 | 0.0181 / 0.000757 |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS | 0.919 / 0.00157 | 22.6 / 0.00667 |  |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS | 0.995 / 0.00259 | 20.4 / 0.00944 |  |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 1.2 / 0.00556 | 17.1 / 0.0147 | 0.0217 / 0.00223 |
| ssys.test_models1.m18_goodwin | 3 | PASS | 1.75 / 0.0118 | 17.1 / 0.0325 | 0.0186 / 0.00131 |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 1.35 / 0.00343 | 16.8 / 0.0158 | 0.0217 / 0.000824 |
| ssys.test_models4.xiong2018 | 3 | PASS | 1.42 / 0.00461 | 17.2 / 0.0208 | 0.018 / 0.00107 |
| ssys.test_models4.de_young1992 | 4 | PASS | 2.09 / 0.0141 | 20.7 / 0.0528 | 0.0489 / 0.00134 |
| ssys.test_models1.m23_mwc | 11 | PASS | 2.66 / 0.0202 | 20.2 / 0.0417 | 0.138 / 0.0013 |

`structure-ssys`: 10 of 10 measured, in 1-3 s each. Over the sample: species median 2.5
(5-95%: 1-7.85), Jacobian density median 0.76, conservation laws median 0, stiffness
span median 5.5 (5-95%: 0-142): small, dense, mostly non-stiff systems.

Cost of the full Antimony sweeps (`bench sweep cost --sample 10`, as above):

| sweep | corpus | measured corr/timing | corr s median (max) | timing s median (max) | corr CPU-h | corr node-h (36/node) | timing node-h (1/node) |
|---|---:|---:|---:|---:|---:|---:|---:|
| rr-antimony | 117 | 10/9 | 3 (3) | 3 (4) | 0.1 | 0.0 | 0.1 |
| amici-sens-antimony | 117 | 10/9 | 22 (26) | 8 (12) | 0.7 | 0.0 | 0.3 |
| structure-ssys | 117 | 10/0 | 2 (3) | | 0.1 | 0.0 | |
| total | | | | | 0.8 | 0.0 | 0.3 |

The planning estimate of a launch of the three (`tools/sweeps_run.py estimate`, timing
planned as if every correctness job had passed): correctness 0.1 node-hours (351 jobs,
one task each), timing 4.8 (rr-antimony 1.14, amici-sens-antimony 3.66), well above the
measured cost, as for the other sweeps.

## The sweeps against BioNetGen's own simulators

`bngsim-run_network`, `bngsim-run_network-ssa`, `bngsim-nfsim` and `structure-bngl-ssa`
were piloted the same way, after the others: 10 models of each (`--sample 10`), bngsim
0.19.0, BioNetGen 2.9.5 (NFsim 2.0.1), correctness on one 28-core node (8 workers),
timing on whole Intel Xeon E5-2650 v4 nodes, one timing job at a time, on one pinned
core. For the exact-SSA sweep a first sample of 10 was drawn from the `bngl-ode` part of
`bngl-ssa` before bng_parity's SSA track joined it, and also passed (10 of 10); the
table is the sample of the committed corpus.

| Sweep | Models | Outcomes | Timed (both agreed) | Solve-time ratio, geometric mean (95% CI) |
|---|---:|---|---:|---|
| `bngsim-run_network` | 10 | PASS 10 | 10 | other/bngsim 7.64 (5.21-11.22) |
| `bngsim-run_network-ssa` | 10 | PASS 10 | 10 | other/bngsim 9.96 (4.74-20.93) |
| `bngsim-nfsim` | 10 | PASS 10 | 10 | nfsim/nf_reject 8.51 (1.94-37.26)<br>own solve (start-up left out): nfsim/nf_reject 1.27 (0.79-2.02) |

A ratio is the other engine's time over BNGsim's warm solve on the models where both
agreed (geometric mean, 95% CI); above 1, BNGsim is faster. run_network and
standalone NFsim are a fresh process per solve or trajectory, so their time holds the
process's start-up and its read of the model: for `bngsim-nfsim` the first line
compares wall times per trajectory, which hold standalone NFsim's start-up (a fresh
BNG2.pl process per trajectory), the second each engine's own account of its solve.
These pilot timings of run_network also hold the read of its output and a launch from
the repository's `.cache` on network storage (about 0.5-5 ms and 1.8 ms a process);
the sweeps now time its process alone, launched from node-local scratch.
Every sampled model passed, so no arbitration ran; the unit tests run each sweep's
arbitration on synthetic results.

The pilot found one bug of the harness's, fixed before these timings: the ODE sweeps'
timing job tried its other engine in a directory it had not made, which run_network,
unlike an in-process engine, needs ("run_network produced no .cdat"), so the first
`bngsim-run_network` timings had BNGsim alone; and a row whose timing had only one
engine still counted. The trial now makes the directory, and a row counts only where
both engines of its headline ratio were timed.

What the pilot shows about cost:

- run_network is a fresh process per solve: on the small networks its warm solve is
  11-65 ms, much of it process start-up and the `.net` read, where BNGsim's is 0.8-24 ms,
  so the ratio there says as much about the process as about the integrator. On fceri_fyn (1281
  species, 15328 reactions) BNGsim's warm solve is 15.5 s against run_network's 52.1 s;
  BNGsim's pre-sim there is 87 s, its compile of the right-hand side (run_network has
  none, and its cold run took 49 s).
- Exact SSA: run_network's time per trajectory is 10-27 ms on the small networks (252 ms
  on v21's 1025 species), again mostly start-up; on p2011_branched_sc, 25 000 events a
  trajectory, the two take the same 24 ms. BNGsim's pre-sim is its propensity compile,
  1.8 s on issue_198_short and 0.1-0.3 s on three others.
- Network-free: NFsim's wall per trajectory is about 0.5 s of BNG2.pl start-up on the
  small models, so its own simulation time is the comparison of the solvers. By each
  engine's own account, `nf_reject` is faster on the three lightest models (at most
  2 ms a trajectory), even on two (model_zap, ft_multi_site_binding), and slower by
  18-38% on five: oscillator (0.58 s against NFsim's 0.46 s a trajectory),
  st_multi_2, ss_tlbr_rings, e6 (10.9 s against 9.2 s) and mtorc1_assembly_v3b (11.3 s
  against 8.2 s). That is a cost finding for BNGsim's embedded NFsim, which the full
  sweep measures over all 227.
- The correctness jobs are cheap except the heaviest network-free models
  (mtorc1_assembly_v3b 29 minutes: two engines' 100 trajectories at about 10 s each).

**`bngsim-run_network`** (pre-sim s / warm solve s; withheld where the two did not agree)

| model | species | finding | bngsim | other |
|---|---:|---|---|---|
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | PASS | 0.0023 / 0.00192 |  / 0.0192 |
| bngl_models.my_models.ode.localfunc_2 | 3 | PASS | 0.000792 / 0.000802 |  / 0.0115 |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | PASS | 0.000981 / 0.0032 |  / 0.0166 |
| bngl_models.my_models.ode.bp_dct | 6 | PASS | 0.00415 / 0.00133 |  / 0.0195 |
| bngl_models.my_models.ode.length | 8 | PASS | 0.000862 / 0.000786 |  / 0.0119 |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | PASS | 0.00179 / 0.00248 |  / 0.0259 |
| bngl_models.my_models.ode.eff_val_v4 | 15 | PASS | 0.00555 / 0.00424 |  / 0.034 |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | PASS | 0.00228 / 0.0119 |  / 0.0636 |
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | PASS | 0.0315 / 0.0236 |  / 0.0647 |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | PASS | 87.2 / 15.5 |  / 52.1 |

**`bngsim-run_network-ssa`** (pre-sim s / warm solve s/trajectory; withheld where the two did not agree)

| model | species | finding | bngsim | other |
|---|---:|---|---|---|
| bngl_library.dn2015b_michaelis_menten | 1 | PASS | 0.00356 / 0.000769 |  / 0.0118 |
| bngl_library.mangan2003_coherentffl_and | 2 | PASS | 0.00107 / 0.000471 |  / 0.0127 |
| bngl_models.my_models.ssa.v11 | 3 | PASS | 0.136 / 0.00506 |  / 0.0247 |
| bngl_library.p2011_branched_sc | 4 | PASS | 0.00147 / 0.0241 |  / 0.024 |
| bngl_models.my_models.ode.issue_198_short | 4 | PASS | 1.77 / 0.000452 |  / 0.00988 |
| rulehub.examples.signal-processing.spkalmanfilter.sp_kalman_filter | 6 | PASS | 0.00165 / 0.00137 |  / 0.0181 |
| rulehub.examples.biology.inflammasomeactivation.inflammasome-activation | 9 | PASS | 0.138 / 0.00104 |  / 0.0138 |
| bngl_models.my_models.ode.test_fixed_1 | 12 | PASS | 0.00118 / 0.00117 |  / 0.0152 |
| bngl_models.my_models.ode.test_continue_1 | 22 | PASS | 0.302 / 0.0138 |  / 0.0274 |
| rulemonkey.tests.models.nfsim_basicmodels.v21 | 1025 | PASS | 0.0293 / 0.00524 |  / 0.252 |

**`bngsim-nfsim`** (pre-sim s / warm solve s/trajectory; withheld where the two did not agree)

| model | species | finding | nf_reject | nfsim |
|---|---:|---|---|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 0.686 / 0.00471 |  / 0.496 |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | PASS | 0.52 / 0.0026 |  / 0.519 |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.469 / 0.595 |  / 0.779 |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | PASS | 1.99 / 11.3 |  / 8.66 |
| rulehub.published.modelzap.model_zap |  | PASS | 3.03 / 7.77 |  / 8.89 |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.603 / 10.9 |  / 9.66 |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.516 / 0.146 |  / 0.411 |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.462 / 0.00229 |  / 0.532 |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.454 / 0.0109 |  / 0.534 |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.46 / 0.142 |  / 0.415 |


`structure-bngl-ssa`: 10 of 10 measured, in 1-12 s each; the track's models (here
mangan2003, v11 and v21) are measured like the others.

Cost of the full sweeps (`bench sweep cost --sample 10`, as above):

| sweep | corpus | measured corr/timing | corr s median (max) | timing s median (max) | corr CPU-h | corr node-h (36/node) | timing node-h (1/node) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bngsim-run_network | 585 | 10/10 | 3 (176) | 4 (643) | 2.1 | 0.1 | 6.5 |
| bngsim-run_network-ssa | 425 | 10/10 | 12 (49) | 40 (123) | 2.5 | 0.1 | 6.9 |
| bngsim-nfsim | 227 | 10/10 | 31 (1722) | 64 (697) | 22.1 | 0.6 | 16.7 |
| structure-bngl-ssa | 425 | 10/0 | 3 (12) | | 0.4 | 0.0 | |
| total | | | | | 27.0 | 0.8 | 30.0 |

The planning estimate of a launch of the four (`tools/sweeps_run.py estimate`, timing
planned as if every correctness job had passed): correctness 2.0 node-hours, timing 37.5
(bngsim-run_network 10.5, bngsim-run_network-ssa 16.0, bngsim-nfsim 11.0), above the
measured cost, as for the other sweeps.

## Launching the full sweeps

`tools/sweeps_run.py launch 0.19.0 --dry-run --test-only`, on a worktree of this branch
with the pilot's configs, wrote every submission and the chain script and submitted
nothing: all twelve sweeps' 8339 correctness jobs (the structure sweeps first) pack
into one array task of the correctness config, planned at 7.4 node-hours, which
`sbatch --test-only` accepted, as it did the chain job after it; the chain's timing
submission then had nothing to pack (no correctness had run), and `status` read the
dry run back. The planning estimates of every sweep (`tools/sweeps_run.py estimate`,
timing planned as if every correctness job had passed):

| sweep | kind | jobs | tasks | est node-h | longest task h | too long |
|---|---|---:|---:|---:|---:|---:|
| structure-biomodels | correctness | 992 | 1 | 0.04 | 0.04 | 0 |
| structure-biomodels | timing | 0 | 0 | 0 | 0 | 0 |
| structure-bngl-ode | correctness | 585 | 1 | 0.04 | 0.04 | 0 |
| structure-bngl-ode | timing | 0 | 0 | 0 | 0 | 0 |
| structure-bngl-nf | correctness | 227 | 1 | 0.01 | 0.01 | 0 |
| structure-bngl-nf | timing | 0 | 0 | 0 | 0 | 0 |
| rr-sbml | correctness | 992 | 1 | 0.1 | 0.1 | 0 |
| rr-sbml | timing | 992 | 2 | 9.83 | 5.83 | 0 |
| rr-net | correctness | 585 | 1 | 1.17 | 1.17 | 0 |
| rr-net | timing | 585 | 2 | 10.54 | 5.83 | 0 |
| amici-sens-sbml | correctness | 992 | 1 | 0.37 | 0.37 | 0 |
| amici-sens-sbml | timing | 992 | 6 | 31.34 | 5.83 | 0 |
| amici-sens-net | correctness | 585 | 1 | 3.55 | 3.55 | 0 |
| amici-sens-net | timing | 585 | 6 | 30.82 | 5.83 | 0 |
| rm-nfsim | correctness | 227 | 1 | 0.2 | 0.2 | 0 |
| rm-nfsim | timing | 227 | 2 | 11.02 | 5.83 | 0 |
| settings-ode-sbml | correctness | 992 | 1 | 0.34 | 0.34 | 0 |
| settings-ode-sbml | timing | 992 | 5 | 28.12 | 5.83 | 0 |
| settings-ode-net | correctness | 585 | 1 | 5.19 | 5.19 | 0 |
| settings-ode-net | timing | 583 | 7 | 37.84 | 5.83 | 2 |
| settings-sens-sbml | correctness | 992 | 1 | 0.31 | 0.31 | 0 |
| settings-sens-sbml | timing | 992 | 5 | 25.46 | 5.82 | 0 |
| settings-sens-net | correctness | 585 | 1 | 4.61 | 4.61 | 0 |
| settings-sens-net | timing | 583 | 6 | 33.9 | 5.83 | 2 |
| total | correctness | | | 15.9 | | |
| total | timing | | | 218.9 | | |

The jobs' own planning estimates are several times the pilot's measured cost
(correctness 15.9 node-hours planned against about 3.5 measured for all twelve sweeps;
timing 219 planned against about 95). A launch packs at the larger of a job's own
estimate and 1.25 times its newest measured wall time, so the packing stays
conservative; the measured wall times keep a job an earlier run saw run long from being
cut at its allocation's end.
