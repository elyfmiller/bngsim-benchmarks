"""The model catalog: one page per pinned model, generated from the specs.

``models/`` sits beside ``published/``, ``showcases/`` and ``features/``. It is a
reading view of ``problems/``: stable catalog IDs (B01/S01/P01, shared with the
paper where the model is the same), bibliography, accession, the pinned source,
verification, each suite's protocol, and the model's size and features.

The specs are the source of truth for the hand-written fields. Counts and
features are computed from the pinned model file, not typed into a spec. Because
a catalog must also be checkable without downloading every model, the computed
facts are cached in ``models/cache.json`` by source sha256; ``bench models index
--refresh`` recomputes them from the pinned files, and an ordinary run uses the
cache. A changed source hash has no cache entry, so the test that regenerates
the catalog fails until the cache is refreshed.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from . import specs
from .specs import Problem

SCHEMA = 1
DIR = "models"
CACHE = "cache.json"
INDEX = "index.json"
README = "README.md"
EXTRACTOR = "catalog-features/2"


class CatalogError(RuntimeError):
    """The catalog cannot be generated from the specs and cache."""


def source_key(problem: Problem) -> tuple[str, str, str, str]:
    src = problem.source
    return (src.get("repo", ""), src.get("commit", ""),
            src.get("path", ""), src.get("sha256", ""))


def source_url(source: dict[str, str]) -> str:
    return (f"https://github.com/{source.get('repo')}/blob/{source.get('commit')}/"
            f"{source.get('path')}")


def model_file(problem: Problem, cache_dir: Path | str):
    """The pinned model file, through the same hash-checked cache as the jobs."""
    from . import fetch
    return fetch.model_file(problem.source, cache_dir)


def _lines(block: str) -> list[str]:
    out = []
    for line in block.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            out.append(line)
    return out


def _bngl_block(text: str, name: str) -> list[str]:
    m = re.search(rf"begin\s+{re.escape(name)}\b(.*?)end\s+{re.escape(name)}\b",
                  text, re.I | re.S)
    return _lines(m.group(1)) if m else []


def _sbml_features(path: Path) -> dict[str, Any]:
    import libsbml

    doc = libsbml.readSBMLFromFile(str(path))
    model = doc.getModel()
    if model is None:
        return {"error": "libSBML found no model"}
    rules = [model.getRule(i) for i in range(model.getNumRules())]
    species = [model.getSpecies(i) for i in range(model.getNumSpecies())]
    return {
        "species": model.getNumSpecies(),
        "reactions": model.getNumReactions(),
        "parameters": model.getNumParameters(),
        "compartments": model.getNumCompartments(),
        "assignment_rules": sum(r.isAssignment() for r in rules),
        "rate_rules": sum(r.isRate() for r in rules),
        "algebraic_rules": sum(r.isAlgebraic() for r in rules),
        "function_definitions": model.getNumFunctionDefinitions(),
        "events": model.getNumEvents(),
        "initial_assignments": model.getNumInitialAssignments(),
        "boundary_species": sum(bool(s.getBoundaryCondition()) for s in species),
        "amount_species": sum(bool(s.getHasOnlySubstanceUnits()) for s in species),
    }


def _bngl_features(path: Path, problem: Problem) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")

    def block(*names: str) -> list[str]:
        for name in names:
            found = _bngl_block(text, name)
            if found:
                return found
        return []

    parameters = block("parameters")
    molecule_types = block("molecule types", "molecules")
    seed_species = block("seed species", "species")
    observables = block("observables", "views")
    functions = block("functions")
    reaction_rules = block("reaction rules", "reactions")
    compartments = block("compartments")
    energy_patterns = block("energy patterns")
    return {
        "parameters": len(parameters),
        "molecule_types": len(molecule_types),
        "seed_species": len(seed_species),
        "observables": len(observables),
        "functions": len(functions),
        "reaction_rules": len(reaction_rules),
        "compartments": len(compartments),
        "energy_patterns": len(energy_patterns),
        "network_free": "nf" in problem.capabilities or "writeXML" in text,
    }


def extract_features(problem: Problem, path: Path) -> dict[str, Any]:
    """Counts and features read from the pinned model file."""
    fmt = problem.source.get("format")
    if fmt == "sbml":
        return {"format": "sbml", **_sbml_features(path)}
    if fmt == "bngl":
        return {"format": "bngl", **_bngl_features(path, problem)}
    return {"format": fmt or "unknown", "note": "no feature extractor for this format"}


def _cache_path(out: Path) -> Path:
    return Path(out) / CACHE


def _read_cache(out: Path) -> dict[str, Any]:
    path = _cache_path(out)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return (data.get("models") or {}) if isinstance(data, dict) else {}


def groups(problems: list[Problem]) -> list[dict[str, Any]]:
    """Core problems grouped by the pinned source model they read."""
    grouped: dict[tuple[str, str, str, str], list[Problem]] = {}
    for p in problems:
        if p.layer != "core" or not p.catalog_id:
            continue
        grouped.setdefault(source_key(p), []).append(p)
    out = []
    for key, members in grouped.items():
        members.sort(key=lambda p: p.id)
        rep = next((p for p in members if not p.derived), members[0])
        out.append({
            "id": rep.catalog_id,
            "accession": next((p.accession for p in members if p.accession), ""),
            "source": dict(rep.source),
            "problems": members,
            "formats": sorted({p.input_format or p.source.get("format", "")
                                for p in members}),
        })
    return sorted(out, key=lambda m: m["id"])


def _entry(problem: Problem, cache_dir: Path | str, cached: dict[str, Any],
           *, refresh: bool, offline: bool) -> dict[str, Any]:
    sha = problem.source["sha256"]
    if not refresh and sha in cached and cached[sha].get("extractor") == EXTRACTOR:
        return cached[sha]
    if offline:
        raise CatalogError(
            f"{problem.id}: no cached features for {problem.source['path']} "
            f"({sha[:12]}); run `bench models index --refresh`")
    path = model_file(problem, cache_dir)
    return {"extractor": EXTRACTOR, "source_sha256": sha,
            "features": extract_features(problem, Path(path))}


def _protocols(members: list[Problem]) -> list[dict[str, Any]]:
    out = []
    for p in members:
        for suite, position in sorted(p.suites.items()):
            out.append({"problem": p.id, "suite": suite, "position": position,
                        "protocol": p.protocol})
    return out


def _model_page(model: dict[str, Any]) -> str:
    rep: Problem = model["problems"][0]
    features = model["features"]
    lines = [
        f"# {model['id']} — {rep.title}",
        "",
        f"- **Catalog ID:** `{model['id']}`",
    ]
    if model["accession"]:
        lines.append(f"- **Accession:** {model['accession']}")
    lines += [
        f"- **Format:** {', '.join(model['formats'])}",
        f"- **Source:** [{rep.source['repo']} @ {rep.source['commit'][:12]}]"
        f"({source_url(rep.source)})",
        f"- **Source SHA-256:** `{rep.source['sha256']}`",
        "",
        "## What it is",
        "",
    ]
    for pub in rep.publications:
        citation = pub.get("citation", "")
        doi = pub.get("doi", "")
        lines.append(f"- {citation}" + (f" doi:[{doi}](https://doi.org/{doi})" if doi else ""))
    if rep.verification:
        lines += ["", "## Verification", ""]
        for label, key in (("Kind", "kind"), ("Evidence", "evidence"),
                           ("Check", "check"), ("Result", "result")):
            value = rep.verification.get(key, "")
            if value:
                lines.append(f"- **{label}:** {value}")
    lines += ["", "## Size and features", "",
              "| quantity | value |", "|---|---:|"]
    for key in sorted(features):
        if key == "format":
            continue
        lines.append(f"| {key.replace('_', ' ')} | {features[key]} |")
    lines += ["", "## Suites and protocols", ""]
    for entry in _protocols(model["problems"]):
        lines += ["",
                  f"### {entry['suite']} (position {entry['position']}; "
                  f"problem `{entry['problem']}`)",
                  "",
                  "```json",
                  json.dumps(entry["protocol"], indent=1, sort_keys=True),
                  "```",
                  "",
                  f"Results: [published/{entry['suite']}/](../published/{entry['suite']}/)"]
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _readme(models: list[dict[str, Any]]) -> str:
    lines = [
        "# Model catalog",
        "",
        "Every model in `problems/core/`, one page per pinned source model. A spec "
        "that reads the same file in another format (the Antimony conversions) "
        "shares its model's page. The pages are generated by `bench models index` "
        "from the specs and the pinned model files; do not edit them by hand.",
        "",
        "IDs follow the paper's B/S/P scheme where the model is the same: B for a "
        "BNGL model, S for an SBML model, P for a PEtab problem. New models are "
        "appended to their prefix and never renumbered.",
        "",
        f"{len(models)} models, {sum(len(m['problems']) for m in models)} problem specs.",
        "",
        "| ID | model | format | size | suites |",
        "|---|---|---|---|---|",
    ]
    for m in models:
        rep: Problem = m["problems"][0]
        f = m["features"]
        if f.get("format") == "sbml":
            size = (f"{f.get('species', '?')} species, {f.get('reactions', '?')} "
                    f"reactions, {f.get('parameters', '?')} parameters")
        else:
            size = (f"{f.get('seed_species', '?')} seed species, "
                    f"{f.get('reaction_rules', '?')} rules, "
                    f"{f.get('parameters', '?')} parameters")
        suites = ", ".join(sorted({s for p in m["problems"] for s in p.suites}))
        label = rep.label or rep.title
        lines.append(f"| [{m['id']}]({m['id']}.md) | {label} | "
                     f"{', '.join(m['formats'])} | {size} | {suites} |")
    lines += ["", "`index.json` is the machine-readable form; `cache.json` holds the "
              "features computed from each pinned source file, keyed by its "
              "sha256.", ""]
    return "\n".join(lines).rstrip() + "\n"


def generated(out: Path | str, *, problems: list[Problem] | None = None,
              cache_dir: Path | str = Path(".cache"), refresh: bool = False,
              offline: bool = False) -> dict[Path, str]:
    """Every file of the catalog, as ``path -> text``, without writing it."""
    out = Path(out)
    problems = specs.load_all(Path("problems")) if problems is None else problems
    cached = {} if refresh else _read_cache(out)
    models = groups(problems)
    entries: dict[str, Any] = {}
    for model in models:
        rep = model["problems"][0]
        entry = _entry(rep, cache_dir, cached, refresh=refresh, offline=offline)
        model["features"] = entry["features"]
        entries[rep.source["sha256"]] = entry
    files: dict[Path, str] = {
        out / CACHE: json.dumps({"schema": SCHEMA, "extractor": EXTRACTOR,
                                 "models": entries}, indent=1, sort_keys=True) + "\n",
        out / INDEX: json.dumps({
            "schema": SCHEMA,
            "models": [{
                "id": m["id"], "accession": m["accession"],
                "title": m["problems"][0].title,
                "formats": m["formats"],
                "source": m["source"],
                "features": m["features"],
                "problems": [p.id for p in m["problems"]],
                "suites": _protocols(m["problems"]),
            } for m in models],
        }, indent=1, sort_keys=True) + "\n",
        out / README: _readme(models),
    }
    for model in models:
        files[out / f"{model['id']}.md"] = _model_page(model)
    return files


def write(files: dict[Path, str]) -> list[Path]:
    """Write generated files, removing stale model pages."""
    if not files:
        return []
    out = next(iter(files)).parent
    expected = {p.name for p in files}
    if out.is_dir():
        for old in out.iterdir():
            if old.is_file() and old.name not in expected:
                old.unlink()
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return sorted(files)


def differing(files: dict[Path, str]) -> list[Path]:
    """Generated files that are missing or differ, plus stale files in the
    catalog directory (a model page whose spec was removed)."""
    stale = [path for path, text in sorted(files.items())
             if not path.exists() or path.read_text(encoding="utf-8") != text]
    if files:
        out = next(iter(files)).parent
        expected = {path.name for path in files}
        if out.is_dir():
            stale += [path for path in sorted(out.iterdir())
                      if path.is_file() and path.name not in expected]
    return stale


__all__ = ["SCHEMA", "DIR", "CACHE", "INDEX", "README", "EXTRACTOR",
           "CatalogError", "source_key", "source_url", "model_file",
           "extract_features", "groups", "generated", "write", "differing"]