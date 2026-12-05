"""COPASI's stochastic direct method fires an event when the trigger's two sides meet at
a whole molecule count and then part on the false side: X > 5 fires when X goes from 5 to
4, X < 2 when X goes from 2 to 3, and X == 3 many times, though none of these triggers
goes from false to true there.

    python -m pip install -r requirements.txt
    python repro.py

1. Four one-reaction models, SBML Level 3, amounts in items in a compartment of size 1;
   each event adds 1 to Y (initialValue true, persistent true, no delay). 1000 runs of the
   Time-Course task with the direct method, 0 to 40 in 400 steps, a seed per run:
   X = 10, X -> at rate 0.1 X; event X > 5. True from t = 0, it only turns false (at X 6 -> 5):
   exact count 0. The same with X > 5.5, the same trigger for whole counts: exact 0.
   X = 0, -> X at rate 1; event X == 3: X passes 3 once, exact count 1.
   X = 0, -> X at rate 1; event X < 2: true from t = 0, turns false at X 1 -> 2: exact 0.
2. BIOMD0000000087 (Proctor et al. 2007), downloaded from a pinned URL and checked against
   its sha256, whose nine events have thresholds on molecule counts (G1cyclin > 100,
   Rad17Utelo == 0, ...): budscar (cell divisions) at t = 43200, 50 runs as published and
   50 with every threshold moved by one half (G1cyclin > 100.5, Rad17Utelo < 0.5, ...),
   which leaves each trigger unchanged for whole counts.
"""
import hashlib
import math
import re
import urllib.request

import COPASI
import numpy as np

print("COPASI", COPASI.CVersion.VERSION.getVersion())

HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="m" substanceUnits="item" timeUnits="second" extentUnits="item">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="X" compartment="c" initialAmount="X0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
      <species id="Y" compartment="c" initialAmount="0" hasOnlySubstanceUnits="true" boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters><parameter id="k" value="RATE" constant="true"/></listOfParameters>
    <listOfReactions>REACTION</listOfReactions>
    <listOfEvents>
      <event id="e" useValuesFromTriggerTime="true">
        <trigger initialValue="true" persistent="true">
          <math xmlns="http://www.w3.org/1998/Math/MathML">TRIGGER</math>
        </trigger>
        <listOfEventAssignments>
          <eventAssignment variable="Y"><math xmlns="http://www.w3.org/1998/Math/MathML">
            <apply><plus/><ci>Y</ci><cn>1</cn></apply></math></eventAssignment>
        </listOfEventAssignments>
      </event>
    </listOfEvents>
  </model>
</sbml>
"""
DECAY = """<reaction id="decay" reversible="false">
  <listOfReactants><speciesReference species="X" stoichiometry="1" constant="true"/></listOfReactants>
  <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>k</ci><ci>X</ci></apply></math></kineticLaw>
</reaction>"""
BIRTH = """<reaction id="make" reversible="false">
  <listOfProducts><speciesReference species="X" stoichiometry="1" constant="true"/></listOfProducts>
  <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><ci>k</ci></math></kineticLaw>
</reaction>"""


def model(x0, rate, reaction, op, threshold):
    trig = f"<apply><{op}/><ci>X</ci><cn>{threshold}</cn></apply>"
    return (HEAD.replace("X0", str(x0)).replace("RATE", str(rate))
            .replace("REACTION", reaction).replace("TRIGGER", trig))


def direct_method(sbml, t_end, steps, seeds, ids):
    dm = COPASI.CRootContainer.addDatamodel()
    if not dm.importSBMLFromString(sbml):
        raise SystemExit("COPASI could not import the SBML")
    model = dm.getModel()
    if model.getQuantityUnit() != "#":
        model.setQuantityUnit("#")  # one particle per unit amount
        model.compileIfNecessary()
    task = dm.getTask("Time-Course")
    task.setMethodType(COPASI.CTaskEnum.Method_directMethod)
    p = task.getProblem()
    p.setOutputStartTime(0.0)
    p.setDuration(t_end)
    p.setStepNumber(steps)
    p.setAutomaticStepSize(False)
    p.setTimeSeriesRequested(True)
    m = task.getMethod()
    m.getParameter("Max Internal Steps").setIntValue(2**31 - 1)
    m.getParameter("Use Random Seed").setBoolValue(True)
    out = []
    for seed in seeds:
        m.getParameter("Random Seed").setIntValue(int(seed))
        if not task.initializeRaw(COPASI.CCopasiTask.OUTPUT_UI) or not task.processRaw(True):
            raise SystemExit("COPASI run failed: " + COPASI.CCopasiMessage.getAllMessageText())
        ts = task.getTimeSeries()
        col = {ts.getSBMLId(j, dm): j for j in range(ts.getNumVariables())}
        out.append([[ts.getData(i, col[s]) for s in ids] for i in range(ts.getRecordedSteps())])
    COPASI.CRootContainer.removeDatamodel(dm)
    return np.array(out)


print("\n1. events counted in Y over 0-40, 1000 runs each")
seeds = range(1, 1001)
bad = []
for label, sbml, exact in [
        ("X = 10, X -> at 0.1 X; X > 5", model(10, 0.1, DECAY, "gt", 5), 0),
        ("X = 10, X -> at 0.1 X; X > 5.5", model(10, 0.1, DECAY, "gt", 5.5), 0),
        ("X = 0, -> X at 1; X == 3", model(0, 1, BIRTH, "eq", 3), 1),
        ("X = 0, -> X at 1; X < 2", model(0, 1, BIRTH, "lt", 2), 0)]:
    a = direct_method(sbml, 40.0, 400, seeds, ["X", "Y"])
    y = a[:, -1, 1]
    first = np.argmax(a[:, :, 1] > 0, axis=1)
    moves = {}
    for i in np.flatnonzero((y > 0) & (first > 0)):
        key = (int(a[i, first[i] - 1, 0]), int(a[i, first[i], 0]))
        moves[key] = moves.get(key, 0) + 1
    where = ""
    if moves:
        (frm, to), k = max(moves.items(), key=lambda kv: kv[1])
        where = f"; in {k} runs Y first changes in the output step where X goes {frm} -> {to}"
    print(f"   {label}: mean count {y.mean():.3f} (exact {exact}), max {y.max():g}{where}")
    if abs(y.mean() - exact) > 0.1:
        bad.append(f"{label}: {y.mean():.2f} events, exact {exact}")

print("\n2. BIOMD0000000087: budscar at t = 43200, 50 runs")
URL = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
       "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000087/BIOMD0000000087_url.xml")
data = urllib.request.urlopen(URL, timeout=120).read()
if hashlib.sha256(data).hexdigest() != "db96e47fdd29c3d867e42f1ef0ce738e973dd1059bdbf473996b3cd48b5acd93":
    raise SystemExit(f"{URL}: sha256 mismatch")
text = data.decode()
subs = {  # (relation, threshold) -> the half-integer form, applied to each trigger's math
    ("geq", "800"): ("gt", "799.5"), ("leq", "1"): ("lt", "1.5"), ("eq", "1"): ("gt", "0.5"),
    ("eq", "0"): ("lt", "0.5"), ("gt", "100"): ("gt", "100.5"), ("geq", "2000"): ("gt", "1999.5")}


def halve(trigger):
    def one(m):
        rel, body, num = m.group(1), m.group(2), m.group(3)
        new_rel, new_num = subs[(rel, num)]
        return f"<{new_rel}/>{body}<cn> {new_num} </cn>"
    return re.sub(r"<(geq|leq|eq|gt)/>(.*?)<cn(?: type=\"integer\")?>\s*([0-9.]+)\s*</cn>", one,
                  trigger, flags=re.S)


half = re.sub(r"<trigger.*?</trigger>", lambda m: halve(m.group(0)), text, flags=re.S)
n_changed = sum(1 for a, b in zip(re.findall(r"<trigger.*?</trigger>", text, flags=re.S),
                                  re.findall(r"<trigger.*?</trigger>", half, flags=re.S)) if a != b)
print(f"   triggers rewritten: {n_changed} of 9")
for label, sbml in (("as published", text), ("thresholds moved by one half", half)):
    b = direct_method(sbml, 43200.0, 100, range(30000001, 30000051), ["budscar"])[:, -1, 0]
    print(f"   {label}: budscar(43200) = {b.mean():.2f} +- {b.std(ddof=1) / math.sqrt(len(b)):.2f}")
print("   an independent exact simulation (2e4 runs): 7.77; the curators' Fig. 5 shows 8 divisions")
if bad:
    print("REPRODUCED: " + "; ".join(bad))
else:
    print("NOT REPRODUCED: every event fired as many times as it should")
