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

**Run once, not kept current.** A showcase demonstrates what BNGsim can do; it is not a
benchmark of the current release and is not re-run as bngsim or the other engines move
on. So a record is judged by the environment it was run in, which its author chose, not
by this checkout's: it must only be a result of the job as the spec now defines it, with
the reference engines' versions it was run with (``_of_this_job``).

**All or nothing.** Every job the study needs must have a result, all from one BNGsim
build and one version of each reference engine, the timings from one node type; every
timing must have passed, beside a correctness result that lets it run. A job the study
marks optional joins only if its result passed and is part of that run; otherwise the
manifest's ``left_out`` names it and says why. Records are
scrubbed with the suite publisher's rules (host names, scheduler job ids, local paths),
and publishing refuses if anything of that kind survives. A study keeps one snapshot: a
later one, if its author publishes one, replaces it, and the old one stays in git
history.

**Generated files.** The tables are a function of the job records, and the README and
figures of the manifest and the tables, so ``bench showcase index`` regenerates them
from the committed snapshot, and a test checks that the committed files match.
"""

from __future__ import annotations

import csv
import dataclasses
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
from .results import _REQUIREMENT_SATISFIED, freshness_key, read_result, result_path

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
    measure, for the manifest. ``optional(problem, job)``: whether the study can be
    published without the job (``publish``). ``tables(entries, records)``: each table's
    columns and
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
    optional: Callable[[specs.Problem, Job], bool] | None = None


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


# The part of a job's definition that names the reference engines' versions, read from
# the environment that makes the job (``env.amici_version``): a showcase keeps those it
# was run with.
VERSIONS = "reference_versions"


def _of_this_job(job: Job, rec: dict[str, Any]) -> bool:
    """Whether ``rec`` is a result of ``job`` as the spec now defines it, judged by the
    environment the record was made in: its key is that of the job, with the reference
    engines' versions the record was run with, in the record's own environment."""
    parts = rec.get("key_parts")
    if not isinstance(parts, dict):
        return False
    ran = (parts.get("job") or {}).get("definition")
    environment = parts.get("environment")
    if not isinstance(ran, dict) or not isinstance(environment, dict):
        return False
    definition = dict(job.definition)
    if VERSIONS in definition and VERSIONS in ran:
        definition[VERSIONS] = ran[VERSIONS]
    as_run = dataclasses.replace(job, definition=definition)
    return rec.get("key") == freshness_key(as_run, environment)


def _ran_with(rec: dict[str, Any]) -> dict[str, str]:
    """The reference engines' versions ``rec`` was run with (each as JSON text)."""
    ran = ((rec.get("key_parts") or {}).get("job") or {}).get("definition") or {}
    return {engine: json.dumps(version, sort_keys=True, default=str)
            for engine, version in (ran.get(VERSIONS) or {}).items()}


def _mixed_versions(records: list[dict[str, Any]]) -> list[str]:
    """The reference engines run at more than one version across ``records``."""
    seen: dict[str, set[str]] = {}
    for rec in records:
        for engine, version in _ran_with(rec).items():
            seen.setdefault(engine, set()).add(version)
    return sorted(e for e, versions in seen.items() if len(versions) > 1)


def _versions(records: list[dict[str, Any]]) -> dict[str, str]:
    """Each reference engine's version across ``records`` (one each, ``_mixed_versions``
    having found none run at two)."""
    out: dict[str, str] = {}
    for rec in records:
        out.update(_ran_with(rec))
    return out


def _left_out(job: Job, rec: dict[str, Any], raw: dict[str, dict[str, Any]],
              run: dict[str, Any]) -> str | None:
    """Why an optional job's record is not part of the run the study's other jobs made
    (``run``: their BNGsim build, reference versions and timing node type), or None when
    it is and the job joins the study."""
    if not _of_this_job(job, rec):
        return "the record is of another definition of the job"
    if rec.get("outcome") != "PASS":
        return str(rec.get("outcome"))
    if job.requires is not None:
        req = raw.get(job.requires) or {}
        allowed = (frozenset(job.requires_outcomes) if job.requires_outcomes is not None
                   else _REQUIREMENT_SATISFIED)
        if req.get("outcome") not in allowed:
            return f"correctness {req.get('outcome')}"
    b = (rec.get("environment") or {}).get("bngsim") or {}
    if (b.get("version"), b.get("build_commit")) != run["build"]:
        return f"another BNGsim build ({b.get('version')})"
    other = sorted(e for e, v in _ran_with(rec).items()
                   if e in run["versions"] and run["versions"][e] != v)
    if other:
        return f"another version of {', '.join(other)}"
    node = (rec.get("environment") or {}).get("node_type")
    if job.kind == TIMING and run["node_type"] is not None and node != run["node_type"]:
        return "another node type"
    return None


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
            results_dir: Path, out_dir: Path, *, root: Path, study: str | None = None,
            slurm_config: Path | None = None, now: dt.datetime | None = None) -> Path:
    """Write ``showcases/<problem>/<study>/<label>/`` and the showcases' index; return
    the snapshot's directory. The study keeps the environment it was run in, whatever
    this checkout's is (``_of_this_job``). A missing result of a job the study needs
    refuses it, as do a record of another definition of its job, more than one BNGsim
    build, version of a reference engine or timing node type, a timing its correctness
    result does not let run, and a timing that did not pass. An optional job joins only
    if its result is part of the same run (``_left_out``)."""
    results_dir, out_dir, root = Path(results_dir), Path(out_dir), Path(root)
    problem, chosen = choose(problems, problem_id, study)
    every = chosen.jobs(problem, jobs)
    if not every:
        raise PublishError(f"{problem.id} defines no jobs for the study {chosen.name}")
    optional = {j.id for j in every
                if chosen.optional is not None and chosen.optional(problem, j)}
    # The checks below are of the jobs the study needs; an optional job joins after
    # them, only if it is part of the same run (``_left_out``).
    mine = [j for j in every if j.id not in optional]

    raw: dict[str, dict[str, Any]] = {}
    missing = []
    left_out: list[dict[str, Any]] = []
    for job in every:
        rec = read_result(results_dir, job)
        if rec is not None:
            raw[job.id] = rec
        elif job.id in optional:
            left_out.append({"job_id": job.id, "setting": job.setting, "reason": "no result"})
        else:
            missing.append(f"{job.id}: no result")
    if missing:
        raise PublishError(f"the {chosen.name} study of {problem.id} is not complete:\n  "
                           + _listed(missing))

    # A showcase is a demonstration, run once and not kept current: each record is
    # judged by the environment it was run in, not this checkout's, and must be of the
    # job the spec now defines.
    other = [f"{job.id}: the record is of another definition of the job"
             for job in mine if not _of_this_job(job, raw[job.id])]
    if other:
        raise PublishError(f"the {chosen.name} study of {problem.id} has results the "
                           "spec no longer defines:\n  " + _listed(other))
    timing_ids = [j.id for j in mine if j.kind == TIMING]
    node_types = sorted({(raw[jid].get("environment") or {}).get("node_type")
                         for jid in timing_ids} - {None})
    if len(node_types) > 1:
        raise PublishError(f"the {chosen.name} study's timings come from more than one "
                           "node type: " + "; ".join(node_types))
    mixed = _mixed_versions([raw[j.id] for j in mine])
    if mixed:
        raise PublishError(f"the {chosen.name} study's results were run with more than "
                           f"one version of {', '.join(mixed)}; a snapshot is one "
                           "environment")
    blocked = []
    for job in mine:
        if job.kind != TIMING or job.requires is None:
            continue
        req = raw.get(job.requires)
        allowed = (frozenset(job.requires_outcomes) if job.requires_outcomes is not None
                   else _REQUIREMENT_SATISFIED)
        if req is None:
            blocked.append(f"{job.id}: its correctness job is not in the study")
        elif req.get("outcome") not in allowed:
            blocked.append(f"{job.id}: correctness {req.get('outcome')}")
    if blocked:
        raise PublishError(f"the {chosen.name} study of {problem.id} has timings its "
                           "correctness result does not let run:\n  " + _listed(blocked))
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
    run = {"build": (version, build_commit), "versions": _versions(records),
           "node_type": node_types[0] if node_types else None}
    for job in every:
        if job.id in optional and job.id in raw:
            why = _left_out(job, raw[job.id], raw, run)
            if why is not None:
                left_out.append({"job_id": job.id, "setting": job.setting, "reason": why})
                del raw[job.id]
    mine = [j for j in every if j.id in raw]
    records = [raw[j.id] for j in mine]
    timing_ids = [j.id for j in mine if j.kind == TIMING]
    order = {j.id: i for i, j in enumerate(every)}
    left_out.sort(key=lambda e: order[e["job_id"]])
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
        "left_out": left_out,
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
