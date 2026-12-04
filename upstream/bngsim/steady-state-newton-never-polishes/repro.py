"""steady_state(method="newton") on Curien et al. 2009 (BIOMD0000000212) never polishes:
it integrates all the way, while libRoadRunner's NLEQ2 solves the same 20 points from
their initial states in a few milliseconds.

    python -m pip install -r requirements.txt
    python repro.py

The scan is the benchmark's: V_AA_RS from 0.15 to 2 (20 points), each from the model's
initial state, rtol 1e-8, atol 1e-10, max_time 1e8.
"""
import hashlib
import platform
import time
import urllib.request
from pathlib import Path

import numpy as np

import bngsim
import roadrunner

URL = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
       "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000212/BIOMD0000000212_url.xml")
SHA256 = "249d919a20eb71e64af3d208dd746cba135571f1d363009f262e302a57c50340"
POINTS = np.linspace(0.15, 2.0, 20)
RTOL, ATOL, MAX_TIME = 1e-8, 1e-10, 1e8

data = urllib.request.urlopen(URL, timeout=120).read()
if hashlib.sha256(data).hexdigest() != SHA256:
    raise SystemExit("BIOMD0000000212_url.xml: sha256 mismatch")
path = "BIOMD0000000212_url.xml"
with open(path, "wb") as f:
    f.write(data)

print(f"bngsim {bngsim.__version__}")
print(f"libRoadRunner {roadrunner.__version__}")
cpu = platform.processor()
if Path("/proc/cpuinfo").exists():
    cpu = next((ln.split(":", 1)[1].strip() for ln in Path("/proc/cpuinfo").read_text().splitlines()
                if ln.startswith("model name")), cpu)
print(f"{platform.system()} {platform.machine()}, {cpu}")
model = bngsim.Model.from_sbml(path)
sim = bngsim.Simulator(model, method="ode")
names = list(model.species_names)


def scan(method):
    out = []
    t0 = time.perf_counter()
    for v in POINTS:
        model.set_param("V_AA_RS", float(v))
        model.reset()
        out.append(sim.steady_state(method=method, max_time=MAX_TIME, rtol=RTOL, atol=ATOL))
    return time.perf_counter() - t0, out


scan("newton")  # warm-up
t_int, integ = scan("integration")
t_new, newton = scan("newton")
used = sorted({str(r.method_used) for r in newton})
print(f'method="integration": {t_int:.4f} s for 20 points, median {np.median([r.n_steps for r in integ]):.0f} steps')
print(f'method="newton":      {t_new:.4f} s for 20 points, median {np.median([r.n_steps for r in newton]):.0f} steps, '
      f"method_used {used}, n_unstable_roots_rejected {sum(r.n_unstable_roots_rejected for r in newton)}")

# KINSOL alone (no burst) from the initial state, and from the state of a run of
# increasing length, at the first point of the scan.
model.set_param("V_AA_RS", float(POINTS[0]))
root = np.array(integ[0].concentrations)
starts, labels = [], []
for t in (0, 1, 10, 100, 1000, 10000):
    model.reset()
    if t == 0:
        starts.append(np.array(model.get_state()))
    else:
        r = sim.run(t_span=(0, t), n_points=2, rtol=RTOL, atol=ATOL)
        starts.append(np.array(r.species)[-1])
    labels.append(t)
model.reset()
at = sim.steady_state_batch(states=np.array(starts), method="newton", newton_burst=False,
                            certify="start", max_time=MAX_TIME, rtol=RTOL, atol=ATOL, n_workers=1)
kin = sim.steady_state_batch(states=np.array(starts), method="newton", newton_burst=False,
                             max_time=MAX_TIME, rtol=RTOL, atol=ATOL, n_workers=1)
print("KINSOL from a run to t (V_AA_RS = 0.15):")
for t, a, k in zip(labels, at, kin):
    y = np.array(k.concentrations)
    rel = np.abs(y - root) / np.maximum(np.abs(root), 1e-30)
    i = int(np.nanargmax(np.where(np.isfinite(rel), rel, np.inf)))
    print(f"  t = {t:>6}: residual there {a.residual:.1e}; KINSOL {k.n_steps} iterations, "
          f"converged {bool(k.converged)}, smallest species {np.nanmin(y):.3g}, "
          f"largest difference from the root {rel[i]:.1e} ({names[i]})")

# libRoadRunner: NLEQ2 from each point's initial state (no presimulation).
rr = roadrunner.RoadRunner(path)
rr.conservedMoietyAnalysis = True
rr.getIntegrator().setValue("relative_tolerance", RTOL)
rr.getIntegrator().setValue("absolute_tolerance", ATOL)
rr.getSteadyStateSolver().setValue("allow_presimulation", False)
ids = list(rr.model.getFloatingSpeciesIds())
col = [ids.index(n) for n in names if n in ids]
keep = [k for k, n in enumerate(names) if n in ids]


def rr_scan():
    out = []
    t0 = time.perf_counter()
    for v in POINTS:
        rr["V_AA_RS"] = float(v)
        rr.reset()
        rr.steadyState()
        out.append(np.array(rr.model.getFloatingSpeciesConcentrations())[col])
    return time.perf_counter() - t0, out


rr_scan()
t_rr, rr_states = rr_scan()
diff = max(float(np.max(np.abs(x - np.array(r.concentrations)[keep])
                        / np.maximum(np.abs(np.array(r.concentrations)[keep]), 1e-12)))
           for x, r in zip(rr_states, integ))
print(f"libRoadRunner NLEQ2 from the initial state: {t_rr:.4f} s for 20 points; "
      f"largest relative difference from bngsim's integration: {diff:.1e}")

if used == ["integration"] and t_new > 5 * t_rr:
    print(f'REPRODUCED: method="newton" integrates at every point ({t_new:.3f} s), '
          f"{t_new / t_rr:.0f}x libRoadRunner's NLEQ2 ({t_rr:.4f} s)")
else:
    print(f'NOT REPRODUCED: method="newton" used {used} in {t_new:.3f} s; '
          f"libRoadRunner {t_rr:.4f} s")
