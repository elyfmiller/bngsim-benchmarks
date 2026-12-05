"""Species COPASI leaves out of its time series because it holds them fixed.

COPASI records in a time series only what its math container does not hold Fixed
(``CTimeSeries::init`` skips ``CMath::SimulationType::Fixed``), by design. Fixed is
more than what an SBML declares fixed: COPASI also holds Fixed a species that no
reaction, rule or event changes, such as one that is only a catalyst or a modifier
(Barua 2013's ``I``, Lang 2024's ``cell__CCND``, Hornberg 2005's ``EGF``). Every
other engine reports such a species, at its initial value throughout, and the
harness compares it, so reading COPASI's output by every compared id raised a
``KeyError`` (``not in index``) that was our column selection, not COPASI's
failure.

A compared species missing from COPASI's output is filled with COPASI's own value
of it, and only when both hold: COPASI holds it fixed (``copasi_fixed_values``), and the SBML
COPASI read gives nothing that could change it over a run (``sbml_unchanged``). A
missing species that fails either check is still COPASI's failure. The filled
species are recorded with their values, and the verdict then compares them as it
compares every other column.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable


def sbml_unchanged(sbml: Path, ids: Iterable[str]) -> dict[str, str | None]:
    """For each SBML species id, ``None`` when nothing in the model can change the
    species over a run, else why it can change.

    Nothing changes a species when no reaction does (it is a boundary species, or
    its net stoichiometry is zero in every reaction, as a catalyst's or a
    modifier's is), no rule and no event assignment sets it, and its compartment
    is constant (so its concentration is its amount over a fixed size). A
    stoichiometry the model can itself set (by math or a rule) counts as a change,
    as does an algebraic rule that names the species.
    """
    import libsbml

    doc = libsbml.readSBMLFromFile(str(sbml))
    model = doc.getModel()
    if model is None:
        return {sid: f"libsbml cannot read {Path(sbml).name}" for sid in ids}
    rule_vars = {model.getRule(i).getVariable() for i in range(model.getNumRules())
                 if not model.getRule(i).isAlgebraic()}
    algebraic = [libsbml.formulaToL3String(model.getRule(i).getMath())
                 for i in range(model.getNumRules()) if model.getRule(i).isAlgebraic()]
    event_vars = {e.getEventAssignment(j).getVariable()
                  for e in (model.getEvent(i) for i in range(model.getNumEvents()))
                  for j in range(e.getNumEventAssignments())}
    set_by_math = rule_vars | event_vars | {
        model.getInitialAssignment(i).getSymbol()
        for i in range(model.getNumInitialAssignments())}

    def stoich(ref) -> float | None:
        """A literal stoichiometry, or None when the model can set it."""
        if ref.isSetStoichiometryMath() or (ref.isSetId() and ref.getId() in set_by_math):
            return None
        if model.getLevel() >= 3 and ref.isSetConstant() and not ref.getConstant():
            return None
        return float(ref.getStoichiometry()) if ref.isSetStoichiometry() or \
            model.getLevel() < 3 else 1.0

    def changed_by_reaction(sid: str) -> str | None:
        for i in range(model.getNumReactions()):
            rx = model.getReaction(i)
            net = 0.0
            for refs, sign in ((rx.getListOfReactants(), -1.0), (rx.getListOfProducts(), 1.0)):
                for ref in refs:
                    if ref.getSpecies() != sid:
                        continue
                    s = stoich(ref)
                    if s is None:
                        return f"reaction {rx.getId()} gives it a stoichiometry the model sets"
                    net += sign * s
            if net != 0.0:
                return f"reaction {rx.getId()} changes it (net stoichiometry {net:g})"
        return None

    out: dict[str, str | None] = {}
    for sid in ids:
        sp = model.getSpecies(sid)
        if sp is None:
            out[sid] = "no such species in the SBML"
            continue
        if sid in rule_vars:
            out[sid] = "a rule sets it"
            continue
        if sid in event_vars:
            out[sid] = "an event assigns it"
            continue
        if any(_names(f, sid) for f in algebraic):
            out[sid] = "an algebraic rule names it"
            continue
        why = None if sp.getBoundaryCondition() else changed_by_reaction(sid)
        if why:
            out[sid] = why
            continue
        comp = model.getCompartment(sp.getCompartment())
        cid = sp.getCompartment()
        if comp is not None and (not comp.getConstant() or cid in rule_vars
                                 or cid in event_vars):
            out[sid] = f"its compartment {cid} can change size"
            continue
        out[sid] = None
    return out


def _names(formula: str, sid: str) -> bool:
    import re

    return re.search(rf"(?<![\w.]){re.escape(sid)}(?![\w.])", formula) is not None


def copasi_fixed_values(dm, ids: Iterable[str], *, numbers: bool = False
                        ) -> dict[str, float | None]:
    """For each SBML species id, COPASI's value of it when COPASI holds it fixed
    (its concentration, or with ``numbers`` its particle number), else ``None``.

    COPASI holds a species fixed when the model declares it so (status ``FIXED``)
    or when COPASI itself marks it unused (``CModelEntity::isUsed`` false: nothing
    in the model changes it, so ``CModel`` leaves it out of the variable species
    and its math container holds it Fixed). The SWIG bindings return the math
    container's simulation type only as an opaque pointer, so this reads COPASI's
    own flags instead."""
    import COPASI

    want = set(ids)
    model = dm.getModel()
    model.compileIfNecessary()
    out: dict[str, float | None] = {sid: None for sid in want}
    for i in range(model.getNumMetabs()):
        metab = model.getMetabolite(i)
        sid = metab.getSBMLId()
        if sid not in want:
            continue
        if metab.getStatus() != COPASI.CModelEntity.Status_FIXED and metab.isUsed():
            continue
        out[sid] = float(metab.getValue() if numbers else metab.getConcentration())
    return out


def fixed_fill(sbml: Path, dm, missing: list[str], *, numbers: bool = False,
               engine: str = "COPASI") -> dict[str, float]:
    """The value to fill each compared species COPASI's output leaves out, or a
    ``RuntimeError`` naming the first that COPASI does not hold Fixed or the SBML
    can change: that one is COPASI's failure, not a fixed species."""
    if not missing:
        return {}
    why = sbml_unchanged(sbml, missing)
    unchanged = [sid for sid in missing if not why.get(sid)]
    values = copasi_fixed_values(dm, unchanged, numbers=numbers) if unchanged else {}
    bad: list[str] = []
    for sid in missing:
        if why.get(sid):
            bad.append(f"{sid} ({why[sid]})")
        elif values.get(sid) is None:
            bad.append(f"{sid} (COPASI does not hold it fixed)")
    if bad:
        raise RuntimeError(f"{engine}'s time series lacks {len(bad)} compared species that "
                           f"are not fixed: {', '.join(bad[:3])}")
    return {sid: float(values[sid]) for sid in missing}


def record(filled: dict[str, Any]) -> dict[str, Any]:
    """What an engine's config records of the species it filled: by id, with the
    value, so a reader sees which columns COPASI did not report."""
    return {"fixed_species_filled": dict(filled)} if filled else {}
