"""SBML events under each engine's exact SSA, on small models with exact answers.

Run from a checkout of this repository, in its environment, on a compute node:

    pixi run python docs/evidence/ssa_sbml_events.py [n]

Each model is run n times (default 1000) per engine, as the ssa-sbml harness runs it:
libRoadRunner's gillespie integrator with fixed output steps, one RoadRunner for every
run, resetAll() and a new seed before each; COPASI's direct method through the harness's
own adapter (bench.capabilities.ssa.CopasiSSA: quantity unit #, no step ceiling, a seed
per run); BNGsim's Model.from_sbml and run_replicates. Every event is SBML Level 3 with
initialValue = true and persistent = true, no delay; Y counts how often it fired.

time event      S := 1 when time > 100; X is made at rate S; a clock 0 -> Z at rate b.
                X(200) is Poisson(100) whatever b is.
true at t = 0   0 -> X at rate 1; event X <= 1. It is true from t = 0 and turns false
                at X = 2: it never fires.
turns false     X = 10, X -> 0 at rate 0.1 X; event X > 5 (or X > 5.5, the same
                trigger for whole counts): true from t = 0, it only turns false.
crosses up      0 -> X at rate 1; event X > 5: fires once, at X 5 -> 6 (by t = 40
                with probability 1 - 4e-12).
X == 3          0 -> X at rate 1: X passes 3 once, so the event fires once.
X < 2           0 -> X at rate 1: true from t = 0, turns false at X = 2: never fires.

Then the true-at-t = 0 model run after run on one RoadRunner: whether a run fires
depends on how the run before it ended.
"""
import math
import os
from collections import Counter
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
<model id="{id}" substanceUnits="item" timeUnits="second" extentUnits="item">
<listOfUnitDefinitions><unitDefinition id="per_second"><listOfUnits>
<unit kind="second" exponent="-1" scale="0" multiplier="1"/></listOfUnits></unitDefinition></listOfUnitDefinitions>
<listOfCompartments><compartment id="c" size="1" constant="true" spatialDimensions="3"/></listOfCompartments>
"""


def species(*decl):
    return "<listOfSpecies>" + "".join(
        f'<species id="{s}" compartment="c" initialAmount="{v}" hasOnlySubstanceUnits="true" '
        f'boundaryCondition="false" constant="false" substanceUnits="item"/>' for s, v in decl) + "</listOfSpecies>\n"


def params(*decl):
    return "<listOfParameters>" + "".join(
        f'<parameter id="{p}" value="{v}" constant="true"/>' for p, v in decl) + "</listOfParameters>\n"


def mathml(x):
    return f'<math xmlns="http://www.w3.org/1998/Math/MathML">{x}</math>'


def reaction(rid, reactants, products, law):
    r = "".join(f'<speciesReference species="{s}" stoichiometry="1" constant="true"/>' for s in reactants)
    p = "".join(f'<speciesReference species="{s}" stoichiometry="1" constant="true"/>' for s in products)
    return (f'<reaction id="{rid}" reversible="false">'
            + (f"<listOfReactants>{r}</listOfReactants>" if r else "")
            + (f"<listOfProducts>{p}</listOfProducts>" if p else "")
            + f"<kineticLaw>{mathml(law)}</kineticLaw></reaction>")


def event(eid, trigger, assigns, initial="true"):
    a = "".join(f'<eventAssignment variable="{v}">{mathml(m)}</eventAssignment>' for v, m in assigns)
    return (f'<event id="{eid}" useValuesFromTriggerTime="true"><trigger initialValue="{initial}" '
            f'persistent="true">{mathml(trigger)}</trigger><listOfEventAssignments>{a}'
            f"</listOfEventAssignments></event>")


def model(mid, sp, pa, rx, ev):
    return (HEAD.format(id=mid) + species(*sp) + (params(*pa) if pa else "")
            + "<listOfReactions>" + "".join(rx) + "</listOfReactions>\n"
            + "<listOfEvents>" + "".join(ev) + "</listOfEvents>\n</model></sbml>\n")


ci = lambda s: f"<ci>{s}</ci>"  # noqa: E731
cn = lambda v: f"<cn>{v}</cn>"  # noqa: E731


def r1(b):
    return model("R1", [("S", 0), ("X", 0), ("Z", 0)], [("k", 1), ("b", b)],
                 [reaction("make_X", ["S"], ["S", "X"],
                           f"<apply><times/>{ci('k')}{ci('S')}</apply>"),
                  reaction("clock", [], ["Z"], ci("b"))],
                 [event("on", f"<apply><gt/><csymbol encoding='text' definitionURL="
                        f"'http://www.sbml.org/sbml/symbols/time'>t</csymbol>{cn(100)}</apply>",
                        [("S", cn(1))])])


R2 = model("R2", [("X", 0), ("Y", 0)], [("k", 1)],
           [reaction("make_X", [], ["X"], ci("k"))],
           [event("low", f"<apply><leq/>{ci('X')}{cn(1)}</apply>", [("Y", cn(1))])])





def birth(trig):
    return model("B", [("X", 0), ("Y", 0)], [("k", 1)],
                 [reaction("make_X", [], ["X"], ci("k"))],
                 [event("e", trig, [("Y", f"<apply><plus/>{ci('Y')}{cn(1)}</apply>")])])


def decay(trig):
    return model("D", [("X", 10), ("Y", 0)], [("d", 0.1)],
                 [reaction("decay", ["X"], [], f"<apply><times/>{ci('d')}{ci('X')}</apply>")],
                 [event("e", trig, [("Y", f"<apply><plus/>{ci('Y')}{cn(1)}</apply>")])])


def rel(op, a, b):
    return f"<apply><{op}/>{a}{b}</apply>"


def run_rr(path, sel, t_end, n_steps, n, seed0):
    import roadrunner
    rr = roadrunner.RoadRunner(path)
    rr.setIntegrator("gillespie")
    rr.getIntegrator().setValue("variable_step_size", False)
    rr.timeCourseSelections = ["time"] + sel
    out = []
    for i in range(n):
        rr.resetAll()
        rr.getIntegrator().setValue("seed", seed0 + i)
        out.append(np.array(rr.simulate(0, t_end, n_steps + 1))[:, 1:])
    return np.stack(out)


def run_copasi(path, sel, t_end, n_steps, n, seed0):
    from bench.capabilities.ssa import CopasiSSA
    c = CopasiSSA(path, sel, {s: s for s in sel}, {"t_end": t_end, "n_steps": n_steps})
    return np.stack([c.trajectory(seed0 + i) for i in range(n)])


def run_bngsim(path, sel, t_end, n_steps, n, seed0):
    import bngsim
    sim = bngsim.Simulator(bngsim.Model.from_sbml(path), method="ssa")
    res = sim.run_replicates(n, seed=seed0, t_span=(0.0, t_end), n_points=n_steps + 1)
    cols = [list(res[0].species_names).index(s) for s in sel]
    return np.stack([np.array(r.species, dtype=float)[:, cols] for r in res])


RUN = {"libRoadRunner": (run_rr, 20000001), "COPASI": (run_copasi, 30000001),
       "BNGsim": (run_bngsim, 1)}


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    import bngsim
    import COPASI
    import roadrunner
    roadrunner.Logger.disableConsoleLogging()  # its time-event warning, on every run
    print(f"libRoadRunner {roadrunner.__version__}, COPASI {COPASI.CVersion.VERSION.getVersion()}, "
          f"bngsim {bngsim.__version__}; {n} runs per engine and model\n")
    tmp = Path(tempfile.mkdtemp(prefix="ssa-events-", dir=os.environ.get("TMPDIR")))
    up6 = 1 - sum(math.exp(-40) * 40 ** j / math.factorial(j) for j in range(6))
    cases = [
        ("time event, b = 0.01", r1(0.01), "X", 200, "mean X(200)", 100.0),
        ("time event, b = 0", r1(0), "X", 200, "mean X(200)", 100.0),
        ("true at t = 0: X <= 1", R2, "Y", 40, "firings", 0.0),
        ("turns false: X > 5", decay(rel("gt", ci("X"), cn(5))), "Y", 40, "firings", 0.0),
        ("turns false: X > 5.5", decay(rel("gt", ci("X"), cn(5.5))), "Y", 40, "firings", 0.0),
        ("crosses up: X > 5", birth(rel("gt", ci("X"), cn(5))), "Y", 40, "firings", up6),
        ("X == 3", birth(rel("eq", ci("X"), cn(3))), "Y", 40, "firings", 1.0),
        ("X < 2", birth(rel("lt", ci("X"), cn(2))), "Y", 40, "firings", 0.0),
    ]
    print("| model | quantity | exact | " + " | ".join(RUN) + " |")
    print("|---|---|--:|" + "--:|" * len(RUN))
    notes = []
    for label, text, var, t_end, what, exact in cases:
        path = tmp / "m.xml"
        path.write_text(text)
        cells = []
        for eng, (fn, seed0) in RUN.items():
            sel = ["X", "Y"] if var == "Y" else ["X"]
            a = fn(str(path), sel, float(t_end), 400, n, seed0)
            v = a[:, -1, sel.index(var)]
            cells.append(f"{v.mean():.3f}" if v.std() == 0 else
                         f"{v.mean():.3f} +- {v.std(ddof=1) / math.sqrt(n):.3f}")
            if var == "Y" and exact == 0.0 and v.mean() > 0:
                # where it fired: X in the output rows before and where Y first changes
                first = np.argmax(a[:, :, 1] > 0, axis=1)
                moves = Counter((int(a[i, first[i] - 1, 0]), int(a[i, first[i], 0]))
                                for i in range(n) if a[i, -1, 1] > 0 and first[i] > 0)
                (frm, to), k = moves.most_common(1)[0]
                notes.append(f"{eng} on '{label}': in {k} of its {int((v > 0).sum())} runs that "
                             f"fire, Y first changes in the output row where X goes {frm} -> {to}")
        print(f"| {label} | {what} | {exact:.5g} | " + " | ".join(cells) + " |")
    print()
    for line in notes:
        print("-", line)
    # one RoadRunner, run after run, on the true-at-t = 0 model
    path = tmp / "R2.xml"
    path.write_text(R2)
    rr = roadrunner.RoadRunner(str(path))
    rr.setIntegrator("gillespie")
    rr.getIntegrator().setValue("variable_step_size", False)
    rr.timeCourseSelections = ["time", "X", "Y"]

    def run(t_end, seed):
        rr.resetAll()
        rr.getIntegrator().setValue("seed", seed)
        r = np.array(rr.simulate(0, t_end, 3))
        return int(r[-1, 1]), int(r[-1, 2])

    print("\nX <= 1 on one RoadRunner, run after run (exact: Y = 0 always):")
    x, y = run(20, 1)
    print(f"  first run after loading, to t = 20: X = {x}, Y = {y}")
    x, y = run(20, 2)
    print(f"  next run, to t = 20 (the last one ended at X > 1, the trigger false): "
          f"X = {x}, Y = {y}")
    seed = 3
    while True:  # a short run that ends at X = 1, with the trigger true
        x, y = run(1.0, seed)
        if x == 1:
            break
        seed += 1
    print(f"  next run, to t = 1, seed {seed}: X = {x}, Y = {y} (it ends with the trigger true)")
    x, y = run(20, 2)
    print(f"  next run, to t = 20, the same seed as the second run: X = {x}, Y = {y}")


if __name__ == "__main__":
    main()
