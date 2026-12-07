"""With AMICI_IMPORT_NPROCS > 1, AMICI's import pool computes derivatives of powers
without AMICI's patch of sympy's Pow derivative, so a model whose power has a base that
starts at 0 builds into one that fails.

    python -m pip install -r requirements.txt
    python repro.py

1. The patch (`_custom_pow_eval_derivative`) is set by `_monkeypatch_sympy` in the
   importing process only. With it active, the pool's workers still have sympy's own
   `Pow._eval_derivative`, and d/dx (x/K)**h comes out as h*(x/K)**h/x there, against
   h*(x/K)**(h - 1)/K in the importing process.
2. A model: x starts at 0 and decays, so it stays at 0, and z1..z8 are each made at rate 1
   and removed at rate (x/K)**h * z_i, with K = 1 and h = 2 (parameters), so z_i(t) = t.
   Its dwdx has 17 entries; AMICI computes a Jacobian in its pool only if it has at least
   16 (`_MIN_PARALLEL_ELEMENTS`). The model is built with AMICI_IMPORT_NPROCS=1 and with
   AMICI_IMPORT_NPROCS=2, and both builds are simulated.
"""
import os
import shutil
import tempfile
from pathlib import Path

import numpy as np
import sympy as sp

MATH = 'xmlns="http://www.w3.org/1998/Math/MathML"'


def min_parallel():
    """The fewest Jacobian entries that AMICI computes in its pool."""
    from amici._symbolic import sympy_utils as su
    return max(16, getattr(su, "_MIN_PARALLEL_ELEMENTS", 16))


def sbml(n_z):
    def reaction(rid, law, reactant=None, product=None, modifier=None):
        parts = [f'      <reaction id="{rid}" reversible="false">']
        for tag, sid in (("listOfReactants", reactant), ("listOfProducts", product)):
            if sid:
                parts.append(f'        <{tag}><speciesReference species="{sid}" '
                             f'stoichiometry="1" constant="true"/></{tag}>')
        if modifier:
            parts.append(f'        <listOfModifiers><modifierSpeciesReference '
                         f'species="{modifier}"/></listOfModifiers>')
        parts += [f"        <kineticLaw><math {MATH}>{law}</math></kineticLaw>",
                  "      </reaction>"]
        return "\n".join(parts)

    hill = ("<apply><power/><apply><divide/><ci> x </ci><ci> K </ci></apply>"
            "<ci> h </ci></apply>")
    zs = [f"z{i}" for i in range(1, n_z + 1)]
    species = "\n".join(
        f'      <species id="{s}" compartment="c" initialAmount="0" '
        'hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>'
        for s in ["x"] + zs)
    reactions = [reaction("x_decay", "<ci> x </ci>", reactant="x")]
    for z in zs:
        reactions.append(reaction(f"make_{z}", "<cn> 1 </cn>", product=z))
        reactions.append(reaction(f"remove_{z}", f"<apply><times/>{hill}<ci> {z} </ci></apply>",
                                  reactant=z, modifier="x"))
    reactions = "\n".join(reactions)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="pow_at_zero">
    <listOfCompartments>
      <compartment id="c" spatialDimensions="3" size="1" constant="true"/>
    </listOfCompartments>
    <listOfSpecies>
{species}
    </listOfSpecies>
    <listOfParameters>
      <parameter id="K" value="1" constant="true"/>
      <parameter id="h" value="2" constant="true"/>
    </listOfParameters>
    <listOfReactions>
{reactions}
    </listOfReactions>
  </model>
</sbml>
"""


def is_patched(_=None):
    from amici._symbolic import sympy_utils as su
    return sp.Pow._eval_derivative is su._custom_pow_eval_derivative


def worker_state(_):
    return os.getpid(), is_patched()


def where_patched(n_rows):
    """With the patch active (as during import): is it active here and in each of the
    pool's workers, and d/dx (x/K)**h here and through the pool (smart_jacobian)."""
    from amici._symbolic import sympy_utils as su

    @su._monkeypatch_sympy
    def look():
        x, K, h = sp.symbols("x K h")
        f = sp.Matrix([(x / K) ** h] * n_rows)
        os.environ["AMICI_IMPORT_NPROCS"] = "1"
        serial = su.smart_jacobian(f, sp.Matrix([x]))[0, 0]
        os.environ["AMICI_IMPORT_NPROCS"] = "2"
        pooled = su.smart_jacobian(f, sp.Matrix([x]))[0, 0]
        workers = dict(su._get_pool(2).map(worker_state, range(32), chunksize=1))
        return is_patched(), [workers[pid] for pid in sorted(workers)], serial, pooled

    try:
        return look()
    finally:
        os.environ["AMICI_IMPORT_NPROCS"] = "1"


def build_and_simulate(path, name, nprocs, times, work):
    from amici import SbmlImporter, import_model_module
    from amici.sim.sundials import run_simulation

    os.environ["AMICI_IMPORT_NPROCS"] = str(nprocs)
    outdir = work / name
    try:
        SbmlImporter(str(path)).sbml2amici(name, outdir, generate_sensitivity_code=False,
                                           verbose=False)
    finally:
        os.environ["AMICI_IMPORT_NPROCS"] = "1"
    model = import_model_module(name, outdir).get_model()
    model.set_timepoints(times)
    rdata = run_simulation(model, model.create_solver())
    return outdir, rdata


def generated(outdir, name, files=("dwdx.cpp", "dwdw.cpp")):
    """The right-hand sides of the generated assignments in ``files``, without the
    model's name."""
    out = {}
    for f in files:
        p = outdir / f
        if p.exists():
            code = [ln.split("//")[0].strip() for ln in p.read_text().replace(name, "M")
                    .splitlines()]
            out[f] = [ln for ln in code if " = " in ln and ln.endswith(";")
                      and not ln.startswith(("const ", "realtype "))]
    return out


def main():
    import json
    from importlib.metadata import PackageNotFoundError, distribution

    import amici

    try:  # the commit, for an install from git
        vcs = json.loads(distribution("amici").read_text("direct_url.json") or "{}")["vcs_info"]
    except (PackageNotFoundError, KeyError, ValueError):
        vcs = None
    print("amici", amici.__version__ + (f" (git {vcs['commit_id'][:7]})" if vcs else ""))
    n = min_parallel()
    here, there, serial, pooled = where_patched(n)
    print("1. patch active in the importing process:", here, "| in the pool's workers:", there)
    print("   d/dx (x/K)**h, AMICI_IMPORT_NPROCS=1:", serial)
    print("   d/dx (x/K)**h, AMICI_IMPORT_NPROCS=2:", pooled)
    x, K, h = sp.symbols("x K h")
    with np.errstate(all="ignore"):  # in floating point, as the generated C++ evaluates it
        at0 = [sp.lambdify((x, K, h), d)(*np.array([0.0, 1.0, 2.0])) for d in (serial, pooled)]
    print("   at x = 0, K = 1, h = 2:", *at0)
    # the pool's derivative divides by x, the importing process's does not
    derivative_differs = (sp.denom(sp.together(pooled)).has(x)
                          and not sp.denom(sp.together(serial)).has(x))

    work = Path(tempfile.mkdtemp())
    path = work / "pow_at_zero.xml"
    path.write_text(sbml(n // 2))  # dwdx: 2 * (n // 2) + 1 entries
    times = np.array([0.0, 1.0, 2.0])
    expected = times
    print(f"2. z1 at t = {times.tolist()}: expected {np.round(expected, 6).tolist()}")
    runs = {}
    for nprocs in (1, 2):
        name = f"pow_at_zero_np{nprocs}"
        outdir, rdata = build_and_simulate(path, name, nprocs, times, work)
        z1 = rdata.by_id("z1")
        ok = rdata.status == 0 and np.allclose(z1, expected, rtol=1e-4, atol=1e-6)
        runs[nprocs] = (rdata.status, ok, generated(outdir, name))
        print(f"   AMICI_IMPORT_NPROCS={nprocs}: status {rdata.status}; z1 = "
              f"{np.round(z1, 6).tolist()}")
    shutil.rmtree(work, ignore_errors=True)
    a, b = runs[1][2], runs[2][2]
    code_differs = a != b
    for f in sorted(set(a) | set(b)):
        diff = [(s1, s2) for s1, s2 in zip(a.get(f, []), b.get(f, [])) if s1 != s2]
        if diff:
            print(f"   {f} differs in {len(diff)} of {len(a[f])} entries, e.g.:")
            print(f"     AMICI_IMPORT_NPROCS=1: {diff[0][0]}")
            print(f"     AMICI_IMPORT_NPROCS=2: {diff[0][1]}")
        elif len(a.get(f, [])) != len(b.get(f, [])):
            print(f"   {f}: {len(a.get(f, []))} entries serial, {len(b.get(f, []))} parallel")

    serial_ok, parallel_ok = runs[1][1], runs[2][1]
    if derivative_differs and code_differs and serial_ok and not parallel_ok:
        print(f"REPRODUCED: the pool's workers lack the Pow-derivative patch "
              f"({there}); built with AMICI_IMPORT_NPROCS=2 the model fails "
              f"(status {runs[2][0]}), with AMICI_IMPORT_NPROCS=1 it gives z1 = t "
              "(status 0)")
    else:
        print(f"NOT REPRODUCED: workers patched {there}, derivative differs "
              f"{derivative_differs}, generated code differs {code_differs}; serial build "
              f"ok {serial_ok}, parallel build ok {parallel_ok}")


if __name__ == "__main__":  # the import pool's workers re-import this module
    main()
