"""AMICI does not fire an SBML Level 2 event whose trigger is `time > 0` from t0 = 0.

    python -m pip install -r requirements.txt
    python repro.py

1. A three-line model: dX/dt = Ins, an event at `time > 0` sets Ins = 1 and one at
   `time > 1` sets Ins = 0, so X(2) = 1.
2. The published case, BIOMD0000000474 (Smith and Shanley 2013, the events file for
   their Figure 3A), downloaded from a pinned URL and checked against its sha256: the
   event at `time > 0` sets Ins = 500000 and the one at `time > 15` sets it back to 0.
"""
import hashlib
import tempfile
import urllib.request
from pathlib import Path

import amici
import numpy as np
from amici.sim.sundials import LinearMultistepMethod, SensitivityOrder, run_simulation

print("amici", amici.__version__)

TIME = ('<csymbol encoding="text" definitionURL="http://www.sbml.org/sbml/symbols/time">'
        ' time </csymbol>')
MATH = 'xmlns="http://www.w3.org/1998/Math/MathML"'


def event(eid, t, value):
    return f"""
      <event id="{eid}">
        <trigger><math {MATH}><apply><gt/>{TIME}<cn> {t} </cn></apply></math></trigger>
        <listOfEventAssignments>
          <eventAssignment variable="Ins"><math {MATH}><cn> {value} </cn></math></eventAssignment>
        </listOfEventAssignments>
      </event>"""


MINIMAL = f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level2/version4" level="2" version="4">
  <model id="dose_at_t0">
    <listOfParameters>
      <parameter id="Ins" value="0" constant="false"/>
      <parameter id="X" value="0" constant="false"/>
    </listOfParameters>
    <listOfRules>
      <rateRule variable="X"><math {MATH}><ci> Ins </ci></math></rateRule>
    </listOfRules>
    <listOfEvents>{event("on", 0, 1)}{event("off", 1, 0)}
    </listOfEvents>
  </model>
</sbml>
"""

SMITH = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
         "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000474/"
         "MODEL1212210000_eventsForFigure3A.xml",
         "b9cb35d09bf07515e7e6bf453346f1eaeba53ccc2b5d08f7b8570d761a3a3a51")


def simulate(sbml_path, name, times, rtol, atol):
    outdir = tempfile.mkdtemp()
    amici.SbmlImporter(str(sbml_path)).sbml2amici(name, outdir, generate_sensitivity_code=False,
                                                  verbose=False)
    model = amici.import_model_module(name, outdir).get_model()
    model.set_timepoints(times)
    solver = model.create_solver()
    solver.set_relative_tolerance(rtol)
    solver.set_absolute_tolerance(atol)
    solver.set_sensitivity_order(SensitivityOrder.none)
    solver.set_linear_multistep_method(LinearMultistepMethod.BDF)
    rdata = run_simulation(model, solver)
    return model, rdata


work = Path(tempfile.mkdtemp())
minimal = work / "dose_at_t0.xml"
minimal.write_text(MINIMAL)
times = [0.0, 0.5, 1.0, 2.0]
model, rdata = simulate(minimal, "dose_at_t0", times, 1e-8, 1e-10)
x = rdata.by_id("X")
print(f"minimal model: status {rdata.status}; X at t = {times}: {np.round(x, 6).tolist()} "
      f"(expected [0, 0.5, 1, 1])")
missed_minimal = abs(float(x[-1]) - 1.0) > 1e-6

data = urllib.request.urlopen(SMITH[0], timeout=120).read()
if hashlib.sha256(data).hexdigest() != SMITH[1]:
    raise SystemExit("BIOMD0000000474: sha256 mismatch")
smith = work / "MODEL1212210000_eventsForFigure3A.xml"
smith.write_bytes(data)
times = np.linspace(0, 2805, 1001)  # the protocol: 0-2805 min, 1000 steps, rtol 1e-6, atol 1e-9
model, rdata = simulate(smith, "smith2013", times, 1e-6, 1e-9)
ins = rdata.by_id("Ins")
for t in (5.61, 14.025, 2799.39):
    k = int(np.argmin(abs(times - t)))
    print(f"BIOMD0000000474: status {rdata.status}; Ins at t = {times[k]:g}: {ins[k]:g}")
missed_smith = float(ins[int(np.argmin(abs(times - 5.61)))]) == 0.0

if missed_minimal or missed_smith:
    print("REPRODUCED: the event whose trigger is `time > 0` does not fire after t0 = 0 "
          f"(minimal X(2) = {float(x[-1]):g}, expected 1; BIOMD0000000474 Ins stays 0 until t = 15)")
else:
    print("NOT REPRODUCED: both events at `time > 0` fire right after t0")
