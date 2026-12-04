"""bngsim reports an SBML species whose id is a reserved word under a renamed id.

    python -m pip install -r requirements.txt
    python repro.py

A two-species model A -> X, with X's id varied, then the two published models that hit
it: each is downloaded from its pinned URL and checked against its sha256.
"""
import hashlib
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import bngsim

MODELS = [
    ("BIOMD0000000648 (Padala et al. 2017)",
     "https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
     "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000648/BIOMD0000000648_url.xml",
     "249dd333c9136b00a035e26ab66d99fa4b4ca117bda8ee9eaef3f50bb1e3413a"),
    ("BIOMD0000000554 (Cloutier et al. 2009)",
     "https://raw.githubusercontent.com/sys-bio/temp-biomodels/"
     "6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000554/BIOMD0000000554_url.xml",
     "e42769e963c40aef09d721cc96948c84930a972e5b8f4533135b8fbd5281b5fa"),
]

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


def fetch(url, sha256, where):
    path = Path(where) / url.rsplit("/", 1)[1]
    data = urllib.request.urlopen(url, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != sha256:
        raise SystemExit(f"{url}: sha256 mismatch")
    path.write_bytes(data)
    return path


def sbml_species_ids(path):
    ids = []
    for el in ET.parse(path).iter():
        if el.tag.endswith("}species") and el.get("id"):
            ids.append(el.get("id"))
    return ids


print("bngsim", bngsim.__version__)
work = tempfile.mkdtemp()
renamed = 0
for sid in ("B", "null", "nan", "NAn", "time", "pi"):
    path = Path(work) / f"m_{sid}.xml"
    path.write_text(SBML.replace("{sid}", sid))
    model = bngsim.Model.from_sbml(str(path))
    result = bngsim.Simulator(model).run(t_span=(0, 1), n_points=3)
    print(f"{sid:5} species_names {list(model.species_names)}  "
          f"result columns {list(result.species_names)}")
    renamed += sid not in model.species_names

for label, url, sha256 in MODELS:
    path = fetch(url, sha256, work)
    ids = sbml_species_ids(path)
    names = list(bngsim.Model.from_sbml(str(path)).species_names)
    missing = [i for i in ids if i not in names]
    print(f"{label}: {len(ids)} SBML species; not in species_names: {missing}; "
          f"renamed: {[n for n in names if n.startswith('_ant_')]}")
    renamed += bool(missing)

if renamed:
    print("REPRODUCED: a species whose SBML id is a reserved word is reported under "
          "a renamed id (_ant_<id>)")
else:
    print("NOT REPRODUCED: every species is reported under its SBML id")
