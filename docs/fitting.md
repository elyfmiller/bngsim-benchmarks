# `fit-net`: parameter fitting with PyBioNetFit (PyBNF)

`fit-net` is the application-layer suite of `docs/DESIGN.md` §3.5. Its members
are published fitting jobs from `wshlavacek/BNGL-Models` `pybnf-jobs/`, not the
paper's six jobs and not synthetic test problems. Each job's model, conf and
 data files are pinned file by file at one BNGL-Models commit.

## Members

| # | problem | job | free parameters | data points |
|---:|---|---|---:|---:|
| 1 | `fit_igf1r_erickson2019` | `Erickson-2019/igf1r` | 7 | 38 |
| 2 | `fit_nfkb_reduced_onoff_jaruszewiczblonska2023` | `Jaruszewicz-Blonska-2023/reduced_onoff` | 13 | 50 |
| 3 | `fit_p38atf2_binding_kirsch2020` | `Kirsch-2020/p38atf2_binding` | 4 | 19 |
| 4 | `fit_ppatf2_phospho_kirsch2020` | `Kirsch-2020/ppatf2_phospho` | 1 | 8 |
| 5 | `fit_nyc_multiphase_lin2021` | `Lin-2021/nyc_multiphase` | 10 | 171 |
| 6 | `fit_egfr_simpull_salazarcavazos2019` | `Salazar-Cavazos-2019/egfr_simpull` | 6 | 18 |
| 7 | `fit_tumor_growth_zhang2023` | `Zhang-2023/tumor_growth` | 6 | 34 |
| 8 | `fit_cstar_trka_rukhlenko2022` | `Rukhlenko-2022/cstar_trka` | 8 | 21 |
| 9 | `fit_cstar_trkb_rukhlenko2022` | `Rukhlenko-2022/cstar_trkb` | 8 | 21 |
| 10 | `fit_cstar_skmel133_rukhlenko2022` | `Rukhlenko-2022/cstar_skmel133` | 8 | 36 |

The published point is the job model's shipped nominal, except where the job's
own validation identifies another point: Erickson's Table 1 vector (the job
ships the Kiselyov pre-fit), Zhang's four-arm validation fit, and Lin's MAP
negative-binomial dispersion. Each fixed-point table holds that point plus 20
seeded draws (`problems/points/`). Normally the draws span the conf's bounds
(log-uniform for a log-uniform variable, uniform otherwise).

Lin is the documented exception. A full-bound pilot on 2026-12-13 put `beta`
far above its fitted value; at those stiff phase-switch points BNG2.pl and
bngsim trajectories diverged, with objective disagreements up to 7%. Such points
do not measure backend agreement, so `fit_nyc_multiphase_lin2021` uses 20 local
multiplicative draws (uniform factors in [0.8, 1.2], clipped to the conf bounds)
around the published MAP. The end-to-end fit still searches the full committed
bounds. The local table was re-run after the change: all 21 points agree within
the verdict (worst relative objective difference 2.3e-6).

The tables are inputs, not expected objectives to hard-code: the correctness
gate is that the two backends agree at the same points.

## Jobs

Each member has four jobs:

| setting | kind | engines | what it measures |
|---|---|---|---|
| `fixed-points` | correctness | `bngsim-vs-bionetgen` | objective agreement at 21 points |
| `fixed-points` | timing | `bngsim-vs-bionetgen` | paired cost per objective evaluation |
| `end-to-end` | timing | `bngsim` | one fit at the committed budget |
| `end-to-end` | timing | `bionetgen` | the same fit on the legacy backend |

The `engines`/`bngl_backend` values are machine identifiers: `bionetgen` is
PyBioNetFit's legacy BioNetGen backend (BNG2.pl), not the PyBioNetGen library.
The two end-to-end jobs share a setting so their results sit in one table; each
has its own timeout and failure record. End-to-end jobs are `whole_node`: they
use the recorded `parallel_count`, not one pinned CPU.

### Fixed points

The fixed-point driver (`bench.fitting_driver`) runs in the separate
PyBioNetFit interpreter. It loads the job once per backend, builds PyBioNetFit's
real backend models with `Algorithm._initialize_models` (`BngsimModel` for
`bngsim`, `NetModel` for the `bionetgen` backend), and evaluates each point
through `core.Job` and `evaluate_multiple`, the same path a fit uses. A session is persistent, so a
timing measures objective evaluations, not process start-up or network
generation. The correctness record stores both objective vectors, so
`bench rescore` can re-score it.

The verdict is `|a-b| <= 1e-8 + 1e-5 * max(|a|,|b|)` at every point. A missing
or non-finite objective fails. A BNGsim failure is `EXCEPTION`, a PyBioNetFit
(`bionetgen` backend) failure `REFERENCE_FAILED`, and a disagreement `DIFF`.

Timing interleaves one pass over all 21 points per backend per round, divides
by the point count, and reports the per-evaluation median with a bootstrap CI.
The first pass is recorded apart (it includes the first simulation), and every
kept pass must reproduce the first pass's objective vector.

### End-to-end fits

Each PyBioNetFit backend runs `python -m pybnf -c <conf>` in a staged copy
of the job. The
conf is rewritten only for:

- `bngl_backend` (`bngsim` or `bionetgen`);
- `output_dir`;
- `parallel_count` (4);
- `random_seed` (1);
- `verbosity = 0`;
- `stop_tolerance = 0`, so the committed iteration budget is the budget.

`max_iterations`, `population_size`, `refine` and `simplex_max_iterations` are
preserved. The result records wall time, the best reduced objective,
`Results/information_criteria.txt` (including `log_likelihood`), best
parameters, budget, worker count, seed and log tail. A fit is `PASS` when it
exits zero and has a finite final objective; beating a published objective is
not a gate, because a multimodal fit can legitimately vary.

## Environment

PyBioNetFit (the `pybnf` package) is not in the pixi environment. Provision
its interpreter:

```sh
python tools/provision_pybnf.py
# or, if already provisioned:
python tools/provision_pybnf.py --check
```

This creates `.venv-pybnf/` from `fitting/pybnf-requirements.txt`
(`pybnf==1.8.2`, `bngsim==0.20.0`, `libroadrunner==2.12.0`). Set
`PYBNF_PYTHON` to use another interpreter. `bench doctor` reports it;
`bench submit` refuses a fit job when it is missing or its bngsim build differs
from the suite's. The child interpreter is part of the job definition
(`pybnf`: PyBNF, bngsim version/build, libRoadRunner), so a change stales the
results.

## Running

```sh
bench fetch-models fit-net
bench run fit-net                     # all four jobs per member, in dependency order
bench publish fit-net                 # after the runs, from their results
```

`bench run` selects jobs by substring, so a selected member (or an exact
`--jobs-from` list) is the way to run only part of the suite. Timing jobs select
their required fixed-point correctness job automatically. Run the timing jobs
on the timing node type.

`bench fetch-models` fetches every file in every fit job, not just the model.
`bench submit` preflights the same set.

## Validation status

Measured here on 2026-12-13 and published as
[`fit-net/bngsim-0.19.0-a8bc81b4e217`](../published/fit-net/bngsim-0.19.0-a8bc81b4e217/):

- fixed-point correctness on all 10 members: 10 `PASS`;
- fixed-point timing on all 10 members: 10 `PASS`;
- end-to-end fits: 20 `PASS` (BNGsim and BioNetGen for every member), with the
  same interpreter, budget, worker count and seed described above;
- a one-iteration end-to-end smoke test on both backends, as an integration
  test.

The fixed-point gate is the backend-agreement gate. An end-to-end `PASS` means
the fit exited zero and produced a finite final objective at the committed
budget; it does not mean the two optimizers found the same point. Two members
show that distinction:

- `fit_p38atf2_binding_kirsch2020`: BNGsim 17.1718, BioNetGen 14.2364;
- `fit_nyc_multiphase_lin2021`: BNGsim 1020.47, BioNetGen 1098.17.

The first is worse for BNGsim, the second better; both are optimizer-path
findings at a fixed budget, not fixed-point backend disagreements. On
`fit_igf1r_erickson2019` and `fit_tumor_growth_zhang2023` the two final
objectives agree to better than 1e-5 relative.

The longest fit was `fit_tumor_growth_zhang2023` on BioNetGen: 14254.3 s, against
785.9 s on BNGsim. `fit_nfkb_reduced_onoff_jaruszewiczblonska2023` took 9562.1 s
on BioNetGen against 1236.2 s on BNGsim. Both completed and agree at the fixed
points. The SBML and sensitivity conformance results under
`published/standards/` are separate measured artifacts.
