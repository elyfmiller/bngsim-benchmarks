# Standards conformance

Four conformance sets live outside the 10-member core suites. They are used
whole, as their maintainers publish them, and are not representative model
suites.

## SBML Test Suite semantic cases (`sbml-semantic`)

The SBML Test Suite is pinned at
`sbmlteam/sbml-test-suite@473e119dd57226c3a7a729d598f9007f06f781c3`
(`3.4.0-36-g473e119dd`, LGPL-2.1-or-later). The pinned tree has 1,823 numbered
case directories; 1,789 are in-scope `TimeCourse` cases and 34 are out of scope.
The upstream `SUITE_PIN.json` says 1,824, an off-by-one; the tree and both
runners use 1,823.

The harness is vendored from `lanl/bngsim` tag `v0.20.0` (the release the bench
environment pins), because bngsim's wheel does not ship `benchmarks/`:

- `fair.py` (upstream `run.py`) runs every engine through one shared grading
  kernel (`_grading.py`, `_engines.py`): identical tolerances, variable
  classification, resolution, amount/concentration conversion, comparison and
  denominator;
- `score.py` is the official-runner-equivalent score: the same
  `CompareResultSets` comparison and `ResultType` classification, with the
  unsupported-tag manifest pinned to `bngsim._sbml_unsupported`.

The vendored files keep their upstream names and are recorded in
`src/bench/standards/_vendor/VENDOR.json` (upstream path, commit and SHA-256 of
each). They use package-relative imports and write only to the bench's
cache/results directories.

### Conventions: the SBML Test Suite's and BNGsim's defaults

BNGsim is run twice, because it deliberately departs from the SBML Test Suite's
conventions in two places:

- **Suite conventions** (`bngsim`, the official-score subject). The
  `--sbml-test-suite` flag makes every case load with
  `bngsim.Model.from_sbml(..., sbml_test_suite=True)` whatever
  `BNGSIM_SBML_TEST_SUITE` says. The `avogadro` csymbol reads as the spec's
  6.02214179e23 instead of BNGsim's SI-exact 6.02214076e23 (cases 00960, 00961
  and 01323), and an empty `AlgebraicRule` is refused rather than treated as a
  no-op (case 01244), so the manifest's tag-level `AlgebraicRule` declaration is
  exact.
- **BNGsim defaults** (`bngsim_default`). The same engine with the flag off and
  `BNGSIM_SBML_TEST_SUITE=0`: the SI-exact constant, and an empty
  `AlgebraicRule` is a supported no-op. Its unsupported cases are classified
  from its own clean refusals, not the suite tag list, because that list cannot
  distinguish an empty rule from a non-empty one.

`bench standards run --engines all` runs both. The fair payload records
`bngsim_status`/`bngsim_default_status`, their errors and timings, the
`engine_conventions` map, and per-engine support. The official score is the
suite-conventions subject: the fair payload and `score_results.json` each record
`sbml_test_suite: true`; `record.json`, `score_results.json`'s `_meta` and the
published `manifest.json` record `conventions: sbml-test-suite`. `bench
standards publish` refuses results whose record and payloads disagree on the
conventions. `--no-bngsim-defaults` is available for a suite-mode-only run.

### Commands

```sh
bench standards list
bench standards fetch                 # sparse checkout of cases/semantic at the pin
bench standards run --engines all     # fair harness: BNGsim, RoadRunner, AMICI, COPASI
bench standards score                 # BNGsim's official-equivalent score + _meta
bench standards publish               # scrubbed snapshot under published/standards/
bench gather                          # reports/standards.{json,md} when records exist
```

`--engines` takes a comma list of `bngsim,rr,amici,copasi`, or `all`. The fair
runner grades every engine through the same kernel; the official-equivalent
score is BNGsim's alone, since the other engines have no official-runner wrapper
here. `conformance.csv` has one row per case with each engine's support, status,
error, max error and wall time beside BNGsim's official outcome. BNG3 is an
explicit probe only (`--engines bng3`), not part of `all`.

**BNG3 is not in the published all-engine run.** Its native reader (BNG3
3.0.0a1) was probed separately (issue #221), through the same grading kernel,
rather than through BNG2's derived `.net`. The adapter
(`src/bench/standards/bng3.py`, registered in memory so the pinned vendor files
stay byte-identical) passed the first 20 cases 20/20. A full probe did not hold
up: BNG3 reports some constructs as `Unsupported or lossy SBML construct(s)`,
and case 01592 (a stochastic, delayed-event case) did not finish in two
independent attempts, blocking the probe for minutes at that case. It is
therefore excluded rather than allowed to stall an unattended full-suite run. `--engines bng3` runs the probe adapter on
a selected case or shard (`--case`, `--quick`, `--shard`).

AMICI compiles a model per case, so a full all-engine run is sharded:

```sh
bench standards run --engines all --shard 1/4 --results results/shards/sbml-semantic-1
# ... shards 2/4, 3/4 and 4/4, in parallel, then:
bench standards merge --shards results/shards/sbml-semantic-{1,2,3,4} \
  --out results/standards/sbml-semantic
bench standards score --results results/standards/sbml-semantic
```

`--shard I/N` runs a deterministic 1-based slice of the case list (it cannot be
combined with `--quick`, `--case` or `--tag-prefix`). `merge` requires the shards
to be the same run and to cover all 1,823 cases; `--allow-partial` is for a
pilot. The merged payload and record are what one full run would have written.
A release run uses the same four shards in parallel, then merges, scores and
publishes them.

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

### Support is not pass/fail

The official database shows green/red only for the tests an engine declares it
supports. Counting a declared-unsupported case as a failure would make a cautious
engine look worse than one that attempts everything, so this track reports the
two apart:

- **Supported / unsupported** comes from each engine's public submission to the
  SBML Test Suite Database (the tags it declares unsupported), recorded in
  `support.py` with version, date and URL, plus any clean measured refusal
  (`cannot faithfully simulate`, `Unable to support`, ...). A crash or wrong
  answer is not reclassified as unsupported. BNGsim's installed runtime SSOT is
  recorded beside the declarations. BNGsim's defaults run is the exception: it
  uses only its own clean refusals, so an empty `AlgebraicRule` (supported
  no-op) is not hidden by the suite-mode tag declaration. BNG3 has no public
  submission, so its unsupported cases are its own clean refusals too.
- **Pass / fail** is measured here on the versions the bench runs, over the
  supported cases. `supported pass` is `pass / (pass + fail)`, the official
  table's metric.
- The hierarchical `comp` cases are outside the shared core table: the other
  three submissions do not cover `comp`, so including them would compare BNGsim's
  extra coverage against engines that never declared it. BNGsim's comp result is
  reported separately.

The support table's denominator is the pinned checkout's: 1,789 in-scope
`TimeCourse` cases, less 123 `comp` cases, gives 1,666 core cases. The official
database table uses 1,664 core cases (its 1,821-case suite, not this 1,823-case
checkout), and its submissions are different engine versions. The two are
reported separately; a count here need not equal a public submission's count.

`conformance.csv` gives each engine's `support` (`supported`, `unsupported` or
`comp`), status, error, max error and wall time per case, so the support split can
be audited case by case. `tag_support.csv` repeats the support/pass/fail
accounting for each suite tag and engine. The `bngsim_*` columns are the
suite-conventions run; `bngsim_default_*` is the same engine at its defaults.

A release run includes the set: `tools/release_run.py publish` checks the record
and its payloads against the frozen run and, on a compute node, runs `bench
standards fetch`, four parallel `bench standards run --engines all --shard i/4`
jobs, `bench standards merge` and `bench standards score` when they are missing
or stale, then publishes the snapshot with the suites.

### Measured result

On the pinned bngsim 0.20.0 build `ffa0ddc5ec43` and suite `473e119d`, run here
on 2026-12-20 as 16 case shards (BNGsim 0.20.0, libRoadRunner 2.12.0, AMICI
1.3.0, COPASI 4.49.313):

| engine | supported | unsupported | pass | fail | supported pass |
|---|---:|---:|---:|---:|---:|
| BNGsim (suite conventions) | 1466 | 200 | 1466 | 0 | 100.0% |
| BNGsim (defaults) | 1467 | 199 | 1464 | 3 | 99.8% |
| libRoadRunner | 1383 | 283 | 1380 | 3 | 99.8% |
| AMICI | 1195 | 471 | 1145 | 50 | 95.8% |
| COPASI | 1308 | 358 | 1270 | 38 | 97.1% |

These are measured on the versions the bench pins, not restatements of the
public submissions, which are older. AMICI's 471 unsupported cases are 379 from
its public tag declaration plus 92 clean refusals measured on 1.3.0; BNGsim's
defaults run has 199 clean refusals, not the suite-mode tag list. The remaining
AMICI and COPASI failures are attempted cases (wrong values, or a crash/load
failure), not unsupported ones.

The 123 hierarchical `comp` cases are reported apart: BNGsim passes 114 and
fails 0 in each mode; libRoadRunner passes 114, AMICI 106 and COPASI 114.

BNGsim's official-equivalent score is the suite-conventions run, unchanged from
the earlier snapshot: 1580 Match, 0 NoMatch, 0 CannotSolve, 243 Unsupported, 0
Error. Match/attempted is 1580/1580; Match over the 1,789 in-scope TimeCourse
cases is 88.3%. The defaults run differs in exactly four cases:

| case | BNGsim defaults | BNGsim suite conventions | why |
|---|---|---|---|
| 00960 | value_mismatch | pass | spec `avogadro` |
| 00961 | value_mismatch | pass | spec `avogadro` |
| 01323 | value_mismatch | pass | spec `avogadro` |
| 01244 | pass (supported empty rule) | load_fail (unsupported) | empty `AlgebraicRule` refused in suite mode |

The previous snapshot, bngsim 0.19.0 (`a8bc81b4e217`) at BNGsim's own defaults,
was 1577 Match, 3 NoMatch, 1 CannotSolve and 242 Unsupported (fair: 1578 pass,
3 value_mismatch).

## DSMTS stochastic cases (`dsmts`)

The 39 DSMTS-proper cases are the stochastic members of the SBML Test Suite's
`cases/stochastic` directory (Evans, Gillespie & Wilkinson 2008). The other 61
stochastic cases use the SBML `distrib` package and are not exact-SSA conformance
cases. The corpus is pinned at the same commit as the semantic suite and vendored
under `src/bench/standards/_vendor/dsmts/` with its per-file SHA-256 manifest and
LGPL licenses, so a run is hermetic. `bench standards dsmts fetch` also checks
out the pinned upstream tree and verifies every vendored byte against it.

The cases are generated into `problems/standards/dsmts_NNNNN.yaml` from the
pinned index/manifest by `tools/build_dsmts_specs.py`; a test regenerates them
and fails on any difference. Each spec carries the case's settings, Z/Y ranges,
published mean/sd CSVs and source hashes. They are `layer: standards` problems
with the `dsmts` capability, and their jobs are opt-in: `bench submit 'dsmts/'`
runs them, an ordinary `bench run` does not.

The verdict is the suite's own. For each variable and time point,

```
Z = sqrt(N) * (observed_mean - expected_mean) / expected_sd
Y = sqrt(N/2) * (observed_var / expected_var - 1)
```

with the case's `mean_range` and `sd_range`. A case passes with at most one Z and
one Y exceedance per variable; `strict_pass` requires none beyond those covered
by a recorded annotation. Cells with zero published SD are skipped. The generated specs use the suite's recommended
10,000 replicates and seed 1000. Two bngsim-documented annotations are carried:
`y_test_noise_dominates` (00003, a heavy-tailed extinction regime) and
`z_test_oracle_offset` (00033, an O(1/N) offset in the published mean). Their
exceedances are recorded but do not count against the case, as in bngsim's own
DSMTS harness.

Outcomes use the standard vocabulary: PASS, DIFF, UNSUPPORTED, BAD_TEST,
EXCEPTION and SKIP. Results are `results/dsmts/<case>/...`; `bench gather`
writes `reports/dsmts-correctness.json` and a summary table. `bench standards
dsmts publish` writes `published/standards/dsmts/<build>/` with
`conformance.csv`, `cases.json`, `record.json`, `manifest.json` and a README,
and adds the set to `published/index.json`.

### Commands

```sh
bench standards dsmts list
bench standards dsmts fetch                 # verify the pinned upstream corpus
bench submit 'dsmts/'                       # 39 opt-in correctness jobs
bench gather                                # reports/dsmts-correctness.json
bench standards dsmts publish               # scrubbed snapshot
```

A release run includes the set: `tools/release_run.py launch` (and `go`) submits the
`dsmts/` jobs with the suites' correctness arrays, and `tools/release_run.py publish`
writes this snapshot before it regenerates `published/index.json`. A run made before
DSMTS joined the release has no `standards` entry in `RUN.json`; its resume does not add
the jobs.

### Measured result

On bngsim 0.19.0 build `a8bc81b4e217`, suite `473e119d`, 10,000 replicates per
case at seed 1000:

| outcome | cases |
|---|---:|
| PASS | 39 |
| DIFF | 0 |
| UNSUPPORTED | 0 |
| BAD_TEST | 0 |
| EXCEPTION | 0 |
| SKIP | 0 |

38 of 39 also pass the strict check, which counts no exceedances beyond those
covered by a recorded annotation. Case `00039` has one Z exceedance, which the
suite's tolerant rule allows. Cases `00003` (three Y exceedances, heavy-tailed
extinction regime) and `00033` (28 Z exceedances, the published mean's O(1/N)
offset) pass through their recorded annotations, as in bngsim's own DSMTS
harness; the raw exceedances remain in `cases.json`.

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

A release run includes the set: `tools/release_run.py publish` checks the record
against the frozen bngsim/AMICI environment and, on a compute node, runs `bench
sens-conformance prepare` and `bench sens-conformance run` when the results are
missing or stale, then publishes the snapshot with the suites.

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

## Discontinuity cases (`discontinuity`)

bngsim's discontinuity suite, vendored at `lanl/bngsim` `v0.20.0`
(`ffa0ddc5ec437847fc1930d5a5e821580dc19a83`) under
`src/bench/_vendor/discontinuity/` with a SHA-256 for every file. It has 102
cases in 10 families: rate laws that switch on time or state, events, pulses,
clocks, sliding, coincident crossings, parked states, residual clocks and
sawtooths. 94 cases have a hand-written closed-form answer, six a hand-written
steady state, one is integrated branch by branch, and one has no answer and
owes a refusal. The suite's own code runs each point and judges it, so a point
means here what it means in bngsim.

The cases were written to catch bngsim's failures during its integrator refactor
(lanl/bngsim#1781), and bngsim's next integrator is being built against them.
The set was not written neutrally, and the published page says so.

### Points and engines

The set runs every time course on bngsim's default ODE engine: 15,326 points per
engine over parameter rows, tolerances from 1e-6 to 1e-12, output grids
(including samples exactly at a crossing) and sets of sensitivity columns. It
includes the 787 points per engine that bngsim's own nightly leaves out because
their outcome depends on the exact step sequence; each row records the reason.
The 42 steady-state points, the 40 diffrax-engine points and the suite's
compiled/interpreted twins are left out: the first two are not time courses
AMICI runs, and the twins test bngsim against itself. Nine cases have no ODE
time-course points and therefore no rows.

Both engines run each point at the case's own tolerances. bngsim runs as a user
runs it, with its default switch handling and compiled-code choice. AMICI is
built once per case and cached. Each run is classed by the suite's outcome and
by everything the engine said while it ran (Python warnings, log lines, and
bngsim's notices): `right`, `refused_as_owed`, `refused`,
`answered_where_none_exists`, `wrong_warned`, `wrong_silent`,
`solver_failure`, `crashed`, `timeout`, `cannot_express`, `reference_failed`
or `harness_error`. AMICI has no way to refuse a run, so on the 704 points per
engine where the case owes a refusal, an AMICI result is classed
`answered_where_none_exists`, in its own column rather than as `wrong_silent`.

### Commands

The 102 cases are generated into `problems/standards/discontinuity_<case>.yaml`
by `tools/build_discontinuity_specs.py`, so they are ordinary opt-in jobs:

```sh
python tools/build_discontinuity_specs.py   # regenerate after re-vendoring
bench discontinuity list
bench submit 'discontinuity/'               # 102 jobs; an ordinary bench run omits them
bench discontinuity summarize               # record.json from the rows
bench discontinuity publish                 # scrubbed snapshot
bench publish --index                       # list it on the results page
```

A job builds its case for AMICI, runs both engines, and writes the per-point
rows to `results/standards/discontinuity/rows/<engine>/<case>.jsonl`; its own
record is `results/discontinuity/<case>/bngsim-amici/default/correctness.json`.
`bench gather` reports one row per case. A job starts its case's rows over, so
a result always belongs to the job key that wrote it. AMICI builds have a
one-hour budget, except `many_switches_3000`, whose generated model needs four
hours; its job's timeout is eight hours.

`bench discontinuity publish` refuses a run whose job records are not all
current, whose rows do not cover the selected points, or which holds a harness
error. A named selection may leave a case out on both engines
(`--exclude-case`) or on one (`--skip case:engine`), which is how a case whose
AMICI build did not finish can still publish bngsim's judged points: bngsim is
scored against the suite's exact answer, not against AMICI, so it needs no AMICI
reference. The page names the selection and the reason. Publishing writes
`published/standards/discontinuity/<build>/` with `runs.csv` (one row per run,
including `warned_by`, the ratios to tolerance and bngsim's known-issue mark),
`record.json`, `amici_coverage.json`, `manifest.json` and a README with a class
table per engine and family. `bench publish --index` adds the set to the
standards section of `published/README.md` and `published/index.json`.

## Freshness and publishing

A standards record is current when the suite commit and case-file manifest, the
vendored harness commit, the bngsim build, the conventions and the selection all
match. `bench publish --index` renders the standards section of
`published/README.md` and the `standards` array of `published/index.json`.
Standards snapshots are not judged by the core suites' member/job staleness
rules.
