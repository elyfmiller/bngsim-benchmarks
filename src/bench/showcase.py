"""Publish a showcase demonstration's results to ``showcases/``, beside ``published/``.

    bench showcase publish PROBLEM [--study NAME] [--results results] [--out showcases]
    bench showcase index [--out showcases]

A showcase (docs/showcases.md) is a verified problem whose full protocol is too costly
for a routine suite refresh. Its results are not a suite's: they are measured once, on
a long allocation, possibly with another bngsim build or on another node type than the
results page reports, and they are not re-run for every release. So they are kept out
of ``published/``, whose page, index and staleness check promise one bngsim release on
one node type, kept current. A showcase's results go to

    showcases/<problem>/<study>/<label>/

where ``label`` names the BNGsim build (``bngsim-<version>-<build commit>``):

    manifest.json        the problem, the study, what was measured on (BNGsim, the other
                         engines, the node type), every job, and each job record's SHA-256
    <table>.csv          the study's tables, generated from the job records
    README.md            the same for people, with the figures
    <figure>.svg         the figures, generated from the tables
    jobs/<job id>.json   every job's full result record, scrubbed

``showcases/README.md`` and ``showcases/index.json`` list every study's snapshot, and the
results page (``published/README.md``) points to them.

**Studies.** A showcase problem may hold several studies, each a set of its jobs with
tables, a README and figures of its own (``STUDIES``; ``studies_for`` the ones a
problem's spec defines). The first is the gradient-cost study of issue #67's time-course
arm (``bench.showcase_gradient``).

**All or nothing.** Every job of the study must have a current result, from one BNGsim
build and, for the timings, one node type, and every timing's requirement must be met (a
current correctness result that lets it run, as for a suite). Records are scrubbed with
the suite publisher's rules (host names, scheduler job ids, local paths), and publishing
refuses if anything of that kind survives. A study keeps one snapshot: a new build's
replaces the old one, which stays in git history.

**Generated files.** The tables are a function of the job records, and the README and
figures of the manifest and the tables, so ``bench showcase index`` regenerates them
from the committed snapshot, and a test checks that the committed files match.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import shutil
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import specs
from .jobs import CORRECTNESS, TIMING, Job
from .publish import (
    PublishError,
    _replacements,
    _sweep,
    build_features,
    csv_text,
    engine_versions,
    forbidden_tokens,
    home_paths,
    leaks,
    replace_older,
    results_checkout,
    scrub,
)
from .results import freshness_key, read_result, result_path, unmet_requirement

DIR = "showcases"
README = "README.md"
MANIFEST = "manifest.json"
INDEX_JSON = "index.json"
SCHEMA = 1
KIND = "showcase"
# How many lines a refusal lists before it counts the rest.
LISTED = 40


@dataclass(frozen=True)
class Study:
    """One study of a showcase problem.

    ``applies(problem)``: whether the problem's spec defines it. ``jobs(problem, jobs)``:
    its jobs, out of every job the specs define. ``protocol(problem)``: what the jobs
    measure, for the manifest. ``tables(entries, records)``: each table's columns and
    rows, from the manifest's job entries and the job records (by job id). ``readme``
    and ``figures``: from the manifest and the tables as read back from their CSVs (every
    value a string), so that regenerating them from the committed files gives the same.
    """

    name: str
    title: str
    applies: Callable[[specs.Problem], bool]
    jobs: Callable[[specs.Problem, list[Job]], list[Job]]
    protocol: Callable[[specs.Problem], dict[str, Any]]
    tables: Callable[[list[dict[str, Any]], dict[str, dict[str, Any]]],
                     dict[str, tuple[list[str], list[dict[str, Any]]]]]
    readme: Callable[[dict[str, Any], dict[str, list[dict[str, str]]]], str]
    figures: Callable[[dict[str, Any], dict[str, list[dict[str, str]]]], dict[str, str]]


def _studies() -> dict[str, Study]:
    from . import showcase_gradient

    return {s.name: s for s in (showcase_gradient.STUDY,)}


def studies_for(problem: specs.Problem) -> list[Study]:
    """The studies a showcase problem's spec defines; none for a problem that is not a
    showcase."""
    if not problem.showcase:
        return []
    return [s for s in _studies().values() if s.applies(problem)]


def study_named(name: str) -> Study:
    try:
        return _studies()[name]
    except KeyError:
        raise PublishError(f"no showcase study is named {name!r}; the studies are "
                           + ", ".join(sorted(_studies()))) from None


def choose(problems: list[specs.Problem], problem_id: str,
           study: str | None = None) -> tuple[specs.Problem, Study]:
    """The problem and the study ``bench showcase publish`` names: the problem's only
    study when none is named."""
    problem = next((p for p in problems if p.id == problem_id), None)
    if problem is None:
        raise PublishError(f"no problem has the id {problem_id!r}")
    if not problem.showcase:
        raise PublishError(f"{problem_id} is not a showcase (docs/showcases.md)")
    found = studies_for(problem)
    if not found:
        raise PublishError(f"{problem_id} defines no showcase study that can be published")
    if study is None:
        if len(found) > 1:
            raise PublishError(f"{problem_id} has more than one study; name one with "
                               "--study: " + ", ".join(s.name for s in found))
        return problem, found[0]
    chosen = study_named(study)
    if chosen not in found:
        raise PublishError(f"{problem_id} does not define the study {study!r}; it defines "
                           + ", ".join(s.name for s in found))
    return problem, chosen


def _listed(lines: list[str]) -> str:
    shown = lines[:LISTED]
    more = len(lines) - len(shown)
    return "\n  ".join(shown + ([f"... and {more} more"] if more else []))


def _problem_entry(problem: specs.Problem) -> dict[str, Any]:
    return {"id": problem.id, "title": problem.title, "label": problem.label or None,
            "source": problem.source, "publications": list(problem.publications),
            "verification": problem.verification, "size": problem.size}


def _job_entries(jobs: list[Job], raw: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Every job, correctness first, with the path of its record in the snapshot."""
    return [{"job_id": j.id, "kind": j.kind, "setting": j.setting,
             "outcome": raw[j.id].get("outcome"), "requires": j.requires,
             "file": f"jobs/{j.id}.json"}
            for j in sorted(jobs, key=lambda j: (j.kind != CORRECTNESS, j.id))]


def _hosts(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for rec in records:
        host = (rec.get("environment") or {}).get("host")
        if isinstance(host, dict) and host not in out:
            out.append(host)
    return out


def _distinct(records: list[dict[str, Any]], *path: str) -> list[Any]:
    out: list[Any] = []
    for rec in records:
        value: Any = rec
        for key in path:
            value = value.get(key) if isinstance(value, dict) else None
        if value is not None and value not in out:
            out.append(value)
    return out


def _read_back(text: str) -> list[dict[str, str]]:
    """A table as its committed CSV holds it: every value a string."""
    return list(csv.DictReader(io.StringIO(text)))


def publish(problems: list[specs.Problem], jobs: list[Job], problem_id: str,
            results_dir: Path, out_dir: Path, fingerprints: dict[str, dict[str, Any]], *,
            root: Path, study: str | None = None, slurm_config: Path | None = None,
            now: dt.datetime | None = None) -> Path:
    """Write ``showcases/<problem>/<study>/<label>/`` and the showcases' index; return
    the snapshot's directory. A missing, stale or blocked result refuses it, as do more
    than one BNGsim build or timing node type."""
    results_dir, out_dir, root = Path(results_dir), Path(out_dir), Path(root)
    problem, chosen = choose(problems, problem_id, study)
    mine = chosen.jobs(problem, jobs)
    if not mine:
        raise PublishError(f"{problem.id} defines no jobs for the study {chosen.name}")

    raw: dict[str, dict[str, Any]] = {}
    missing = []
    for job in mine:
        rec = read_result(results_dir, job)
        if rec is None:
            missing.append(f"{job.id}: no result")
        else:
            raw[job.id] = rec
    if missing:
        raise PublishError(f"the {chosen.name} study of {problem.id} is not complete:\n  "
                           + _listed(missing))

    # A timing is current on the node type it was measured on, as for a suite.
    timing_ids = [j.id for j in mine if j.kind == TIMING]
    node_types = sorted({(raw[jid].get("environment") or {}).get("node_type")
                         for jid in timing_ids} - {None})
    if len(node_types) > 1:
        raise PublishError(f"the {chosen.name} study's timings come from more than one "
                           "node type: " + "; ".join(node_types))
    fps = dict(fingerprints)
    if node_types:
        fps[TIMING] = {**fps[TIMING], "node_type": node_types[0]}
    stale = [f"{job.id}: result is stale" for job in mine
             if raw[job.id].get("key") != freshness_key(job, fps[job.kind])]
    by_id = {j.id: j for j in jobs}
    blocked = []
    for job in mine:
        unmet = unmet_requirement(job, results_dir, fps, by_id) if job.kind == TIMING else None
        if unmet is not None:
            blocked.append(f"{job.id}: {unmet[1]}")
    if stale or blocked:
        raise PublishError(f"the {chosen.name} study of {problem.id} is not current:\n  "
                           + _listed(stale + blocked))
    # A study is measured once, so a timing that failed (a sharded group run without
    # the node to itself, say) is run again, not published as a gap.
    failed = [f"{jid}: {raw[jid].get('outcome')}" for jid in timing_ids
              if raw[jid].get("outcome") != "PASS"]
    if failed:
        raise PublishError(f"the {chosen.name} study of {problem.id} has timings that "
                           "did not pass; run them again (bench run PATTERN --force):\n  "
                           + _listed(failed))

    records = [raw[j.id] for j in mine]
    builds = {(b.get("version"), b.get("build_commit")) for b in
              ((rec.get("environment") or {}).get("bngsim") or {} for rec in records)}
    if len(builds) != 1:
        raise PublishError(f"the {chosen.name} study's results come from {len(builds)} "
                           "BNGsim builds; a snapshot is one build")
    version, build_commit = next(iter(builds))
    if not version or not build_commit:
        raise PublishError("the results do not name their BNGsim version and build")
    label = f"bngsim-{version}-{str(build_commit)[:12]}"
    dest = out_dir / problem.id / chosen.name / label

    made_in = results_checkout(results_dir)
    scrubbed = {jid: scrub(rec, root, *made_in) for jid, rec in raw.items()}
    tokens = forbidden_tokens(records, slurm_config)
    found: list[str] = []
    for jid, rec in scrubbed.items():
        found += leaks(rec, tokens, jid) + home_paths(rec, jid)

    entries = _job_entries(mine, raw)
    texts = {name: csv_text(columns, rows)
             for name, (columns, rows) in chosen.tables(entries, scrubbed).items()}
    for name, text in texts.items():
        found += leaks(text, tokens, name)
    hosts = _hosts(list(scrubbed.values()))
    timing_hosts = _hosts([scrubbed[jid] for jid in timing_ids])
    manifest: dict[str, Any] = {
        "schema": SCHEMA,
        "kind": KIND,
        "problem": _problem_entry(problem),
        "study": {"name": chosen.name, "title": chosen.title},
        "published": (now or dt.datetime.now(dt.UTC)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bngsim": {"version": version, "build_commit": build_commit,
                   **build_features(records)},
        "engines": engine_versions(records),
        "host": (timing_hosts or hosts or [None])[0],
        "hosts": hosts,
        "node_type": node_types[0] if node_types else None,
        "harness": {
            "bench": _distinct(records, "environment", "harness", "bench"),
            "parity_core": _distinct(records, "environment", "harness", "parity_core"),
            "source_commits": _distinct(records, "environment", "harness_source", "commit"),
        },
        "protocol": chosen.protocol(problem),
        "jobs": entries,
        "tables": sorted(texts),
        "records": {},
    }
    manifest = _sweep(manifest, _replacements(root, *made_in))
    found += leaks(manifest, tokens, "manifest") + home_paths(manifest, "manifest")
    if found:
        raise PublishError("refusing to publish: local details survived the scrub:\n  "
                           + _listed(found))

    # Every file is made before any is written, so a refusal or an error leaves no
    # partial snapshot behind.
    files: dict[Path, str] = {}
    for job in mine:
        text = json.dumps(scrubbed[job.id], indent=1, sort_keys=True) + "\n"
        files[result_path(dest / "jobs", job)] = text
        data = text.encode("utf-8")
        manifest["records"][f"jobs/{job.id}.json"] = {
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}
    files[dest / MANIFEST] = json.dumps(manifest, indent=1, default=str) + "\n"
    files.update(_snapshot_files(dest, manifest,
                                 {job.id: scrubbed[job.id] for job in mine}))
    if dest.exists():
        shutil.rmtree(dest)
    write(files)
    replace_older(dest)
    write(index_files(out_dir))
    return dest


# --------------------------------------------------------------------------- #
# Generated files
# --------------------------------------------------------------------------- #
def snapshots(out_dir: Path | str) -> list[Path]:
    """Every showcase snapshot directory under ``out_dir``, in path order."""
    out_dir = Path(out_dir)
    if not out_dir.is_dir():
        return []
    return sorted(p.parent for p in out_dir.glob(f"*/*/bngsim-*/{MANIFEST}"))


def _manifest(snap: Path) -> dict[str, Any]:
    return json.loads((snap / MANIFEST).read_text(encoding="utf-8"))


def snapshot_files(snap: Path) -> dict[Path, str]:
    """A snapshot's generated files and what they should hold: the tables from its job
    records, then the README and figures from its manifest and the tables."""
    snap = Path(snap)
    manifest = _manifest(snap)
    records = {e["job_id"]: json.loads((snap / e["file"]).read_text(encoding="utf-8"))
               for e in manifest.get("jobs") or []}
    return _snapshot_files(snap, manifest, records)


def _snapshot_files(snap: Path, manifest: dict[str, Any],
                    records: dict[str, dict[str, Any]]) -> dict[Path, str]:
    chosen = study_named((manifest.get("study") or {}).get("name") or "")
    entries = manifest.get("jobs") or []
    texts = {name: csv_text(columns, rows)
             for name, (columns, rows) in chosen.tables(entries, records).items()}
    tables = {name: _read_back(text) for name, text in texts.items()}
    files = {snap / name: text for name, text in texts.items()}
    files[snap / README] = chosen.readme(manifest, tables)
    files.update({snap / name: svg for name, svg in chosen.figures(manifest, tables).items()})
    return files


def index(out_dir: Path | str) -> list[dict[str, Any]]:
    """Every showcase snapshot, for ``showcases/index.json`` and the results page's
    pointer: paths relative to ``out_dir``. Empty without a ``showcases/`` directory."""
    out_dir = Path(out_dir)
    out = []
    for snap in snapshots(out_dir):
        m = _manifest(snap)
        problem = m.get("problem") or {}
        rel = snap.relative_to(out_dir).as_posix()
        out.append({
            "problem": problem.get("id"), "title": problem.get("title"),
            "model": _model(problem),
            "study": (m.get("study") or {}).get("name"),
            "study_title": (m.get("study") or {}).get("title"),
            "snapshot": rel, "readme": f"{rel}/{README}",
            "bngsim": m.get("bngsim"), "engines": m.get("engines"),
            "node_type": m.get("node_type"), "published": m.get("published"),
            "jobs": len(m.get("jobs") or []),
        })
    return out


def _model(problem: dict[str, Any]) -> str:
    """How a showcase names its model: the problem's label, else its first
    publication's first author and year (``Fröhlich 2018``)."""
    from . import summary

    return summary.model_label(problem)


def _node(text: str | None) -> str:
    return (text or "").replace(" | ", ", ")


def _date(stamp: str | None) -> str:
    return (stamp or "")[:10]


def index_readme(entries: list[dict[str, Any]]) -> str:
    """``showcases/README.md``: what a showcase is and every study's snapshot."""
    from . import summary

    lines = [
        "# Showcase demonstrations", "",
        "A showcase is a large application that we run in full, but not for every bngsim "
        "release, because it is too costly. Each study below was measured once, with the "
        "bngsim build and the other simulators its page names, on the computer its page "
        "names. These results are kept apart from the [results page]"
        "(../published/README.md), which reports one bngsim release on one type of "
        "computer and is kept current with each release.", "",
        "This page and each study's page are generated by `bench showcase publish` and "
        "`bench showcase index` from the committed job records, so they should not be "
        "edited by hand. [docs/showcases.md](../docs/showcases.md) describes the "
        "showcases and how to run them.", "",
    ]
    if not entries:
        return "\n".join(lines + ["No showcase results are published yet.", ""])
    rows = []
    for e in entries:
        b = e.get("bngsim") or {}
        rows.append([f"[{e['model']}]({e['readme']})", summary._cell(e["study_title"]),
                     f"{b.get('version')} ({str(b.get('build_commit'))[:12]})",
                     summary._cell(_node(e.get("node_type")) or "none"),
                     _date(e.get("published"))])
    lines += summary._table(["model", "study", "bngsim", "computer", "published"],
                            "lllll", rows)
    return "\n".join(lines) + "\n"


def index_files(out_dir: Path | str) -> dict[Path, str]:
    """``showcases/README.md`` and ``index.json``, from the snapshots."""
    out_dir = Path(out_dir)
    entries = index(out_dir)
    return {out_dir / README: index_readme(entries),
            out_dir / INDEX_JSON: json.dumps({"schema": SCHEMA, "showcases": entries},
                                             indent=1) + "\n"}


def generated(out_dir: Path | str) -> dict[Path, str]:
    """Every generated file under ``out_dir`` and what it should hold; nothing without
    a ``showcases/`` directory."""
    out_dir = Path(out_dir)
    if not out_dir.is_dir():
        return {}
    files: dict[Path, str] = {}
    for snap in snapshots(out_dir):
        files.update(snapshot_files(snap))
    files.update(index_files(out_dir))
    return files


def differing(files: dict[Path, str]) -> list[Path]:
    """The generated files whose committed text is not what they should hold."""
    return [p for p, text in files.items()
            if not p.exists() or p.read_text(encoding="utf-8") != text]


def write(files: dict[Path, str]) -> list[Path]:
    """Write every file that differs; return those written."""
    changed = differing(files)
    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(files[p], encoding="utf-8")
    return changed


__all__ = [
    "DIR",
    "INDEX_JSON",
    "MANIFEST",
    "README",
    "Study",
    "choose",
    "generated",
    "index",
    "index_files",
    "index_readme",
    "publish",
    "snapshot_files",
    "snapshots",
    "studies_for",
]
