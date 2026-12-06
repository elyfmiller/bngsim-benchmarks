#!/usr/bin/env python3
"""Build the sweeps' corpus manifests (``sweeps/corpora/*.json``) from lanl/bngsim's
own parity corpora, at one pinned lanl/bngsim commit (docs/sweeps.md §2).

    python tools/build_sweep_corpora.py --bngsim ~/bngsim --commit <sha> [--out sweeps/corpora]

Everything is read with ``git show <commit>:<path>`` from a lanl/bngsim checkout, so
the manifests describe that commit exactly whatever the checkout's working tree holds;
the checkout is only read. Three corpora:

- ``biomodels``: the curated BioModels of bngsim's ``rr_parity`` ODE job manifest
  that come from sys-bio/temp-biomodels (the pin the ode-sbml suite uses), each SBML
  file pinned by the sha256 bngsim's ``temp_biomodels_manifest.json`` records, each
  protocol the job's SED-ML-derived time course. With ``--sedml DIR``, the SED-ML the
  job names is read at the same pin (downloaded once into DIR) and pinned by its
  sha256, and the algorithm parameters its time course sets that every engine can be
  given -- the step cap (KISAO:0000467, ``max_step``), the internal steps per output
  interval (KISAO:0000415, ``max_steps``) and whether to integrate the model reduced
  by its conservation laws (KISAO:0000216, ``reduced_model``) -- join the protocol,
  so a model runs as its SED-ML says. The jobs whose SBML comes from the BioModels
  REST API instead are listed as excluded, with that reason.
- ``bngl-ode``: the BNGL models of bngsim's ``bng_parity`` corpus that its ODE
  full-network suite generated a network for (``ode_fullnet``), each pinned as
  bngsim vendors it (``parity_checks/bng_parity/models/...``, the sha256 its
  ``manifest.json`` records, with the file's upstream origin), each protocol the
  network generation and the time course that suite resolved from the model's own
  actions. The models whose network generation did not terminate are excluded.
- ``bngl-nf``: the models of bng_parity's network-free track (the jobs whose methods
  include ``nf``), pinned the same way, each protocol the model's representative
  network-free ``simulate`` (the one with the longest span), run from the seed
  species, its ``t_end``, ``n_steps`` and ``gml`` resolved against the model's
  parameters. A model whose network is also finite (it is in ``bngl-ode``) carries
  that network's generation, for exact SSA on it as an arbiter.

Tolerances are not the corpus's: each sweep sets its own (``bench.sweeps``).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

BNGSIM_REPO = "lanl/bngsim"
RR = "parity_checks/rr_parity"
BNG = "parity_checks/bng_parity"
FULLNET = "benchmarks/suites/ode_fullnet"
_ID_BAD = re.compile(r"[^a-z0-9_.=@-]+")


def show(checkout: Path, commit: str, path: str) -> str:
    out = subprocess.run(["git", "-C", str(checkout), "show", f"{commit}:{path}"],
                         capture_output=True, text=True, check=False)
    if out.returncode != 0:
        raise SystemExit(f"git show {commit}:{path}: {out.stderr.strip()}")
    return out.stdout


def show_json(checkout: Path, commit: str, path: str):
    return json.loads(show(checkout, commit, path))


def provenance_class(model_id: str) -> str:
    """docs/DESIGN.md §4.3's provenance classes, from where bng_parity vendored a file."""
    parts = model_id.split("/")
    src, sub = parts[1], parts[2] if len(parts) > 2 else ""
    if src == "rulehub":
        return "peer_reviewed" if sub == "Published" else "example"
    if src == "rulemonkey":
        return "test"
    if src == "curated":
        return "peer_reviewed"
    if src == "bngl_library":
        return "example"
    return "working"  # bngl_models/my_models: BNGL-Models' working models


def bngl_id(model_id: str) -> str:
    """A problem id from a bng_parity model id: the tier dropped (it is a cost
    class, not part of the model), the path kept, lower case."""
    parts = model_id.split("/")[1:]
    stem = "/".join(parts)
    if stem.endswith(".bngl"):
        stem = stem[: -len(".bngl")]
    return _ID_BAD.sub("_", stem.lower().replace("/", "."))


def core_pins() -> dict[str, dict]:
    """temp-biomodels files this repository's core specs pin (path -> a record in the
    temp-biomodels manifest's shape), for the few bngsim's manifest has no entry for:
    each sha256 there was checked against the file at the pin by the suite's agent."""
    import yaml

    out = {}
    for spec in sorted(Path("problems").rglob("*.yaml")):
        doc = yaml.safe_load(spec.read_text(encoding="utf-8")) or {}
        src = doc.get("source") or {}
        if src.get("repo") == "sys-bio/temp-biomodels" and not doc.get("derived"):
            out[src["path"]] = {"origin": {"repo": src["repo"], "commit": src["commit"],
                                           "path": src["path"]},
                                "sha256": src["sha256"], "license": {"spdx": "CC0-1.0"},
                                "pinned_by": str(spec)}
    return out


def biomodels(checkout: Path, commit: str) -> dict:
    jobs = show_json(checkout, commit, f"{RR}/ode_jobs.json")["jobs"]
    man = show_json(checkout, commit, f"{RR}/temp_biomodels_manifest.json")
    sbml = {}
    records = man.get("records")
    if not isinstance(records, list):
        raise SystemExit("temp_biomodels_manifest.json: no record list")
    for r in records:
        if r.get("artifact") == "sbml":
            sbml[r["id"]] = r
    core = core_pins()
    models, excluded = [], []
    for j in jobs:
        p = j["params"]
        mid = j["model_id"]
        if p.get("sbml_origin") != "temp-biomodels":
            excluded.append({"model": mid, "reason": "its SBML is not in sys-bio/temp-biomodels "
                             "at the pin (lanl/bngsim reads it from the BioModels REST API)"})
            continue
        key = f"{mid}/{Path(j['model']).name}"
        rec = sbml.get(key) or core.get(f"final/{key}")
        if rec is None:
            excluded.append({"model": mid, "reason": f"no SBML record {key} in "
                             "temp_biomodels_manifest.json"})
            continue
        o = rec["origin"]
        t0 = float(p["initial_time"])
        out_start = float(p.get("t_start", t0))
        proto = {"t_start": t0, "t_end": float(p["t_end"]), "n_steps": int(p["n_points"]) - 1}
        if out_start > t0:
            proto["output_start"] = out_start
        entry = {
            "id": _ID_BAD.sub("_", mid.lower()),
            "model": mid,
            "source": {"repo": o["repo"], "commit": o["commit"], "path": o["path"],
                       "sha256": rec["sha256"], "format": "sbml"},
            "class": "peer_reviewed" if mid.startswith("BIOMD") else "noncurated_biomodels",
            "license": (rec.get("license") or {}).get("spdx"),
            "protocol": proto,
            "horizon": p.get("horizon_source"),
        }
        if rec.get("pinned_by"):
            entry["pinned_by"] = rec["pinned_by"]
        if j.get("overrides"):
            entry["bngsim_adjudication"] = [
                {"field": ov.get("field"), "reason": str(ov.get("reason", ""))[:300]}
                for ov in j["overrides"]]
        models.append(entry)
    return {"models": models, "excluded": excluded,
            "jobs": {j["model_id"]: j["params"] for j in jobs},
            "derived_from": [f"{RR}/ode_jobs.json", f"{RR}/temp_biomodels_manifest.json"]}


# The SED-ML algorithm parameters a protocol carries (bench.capabilities.ode.SEDML_KISAO).
SEDML_KISAO = {"KISAO:0000467": "max_step", "KISAO:0000415": "max_steps",
               "KISAO:0000216": "reduced_model"}


def _sedml_bytes(repo: str, commit: str, path: str, cache: Path) -> bytes:
    """A file of ``repo`` at ``commit``, downloaded once into ``cache``."""
    import urllib.parse
    import urllib.request

    local = cache / commit / path
    if not local.exists():
        url = (f"https://raw.githubusercontent.com/{repo}/{commit}/"
               + urllib.parse.quote(path))
        with urllib.request.urlopen(url, timeout=60) as fh:  # noqa: S310 - a fixed host
            data = fh.read()
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_bytes(data)
    return local.read_bytes()


def _kisao(value: str):
    v = value.strip()
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    f = float(v)
    return int(f) if f.is_integer() else f


def sedml_settings(data: bytes, proto: dict) -> tuple[dict, dict]:
    """The algorithm parameters (``SEDML_KISAO``) of the SED-ML's uniform time course
    that matches ``proto`` (its initial and end times; the first one where none
    matches), and what was read: ``(settings, {"simulation", "matched"})``."""
    import xml.etree.ElementTree as ET

    root = ET.fromstring(data)
    sims = [e for e in root.iter() if e.tag.rsplit("}", 1)[-1] == "uniformTimeCourse"]
    if not sims:
        return {}, {"simulation": None, "matched": False}

    def close(a, b) -> bool:
        return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(b)))

    match = [e for e in sims if close(e.get("initialTime", 0), proto["t_start"])
             and close(e.get("outputEndTime", "nan"), proto["t_end"])]
    sim = (match or sims)[0]
    out: dict = {}
    for p in sim.iter():
        if p.tag.rsplit("}", 1)[-1] != "algorithmParameter":
            continue
        key = SEDML_KISAO.get(str(p.get("kisaoID", "")).replace("_", ":"))
        if key and p.get("value") not in (None, ""):
            val = _kisao(p.get("value"))
            if key == "reduced_model":
                val = bool(val)
            if key == "max_step" and not (isinstance(val, (int, float)) and val > 0):
                continue
            if key == "max_steps" and not (isinstance(val, int) and val > 0):
                continue
            out[key] = float(val) if key == "max_step" else val
    return out, {"simulation": sim.get("id"), "matched": bool(match)}


def add_sedml(models: list[dict], jobs_by_model: dict[str, dict], cache: Path) -> int:
    """Pin each biomodels entry's SED-ML (the file its bngsim job names, beside the
    SBML at the same commit) and put its algorithm parameters in the protocol."""
    import hashlib

    n = 0
    for m in models:
        name = (jobs_by_model.get(m["model"]) or {}).get("sedml")
        if not name:
            continue
        src = m["source"]
        path = str(Path(src["path"]).parent / name)
        data = _sedml_bytes(src["repo"], src["commit"], path, cache)
        settings, how = sedml_settings(data, m["protocol"])
        m["sedml"] = {"repo": src["repo"], "commit": src["commit"], "path": path,
                      "sha256": hashlib.sha256(data).hexdigest(), **how}
        if settings:
            m["protocol"].update(settings)
            n += 1
    return n


def _bng_records(checkout: Path, commit: str) -> dict[str, dict]:
    return {r["id"]: r for r in show_json(checkout, commit, f"{BNG}/manifest.json")["records"]}


def show_sha256(checkout: Path, commit: str, path: str) -> str:
    """The sha256 of a file's bytes at ``commit`` (what a download at that commit gets)."""
    import hashlib

    out = subprocess.run(["git", "-C", str(checkout), "show", f"{commit}:{path}"],
                         capture_output=True, check=True)
    return hashlib.sha256(out.stdout).hexdigest()


def _bng_source(rec: dict, commit: str, checkout: Path) -> dict:
    """The vendored file, pinned by its own bytes at the commit. bng_parity's manifest
    records the upstream file's sha256, which a patched copy (``__PATCHED``) does not
    have; that one is kept as the origin's."""
    path = f"{BNG}/models/{rec['vendored']}"
    return {"repo": BNGSIM_REPO, "commit": commit, "path": path,
            "sha256": show_sha256(checkout, commit, path), "format": "bngl"}


def _origin(rec: dict) -> dict:
    o = rec.get("origin") or {}
    out = {k: o.get(k) for k in ("repo", "commit", "path")}
    out["sha256"] = rec.get("sha256")
    if rec.get("patched"):
        out["patched"] = True
    return out


def bngl_ode(checkout: Path, commit: str) -> dict:
    recs = _bng_records(checkout, commit)
    nets = show_json(checkout, commit, f"{FULLNET}/nets_manifest.json")
    report = show_json(checkout, commit, f"{FULLNET}/report_ode_timing_fullnet.json")
    spec = {r["model_id"]: r["timing"]["spec"] for r in report["results"]}
    models, excluded = [], []
    for mid, n in sorted(nets.items()):
        if n.get("status") != "ok":
            excluded.append({"model": mid, "reason": f"network generation: {n.get('status')} "
                             f"(lanl/bngsim ode_fullnet, {n.get('netgen_timeout_used')} s)"})
            continue
        s = spec.get(mid)
        if s is None:
            excluded.append({"model": mid, "reason": "no resolved time course in "
                             "ode_fullnet/report_ode_timing_fullnet.json"})
            continue
        rec = recs[mid]
        models.append({
            "id": bngl_id(mid),
            "model": mid,
            "source": _bng_source(rec, commit, checkout),
            "origin": _origin(rec),
            "class": provenance_class(mid),
            "license": (rec.get("license") or {}).get("spdx"),
            "protocol": {"netgen": n["gen_network"], "t_start": float(s["t_start"]),
                         "t_end": float(s["t_end"]), "n_steps": int(s["n_steps"])},
            "horizon": s.get("horizon_source"),
            "size": {"species": int(n["n_species"]), "reactions": int(n["n_reactions"])},
        })
    return {"models": models, "excluded": excluded,
            "derived_from": [f"{BNG}/manifest.json", f"{FULLNET}/nets_manifest.json",
                             f"{FULLNET}/report_ode_timing_fullnet.json"]}


# -- the network-free track's representative simulate ---------------------------
# simulate({...}) / simulate_<method>({...}), and parameter_scan / bifurcate, each of
# which runs a simulation with its own method=> and t_end=> (bng_parity's rule).
_SIM_RE = re.compile(r"(simulate(?:_(\w+))?|parameter_scan|bifurcate)\s*\(\s*\{([^}]*)\}",
                     re.DOTALL)
_GEN_NETWORK_RE = re.compile(r"generate_network\s*\(\s*\{[^}]*\}\s*\)")
_PARAMS_RE = re.compile(r"^\s*begin\s+parameters\b(.*?)^\s*end\s+parameters\b",
                        re.DOTALL | re.MULTILINE | re.IGNORECASE)
NF_METHODS = ("nf",)


def _strip_comments(text: str) -> str:
    return re.sub(r"#[^\n]*", "", text)


def bngl_parameters(text: str) -> dict[str, float]:
    """The model's parameters, each evaluated in order (an expression may use the
    ones before it); one that does not evaluate is left out."""
    m = _PARAMS_RE.search(_strip_comments(text))
    if not m:
        return {}
    env: dict[str, float] = {}
    pending = []
    for line in m.group(1).splitlines():
        s = re.sub(r"^\s*\d+\s+", "", line.strip())  # an index column
        if not s:
            continue
        s = s.replace("=", " ", 1) if "=" in s.split()[0] or re.match(r"^\w+\s*=", s) else s
        toks = s.split(None, 1)
        if len(toks) == 2:
            pending.append((toks[0], toks[1].strip()))
    for _ in range(3):
        for name, expr in pending:
            if name in env:
                continue
            v = _eval(expr, env)
            if v is not None:
                env[name] = v
    return env


def _eval(expr: str, env: dict[str, float]) -> float | None:
    e = expr.replace("^", "**")
    if not re.fullmatch(r"[\w\s.+\-*/()eE]*", e):
        return None
    try:
        v = eval(e, {"__builtins__": {}}, {**vars(math), **env})  # noqa: S307 - arithmetic only
    except Exception:  # noqa: BLE001
        return None
    return float(v) if isinstance(v, (int, float)) and math.isfinite(v) else None


def nf_spec(text: str, methods: tuple[str, ...] = NF_METHODS) -> dict | None:
    """The representative network-free simulate: the nf action with the longest
    resolved span, as bng_parity picks it (or, with ``methods``, the representative
    simulate of those methods: ``("ssa",)`` for exact SSA)."""
    params = bngl_parameters(text)
    best = None
    for m in _SIM_RE.finditer(_strip_comments(text)):
        suffix, blob = m.group(2), m.group(3)
        if suffix:
            method = suffix
        else:
            mm = re.search(r"method\s*=>\s*['\"]?(\w+)['\"]?", blob)
            method = mm.group(1) if mm else None
        if not method or method.lower() not in methods:
            continue

        def arg(key, blob=blob):
            am = re.search(rf"\b{key}\s*=>\s*([^,}}]+)", blob)
            return None if am is None else _eval(am.group(1).strip().strip("\"'"), params)

        t_end = arg("t_end")
        if t_end is None:
            continue
        t_start = arg("t_start") or 0.0
        n_steps = arg("n_steps") or arg("n_output_steps")
        gml = arg("gml")
        span = t_end - t_start
        if span <= 0:
            continue
        sp = {"t_start": t_start, "t_end": t_end,
              "n_steps": int(n_steps) if n_steps and n_steps >= 1 else 50}
        if gml and gml >= 1:
            sp["gml"] = int(gml)
        if best is None or span >= best[0]:
            best = (span, sp)
    return best[1] if best else None


def nf_action(sp: dict) -> str:
    def num(x):
        return repr(float(x)) if not float(x).is_integer() else str(int(x))
    args = [f'method=>"nf"', f"t_end=>{num(sp['t_end'])}", f"n_steps=>{int(sp['n_steps'])}"]
    if sp.get("t_start"):
        args.insert(1, f"t_start=>{num(sp['t_start'])}")
    if sp.get("gml"):
        args.append(f"gml=>{int(sp['gml'])}")
    return "simulate({" + ",".join(args) + "})"


def bngl_nf(checkout: Path, commit: str) -> dict:
    recs = _bng_records(checkout, commit)
    jobs = show_json(checkout, commit, f"{BNG}/jobs.json")["jobs"]
    models, excluded = [], []
    for j in jobs:
        if "nf" not in j["params"]["methods"]:
            continue
        mid = j["model_id"]
        rec = recs[mid]
        text = show(checkout, commit, f"{BNG}/models/{rec['vendored']}")
        sp = nf_spec(text)
        if sp is None:
            excluded.append({"model": mid, "reason": "no network-free simulate action whose "
                             "t_end resolves to a number"})
            continue
        proto = {"actions": nf_action(sp)}
        entry = {
            "id": bngl_id(mid),
            "model": mid,
            "source": _bng_source(rec, commit, checkout),
            "origin": _origin(rec),
            "class": provenance_class(mid),
            "license": (rec.get("license") or {}).get("spdx"),
            "protocol": proto,
            "horizon": "model",
            "tier": mid.split("/")[0],
        }
        if {"ode", "ssa"} & set(j["params"]["methods"]):
            # bng_parity also runs this file on its generated network: a finite
            # network, on which exact SSA is an arbiter. Its own generate_network.
            g = _GEN_NETWORK_RE.search(_strip_comments(text))
            entry["netgen"] = re.sub(r"\s+", "", g.group(0)) if g else \
                "generate_network({overwrite=>1})"
        models.append(entry)
    return {"models": models, "excluded": excluded,
            "derived_from": [f"{BNG}/manifest.json", f"{BNG}/jobs.json"]}


def sbml_sizes(models: list[dict], cache: Path) -> None:
    """Each SBML entry's species and reactions, counted with libsbml from the cached
    file (planning only; a missing file leaves the entry without a size)."""
    import libsbml

    from bench.fetch import model_cache_path, sha256_file

    for m in models:
        path = model_cache_path(m["source"], cache)
        if not path.exists() or sha256_file(path) != m["source"]["sha256"]:
            continue
        doc = libsbml.readSBMLFromFile(str(path))
        model = doc.getModel()
        if model is not None:
            m["size"] = {"species": model.getNumSpecies(), "reactions": model.getNumReactions()}


def dump(doc: dict) -> str:
    """The manifest as JSON with one model (and one exclusion) per line, so a diff of
    two builds reads model by model."""
    head = {k: v for k, v in doc.items() if k not in ("models", "excluded")}
    lines = ["{"]
    for k, v in head.items():
        lines.append(f" {json.dumps(k)}: {json.dumps(v)},")
    for key in ("models", "excluded"):
        rows = doc[key]
        lines.append(f" {json.dumps(key)}: [")
        lines += [f"  {json.dumps(r, separators=(',', ':'))}{',' if i < len(rows) - 1 else ''}"
                  for i, r in enumerate(rows)]
        lines.append(" ]," if key == "models" else " ]")
    return "\n".join(lines + ["}"]) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--bngsim", type=Path, required=True, help="a lanl/bngsim checkout (read only)")
    ap.add_argument("--commit", required=True, help="the lanl/bngsim commit to read")
    ap.add_argument("--out", type=Path, default=Path("sweeps/corpora"))
    ap.add_argument("--cache", type=Path,
                    help="a model cache (bench sweep fetch): count each SBML's species and "
                         "reactions from its cached file, for planning and pilot sampling")
    ap.add_argument("--sedml", type=Path,
                    help="read each BioModels entry's SED-ML at its pin (downloaded once into "
                         "this directory) and carry its algorithm parameters in the protocol")
    ap.add_argument("--only", choices=("biomodels", "bngl-ode", "bngl-nf"), action="append",
                    help="write only this corpus (repeatable; default: all three)")
    args = ap.parse_args(argv)
    commit = subprocess.run(["git", "-C", str(args.bngsim), "rev-parse", args.commit],
                            capture_output=True, text=True, check=True).stdout.strip()
    args.out.mkdir(parents=True, exist_ok=True)
    ode = bngl_ode(args.bngsim, commit)
    built = {"biomodels": biomodels(args.bngsim, commit), "bngl-ode": ode,
             "bngl-nf": bngl_nf(args.bngsim, commit)}
    if args.cache:
        sbml_sizes(built["biomodels"]["models"], args.cache)
    if args.sedml:
        n = add_sedml(built["biomodels"]["models"], built["biomodels"].pop("jobs"), args.sedml)
        print(f"biomodels: {n} protocols take algorithm parameters from their SED-ML")
    built["biomodels"].pop("jobs", None)
    for name, body in built.items():
        if args.only and name not in args.only:
            continue
        ids = [m["id"] for m in body["models"]]
        dups = sorted({i for i in ids if ids.count(i) > 1})
        if dups:
            raise SystemExit(f"{name}: duplicate ids {dups[:5]}")
        doc = {"corpus": name, "schema": 1,
               "built_from": {"repo": BNGSIM_REPO, "commit": commit,
                              "files": body["derived_from"]},
               "n_models": len(body["models"]), "models": body["models"],
               "excluded": body["excluded"]}
        path = args.out / f"{name}.json"
        path.write_text(dump(doc), encoding="utf-8")
        print(f"{name}: {len(body['models'])} models, {len(body['excluded'])} excluded -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
