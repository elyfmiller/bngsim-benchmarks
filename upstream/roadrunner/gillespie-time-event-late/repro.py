"""libRoadRunner's gillespie integrator fires a time-triggered event at its first
reaction after the trigger time, not at the trigger time, and never if no reaction
can fire before it.

    python -m pip install -r requirements.txt
    python repro.py

1. Two reactions: X is made at rate k*S (k = 1), and a clock reaction 0 -> Z runs at
   rate b. S starts at 0 and an event sets S = 1 when time > 100. X(200) is then
   Poisson with mean 100 whatever b is. 1000 runs each for b = 0.01 and b = 0.
2. BIOMD0000000862 (Proctor and Smith 2017, model 0), downloaded from a pinned URL and
   checked against its sha256: an event sets Signal = 100 when time > 3600, and
   TF1_mRNA is made at rate 0.01*Signal. 4000 trajectories, 0 to 28800 in 100 steps;
   TF1_mRNA at t = 3744, the first output after the event.
"""
import hashlib
import math
import urllib.request

import numpy as np
import roadrunner

roadrunner.Logger.disableConsoleLogging()  # the warning below is printed on every run
print("libRoadRunner", roadrunner.__version__)

MODEL = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="time_event" substanceUnits="item" timeUnits="second" extentUnits="item">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="S" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
      <species id="X" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
      <species id="Z" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters>
      <parameter id="k" value="1" constant="true"/>
      <parameter id="b" value="B_VALUE" constant="true"/>
    </listOfParameters>
    <listOfReactions>
      <reaction id="make_X" reversible="false">
        <listOfReactants><speciesReference species="S" stoichiometry="1" constant="true"/></listOfReactants>
        <listOfProducts>
          <speciesReference species="S" stoichiometry="1" constant="true"/>
          <speciesReference species="X" stoichiometry="1" constant="true"/>
        </listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>k</ci><ci>S</ci></apply></math></kineticLaw>
      </reaction>
      <reaction id="clock" reversible="false">
        <listOfProducts><speciesReference species="Z" stoichiometry="1" constant="true"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><ci>b</ci></math></kineticLaw>
      </reaction>
    </listOfReactions>
    <listOfEvents>
      <event id="on" useValuesFromTriggerTime="true">
        <trigger initialValue="true" persistent="true">
          <math xmlns="http://www.w3.org/1998/Math/MathML"><apply><gt/>
            <csymbol encoding="text" definitionURL="http://www.sbml.org/sbml/symbols/time">t</csymbol><cn>100</cn></apply></math>
        </trigger>
        <listOfEventAssignments>
          <eventAssignment variable="S"><math xmlns="http://www.w3.org/1998/Math/MathML"><cn>1</cn></math></eventAssignment>
        </listOfEventAssignments>
      </event>
    </listOfEvents>
  </model>
</sbml>
"""

PROCTOR = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
           "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000862/Proctor2017_model0.xml")
PROCTOR_SHA256 = "0050d1729c11a81a5ebf24ebc4d9460af956e84899429f30115d47b0620d26be"


def ensemble(rr, sel, t_end, n_points, n, seed0):
    rr.setIntegrator("gillespie")
    rr.getIntegrator().setValue("variable_step_size", False)
    rr.timeCourseSelections = ["time"] + sel
    out = []
    for i in range(n):
        rr.resetAll()
        rr.getIntegrator().setValue("seed", seed0 + i)
        out.append(np.array(rr.simulate(0, t_end, n_points))[:, 1:])
    return np.stack(out)


print("\n1. X made at rate k*S after an event sets S = 1 at time > 100; exact E[X(200)] = 100")
print("   (a new RoadRunner for each run here, so that no run depends on the one before)")
bad = []
for b, late in ((0.01, 100 - (1 - math.exp(-1)) / 0.01), (0.0, 0.0)):
    a = np.concatenate([ensemble(roadrunner.RoadRunner(MODEL.replace("B_VALUE", repr(b))),
                                 ["X"], 200, 21, 1, 1 + i) for i in range(1000)])
    x = a[:, -1, 0]
    first = np.array([np.argmax(tr[:, 0] > 0) * 10.0 if tr[-1, 0] > 0 else np.nan for tr in a])
    se = x.std(ddof=1) / math.sqrt(len(x)) if x.std() > 0 else 0.0
    print(f"   b = {b:g}: mean X(200) = {x.mean():.2f} (+- {se:.2f}); runs with "
          f"X(200) = 0: {np.mean(x == 0):.3f}; median first output with X > 0: "
          f"t = {np.nanmedian(first) if np.isfinite(first).any() else float('nan'):g}; if the "
          f"event fired at the first reaction after t = 100: mean {late:.2f}, "
          f"X(200) = 0 in {math.exp(-100 * b):.3f} of runs")
    if abs(x.mean() - 100) > 10:
        bad.append(f"b = {b:g}: E[X(200)] = {x.mean():.1f}, exact 100")

print("\n2. BIOMD0000000862 model 0: TF1_mRNA at t = 3744 (event at time > 3600)")
data = urllib.request.urlopen(PROCTOR, timeout=120).read()
if hashlib.sha256(data).hexdigest() != PROCTOR_SHA256:
    raise SystemExit(f"{PROCTOR}: sha256 mismatch")
rr = roadrunner.RoadRunner(data.decode())
a = ensemble(rr, ["TF1_mRNA"], 28800, 101, 4000, 20000001)
x = a[:, 13, 0]
print(f"   libRoadRunner gillespie: {x.mean():.2f} +- {x.std(ddof=1) / math.sqrt(len(x)):.2f} "
      "(4000 trajectories)")
print("   with the event at t = 3600 exactly (an independent exact simulation, 1e5 "
      "trajectories): 133.25 +- 0.04")
if bad:
    print("REPRODUCED: " + "; ".join(bad))
else:
    print("NOT REPRODUCED: the time event fires on time")
