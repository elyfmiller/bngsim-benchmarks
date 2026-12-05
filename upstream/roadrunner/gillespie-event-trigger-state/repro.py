"""libRoadRunner's gillespie integrator fires an event whose trigger is already true at
t = 0 (initialValue = true) at its first reaction, and it keeps each trigger's last value
from the run before: resetAll() does not clear it.

    python -m pip install -r requirements.txt
    python repro.py

1. 0 -> X at rate 1, X(0) = 0, and an event that sets Y = 1 when X <= 1 (initialValue
   true, persistent true). The trigger is true from t = 0 and turns false at X = 2, so the
   event never fires and Y stays 0. 1000 runs to t = 20 on one RoadRunner (resetAll() and
   a new seed before each), 200 runs with a new RoadRunner each, the default integrator
   (cvode), and runs one after another on one RoadRunner.
2. BIOMD0000000087 (Proctor et al. 2007, SBML Level 2), downloaded from a pinned URL and
   checked against its sha256. Its events ssDNAremoval (Mec1RPAssDNA + RPAssDNA + ssDNA <=
   1; sets recovery = 1) and SphaseRecoveryCompleted (Rad17Utelo == 0; sets recovery = 0)
   are both true at t = 0. 1000 runs to t = 43200 in 100 steps on one RoadRunner;
   recovery at t = 432, by how the run before ended.
"""
import hashlib
import urllib.request

import numpy as np
import roadrunner

roadrunner.Logger.disableConsoleLogging()
print("libRoadRunner", roadrunner.__version__)

MODEL = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="true_at_start" substanceUnits="item" timeUnits="second" extentUnits="item">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="X" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
      <species id="Y" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters><parameter id="k" value="1" constant="true"/></listOfParameters>
    <listOfReactions>
      <reaction id="make_X" reversible="false">
        <listOfProducts><speciesReference species="X" stoichiometry="1" constant="true"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><ci>k</ci></math></kineticLaw>
      </reaction>
    </listOfReactions>
    <listOfEvents>
      <event id="low" useValuesFromTriggerTime="true">
        <trigger initialValue="true" persistent="true">
          <math xmlns="http://www.w3.org/1998/Math/MathML"><apply><leq/><ci>X</ci><cn>1</cn></apply></math>
        </trigger>
        <listOfEventAssignments>
          <eventAssignment variable="Y"><math xmlns="http://www.w3.org/1998/Math/MathML"><cn>1</cn></math></eventAssignment>
        </listOfEventAssignments>
      </event>
    </listOfEvents>
  </model>
</sbml>
"""

TELOMERE = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
            "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000087/BIOMD0000000087_url.xml")
TELOMERE_SHA256 = "db96e47fdd29c3d867e42f1ef0ce738e973dd1059bdbf473996b3cd48b5acd93"


def gillespie(rr, sel):
    rr.setIntegrator("gillespie")
    rr.getIntegrator().setValue("variable_step_size", False)
    rr.timeCourseSelections = ["time"] + sel
    return rr


def run(rr, t_end, n_points, seed):
    rr.resetAll()
    rr.getIntegrator().setValue("seed", seed)
    return np.array(rr.simulate(0, t_end, n_points))[:, 1:]


print("\n1. 0 -> X, event X <= 1 sets Y = 1 (true from t = 0): Y should stay 0")
rr = gillespie(roadrunner.RoadRunner(MODEL), ["X", "Y"])
y = np.array([run(rr, 20, 3, 1 + i)[-1, 1] for i in range(1000)])
print(f"   one RoadRunner, 1000 runs: Y = 1 at t = 20 in {np.mean(y == 1):.3f} of runs")
y_new = np.array([run(gillespie(roadrunner.RoadRunner(MODEL), ["X", "Y"]), 20, 3, 1 + i)[-1, 1]
                  for i in range(200)])
print(f"   a new RoadRunner for each of 200 runs: Y = 1 in {np.mean(y_new == 1):.3f} of runs")
cv = roadrunner.RoadRunner(MODEL)
cv.timeCourseSelections = ["time", "X", "Y"]
print(f"   default integrator (cvode), X made at rate 1 continuously: Y(20) = "
      f"{np.array(cv.simulate(0, 20, 3))[-1, 2]:g}")
print("   run after run on one RoadRunner:")
rr = gillespie(roadrunner.RoadRunner(MODEL), ["X", "Y"])
a = run(rr, 20, 3, 2)
print(f"     to t = 20, seed 2: X = {a[-1, 0]:g}, Y = {a[-1, 1]:g}")
seed = 3
while True:
    a = run(rr, 1.0, 3, seed)
    if a[-1, 0] == 1:
        break
    seed += 1
print(f"     to t = 1, seed {seed}: X = {a[-1, 0]:g}, Y = {a[-1, 1]:g} (it ends with X <= 1, the trigger true)")
b = run(rr, 20, 3, 2)
print(f"     to t = 20, seed 2 again: X = {b[-1, 0]:g}, Y = {b[-1, 1]:g}")

print("\n2. BIOMD0000000087: recovery at t = 432, by how the run before ended")
data = urllib.request.urlopen(TELOMERE, timeout=120).read()
if hashlib.sha256(data).hexdigest() != TELOMERE_SHA256:
    raise SystemExit(f"{TELOMERE}: sha256 mismatch")
sel = ["recovery", "Mec1RPAssDNA", "RPAssDNA", "ssDNA", "Rad17Utelo"]
rr = gillespie(roadrunner.RoadRunner(data.decode()), sel)
runs = np.stack([run(rr, 43200, 101, 20000001 + i) for i in range(1000)])
rec = runs[1:, 1, 0]
end = runs[:-1, -1]
remove_true = end[:, 1] + end[:, 2] + end[:, 3] <= 1
srec_true = end[:, 4] == 0
for r in (True, False):
    for s in (True, False):
        m = (remove_true == r) & (srec_true == s)
        if m.any():
            print(f"   run before ended with ssDNAremoval's trigger {str(r).lower():5}, "
                  f"SphaseRecoveryCompleted's {str(s).lower():5}: {int(m.sum()):4d} runs, "
                  f"recovery(432) = 1 in {rec[m].mean():.3f}")
print(f"   first run: recovery(432) = {runs[0, 1, 0]:g}")
print("   an independent exact simulation that does not fire either event at t = 0 (2e4 "
      "trajectories) has recovery(432) = 1 in 0.065 of runs")
after_false = rec[~remove_true & srec_true].mean() if (~remove_true & srec_true).any() else 0.0
if np.mean(y == 1) > 0.5 and b[-1, 1] == 0 and after_false > 0.5:
    print("REPRODUCED: an event true at t = 0 fires at the first reaction (Y = 1 in "
          f"{np.mean(y == 1):.3f} of runs, exact 0), and whether it fires depends on the run "
          f"before (BIOMD0000000087: recovery(432) = 1 in {after_false:.3f} after a run that "
          "ended with the trigger false, 0.065 exact)")
else:
    print("NOT REPRODUCED")
