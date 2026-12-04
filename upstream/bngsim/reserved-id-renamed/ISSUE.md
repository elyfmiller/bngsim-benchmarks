# Model.from_sbml reports a species whose SBML id is a reserved word under a new name: `null` comes back as `_ant_null`

When an SBML species id is a reserved word of the expression parser (`null`, `nan` in any case, `time`), the SBML loader renames it to `_ant_<id>` (`_safe_name` in `_sbml_loader.py`), and the new name is what `Model.species_names` and the result columns report. Code that looks the species up by its SBML id does not find it, and nothing says it was renamed.

bngsim 0.18.0 (PyPI), Python 3.12, Linux x86_64.

## Repro

A two-species model, `A -> X` with rate `k*A`, with `X`'s id varied:

```python
import bngsim

SBML = """<?xml version="1.0" encoding="UTF-8"?>
<sbml xmlns="http://www.sbml.org/sbml/level3/version2/core" level="3" version="2">
  <model id="m">
    <listOfCompartments><compartment id="c" size="1" constant="true"/></listOfCompartments>
    <listOfSpecies>
      <species id="A" compartment="c" initialConcentration="10" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
      <species id="{sid}" compartment="c" initialConcentration="0" hasOnlySubstanceUnits="false"
               boundaryCondition="false" constant="false"/>
    </listOfSpecies>
    <listOfParameters><parameter id="k" value="1" constant="true"/></listOfParameters>
    <listOfReactions>
      <reaction id="r" reversible="false">
        <listOfReactants><speciesReference species="A" stoichiometry="1" constant="true"/></listOfReactants>
        <listOfProducts><speciesReference species="{sid}" stoichiometry="1" constant="true"/></listOfProducts>
        <kineticLaw><math xmlns="http://www.w3.org/1998/Math/MathML">
          <apply><times/><ci>k</ci><ci>A</ci></apply></math></kineticLaw>
      </reaction>
    </listOfReactions>
  </model>
</sbml>
"""
for sid in ("B", "null", "nan", "NAn", "time", "pi"):
    path = f"m_{sid}.xml"
    open(path, "w").write(SBML.replace("{sid}", sid))
    model = bngsim.Model.from_sbml(path)
    result = bngsim.Simulator(model).run(t_span=(0, 1), n_points=3)
    print(sid, list(model.species_names), list(result.species_names))
```

```
B    ['A', 'B']          ['A', 'B']
null ['A', '_ant_null']  ['A', '_ant_null']
nan  ['A', '_ant_nan']   ['A', '_ant_nan']
NAn  ['A', '_ant_NAn']   ['A', '_ant_NAn']
time ['A', '_ant_time']  ['A', '_ant_time']
pi   ['A', 'pi']         ['A', 'pi']
```

`pi` is kept as it is.

Two curated BioModels hit this. BIOMD0000000648 (Padala et al. 2017, ERK-AKT-WNT signaling) has a species `null`, reported as `_ant_null`, and BIOMD0000000554 (Cloutier et al. 2009, brain energy metabolism) has a species `NAn`, reported as `_ant_NAn`. In a benchmark that compares species by SBML id with libRoadRunner, COPASI and AMICI, neither model could be compared.

## Expected

`species_names` and the result columns use the SBML ids, with the rename kept inside the engine. If that is not possible, a documented way to map a reported name back to its SBML id, and a warning when a species is renamed.

Related: #1806, where a parameter named `and` loads from SBML as `_ant_and`, and #1520 (closed), where a user id equal to a loader-made name overwrote it.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
repro.py runs the code above and also loads both BioModels files from their pinned URLs (sha256 checked).
Searched for duplicates, 2026-12-04: gh search issues --repo lanl/bngsim "_ant_" | "reserved word" |
"_safe_name" | "renamed species id" | "species_names SBML id" | "species named null" | "nan species id":
no duplicate. Closest: #1806 (open; and/or parameter refuses forward sensitivity, mentions _ant_and),
#1520 (closed; loader-made name collision), #770 (closed; or/and in BNGL), #776 (closed; scalar named time),
#756 (closed; E/pi parsed as sympy constants).
-->
