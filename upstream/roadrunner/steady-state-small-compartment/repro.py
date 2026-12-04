"""libRoadRunner's steadyState() returns a state that is not a steady state, with no
error, when the compartment is small.

    python -m pip install -r requirements.txt
    python repro.py

1. A one-cycle phosphorylation model (E1 phosphorylates KKK, E2 dephosphorylates it,
   mass action through the enzyme complexes, in concentration units), solved with the
   compartment at four sizes. The steady-state concentrations do not depend on the size.
2. BIOMD0000000009 (Huang and Ferrell 1996), downloaded from a pinned URL and checked
   against its sha256, whose compartment has size 4e-12, at E1 = 1.12884e-5.
Each is compared with a time course from the same initial state to t = 1e6.
"""
import hashlib
import urllib.request

import numpy  # noqa: F401  (imported before roadrunner on purpose; harmless elsewhere)
import roadrunner

roadrunner.Logger.setLevel(roadrunner.Logger.LOG_ERROR)
print("libRoadRunner", roadrunner.__version__)

CYCLE = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="cycle">
    <listOfCompartments><compartment id="c" size="SIZE" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="E1" compartment="c" initialConcentration="1.12884e-5" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
      <species id="E2" compartment="c" initialConcentration="3e-4" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
      <species id="KKK" compartment="c" initialConcentration="3e-3" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
      <species id="P_KKK" compartment="c" initialConcentration="0" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
      <species id="E1_KKK" compartment="c" initialConcentration="0" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
      <species id="E2_P_KKK" compartment="c" initialConcentration="0" hasOnlySubstanceUnits="false" boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters>
      <parameter id="a" value="1000" constant="true"/>
      <parameter id="d" value="150" constant="true"/>
      <parameter id="k" value="150" constant="true"/>
    </listOfParameters>
    <listOfReactions>
      <reaction id="b1" reversible="true">
        <listOfReactants>
          <speciesReference species="E1" stoichiometry="1" constant="true"/>
          <speciesReference species="KKK" stoichiometry="1" constant="true"/>
        </listOfReactants>
        <listOfProducts><speciesReference species="E1_KKK" stoichiometry="1" constant="true"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>c</ci>
          <apply><minus/><apply><times/><ci>a</ci><ci>E1</ci><ci>KKK</ci></apply><apply><times/><ci>d</ci><ci>E1_KKK</ci></apply></apply></apply></math></kineticLaw>
      </reaction>
      <reaction id="c1" reversible="false">
        <listOfReactants><speciesReference species="E1_KKK" stoichiometry="1" constant="true"/></listOfReactants>
        <listOfProducts>
          <speciesReference species="E1" stoichiometry="1" constant="true"/>
          <speciesReference species="P_KKK" stoichiometry="1" constant="true"/>
        </listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>c</ci><ci>k</ci><ci>E1_KKK</ci></apply></math></kineticLaw>
      </reaction>
      <reaction id="b2" reversible="true">
        <listOfReactants>
          <speciesReference species="E2" stoichiometry="1" constant="true"/>
          <speciesReference species="P_KKK" stoichiometry="1" constant="true"/>
        </listOfReactants>
        <listOfProducts><speciesReference species="E2_P_KKK" stoichiometry="1" constant="true"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>c</ci>
          <apply><minus/><apply><times/><ci>a</ci><ci>E2</ci><ci>P_KKK</ci></apply><apply><times/><ci>d</ci><ci>E2_P_KKK</ci></apply></apply></apply></math></kineticLaw>
      </reaction>
      <reaction id="c2" reversible="false">
        <listOfReactants><speciesReference species="E2_P_KKK" stoichiometry="1" constant="true"/></listOfReactants>
        <listOfProducts>
          <speciesReference species="E2" stoichiometry="1" constant="true"/>
          <speciesReference species="KKK" stoichiometry="1" constant="true"/>
        </listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML"><apply><times/><ci>c</ci><ci>k</ci><ci>E2_P_KKK</ci></apply></math></kineticLaw>
      </reaction>
    </listOfReactions>
  </model>
</sbml>
"""

HUANG = ("https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
         "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000009/BIOMD0000000009_url.xml",
         "a82da27866e2ea32dd5a8447e2a2f294a8c0e7276e2ba3ded14b30c14e540fc1")


def steady(sbml, dose=None):
    """steadyState() as we call it: conserved-moiety analysis on, presimulation allowed,
    CVODE at rtol 1e-8, atol 1e-10; the solver's other settings are its defaults."""
    r = roadrunner.RoadRunner(sbml)
    r.conservedMoietyAnalysis = True
    integrator = r.getIntegrator()
    integrator.setValue("relative_tolerance", 1e-8)
    integrator.setValue("absolute_tolerance", 1e-10)
    r.getSteadyStateSolver().setValue("allow_presimulation", True)
    if dose:
        r.setValue(f"init([{dose[0]}])", dose[1])
        r.reset()
    return r, r.steadyState()


def integrated(sbml, dose=None):
    r = roadrunner.RoadRunner(sbml)
    integrator = r.getIntegrator()
    integrator.setValue("relative_tolerance", 1e-8)
    integrator.setValue("absolute_tolerance", 1e-10)
    if dose:
        r.setValue(f"init([{dose[0]}])", dose[1])
        r.reset()
    r.simulate(0, 1e6, 2)
    return r


wrong = []
print("\n1. one phosphorylation cycle; [P_KKK] at steady state")
for size in ("1", "1e-6", "1e-9", "4e-12"):
    sbml = CYCLE.replace("SIZE", size)
    r, ret = steady(sbml)
    t = integrated(sbml)
    ok = abs(r["[P_KKK]"] - t["[P_KKK]"]) <= 1e-4 * abs(t["[P_KKK]"])
    print(f"   size {size:>6}: steadyState() returned {ret:.3g}, [P_KKK] = {r['[P_KKK]']:.6g}; "
          f"time course to t = 1e6: {t['[P_KKK]']:.6g}{'' if ok else '   <-- wrong'}")
    if not ok:
        wrong.append(f"cycle at size {size}")

print("\n2. BIOMD0000000009 (compartment size 4e-12), E1 = 1.12884e-5")
data = urllib.request.urlopen(HUANG[0], timeout=120).read()
if hashlib.sha256(data).hexdigest() != HUANG[1]:
    raise SystemExit("BIOMD0000000009: sha256 mismatch")
text = data.decode("utf-8")
dose = ("E1", 1.12884e-5)
for label, sbml in (("as published", text), ("compartment size 1", text.replace('size="4E-12"', 'size="1"'))):
    r, ret = steady(sbml, dose)
    t = integrated(sbml, dose)
    ok = abs(r["[K]"] - t["[K]"]) <= 1e-4 * abs(t["[K]"])
    print(f"   {label}: steadyState() returned {ret:.3g}, [K] = {r['[K]']:.6g}, "
          f"[PP_K] = {r['[PP_K]']:.6g}; time course to t = 1e6: [K] = {t['[K]']:.6g}, "
          f"[PP_K] = {t['[PP_K]']:.6g}{'' if ok else '   <-- wrong'}")
    if not ok:
        wrong.append(f"BIOMD0000000009 {label}")

if wrong:
    print("\nREPRODUCED: steadyState() returned a state that is not the steady state, with no "
          "error, for: " + "; ".join(wrong))
else:
    print("\nNOT REPRODUCED: every steadyState() agrees with the time course")
