"""AMICI's code generation for a network with many reactions spends most of its time on
dwdw, whose recursion depth it finds with dense matrices of n_w x n_w entries.

    python -m pip install -r requirements.txt
    python repro.py                      # synthetic networks, code generation only
    python repro.py --sizes 1000 2000 4000 8000
    python repro.py --marm2 [--budget 3600] [--stacks 240]

The synthetic network has N reactions X_i -> P, reaction i at rate k*X_i*g, where g is an
assignment rule (g = P), so n_w = N + 1 (N fluxes and g) and dwdw has N nonzeros, the
fluxes' dependence on g. Each size runs
SbmlImporter.sbml2amici(generate_sensitivity_code=False, observation_model=[],
compile=False) and reports AMICI's own step timings.

--marm2 runs the whole import, compilation included, on Froehlich et al. 2023's MARM2
model (MAPK signaling under RAF and MEK inhibitors): BioNetGen's network of the authors'
BNGL (1612 species, 17516 mass-action reactions, 414 parameters, 58 assignment rules),
written as SBML (frohlich2023_marm2_network.xml.gz, next to this script; its sha256 is
checked), as a benchmark runs it (generate_sensitivity_code=False, AMICI's defaults
otherwise), and stops it at --budget seconds (default 3600), saying which step it was in.
--stacks prints the Python stack of the import every SECONDS.

Each import runs in a child process; the first line printed names AMICI's version.
"""
import argparse
import gzip
import hashlib
import logging
import os
import re
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARM2 = HERE / "frohlich2023_marm2_network.xml.gz"
MARM2_SHA256 = "4acea4a978c562c63e75189adb88c691c85d4932f50fb4f13be85da24291edcd"
# AMICI's top-level steps, in the order sbml2amici runs them.
STEPS = ("importing SBML", "generating cpp code", "compiling cpp code")
FINISHED = re.compile(r"Finished (\w[\w .]*?)\s*\+*\s*\(([0-9.E+-]+)s\)")


def synthetic_sbml(n):
    species = "".join(
        f'<species id="{s}" compartment="c" initialConcentration="1" '
        'hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>'
        for s in [f"X{i}" for i in range(n)] + ["P"])
    reactions = "".join(
        f'<reaction id="r{i}" reversible="false"><listOfReactants>'
        f'<speciesReference species="X{i}" stoichiometry="1" constant="true"/></listOfReactants>'
        '<listOfProducts><speciesReference species="P" stoichiometry="1" constant="true"/>'
        '</listOfProducts><kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">'
        f'<apply><times/><ci>k</ci><ci>X{i}</ci><ci>g</ci></apply>'
        '</math></kineticLaw></reaction>' for i in range(n))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
<model id="synthetic_{n}">
<listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
<listOfSpecies>{species}</listOfSpecies>
<listOfParameters><parameter id="k" value="0.1" constant="true"/>
<parameter id="g" constant="false"/></listOfParameters>
<listOfRules><assignmentRule variable="g">
<math xmlns="http://www.w3.org/1998/Math/MathML"><ci>P</ci></math></assignmentRule></listOfRules>
<listOfReactions>{reactions}</listOfReactions>
</model></sbml>
"""


def child(sbml, outdir, options):
    import amici

    if options and options[-1].startswith("stacks="):
        import faulthandler

        faulthandler.dump_traceback_later(float(options.pop()[7:]), repeat=True,
                                          file=sys.stdout)
    logging.basicConfig(level=logging.DEBUG, stream=sys.stdout,
                        format="%(name)s %(levelname)s %(message)s")
    kw = {"generate_sensitivity_code": False, "verbose": logging.DEBUG}
    if "synthetic" in options:
        kw.update(observation_model=[], compile=False)
    amici.SbmlImporter(sbml).sbml2amici("repro_model", outdir, **kw)
    print("SBML2AMICI DONE", flush=True)


def run_child(sbml, outdir, options, budget, show):
    """sbml2amici in a child process: (finished, {step: seconds}, elapsed)."""
    t0 = time.perf_counter()
    proc = subprocess.Popen([sys.executable, "-I", __file__, "--child", str(sbml), str(outdir),
                             ",".join(options) or "-"], stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, start_new_session=True)
    done, steps = [], {}

    def read():
        for line in proc.stdout:
            line = line.rstrip()
            if "SBML2AMICI DONE" in line:
                done.append(True)
            m = FINISHED.search(line) if line.startswith("amici") else None
            if m:
                steps.setdefault(m.group(1).strip(), float(m.group(2)))
            if show(line, m):
                print(f"{time.perf_counter() - t0:8.0f} s  {line}", flush=True)

    reader = threading.Thread(target=read, daemon=True)
    reader.start()
    try:
        proc.wait(timeout=budget)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        proc.wait()
    reader.join(timeout=10)
    return bool(done), steps, time.perf_counter() - t0


def synthetic(sizes, work):
    rows = []
    for n in sizes:
        sbml = work / f"synthetic_{n}.xml"
        sbml.write_text(synthetic_sbml(n))
        ok, steps, total = run_child(sbml, work / f"synthetic_{n}", ["synthetic"], None,
                                     lambda line, m: False)
        if not ok:
            raise SystemExit(f"N = {n}: sbml2amici failed")
        rows.append((n, total, steps.get("computing dwdw", 0.0), steps.get("computing dwdx", 0.0),
                     steps.get("computing dxdotdw", 0.0)))
        print(f"N = {n:5d}: code generation {total:7.1f} s; computing dwdw {rows[-1][2]:7.1f} s, "
              f"dwdx {rows[-1][3]:6.1f} s, dxdotdw {rows[-1][4]:6.1f} s", flush=True)
    (n1, _, d1, _, _), (n2, _, d2, _, _) = rows[-2], rows[-1]
    exponent = (__import__("math").log(d2 / d1) / __import__("math").log(n2 / n1)
                if d1 > 0 and d2 > 0 else float("nan"))
    print(f"computing dwdw grows as N^{exponent:.1f} from N = {n1} to {n2}")
    if exponent > 2.0:
        print(f"REPRODUCED: computing dwdw grows as N^{exponent:.1f} (from {d1:.1f} s at "
              f"N = {n1} to {d2:.1f} s at N = {n2})")
    else:
        print(f"NOT REPRODUCED: computing dwdw grows as N^{exponent:.1f}")


def marm2(work, budget, stacks):
    data = gzip.decompress(MARM2.read_bytes())
    if hashlib.sha256(data).hexdigest() != MARM2_SHA256:
        raise SystemExit(f"{MARM2.name}: sha256 mismatch")
    sbml = work / "frohlich2023_marm2_network.xml"
    sbml.write_bytes(data)
    print(f"{sbml.name}: {len(data) / 1e6:.1f} MB; output in {work}", flush=True)

    def show(line, m):
        if m:  # AMICI's top-level steps (INFO), and any sub-step of a second or more
            return " INFO " in line or float(m.group(2)) >= 1.0
        return bool(stacks) and line.startswith(("Timeout (", "Thread ", '  File "'))

    options = [f"stacks={stacks}"] if stacks else []
    ok, steps, total = run_child(sbml, work / "repro_model", options, budget, show)
    for step in STEPS:
        print(f"  {step}: " + (f"{steps[step]:.0f} s" if step in steps else "not finished"))
    if ok:
        print(f"NOT REPRODUCED: sbml2amici finished in {total:.0f} s")
    else:
        step = next((s for s in STEPS if s not in steps), "?")
        print(f"REPRODUCED: sbml2amici did not finish within {budget:.0f} s (stopped in: {step})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sizes", type=int, nargs="+", default=[1000, 2000, 4000])
    ap.add_argument("--marm2", action="store_true")
    ap.add_argument("--budget", type=float, default=3600.0)
    ap.add_argument("--stacks", type=float, metavar="SECONDS")
    ap.add_argument("--child", nargs=3, help=argparse.SUPPRESS)
    args = ap.parse_args()
    if args.child:
        opts = [] if args.child[2] == "-" else args.child[2].split(",")
        return child(args.child[0], args.child[1], opts)

    import amici

    print("amici", amici.__version__, flush=True)
    work = Path(tempfile.mkdtemp(prefix="amici-repro-"))
    if args.marm2:
        marm2(work, args.budget, args.stacks)
    else:
        synthetic(args.sizes, work)


if __name__ == "__main__":
    main()
