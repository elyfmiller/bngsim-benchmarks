# Sweeps: pilot and cost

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
| `amici-sbml` | 10 | BAD_TEST 4, PASS 5, REFERENCE_FAILED 1 | 5 | other/bngsim 4.71 (3.58-6.21); other_ode/bngsim_ode 7.04 (4.60-10.77) |
| `amici-net` | 10 | PASS 8, REFERENCE_FAILED 2 | 8 | other/bngsim 2.45 (1.41-4.27); other_ode/bngsim_ode 3.86 (2.64-5.63) |
| `rm-nfsim` | 10 | PASS 9, TIMEOUT 1 | 9 | nf_reject/nf_exact 1.00 (0.67-1.50); nfsim/nf_exact 10.98 (1.65-72.87); nfsim/nf_reject 10.93 (2.33-51.12)<br>own solve (start-up left out): nf_reject/nf_exact 0.69 (0.53-0.89); nfsim/nf_exact 0.91 (0.51-1.62); nfsim/nf_reject 1.32 (0.81-2.14) |

A ratio is the other engine's warm solve over BNGsim's, on the models where both
agreed (geometric mean, 95% CI); above 1, BNGsim is faster. For rm-nfsim the first line
compares wall times per trajectory, which hold standalone NFsim's start-up (a fresh
BNG2.pl process per trajectory), the second each engine's own account of its solve.

What the non-PASS rows are -- none is a wrong answer of BNGsim's:

- `rr-sbml` BIOMD0000000020: BAD_TEST, the SBML holds no species.
- `amici-sbml` BIOMD0000000020: BAD_TEST, as above. BIOMD0000000368: BAD_TEST, every one of
  its 8 species is set by a rate rule, and the sensitivity path compares only species no
  rule sets (the harness's limit; `rr-sbml` compares them and passes). BIOMD0000000794:
  BAD_TEST, its time course starts after 0 and it reads the clock, and the sensitivity
  path starts every course at 0 (the harness's limit; `rr-sbml` passes). BIOMD0000000470
  (786 species): BAD_TEST, both failed: BNGsim's compiled forward-sensitivity
  right-hand side for its 2797 parameters (87.5 MB of C) did not compile within
  bngsim's 600 s code-generation limit, and AMICI refuses the model ("features that are
  currently not supported by the AMICI SBML importer"). BIOMD0000000572 (112
  parameters): REFERENCE_FAILED, AMICI's forward-sensitivity solve stops with status -1
  (too much work) at rtol 1e-9 and atol 1e-12, which BNGsim solved.
- `amici-net` rassosgdp_v3_copy_fit11: REFERENCE_FAILED, AMICI status -1 (too much work)
  where BNGsim took 1659 steps. fceri_fyn (1281 species, 27 parameters): REFERENCE_FAILED,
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

**`amici-sbml`** (pre-sim s / warm solve s; withheld where the two did not agree)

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

**`amici-net`** (pre-sim s / warm solve s; withheld where the two did not agree)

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
| amici-sbml | 992 | 10/5 | 27 (1592) | 41 (82) | 30.7 | 0.9 | 14.9 |
| amici-net | 585 | 10/8 | 30 (1517) | 39 (125) | 19.0 | 0.5 | 9.4 |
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
| amici-sbml | correctness | 992 | 1 | 0.37 | 0.37 | 0 |
| amici-sbml | timing | 992 | 6 | 31.34 | 5.83 | 0 |
| amici-net | correctness | 585 | 1 | 3.55 | 3.55 | 0 |
| amici-net | timing | 585 | 6 | 30.82 | 5.83 | 0 |
| rm-nfsim | correctness | 227 | 1 | 0.2 | 0.2 | 0 |
| rm-nfsim | timing | 227 | 2 | 11.02 | 5.83 | 0 |

Correctness is cheap: a few node-hours for the whole corpus, run anywhere. Timing
dominates, because each timing job has a node to itself: tens of node-hours, a few
hours of wall time on a partition of a dozen nodes of one CPU model. The interpolation
undercounts where the pilot could not time the largest models (a model whose engines
did not agree, or ran out of their budget, is not timed): the full timing of the
largest networks is the least certain part.
