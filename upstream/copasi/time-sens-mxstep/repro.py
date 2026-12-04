"""COPASI's Time-Course Sensitivities stop at LSODA's step limit for one parameter of a
small binding model, while its time course takes milliseconds.

    python -m pip install -r requirements.txt
    python repro.py

Uses the COPASI Python API (python-copasi) only, on the SBML file next to this script
(Erickson et al. 2019, IGF1 binding to IGF1R: 27 species, 96 reactions), over 0-14400
in 48 steps at rtol = atol = 1e-8. The failing run takes about a minute.

IGF1_cold_total = IGF1_cold_conc*(NA*V_ref) and IGF1_hot_total = IGF1_hot_conc*(NA*V_ref)
(initial assignments) set the initial amounts of cold and hot IGF1; IGF1_cold_conc is 0
in the file, IGF1_hot_conc is 7e-12.
"""
import hashlib
import time
from pathlib import Path

import COPASI

HERE = Path(__file__).resolve().parent
MODEL = HERE / "igf1r_ligand_binding_erickson2019.xml"
MODEL_SHA256 = "fadccb8d1977732da1b1146f320b4847caf6698808d2b89724a3879c8d244c16"
T_END, STEPS, RTOL, ATOL = 14400.0, 48, 1e-8, 1e-8


def cn(obj):
    return COPASI.CRegisteredCommonName(obj.getCN().getString())


def setup(task):
    problem, method = task.getProblem(), task.getMethod()
    problem.setOutputStartTime(0.0)
    problem.setDuration(T_END)
    problem.setStepNumber(STEPS)
    problem.setAutomaticStepSize(False)
    problem.setTimeSeriesRequested(False)
    method.getParameter("Relative Tolerance").setDblValue(RTOL)
    method.getParameter("Absolute Tolerance").setDblValue(ATOL)
    return problem


def run(task, handler):
    before = COPASI.CCopasiMessage.size()
    t0 = time.perf_counter()
    ok = (task.initializeRawWithOutputHandler(COPASI.CCopasiTask.OUTPUT_UI, handler)
          and task.processRaw(True))
    seconds = time.perf_counter() - t0
    error = ""
    if not ok:
        text = COPASI.CCopasiMessage.getAllMessageText() if COPASI.CCopasiMessage.size() > before else ""
        lines = [line.strip() for line in text.splitlines()]
        start = next((i for i, line in enumerate(lines) if "integration failed" in line), 0)
        error = " ".join(line for line in lines[start:start + 6] if line)
    return ok, seconds, handler.getNumRowsDuring(), error


data = MODEL.read_bytes()
if hashlib.sha256(data).hexdigest() != MODEL_SHA256:
    raise SystemExit(f"{MODEL.name}: sha256 mismatch")
print(f"COPASI {COPASI.CVersion.VERSION.getVersion()} (python-copasi, no BASICO)")
dm = COPASI.CRootContainer.addDatamodel()
if not dm.importSBMLFromString(data.decode()):
    raise SystemExit("SBML import failed")
model = dm.getModel()
values = {model.getModelValue(i).getSBMLId(): model.getModelValue(i)
          for i in range(model.getNumModelValues())}
species = [model.getMetabolite(i) for i in range(model.getNumMetabs())]

task = dm.getTask("Time-Course")
setup(task)
handler = COPASI.CDataHandler()
handler.addDuringName(cn(model.getValueReference()))
ok, seconds, rows, error = run(task, handler)
print(f"Time-Course: ok={ok}, {seconds:.3f} s, {rows} output times {error}")

failed = []
for param in ("IGF1_hot_conc", "IGF1_cold_total", "IGF1_cold_conc"):
    task = dm.getTask("Time-Course Sensitivities")
    problem = setup(task)
    problem.clearParameterCNs()
    problem.clearTargetCNs()
    problem.addParameterCN(cn(values[param].getInitialValueReference()))
    for s in species:
        problem.addTargetCN(cn(s.getConcentrationReference()))
    handler = COPASI.CDataHandler()
    handler.addDuringName(cn(model.getValueReference()))
    ok, seconds, rows, error = run(task, handler)
    print(f"Time-Course Sensitivities to {param} (value {values[param].getInitialValue():g}): "
          f"ok={ok}, {seconds:.2f} s, {rows} of {STEPS + 1} output times {error}")
    if not ok:
        failed.append(param)

if "IGF1_cold_conc" in failed:
    print("REPRODUCED: the sensitivities to IGF1_cold_conc stop at LSODA's step limit")
else:
    print("NOT REPRODUCED: the sensitivities to IGF1_cold_conc finish")
