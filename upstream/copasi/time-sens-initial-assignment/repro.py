"""COPASI's time-course sensitivities miss a parameter's effect through another
parameter that an initial assignment sets.

    python -m pip install -r requirements.txt
    python repro.py

Uses the COPASI Python API (python-copasi) only. Part 1 is a two-reaction model with a
closed form. Part 2 is a published model (Jaruszewicz-Blonska et al. 2023, reduced
NF-kB on/off), in the SBML file next to this script, where the rate constant of one
reaction is the parameter _rateLaw2 = k_deg + k_3: COPASI's sensitivity to k_3 is
compared with central finite differences of COPASI's own time course.
"""
import hashlib
import math
from pathlib import Path

import COPASI

HERE = Path(__file__).resolve().parent
NFKB = HERE / "nfkb_reduced_onoff_jaruszewiczblonska2023.xml"
NFKB_SHA256 = "022acfdabd45646581c68a6ce35f7f3ed31394937d334e0c28e361620fff7611"

TWO_REACTIONS = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="m">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="A" compartment="c" initialConcentration="10" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
      <species id="B" compartment="c" initialConcentration="8" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters>
      <parameter id="k1" value="0.3" constant="true"/>
      <parameter id="k2" value="0.2" constant="true"/>
      <parameter id="k" value="0" constant="true"/>
    </listOfParameters>
    <listOfInitialAssignments>
      <initialAssignment symbol="k"><math xmlns="http://www.w3.org/1998/Math/MathML">
        <apply><plus/><ci>k1</ci><ci>k2</ci></apply></math></initialAssignment>
    </listOfInitialAssignments>
    <listOfReactions>
      <reaction id="r1" reversible="false">
        <listOfReactants><speciesReference species="A" stoichiometry="1" constant="true"/></listOfReactants>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>k</ci><ci>A</ci></apply></math></kineticLaw>
      </reaction>
      <reaction id="r2" reversible="false">
        <listOfReactants><speciesReference species="B" stoichiometry="1" constant="true"/></listOfReactants>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>k1</ci><ci>B</ci></apply></math></kineticLaw>
      </reaction>
    </listOfReactions>
  </model>
</sbml>
"""


def cn(obj):
    return COPASI.CRegisteredCommonName(obj.getCN().getString())


def load(sbml_text):
    dm = COPASI.CRootContainer.addDatamodel()
    if not dm.importSBMLFromString(sbml_text):
        raise SystemExit("SBML import failed")
    model = dm.getModel()
    values = {model.getModelValue(i).getSBMLId(): model.getModelValue(i)
              for i in range(model.getNumModelValues())}
    species = {model.getMetabolite(i).getSBMLId(): model.getMetabolite(i)
               for i in range(model.getNumMetabs())}
    return dm, model, values, species


def sensitivities(dm, model, values, species, params, targets, t_end, steps, rtol, atol):
    """The Time-Course Sensitivities task: d[target]/d(initial value of param), at
    each output time, as {time: [[d target_i / d param_j]]}."""
    task = dm.getTask("Time-Course Sensitivities")
    problem = task.getProblem()
    problem.clearParameterCNs()
    problem.clearTargetCNs()
    for p in params:
        problem.addParameterCN(cn(values[p].getInitialValueReference()))
    for s in targets:
        problem.addTargetCN(cn(species[s].getConcentrationReference()))
    problem.setOutputStartTime(0.0)
    problem.setDuration(t_end)
    problem.setStepNumber(steps)
    problem.setAutomaticStepSize(False)
    problem.setTimeSeriesRequested(False)
    method = task.getMethod()
    method.getParameter("Relative Tolerance").setDblValue(rtol)
    method.getParameter("Absolute Tolerance").setDblValue(atol)
    array = problem.getTargetsResultAnnotated()
    names = [cn(model.getValueReference())]
    for i in range(len(targets)):
        for j in range(len(params)):
            index = COPASI.SizeTStdVector()
            index.push_back(i)
            index.push_back(j)
            names.append(cn(array.addElementReference(index)))
    handler = COPASI.CDataHandler()
    for name in names:
        handler.addDuringName(name)
    if not (task.initializeRawWithOutputHandler(COPASI.CCopasiTask.OUTPUT_UI, handler)
            and task.processRaw(True)):
        raise SystemExit(COPASI.CCopasiMessage.getAllMessageText())
    out = {}
    for r in range(handler.getNumRowsDuring()):
        row = list(handler.getNthRow(r))
        out[row[0]] = [row[1 + i * len(params):1 + (i + 1) * len(params)]
                       for i in range(len(targets))]
    return out


def time_course(dm, model, species, target, t_end, steps, rtol, atol):
    """The Time-Course task (LSODA): the target's concentration at each output time."""
    task = dm.getTask("Time-Course")
    problem = task.getProblem()
    problem.setOutputStartTime(0.0)
    problem.setDuration(t_end)
    problem.setStepNumber(steps)
    problem.setAutomaticStepSize(False)
    problem.setTimeSeriesRequested(False)
    method = task.getMethod()
    method.getParameter("Relative Tolerance").setDblValue(rtol)
    method.getParameter("Absolute Tolerance").setDblValue(atol)
    handler = COPASI.CDataHandler()
    handler.addDuringName(cn(model.getValueReference()))
    handler.addDuringName(cn(species[target].getConcentrationReference()))
    if not (task.initializeRawWithOutputHandler(COPASI.CCopasiTask.OUTPUT_UI, handler)
            and task.processRaw(True)):
        raise SystemExit(COPASI.CCopasiMessage.getAllMessageText())
    return {row[0]: row[1] for row in (list(handler.getNthRow(r))
                                       for r in range(handler.getNumRowsDuring()))}


print(f"COPASI {COPASI.CVersion.VERSION.getVersion()} (python-copasi, no BASICO)")

# Part 1: k = k1 + k2 by an initial assignment; A' = -k A, B' = -k1 B.
# A(t) = 10 exp(-(k1 + k2) t), so dA/dk1 = dA/dk2 = -t A(t); dB/dk1 = -t B(t).
dm, model, values, species = load(TWO_REACTIONS)
res = sensitivities(dm, model, values, species, ["k1", "k2"], ["A", "B"], 2.0, 2, 1e-8, 1e-10)
wrong = False
print("part 1: k = k1 + k2 (initial assignment), A' = -k A, B' = -k1 B")
for t, ((dA_dk1, dA_dk2), (dB_dk1, dB_dk2)) in sorted(res.items()):
    A, B = 10 * math.exp(-0.5 * t), 8 * math.exp(-0.3 * t)
    print(f"  t = {t:g}: dA/dk1 = {dA_dk1:.6g} (exact {-t * A:.6g}), "
          f"dA/dk2 = {dA_dk2:.6g} (exact {-t * A:.6g}), "
          f"dB/dk1 = {dB_dk1:.6g} (exact {-t * B:.6g})")
    wrong |= abs(dA_dk1 + t * A) > 1e-4 * (1 + t * A)
COPASI.CRootContainer.removeDatamodel(dm)

# Part 1b: the same through a species no reaction changes. E = 3*E0 by an initial
# assignment, used as a catalyst in B' = -k1 E B: B(t) = 8 exp(-3 k1 E0 t), so
# dB/dE0 = -3 k1 t B(t).
CATALYST = (TWO_REACTIONS
            .replace('<species id="B"', '<species id="E" compartment="c" initialConcentration="0" '
                     'hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>\n'
                     '      <species id="B"')
            .replace('<parameter id="k" value="0" constant="true"/>',
                     '<parameter id="k" value="0" constant="true"/>\n'
                     '      <parameter id="E0" value="2" constant="true"/>')
            .replace('</listOfInitialAssignments>',
                     '  <initialAssignment symbol="E"><math xmlns="http://www.w3.org/1998/Math/MathML">\n'
                     '        <apply><times/><cn>3</cn><ci>E0</ci></apply></math></initialAssignment>\n'
                     '    </listOfInitialAssignments>')
            .replace('<apply><times/><ci>k1</ci><ci>B</ci></apply>',
                     '<apply><times/><ci>k1</ci><ci>E</ci><ci>B</ci></apply>'))
dm, model, values, species = load(CATALYST)
res = sensitivities(dm, model, values, species, ["E0"], ["B"], 2.0, 2, 1e-8, 1e-10)
print("part 1b: E = 3*E0 (initial assignment; no reaction changes E), B' = -k1 E B")
for t, ((dB_dE0,),) in sorted(res.items()):
    B = 8 * math.exp(-0.3 * 6 * t)
    print(f"  t = {t:g}: dB/dE0 = {dB_dE0:.6g} (exact {-0.9 * t * B:.6g})")
    wrong |= abs(dB_dE0 + 0.9 * t * B) > 1e-4 * (1 + 0.9 * t * B)
COPASI.CRootContainer.removeDatamodel(dm)

# Part 2: the published model, as the benchmark runs it (0-43200 in 144 steps,
# rtol 1e-8, atol 1e-10). _rateLaw2 = k_deg + k_3 is the rate constant of IKK(st~a)
# decay; k_3 appears nowhere else.
data = NFKB.read_bytes()
if hashlib.sha256(data).hexdigest() != NFKB_SHA256:
    raise SystemExit(f"{NFKB.name}: sha256 mismatch")
T_END, STEPS, RTOL, ATOL = 43200.0, 144, 1e-8, 1e-10
dm, model, values, species = load(data.decode())
res = sensitivities(dm, model, values, species, ["k_3"], ["IKK_st_a", "NFkB"],
                    T_END, STEPS, RTOL, ATOL)
k3 = values["k_3"].getInitialValue()
h = 1e-3 * k3
fd = {}
for target in ("IKK_st_a", "NFkB"):
    runs = []
    for v in (k3 + h, k3 - h):
        values["k_3"].setInitialValue(v)
        model.updateInitialValues(values["k_3"].getInitialValueReference())
        runs.append(time_course(dm, model, species, target, T_END, STEPS, RTOL, ATOL))
    values["k_3"].setInitialValue(k3)
    model.updateInitialValues(values["k_3"].getInitialValueReference())
    fd[target] = {t: (runs[0][t] - runs[1][t]) / (2 * h) for t in runs[0]}
print("part 2: Jaruszewicz-Blonska 2023, d/dk_3, where _rateLaw2 = k_deg + k_3")
for i, target in enumerate(("IKK_st_a", "NFkB")):
    peak = max(abs(x) for x in fd[target].values())
    worst = max(abs(res[t][i][0] - fd[target][t]) for t in fd[target]) / peak
    t_peak = max(fd[target], key=lambda t: abs(fd[target][t]))
    print(f"  {target}: at t = {t_peak:g}, sensitivities task {res[t_peak][i][0]:.6g}, "
          f"central differences {fd[target][t_peak]:.6g}; largest difference "
          f"{worst:.2f} of the column's peak")
    wrong |= worst > 0.01

if wrong:
    print("REPRODUCED: the sensitivities task leaves out a parameter's effect through a "
          "parameter set by an initial assignment (dA/dk1 = 0 where the exact value is -t A)")
else:
    print("NOT REPRODUCED: the sensitivities agree with the closed form and with "
          "finite differences")
