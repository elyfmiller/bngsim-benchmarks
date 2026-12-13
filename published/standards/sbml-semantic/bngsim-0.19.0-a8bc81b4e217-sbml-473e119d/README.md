# sbml-semantic

SBML Test Suite semantic cases (TimeCourse), bngsim's own conventions. BNGsim 0.19.0 (a8bc81b4e217), suite 3.4.0-36-g473e119dd at `473e119dd572`.

This is a standards conformance artifact, not a core suite. The suite is used whole at its pinned commit; the per-case rows are in `conformance.csv`. `bngsim` conventions (the pinned release's own SBML semantics), not the SBML Test Suite's post-0.19.0 conventions mode.

## Official-equivalent score

| outcome | cases |
|---|---:
| Match | 1577 |
| NoMatch | 3 |
| CannotSolve | 1 |
| Unsupported | 242 |
| Error | 0 |
| Unavailable | 0 |
| Skipped | 0 |

## Fair harness (shared grading)

| status | cases |
|---|---:
| load_fail | 175 |
| pass | 1578 |
| sim_fail | 33 |
| skipped | 34 |
| value_mismatch | 3 |

Files: `sbml_test_suite_results.json` (fair), `score_results.json` (official-equivalent, with `_meta`), `record.json` (bench provenance/freshness), `conformance.csv`.

Re-run: `bench standards fetch && bench standards run && bench standards score && bench standards publish`.
