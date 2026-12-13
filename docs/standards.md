# Standards conformance

Two conformance sets live outside the 10-member core suites. They are used whole,
as their maintainers publish them, and are not representative model suites.

## SBML Test Suite semantic cases (`sbml-semantic`)

The SBML Test Suite is pinned at
`sbmlteam/sbml-test-suite@473e119dd57226c3a7a729d598f9007f06f781c3`
(`3.4.0-36-g473e119dd`, LGPL-2.1-or-later). The pinned tree has 1,823 numbered
case directories; 1,789 are in-scope `TimeCourse` cases and 34 are out of scope.
The upstream `SUITE_PIN.json` says 1,824, an off-by-one; the tree and both
runners use 1,823.

The harness is vendored from `lanl/bngsim` tag `v0.19.0` (the release the bench
environment pins), because bngsim's wheel does not ship `benchmarks/`:

- `fair.py` (upstream `run.py`) runs every engine through one shared grading
  kernel (`_grading.py`, `_engines.py`): identical tolerances, variable
  classification, resolution, amount/concentration conversion, comparison and
  denominator;
- `score.py` is the official-runner-equivalent score: the same
  `CompareResultSets` comparison and `ResultType` classification, with the
  unsupported-tag manifest pinned to `bngsim._sbml_unsupported`.

The vendored files keep their upstream names and are recorded in
`src/bench/standards/_vendor/`. They use package-relative imports and write only
to the bench's cache/results directories.

### Commands

```sh
bench standards list
bench standards fetch                 # sparse checkout of cases/semantic at the pin
bench standards run                   # fair harness, BNGsim
bench standards score                 # official-equivalent score + _meta
bench standards publish               # scrubbed snapshot under published/standards/
bench gather                          # reports/standards.{json,md} when records exist
```

`bench standards fetch` writes a per-file SHA-256 manifest beside the checkout
(`.bench-manifest.json`); `run` and `score` recompute it and refuse a changed
corpus. `SBML_TEST_SUITE_DIR` may point at a checkout or its `cases/semantic`;
`--allow-unpinned` is for deliberate local experiments. `--effort`, `--quick`,
`--case` and `--tag-prefix` select subsets; a subset is recorded as such.

Results are `results/standards/sbml-semantic/`:

- `sbml_test_suite_results.json` (fair, per case);
- `score_results.json` (official-equivalent, with `_meta` for downstream
  consumers);
- `record.json` (bench provenance and freshness key).

Published snapshots are `published/standards/sbml-semantic/<build>/` with
`manifest.json`, `conformance.csv` (one row per case, both vocabularies),
`README.md`, and the scrubbed payloads. `published/index.json` gains a
`standards` array; the core `suites` array is unchanged.

### Measured result

On the pinned bngsim 0.19.0 build `a8bc81b4e217` and suite `473e119d`, run here
on 2026-12-13:

| fair status | cases | official outcome | cases |
|---|---:|---|---:|
| pass | 1578 | Match | 1577 |
| load_fail | 175 | NoMatch | 3 |
| sim_fail | 33 | CannotSolve | 1 |
| value_mismatch | 3 | Unsupported | 242 |
| harness_error | 0 | Error | 0 |

1,789 cases are in scope; 34 are out of scope. Official Match/attempted is
1577/1580 (99.8%); Match over in-scope TimeCourse is 1577/1789 (88.1%). The three
NoMatch cases are the suite's pre-2019 Avogadro constant against bngsim's
SI-exact default; `01244` is CannotSolve because `AlgebraicRule` is declared
unsupported. The fair harness passes `01244`. These are bngsim-conventions
results, not the post-0.19.0 SBML-Test-Suite conventions mode.

## AMICI sensitivity edge cases (`sens-conformance`)

Thirteen cases, in two blocks:

- six analytic oracles: hand-written `.net` files with a closed-form
  sensitivity (or a conservation-law invariant), scored against the truth;
- seven AMICI fixtures: the models AMICI's own regression suite uses for
  discontinuities, event sensitivities, a spline and a stiff DAE. The SBML is
  captured from the pinned AMICI's own importers, so BNGsim reads exactly the
  document AMICI compiles.

The fixture source is pinned separately from the engine:
`amici/testing/models.py` at `f9f0dfe35e1299145da0379797f565e71eed5e5d`,
sha256 `f2dee555…f1cd8`. `bench sens-conformance prepare` writes the oracle
nets/SBML and captures the fixture SBML into the cache with a manifest.

```sh
bench sens-conformance list
bench sens-conformance prepare
bench sens-conformance run                 # all 13, each engine in a forked child
bench sens-conformance run --kind oracle   # or fixture
bench sens-conformance publish
```

Each engine runs under a wall budget. AMICI runs first for a fixture and its
free-parameter list is authoritative; BNGsim gets the same list. Analytic
tensors are compared with the shared cross-engine metric (`xval`): a true
relative error over cells that clear a fraction of BNGsim's peak and the
solver-absolute-tolerance bar. Where a fixture disagrees, each engine's analytic
column is compared with a central finite difference of its own model; the
arbitration record says `agree`, `no_signal`, `dependence_lost`, `bngsim`,
`amici`, `models_differ`, `fd_inconclusive` or `inconclusive`, and never guesses.

Results are `results/standards/sens-conformance/`:
`oracle.json`, `fixtures.json`, `arbitration.json`, `tensors.npz` and
`record.json`. Published snapshots are
`published/standards/sens-conformance/<build>/` with `conformance.csv` and the
scrubbed records.

### Measured result

On bngsim 0.19.0 `a8bc81b4e217` and AMICI 1.2.0+bench.2 `f9f0dfe3`, run here on
2026-12-13 (one warm-up-free repetition, `rtol=atol=1e-8` for fixtures and
`1e-10` for oracles):

| block | PASS | other |
|---|---:|---|
| analytic oracles (6) | 6 | — |
| AMICI fixtures (7) | 6 | `robertson`: BNGsim `UNSUPPORTED` (an algebraic rule; bngsim has no DAE solver) |

All six oracles pass on both engines. In particular `ic_const_assignment` now
passes on AMICI 1.2.0; the older AMICI failure recorded in the paper is not
assumed. The six runnable fixtures agree within the `1e-3` gate
(`sens_max_relerr_signal` 8.0e-7 to 2.7e-4). No fixture required an arbitration
verdict against BNGsim.

## Freshness and publishing

A standards record is current when the suite commit and case-file manifest, the
vendored harness commit, the bngsim build, the conventions and the selection all
match. `bench publish --index` renders the standards section of
`published/README.md` and the `standards` array of `published/index.json`.
Standards snapshots are not judged by the core suites' member/job staleness
rules.
