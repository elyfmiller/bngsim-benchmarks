"""bngsim's forward sensitivities on Giordano et al. 2020 (PEtab Giordano_Nature2020)
take longer than its own central finite differences.

    python -m pip install -r requirements.txt
    python repro.py

Downloads the PEtab problem from its pinned commit (sha256 checked), applies its
nominal parameters and the one simulation condition its data use, and times, warm, at rtol 1e-8 and
atol 1e-10 at the 46 measurement times:
  - forward sensitivities to the 43 estimated rate parameters (staggered and simultaneous);
  - one plain solve, and central finite differences for the same 43 parameters
    (2 x 43 plain solves, each from the initial state).
"""
import csv
import hashlib
import io
import os
import statistics
import time
import urllib.request

import numpy as np

# As the benchmark runs it: no time budget on deriving the sensitivity right-hand side.
os.environ["BNGSIM_SENS_DERIV_BUDGET_S"] = "inf"
import bngsim  # noqa: E402

BASE = ("https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/"
        "4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Giordano_Nature2020/")
FILES = {
    "model_Giordano_Nature2020.xml":
        "1855fb5673300b7b1fc0890d5d5d810deb7731101dc227b6cb16042b0c615675",
    "parameters_Giordano_Nature2020.tsv":
        "c7b0c7958818d13489bb426fd1daf01e29bf324fd512b51e5dcc29a8cdc1588c",
    "experimentalCondition_Giordano_Nature2020.tsv":
        "29bd52be19e6cfe7a7a46fe0780e1b29e68ce6ce807c0b4851614c03cfc717f7",
    "measurementData_Giordano_Nature2020.tsv":
        "a81b7192cda7fabefa1eeb2773d813836bbd263210d4fc90f70c259c56b53bbc",
}
RTOL, ATOL, ROUNDS = 1e-8, 1e-10, 20


def fetch(name):
    data = urllib.request.urlopen(BASE + name, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != FILES[name]:
        raise SystemExit(f"{name}: sha256 mismatch")
    return data


def table(name):
    return list(csv.DictReader(io.StringIO(fetch(name).decode("utf-8-sig")), delimiter="\t"))


sbml = os.path.abspath("model_Giordano_Nature2020.xml")
with open(sbml, "wb") as f:
    f.write(fetch("model_Giordano_Nature2020.xml"))
params = table("parameters_Giordano_Nature2020.tsv")
measurements = table("measurementData_Giordano_Nature2020.tsv")
(used,) = {r["simulationConditionId"] for r in measurements}
(condition,) = [c for c in table("experimentalCondition_Giordano_Nature2020.tsv")
                if c["conditionId"] == used]
times = sorted({float(r["time"]) for r in measurements})


def load():
    model = bngsim.Model.from_sbml(sbml)
    names = set(model.param_names)
    values = {r["parameterId"]: float(r["nominalValue"]) for r in params}
    values.update({k: float(v) for k, v in condition.items()
                   if k not in ("conditionId", "conditionName")})
    values = {k: v for k, v in values.items() if k in names}
    return model, values


model, values = load()
sens_params = [r["parameterId"] for r in params
               if r["estimate"] == "1" and r["parameterId"] in values]
atol = bngsim.ExactAtol(ATOL)


def solve(sim, model, vals):
    for k, v in vals.items():
        model.set_param(k, v)
    model.reset()
    return sim.run(sample_times=times, rtol=RTOL, atol=atol)


def timed(fn):
    fn()  # warm-up
    out = []
    for _ in range(ROUNDS):
        t0 = time.perf_counter()
        fn()
        out.append(time.perf_counter() - t0)
    return statistics.median(out)


print(f"bngsim {bngsim.__version__}")
print(f"{len(model.species_names)} species, {len(sens_params)} sensitivity parameters, "
      f"{len(times)} output times")
results = {}
for method in ("staggered", "simultaneous"):
    m, vals = load()
    sim = bngsim.Simulator(m, method="ode", sensitivity_params=sens_params,
                           sensitivity_method=method)
    r = solve(sim, m, vals)
    results[method] = np.asarray(r.sensitivities)
    secs = timed(lambda: solve(sim, m, vals))
    stats = dict(getattr(r, "solver_stats", None) or {})
    print(f"forward sensitivities ({method}): {secs:.4f} s  backend={sim.codegen_backend} "
          f"analytic_sens_rhs={sim.has_analytic_sens_rhs} solver_stats={stats}")
    results[method + "_s"] = secs

pm, pvals = load()
plain = bngsim.Simulator(pm, method="ode")
r = solve(plain, pm, pvals)
one = timed(lambda: solve(plain, pm, pvals))
print(f"one plain solve: {one:.5f} s  backend={plain.codegen_backend} "
      f"solver_stats={dict(getattr(r, 'solver_stats', None) or {})}")


def central_fd():
    cols = []
    for p in sens_params:
        h = 1e-4 * abs(pvals[p])
        hi = np.asarray(solve(plain, pm, {**pvals, p: pvals[p] + h}).species)
        lo = np.asarray(solve(plain, pm, {**pvals, p: pvals[p] - h}).species)
        cols.append((hi - lo) / (2 * h))
    solve(plain, pm, pvals)
    return np.stack(cols, axis=-1)


t0 = time.perf_counter()
fd = central_fd()
fd_s = time.perf_counter() - t0
print(f"central finite differences, {2 * len(sens_params)} plain solves: {fd_s:.4f} s")

ratio = results["staggered_s"] / fd_s
if ratio > 1:
    print(f"REPRODUCED: forward sensitivities take {results['staggered_s']:.3f} s, "
          f"{ratio:.1f}x the {fd_s:.3f} s of central finite differences")
else:
    print(f"NOT REPRODUCED: forward sensitivities take {results['staggered_s']:.3f} s, "
          f"less than the {fd_s:.3f} s of central finite differences")
