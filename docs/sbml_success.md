# SBML processing success

The BNG3 sweep deliberately feeds BNG3 the **same `.net` BNG2/BNGsim derived from
an SBML model**, so it measures solver agreement, not BNG3's own SBML reader.
This study asks the separate question: how often can each simulator that accepts
SBML actually process it, and where do their simulations agree?

It is part of the test suite: `tests/test_sbml_success.py`, with the
implementation in `src/bench/sbml_success.py`. The fast tests check the
accounting. The real study is integration-marked.

## What is measured

**Conversion to `.net` (every corpus model).**

- BNGsim: `bngsim.convert.sbml_to_bngl(strict=True)`, then BNG2.pl
  `generate_network`.
- BNG3: `bionetgen.from_sbml`, `generate_network()`, and `write_net`.

A converter succeeds when it writes a `.net`. This is attempted for every model,
including one with no state species, and the success rate's denominator is the
whole corpus.

**Native SBML simulation (every corpus model).**

Conversion is not simulation. A model whose SBML cannot be written as a `.net`
can still be simulated by an SBML reader, so every simulator is also run on the
original SBML through its own path:

- BNGsim: `Model.from_sbml`;
- BNG3: `from_sbml` and its native ODE backend (not its optional BNGsim
  backend, and not the BNG2-derived `.net` used by `bngsim-bng3-sbml`);
- libRoadRunner, AMICI and COPASI: their SBML readers.

Each simulator is attempted independently on every model, with the model's own
protocol. A simulator that cannot load or finish a model is a failure for that
simulator, never a reason to remove the model from another simulator's
denominator. A model with no state species has nothing to compare, so it is
**not applicable**, reported apart rather than as a failure for every simulator;
the success-rate denominator is the models with a state species.

**Agreement.** A pair is compared only where both simulators succeeded. A
libRoadRunner failure therefore does not change BNGsim–BNG3 agreement, and a
BNG3 conversion failure does not count as a BNGsim–libRoadRunner disagreement.
The report also gives the subset where all five simulators succeeded and every
pair agreed.

## Running it

The integration test is opt-in (`SBML_SUCCESS_RUN=1`) because a real corpus run
can take a long time, mostly in AMICI. To run the whole BioModels corpus and
keep the report:

```sh
SBML_SUCCESS_RUN=1 SBML_SUCCESS_FULL=1 SBML_SUCCESS_WORKERS=8 \
SBML_SUCCESS_OUT=reports/sbml-success \
  pixi run pytest tests/test_sbml_success.py -m integration -s
```

Without `SBML_SUCCESS_FULL=1`, a four-model sample spread evenly over model size
is used.

Useful environment variables:

| variable | meaning |
|---|---|
| `SBML_SUCCESS_FULL=1` | every model of `sweeps/corpora/biomodels.json` (default: the sample) |
| `SBML_SUCCESS_SAMPLE=N` | a different sample size, spread evenly over model size |
| `SBML_SUCCESS_WORKERS=N` | models in parallel, each engine still isolated |
| `SBML_SUCCESS_BUDGET=seconds` | per-conversion/simulation wall budget (default 300) |
| `SBML_SUCCESS_CACHE=DIR` | model cache (default `.cache`) |
| `SBML_SUCCESS_OUT=DIR` | write `summary.md` and `records.json` there |

It needs the pinned BioNetGen (`BNGPATH`, from `bench fetch-bionetgen`), BNG3,
and the corpus model cache (`bench sweep fetch`). AMICI builds use the same
compiled-model store as the sweeps (`<cache>/amici-builds`, or
`$BENCH_AMICI_BUILDS`), so a re-run with the same cache imports them instead of
compiling again. `summary.md` holds the
per-simulator success rates and pairwise agreement table; `records.json` holds
every model's conversion, simulation and agreement record.

A model's common-protocol flag (state species, no events, no delayed output, no
step cap, no reduced-model setting) is recorded too, so a like-for-like subset
can be analyzed without changing the all-model success rates.

The rates are descriptive, not pass/fail thresholds: the test asserts that every
model and engine is accounted for, not that an external simulator handles a
particular SBML construct. That keeps a COPASI or AMICI failure from becoming a
harness failure while still recording it.

## Reference full-corpus result

Run on 2026-12-15 with the repository's pinned engines, a 300 s per-attempt
budget, on all 992 BioModels entries. AMICI's plain trajectories came from the
existing 0.20.0 sweep where it stored them, with direct plain-ODE retries for
the models it did not; BNGsim, BNG3 and COPASI were run directly, and
libRoadRunner's stored plain trajectories were used.

**Conversion to `.net`** (all 992 models; this is not a simulation result):

| converter | succeeded | rate |
|---|---:|---:|
| BNGsim (`sbml_to_bngl` + BNG2.pl) | 854 / 992 | 86.1% |
| BNG3 (`from_sbml` + `write_net`) | 757 / 992 | 76.3% |

The `.net` format cannot express every SBML construct. A conversion failure is
not a simulation failure: the same model can still be read natively.

**Native SBML simulation** (the 966 models with a state species; 26 have none
and are not applicable):

| simulator | succeeded | rate |
|---|---:|---:|
| BNGsim | 959 / 966 | 99.3% |
| BNG3 | 917 / 966 | 94.9% |
| libRoadRunner | 954 / 966 | 98.8% |
| AMICI | 892 / 966 | 92.3% |
| COPASI | 957 / 966 | 99.1% |

BNGsim's seven failures are `fast="true"` reactions it cannot honor under ODE.
BNG3's native path is much more capable than its `.net` export: it simulates
917 models, while `write_net` succeeds on 757. That is why the study keeps
conversion and simulation separate.

Pairwise agreement is reported only where both simulators succeeded. In this
run, all five succeeded on 852 models and every pairwise comparison agreed on
674 of them (79.1%). The full per-model records and the pairwise table are
written by the test to `SBML_SUCCESS_OUT`.
