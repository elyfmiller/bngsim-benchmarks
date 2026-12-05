"""A species COPASI holds fixed and so leaves out of its time series: COPASI's
design (it records no Fixed entity), not its failure. Its column is filled at
COPASI's value only when COPASI and the SBML both say nothing changes it.

The SBML side runs on libsbml; COPASI's side on COPASI itself (skipped where the
environment has no BASICO), and on fakes for what COPASI never does on its own."""

from __future__ import annotations

import types
from pathlib import Path

import numpy as np
import pytest

from bench.capabilities import copasi_fixed, ode, ssa

_SPECIES = """      <species id="{id}" compartment="{c}" initialAmount="{v}" hasOnlySubstanceUnits="true"
               boundaryCondition="{b}" constant="false"/>"""


def _sbml(species, reactions="", rules="", events="", compartments=""):
    sp = "\n".join(_SPECIES.format(id=i, c=c, v=v, b=str(b).lower())
                   for i, c, v, b in species)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version1/core" level="3" version="1">
  <model id="m">
    <listOfCompartments>
      <compartment id="c" size="1" constant="true" spatialDimensions="3"/>
{compartments}
    </listOfCompartments>
    <listOfSpecies>
{sp}
    </listOfSpecies>
    <listOfParameters><parameter id="k" value="0.5" constant="true"/></listOfParameters>
    <listOfReactions>{reactions}</listOfReactions>
    {rules}
    {events}
  </model>
</sbml>
"""


def _ref(s, n=1):
    return f'<speciesReference species="{s}" stoichiometry="{n}" constant="true"/>'


def _reaction(rid, reactants, products, law="<ci>k</ci>"):
    return (f'<reaction id="{rid}" reversible="false">'
            f'<listOfReactants>{"".join(_ref(s) for s in reactants)}</listOfReactants>'
            f'<listOfProducts>{"".join(_ref(s) for s in products)}</listOfProducts>'
            f'<kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">{law}</math>'
            '</kineticLaw></reaction>')


MATH = '<math xmlns="http://www.w3.org/1998/Math/MathML">'
# A + K -> B + K: K is a catalyst, which no reaction changes (Barua 2013's I).
CATALYSED = _reaction("r1", ["A", "K"], ["B", "K"],
                      "<apply><times/><ci>k</ci><ci>A</ci><ci>K</ci></apply>")


@pytest.fixture
def catalysed(tmp_path):
    path = tmp_path / "catalysed.xml"
    path.write_text(_sbml([("A", "c", 10, False), ("B", "c", 0, False), ("K", "c", 2, False)],
                          reactions=CATALYSED))
    return path


def test_the_sbml_says_which_species_nothing_changes(tmp_path):
    pytest.importorskip("libsbml")
    path = tmp_path / "m.xml"
    path.write_text(_sbml(
        [("A", "c", 10, False), ("B", "c", 0, False), ("K", "c", 2, False),
         ("S", "c", 5, True), ("R", "c", 1, False), ("E", "c", 3, False),
         ("W", "v", 1, False), ("Z", "c", 0, False)],
        compartments='<compartment id="v" size="1" constant="false" spatialDimensions="3"/>',
        reactions=CATALYSED + _reaction("r2", ["S"], ["Z"]),
        rules=f'<listOfRules><rateRule variable="R">{MATH}<cn>1</cn></math></rateRule>'
              f'<rateRule variable="v">{MATH}<cn>1</cn></math></rateRule></listOfRules>',
        events=f'<listOfEvents><event id="e1" useValuesFromTriggerTime="true"><trigger '
               f'initialValue="false" persistent="true">{MATH}<apply><gt/><csymbol '
               'encoding="text" definitionURL="http://www.sbml.org/sbml/symbols/time">t'
               '</csymbol><cn>5</cn></apply></math></trigger><listOfEventAssignments>'
               f'<eventAssignment variable="E">{MATH}<cn>4</cn></math></eventAssignment>'
               '</listOfEventAssignments></event></listOfEvents>'))
    why = copasi_fixed.sbml_unchanged(path, ["A", "B", "K", "S", "R", "E", "W", "Z", "Q"])
    assert why["K"] is None  # a catalyst: net stoichiometry 0 in its one reaction
    assert why["S"] is None  # a boundary species a reaction consumes
    assert why["A"] == "reaction r1 changes it (net stoichiometry -1)"
    assert why["Z"] == "reaction r2 changes it (net stoichiometry 1)"
    assert why["R"] == "a rule sets it"
    assert why["E"] == "an event assigns it"
    assert why["W"] == "its compartment v can change size"
    assert why["Q"] == "no such species in the SBML"


class _Metab:
    def __init__(self, sid, *, fixed=False, used=True, conc=1.0, number=6.0):
        self.sid, self.fixed, self.used, self.conc, self.number = sid, fixed, used, conc, number

    def getSBMLId(self):
        return self.sid

    def getStatus(self):
        return 0 if self.fixed else 2

    def isUsed(self):
        return self.used

    def getConcentration(self):
        return self.conc

    def getValue(self):
        return self.number


def _fake_dm(monkeypatch, metabs):
    import sys

    cop = types.ModuleType("COPASI")
    cop.CModelEntity = types.SimpleNamespace(Status_FIXED=0)
    monkeypatch.setitem(sys.modules, "COPASI", cop)
    model = types.SimpleNamespace(compileIfNecessary=lambda: None,
                                  getNumMetabs=lambda: len(metabs),
                                  getMetabolite=lambda i: metabs[i])
    return types.SimpleNamespace(getModel=lambda: model)


def test_copasi_holds_fixed_what_it_declares_fixed_or_marks_unused(monkeypatch):
    dm = _fake_dm(monkeypatch, [_Metab("A"), _Metab("K", used=False, conc=2.0, number=12.0),
                                _Metab("S", fixed=True, conc=5.0)])
    assert copasi_fixed.copasi_fixed_values(dm, ["A", "K", "S"]) == \
        {"A": None, "K": 2.0, "S": 5.0}
    assert copasi_fixed.copasi_fixed_values(dm, ["K"], numbers=True) == {"K": 12.0}


def test_a_missing_species_is_filled_only_when_both_say_it_is_fixed(monkeypatch, catalysed):
    pytest.importorskip("libsbml")
    dm = _fake_dm(monkeypatch, [_Metab("A", used=False), _Metab("K", used=False, conc=2.0)])
    assert copasi_fixed.fixed_fill(catalysed, dm, ["K"]) == {"K": 2.0}
    assert copasi_fixed.fixed_fill(catalysed, dm, []) == {}
    # COPASI holds A fixed, but a reaction changes it: COPASI's failure, said so.
    with pytest.raises(RuntimeError, match=r"lacks 1 compared species that are not fixed: "
                                           r"A \(reaction r1 changes it"):
        copasi_fixed.fixed_fill(catalysed, dm, ["A", "K"])
    # The SBML says K is fixed, but COPASI does not hold it so: still a failure.
    dm = _fake_dm(monkeypatch, [_Metab("K", used=True)])
    with pytest.raises(RuntimeError, match=r"K \(COPASI does not hold it fixed\)"):
        copasi_fixed.fixed_fill(catalysed, dm, ["K"])


PROTO = {"t_start": 0, "t_end": 10, "n_steps": 10, "rtol": 1e-8, "atol": 1e-12}


@pytest.mark.parametrize("make", [
    lambda p: ode.CopasiSBML(p, ["A", "B", "K"], dict(PROTO, output_start=0)),
    lambda p: ode.CopasiODE(p, ["A()", "B()", "K()"], {"A()": "A", "B()": "B", "K()": "K"},
                            dict(PROTO)),
])
def test_real_copasi_leaves_out_a_catalyst_and_the_harness_fills_it(catalysed, make):
    pytest.importorskip("basico")
    eng = make(catalysed)
    df = eng.run()
    assert "K" not in df.columns and {"A", "B"} <= set(df.columns)  # COPASI's design
    traj = eng.trajectory(df)
    assert traj.shape == (11, 3)
    np.testing.assert_array_equal(traj[:, 2], np.full(11, 2.0))
    np.testing.assert_allclose(traj[:, 0] + traj[:, 1], 10.0, rtol=1e-6)
    assert traj[-1, 1] > 9.0  # A -> B ran, catalysed by K = 2
    assert eng.config()["fixed_species_filled"] == {"K": 2.0}
    # Reused, not re-decided, on the next (warm) run.
    np.testing.assert_array_equal(eng.trajectory(eng.warm()), traj)


def test_a_model_copasi_reports_whole_records_no_fill(tmp_path):
    pytest.importorskip("basico")
    path = tmp_path / "plain.xml"
    path.write_text(_sbml([("A", "c", 10, False), ("B", "c", 0, False)],
                          reactions=_reaction("r1", ["A"], ["B"],
                                              "<apply><times/><ci>k</ci><ci>A</ci></apply>")))
    eng = ode.CopasiSBML(path, ["A", "B"], dict(PROTO, output_start=0))
    assert eng.trajectory(eng.run()).shape == (11, 2)
    assert "fixed_species_filled" not in eng.config()


def test_real_copasi_ssa_fills_a_catalyst_at_its_particle_number(catalysed):
    pytest.importorskip("basico")
    eng = ssa.CopasiSSA(catalysed, ["A", "B", "K"], {"A": "A", "B": "B", "K": "K"},
                        {"t_end": 5.0, "n_steps": 10})
    traj = eng.trajectory(7)
    assert traj.shape == (11, 3)
    np.testing.assert_array_equal(traj[:, 2], np.full(11, 2.0))
    assert (traj[:, 0] + traj[:, 1] == 10).all()
    assert eng.config()["fixed_species_filled"] == {"K": 2.0}


def test_real_copasi_takes_the_sedmls_step_settings(catalysed):
    pytest.importorskip("basico")
    eng = ode.CopasiSBML(catalysed, ["A", "B", "K"],
                         dict(PROTO, output_start=0, max_step=0.25, max_steps=1234))
    eng.trajectory(eng.run())
    method = eng.dm.getTask("Time-Course").getMethod()
    assert method.getParameter("Max Internal Step Size").getDblValue() == 0.25
    assert method.getParameter("Max Internal Steps").getIntValue() == 1234
    rec = eng.config()["sedml_settings"]
    assert rec["max_step"]["applied"] == "LSODA Max Internal Step Size"
    assert rec["max_steps"]["applied"].startswith("LSODA Max Internal Steps")


@pytest.mark.parametrize("reduced", [False, True])
def test_real_copasi_takes_the_sedmls_reduction_setting(catalysed, reduced):
    pytest.importorskip("basico")
    eng = ode.CopasiSBML(catalysed, ["A", "B", "K"],
                         dict(PROTO, output_start=0, reduced_model=reduced))
    traj = eng.trajectory(eng.run())
    method = eng.dm.getTask("Time-Course").getMethod()
    assert method.getParameter("Integrate Reduced Model").getBoolValue() is reduced
    assert eng.config()["sedml_settings"]["reduced_model"] == {
        "kisao": "KISAO:0000216", "value": reduced, "applied": "LSODA Integrate Reduced Model"}
    np.testing.assert_allclose(traj[:, 0] + traj[:, 1], 10.0, rtol=1e-6)


def test_copasi_never_runs_uncapped_when_it_did_not_take_the_cap(catalysed, monkeypatch):
    pytest.importorskip("basico")
    eng = ode.CopasiSBML(catalysed, ["A", "B", "K"], dict(PROTO, output_start=0, max_step=0.25))
    df = eng.run()
    eng.dm.getTask("Time-Course").getMethod().getParameter(
        "Max Internal Step Size").setDblValue(0.0)
    with pytest.raises(RuntimeError, match="^UNSUPPORTED: COPASI's LSODA did not take"):
        eng.trajectory(df)


def test_the_filled_species_reach_the_record(catalysed):
    # The module's one record shape, as every COPASI adapter writes it.
    assert copasi_fixed.record({}) == {}
    assert copasi_fixed.record({"K": 2.0}) == {"fixed_species_filled": {"K": 2.0}}
    assert Path(catalysed).exists()
