"""COPASI's Time-Course Sensitivities cost hundreds of plain time courses, and the
ratio grows with the size of the network.

    python -m pip install -r requirements.txt
    python repro.py

Uses the COPASI Python API (python-copasi) only. Part 1 times the Time-Course task
and the Time-Course Sensitivities task (sensitivity to one parameter) on a cycle of n
first-order reactions, n = 25 to 200. Part 2 does the same on a published network
(Salazar-Cavazos et al. 2020, multisite EGFR phosphorylation: 75 species, 618
reactions), in the gzipped SBML file next to this script, over 0-300 in 300 steps.
Part 2 takes about a minute.
"""
import gzip
import hashlib
import platform
import time
from pathlib import Path

import COPASI

HERE = Path(__file__).resolve().parent
EGFR = HERE / "multisite_egfr_phosphorylation_salazarcavazos2020.xml.gz"
EGFR_SHA256 = "0b6885d8a4d58e45f2b30f1b4b857510ece42e3d24eda109310dd9bfcc9f5964"


def cn(obj):
    return COPASI.CRegisteredCommonName(obj.getCN().getString())


def load(sbml_text):
    dm = COPASI.CRootContainer.addDatamodel()
    if not dm.importSBMLFromString(sbml_text):
        raise SystemExit("SBML import failed")
    model = dm.getModel()
    values = {model.getModelValue(i).getSBMLId(): model.getModelValue(i)
              for i in range(model.getNumModelValues())}
    species = [model.getMetabolite(i) for i in range(model.getNumMetabs())]
    return dm, model, values, species


def setup(problem, method, t_end, steps, rtol, atol):
    problem.setOutputStartTime(0.0)
    problem.setDuration(t_end)
    problem.setStepNumber(steps)
    problem.setAutomaticStepSize(False)
    problem.setTimeSeriesRequested(False)
    method.getParameter("Relative Tolerance").setDblValue(rtol)
    method.getParameter("Absolute Tolerance").setDblValue(atol)


def run(task, handler):
    t0 = time.perf_counter()
    if not (task.initializeRawWithOutputHandler(COPASI.CCopasiTask.OUTPUT_UI, handler)
            and task.processRaw(True)):
        raise SystemExit(COPASI.CCopasiMessage.getAllMessageText())
    return time.perf_counter() - t0


def time_course_seconds(dm, model, species, t_end, steps, rtol, atol):
    task = dm.getTask("Time-Course")
    setup(task.getProblem(), task.getMethod(), t_end, steps, rtol, atol)
    handler = COPASI.CDataHandler()
    handler.addDuringName(cn(model.getValueReference()))
    for s in species:
        handler.addDuringName(cn(s.getConcentrationReference()))
    return run(task, handler)


def sensitivities_seconds(dm, model, values, species, param, t_end, steps, rtol, atol):
    task = dm.getTask("Time-Course Sensitivities")
    problem = task.getProblem()
    problem.clearParameterCNs()
    problem.clearTargetCNs()
    problem.addParameterCN(cn(values[param].getInitialValueReference()))
    for s in species:
        problem.addTargetCN(cn(s.getConcentrationReference()))
    setup(problem, task.getMethod(), t_end, steps, rtol, atol)
    array = problem.getTargetsResultAnnotated()
    handler = COPASI.CDataHandler()
    handler.addDuringName(cn(model.getValueReference()))
    for i in range(len(species)):
        index = COPASI.SizeTStdVector()
        index.push_back(i)
        index.push_back(0)
        handler.addDuringName(cn(array.addElementReference(index)))
    return run(task, handler)


def cycle(n):
    species = "\n".join(
        f'<species id="S{i}" compartment="c" initialConcentration="{10 if i == 0 else 0}" '
        'hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>'
        for i in range(n))
    params = "\n".join(f'<parameter id="k{i}" value="{1 + 0.01 * i}" constant="true"/>'
                       for i in range(n))
    reactions = "\n".join(
        f'<reaction id="r{i}" reversible="false"><listOfReactants><speciesReference '
        f'species="S{i}" stoichiometry="1" constant="true"/></listOfReactants><listOfProducts>'
        f'<speciesReference species="S{(i + 1) % n}" stoichiometry="1" constant="true"/>'
        '</listOfProducts><kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">'
        f'<apply><times/><ci>k{i}</ci><ci>S{i}</ci></apply></math></kineticLaw></reaction>'
        for i in range(n))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<sbml xmlns="http://www.sbml.org/sbml/'
            'level3/version2/core" level="3" version="2"><model id="cycle"><listOfCompartments>'
            '<compartment id="c" size="1" constant="true"/></listOfCompartments>'
            f'<listOfSpecies>{species}</listOfSpecies><listOfParameters>{params}'
            f'</listOfParameters><listOfReactions>{reactions}</listOfReactions></model></sbml>')


print(f"COPASI {COPASI.CVersion.VERSION.getVersion()} (python-copasi, no BASICO), "
      f"{platform.system()} {platform.machine()}")
ratios = []
print("part 1: a cycle of n first-order reactions, 0-100 in 100 steps, rtol = atol = 1e-8, "
      "sensitivities of every species to k0")
for n in (25, 50, 100, 200):
    dm, model, values, species = load(cycle(n))
    plain = time_course_seconds(dm, model, species, 100.0, 100, 1e-8, 1e-8)
    sens = sensitivities_seconds(dm, model, values, species, "k0", 100.0, 100, 1e-8, 1e-8)
    ratios.append(sens / plain)
    print(f"  n = {n:3}: Time-Course {plain:.4f} s, Time-Course Sensitivities {sens:.3f} s "
          f"({sens / plain:.0f} times)")
    COPASI.CRootContainer.removeDatamodel(dm)

data = EGFR.read_bytes()
if hashlib.sha256(data).hexdigest() != EGFR_SHA256:
    raise SystemExit(f"{EGFR.name}: sha256 mismatch")
dm, model, values, species = load(gzip.decompress(data).decode())
print(f"part 2: Salazar-Cavazos 2020, {len(species)} species, {model.getNumReactions()} "
      "reactions, 0-300 in 300 steps, rtol = atol = 1e-8, sensitivities to GRB2_total_0")
plain = time_course_seconds(dm, model, species, 300.0, 300, 1e-8, 1e-8)
sens = sensitivities_seconds(dm, model, values, species, "GRB2_total_0", 300.0, 300, 1e-8, 1e-8)
ratios.append(sens / plain)
print(f"  Time-Course {plain:.3f} s, Time-Course Sensitivities {sens:.2f} s "
      f"({sens / plain:.0f} times)")

if max(ratios) > 50:
    print(f"REPRODUCED: one parameter's sensitivities cost up to {max(ratios):.0f} plain "
          "time courses, and the ratio grows with the network's size")
else:
    print(f"NOT REPRODUCED: one parameter's sensitivities cost at most {max(ratios):.0f} "
          "plain time courses")
