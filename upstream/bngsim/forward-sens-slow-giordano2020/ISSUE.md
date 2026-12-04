# Forward sensitivities on a model with time switches spend most of each run in clock_crossing_compensated: Giordano 2020 takes 0.63 s, twice its own central finite differences

On the PEtab problem Giordano_Nature2020 (13 species, 43 estimated rate parameters, rates switched by `time()` thresholds), one warm run with forward sensitivities takes 0.63 s, while central finite differences over the same 43 parameters, 86 plain solves, take 0.32 s. A profile puts about 95% of the forward run in `clock_crossing_compensated`, which is called 246 times per run on 13 distinct threshold expressions and re-parses them with sympy each time.

bngsim 0.18.0 (PyPI), Python 3.12, Linux x86_64 (Xeon E5-2695 v4).

## Repro

`repro.py` (below) downloads the problem from Benchmark-Models-PEtab at commit 4d20850 (sha256 checked), sets the nominal parameter values and the condition the data use (`pred1`), and times warm runs at the 46 measurement times, rtol 1e-8, `ExactAtol(1e-10)`, with `BNGSIM_SENS_DERIV_BUDGET_S=inf`. The core of it:

```python
model = bngsim.Model.from_sbml("model_Giordano_Nature2020.xml")
sim = bngsim.Simulator(model, method="ode", sensitivity_params=params,  # the 43
                       sensitivity_method="staggered")
for k, v in values.items():
    model.set_param(k, v)
model.reset()
r = sim.run(sample_times=times, rtol=1e-8, atol=bngsim.ExactAtol(1e-10))
```

```
bngsim 0.18.0; 13 species, 43 sensitivity parameters, 46 output times
forward sensitivities (staggered): 0.6316 s  backend=cc analytic_sens_rhs=True n_steps 253, n_rhs_evals 560
forward sensitivities (simultaneous): 0.6355 s  backend=cc analytic_sens_rhs=True n_steps 245, n_rhs_evals 338
one plain solve: 0.00380 s  backend=exprtk n_steps 239, n_rhs_evals 411
central finite differences, 86 plain solves: 0.3179 s
```

<!-- include repro.py -->

The integration itself is short: 253 steps. Profiling five warm runs with cProfile gives 6.1 s in total, 5.9 s of it under `clock_crossing_compensated` (`_switch_sensitivity.py:9907`), mostly in sympy's `parse_expr` (3,820 calls) through `_threshold_compensated`, `_clock_guard_cannot_cross`, `_parse_clock_expr` and `_prepare_derived_expr`. Counting its calls in one run:

```
246 calls, 13 distinct atoms
42 time()<=(initialTimeManual+50.0)
42 time()>(50.0+initialTimeManual)
39 time()>(22.0+initialTimeManual)
27 time()<=(22.0+initialTimeManual)
...
```

## Expected

Forward sensitivities cost a small multiple of a plain solve, and well under central finite differences. For comparison, in our benchmark on one machine (bngsim 0.17.2, AMICI 1.1.0), AMICI's forward sensitivities on this problem took 0.033 s, and bngsim's took 0.52 s, against 0.32 s for bngsim's own central finite differences.

The answer for an atom does not change while its parameter values do not, so it could be computed once per run, or kept until a parameter changes.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Source: published/sens-sbml/bngsim-0.17.2-932ea5e13396/timing.csv, covid19_italy_interventions_giordano2020:
bngsim 0.5216 s (staggered), bngsim_simultaneous 0.5199 s, bngsim_ode_central_fd 0.3153 s (computed: 2N plain
solves), amici 0.0331 s, roadrunner_central_fd 0.1369 s.
repro.py prints the full solver_stats; the profile and call count came from the same script under cProfile and
with clock_crossing_compensated wrapped by a counter (both on bngsim 0.18.0).
Searched for duplicates, 2026-12-04: gh search issues --repo lanl/bngsim "clock_crossing_compensated" |
"sensitivity slow" | "slower than finite differences" | "parse_expr" | "Giordano" | "sensitivities slower than
AMICI" | "switch sensitivity cost": no duplicate. Related: #1781 (open tracking epic to rebuild the switch
handling; does not mention this cost), #540 (closed; sympy cost at derivation time, not per run).
-->
