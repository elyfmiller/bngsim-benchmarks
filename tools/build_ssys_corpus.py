#!/usr/bin/env python3
"""Build the ``ssys`` sweep corpus (``sweeps/corpora/ssys.json``): the Antimony test
models of lanl/ssys at one pinned commit (docs/sweeps.md §2).

    python tools/build_ssys_corpus.py --ssys <lanl/ssys checkout> --commit <sha> [--out sweeps/corpora]

Every file is read with ``git show <commit>:<path>`` from a lanl/ssys checkout, so the
manifest describes that commit exactly whatever the checkout's working tree holds; the
checkout is only read. The corpus is every ``.ant`` file of ``test_models1/`` to
``test_models4/`` (117 at 138ca971485f; the repository's TEST_MODELS.md describes them),
each pinned by repository, commit, path and the sha256 of its bytes, fetched and checked
like any other corpus file (``bench sweep fetch``).

Each file carries its own initial conditions and parameters, and its own time course
in a comment, ``// @SIM T_START=0 T_END=20 N_STEPS=400`` (ssys's simulation metadata:
``T_START`` defaults to 0 and ``N_STEPS`` to 500 there). The protocol is that time
course. The line's other keys (``EPS_INIT``, ``EPS_SLACK``) are settings of ssys's own
recasting, not of the model: they are recorded beside the entry (``sim_metadata``) and
applied by no engine. A file with no ``@SIM`` line giving ``T_END``, or one libantimony
cannot read, is excluded with the reason.

The size is the model as libantimony's SBML of the text has it: ``species`` the number
of variables it integrates -- its species, and every global parameter a rate rule
integrates (Antimony makes an undeclared variable a parameter, so in about half of
these files the ODE's variables are parameters with rate rules) -- beside the SBML's
own counts (``sbml_species``, ``rate_rule_parameters``, ``rate_rules``,
``reactions``), for pilot sampling and planning.

Every model is of provenance class ``test`` (docs/DESIGN.md §4.3): the collection is
ssys's own test suite, the equations of published models transcribed, with initial
conditions, parameter values and horizons chosen by ssys's authors for its validation,
not records curated as those publications' models.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = "lanl/ssys"
DIRS = ("test_models1", "test_models2", "test_models3", "test_models4")
LICENSE = "MIT"
CLASS = "test"
_ID_BAD = re.compile(r"[^a-z0-9_.=@-]+")
_SIM_RE = re.compile(r"^\s*//\s*@SIM\b(.*)$", re.MULTILINE)
_KV_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([^\s;]+)")
# ssys's own defaults for a key the line leaves out (TEST_MODELS.md, "Simulation
# Metadata"); T_END has none.
SIM_DEFAULTS = {"T_START": 0.0, "N_STEPS": 500}


def git(checkout: Path, *args: str, text: bool = True):
    out = subprocess.run(["git", "-C", str(checkout), *args], capture_output=True,
                         text=text, check=False)
    if out.returncode != 0:
        err = out.stderr if text else out.stderr.decode(errors="replace")
        raise SystemExit(f"git {' '.join(args)}: {err.strip()}")
    return out.stdout


def model_id(path: str) -> str:
    """``test_models1/m07_SIR.ant`` -> ``ssys.test_models1.m07_sir``."""
    stem = path[: -len(".ant")] if path.endswith(".ant") else path
    return "ssys." + _ID_BAD.sub("_", stem.lower().replace("/", "."))


def sim_metadata(text: str) -> dict[str, str] | None:
    """The ``@SIM`` line's keys and values as written (the last line, if several)."""
    lines = _SIM_RE.findall(text)
    if not lines:
        return None
    return {k.upper(): v for k, v in _KV_RE.findall(lines[-1])}


def protocol(sim: dict[str, str]) -> dict[str, float | int]:
    """The time course an ``@SIM`` line gives, with ssys's defaults; ValueError when it
    gives no end time or one that is not after the start."""
    if "T_END" not in sim:
        raise ValueError("the @SIM line gives no T_END")
    t0 = float(sim.get("T_START", SIM_DEFAULTS["T_START"]))
    t1 = float(sim["T_END"])
    n = int(float(sim.get("N_STEPS", SIM_DEFAULTS["N_STEPS"])))
    if not t1 > t0 or n < 1:
        raise ValueError(f"the @SIM time course is empty (T_START {t0:g}, T_END {t1:g}, "
                         f"N_STEPS {n})")
    return {"t_start": t0, "t_end": t1, "n_steps": n}


def size(text: str) -> dict[str, int]:
    """The model's size from libantimony's SBML of ``text`` (see the module docstring)."""
    import antimony
    import libsbml

    antimony.clearPreviousLoads()
    if antimony.loadAntimonyString(text) < 0:
        raise ValueError(f"libantimony cannot read it: "
                         f"{(antimony.getLastError() or '').strip()[:200]}")
    sbml = antimony.getSBMLString(antimony.getMainModuleName())
    model = libsbml.readSBMLFromString(sbml).getModel()
    if model is None:
        raise ValueError("libantimony wrote no SBML model")
    rate = [model.getRule(i).getVariable() for i in range(model.getNumRules())
            if model.getRule(i).isRate()]
    assigned = {model.getRule(i).getVariable() for i in range(model.getNumRules())
                if model.getRule(i).isAssignment()}
    params = {model.getParameter(i).getId() for i in range(model.getNumParameters())}
    state = [model.getSpecies(i).getId() for i in range(model.getNumSpecies())
             if not model.getSpecies(i).getConstant()
             and model.getSpecies(i).getId() not in assigned]
    rr_params = [v for v in rate if v in params]
    return {"species": len(state) + len(rr_params), "reactions": model.getNumReactions(),
            "sbml_species": model.getNumSpecies(), "rate_rule_parameters": len(rr_params),
            "rate_rules": len(rate)}


def build(checkout: Path, commit: str) -> dict:
    models, excluded = [], []
    files = git(checkout, "ls-tree", "-r", "--name-only", commit, "--", *DIRS).split()
    for path in sorted(f for f in files if f.endswith(".ant")):
        data = git(checkout, "show", f"{commit}:{path}", text=False)
        text = data.decode("utf-8")
        sim = sim_metadata(text)
        try:
            if sim is None:
                raise ValueError("no @SIM line: the file gives no time course")
            proto = protocol(sim)
            sz = size(text)
        except ValueError as exc:
            excluded.append({"model": path, "reason": str(exc)})
            continue
        extra = {k: v for k, v in sim.items() if k not in ("T_START", "T_END", "N_STEPS")}
        entry = {
            "id": model_id(path),
            "model": path,
            "source": {"repo": REPO, "commit": commit, "path": path,
                       "sha256": hashlib.sha256(data).hexdigest(), "format": "antimony"},
            "class": CLASS,
            "license": LICENSE,
            "protocol": proto,
            "horizon": "model",
            "size": sz,
        }
        if extra:
            entry["sim_metadata"] = extra
        models.append(entry)
    return {"models": models, "excluded": excluded}


def main(argv: list[str] | None = None) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from build_sweep_corpora import dump

    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ssys", type=Path, required=True, help="a lanl/ssys checkout (read only)")
    ap.add_argument("--commit", required=True, help="the lanl/ssys commit to read")
    ap.add_argument("--out", type=Path, default=Path("sweeps/corpora"))
    args = ap.parse_args(argv)
    commit = git(args.ssys, "rev-parse", args.commit).strip()
    body = build(args.ssys, commit)
    ids = [m["id"] for m in body["models"]]
    dups = sorted({i for i in ids if ids.count(i) > 1})
    if dups:
        raise SystemExit(f"ssys: duplicate ids {dups[:5]}")
    doc = {"corpus": "ssys", "schema": 1,
           "built_from": {"repo": REPO, "commit": commit, "files": [f"{d}/*.ant" for d in DIRS]},
           "n_models": len(body["models"]), "models": body["models"],
           "excluded": body["excluded"]}
    args.out.mkdir(parents=True, exist_ok=True)
    path = args.out / "ssys.json"
    path.write_text(dump(doc), encoding="utf-8")
    print(f"ssys: {len(body['models'])} models, {len(body['excluded'])} excluded -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
