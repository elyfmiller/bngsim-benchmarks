# sbml-semantic

SBML Test Suite semantic cases (TimeCourse), in the suite's conventions. BNGsim 0.20.0 (ffa0ddc5ec43), suite 3.4.0-36-g473e119dd at `473e119dd572`.

This is a standards conformance artifact, not a core suite. The suite is used whole at its pinned commit; the per-case rows are in `conformance.csv`.

## Conventions: `sbml-test-suite`

BNGsim ran in its SBML Test Suite conventions mode (`sbml_test_suite=True`, the runners' `--sbml-test-suite`), not at its defaults. This is a deliberate non-default mode: every other track in this repository runs each engine at its own defaults, but this one tests conformance to the SBML specification, and the suite's expected values follow the spec's constants. In this mode the `avogadro` csymbol reads as the spec's 6.02214179e23 instead of BNGsim's default, the SI value 6.02214076e23 (cases 00960, 00961 and 01323), and an empty `AlgebraicRule` is refused, as the suite's tag-level `AlgebraicRule` declaration says (case 01244). Nothing else about the load or the run changes.

## Official-equivalent score

| outcome | cases |
|---|---:
| Match | 1580 |
| NoMatch | 0 |
| CannotSolve | 0 |
| Unsupported | 243 |
| Error | 0 |
| Unavailable | 0 |
| Skipped | 0 |

## Fair harness (shared grading)

| status | cases |
|---|---:
| load_fail | 176 |
| pass | 1580 |
| sim_fail | 33 |
| skipped | 34 |

Files: `sbml_test_suite_results.json` (fair), `score_results.json` (official-equivalent, with `_meta`), `record.json` (bench provenance/freshness), `conformance.csv`.

Re-run: `bench standards fetch && bench standards run && bench standards score && bench standards publish`.
