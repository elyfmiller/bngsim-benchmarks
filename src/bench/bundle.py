"""Portable result bundles: one complete, current set of results for one BNGsim build.

    bench bundle create [PATTERN...] [--out DIR] [--sweeps NAME,...]
    bench bundle validate BUNDLE

A bundle is a directory, ready to attach to a release or read in another checkout::

    manifest.json          format, BNGsim build, membership, and every file's sha256
    summary.md             a rendered summary of the bundled jobs
    results/               one scrubbed JSON record per job, and its trajectories
    reports/               gathered reports for the bundled jobs
    environment/           the environment lock (pixi.toml/pixi.lock when present)
    hardware.json          node types and hardware, without host names or job ids

Creation refuses a selection with missing or stale results, results from more than
one BNGsim build, a trajectory whose file does not match its record, or anything
local the scrub cannot remove (a host name, a scheduler id, a home path). Validation
needs only the bundle: it checks the manifest, every file's size and sha256, that
there are no extra or missing files, and that no host identifiers or local paths
survived. The manifest itself is not signed; a consumer who needs authenticity
should verify the release asset's checksum from the release page.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import tempfile
from pathlib import Path
from typing import Any, Iterable

from . import jobs as jobs_mod
from . import publish, specs
from .jobs import CORRECTNESS, TIMING, Job
from .results import (_sha256, freshness_key, key_parts, read_result, result_path,
                      trajectories_path)

SCHEMA = 1
KIND = "bngsim-benchmarks/result-bundle"
MANIFEST = "manifest.json"
_TEXT_SUFFIXES = {".json", ".md", ".csv", ".txt", ".yaml", ".yml", ".toml", ".lock"}
# A home-relative path names no user and is portable; an absolute one is not.
_LOCAL_PATH = re.compile(r"(?:/home/[^/\s]+/|/Users/[^/\s]+/|~/)")
_ABSOLUTE_HOME = re.compile(r"(?:/home/[^/\s]+/|/Users/[^/\s]+/)")


class BundleError(RuntimeError):
    """The bundle cannot be created or validated; the message says why."""


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, default=str) + "\n", encoding="utf-8")


def _rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _safe_rel(name: str) -> bool:
    p = Path(name)
    return bool(name) and not p.is_absolute() and ".." not in p.parts and p.as_posix() == name


def _check_clean(obj: Any, tokens: list[str], where: str) -> None:
    found = publish.leaks(obj, tokens, where) + publish.home_paths(obj, where)
    if found:
        raise BundleError("local information survived the scrub: " + "; ".join(found[:5]))


def _scrub_text(text: str, root: Path, *more: Path) -> str:
    return publish._sweep(text, publish._replacements(root, *more))


def _checkouts(*results_dirs: Path) -> list[Path]:
    """The checkouts the results were made in: a ``results/`` beside src/ and
    problems/, and a ``results/sweeps`` whose parent is that results directory."""
    out: list[Path] = []
    for directory in results_dirs:
        directory = Path(directory)
        out.extend(publish.results_checkout(directory))
        if directory.name == "sweeps":
            run = directory.resolve().parent.parent
            if (run / "src" / "bench").is_dir() and (run / "problems").is_dir():
                out.append(run)
    return list(dict.fromkeys(out))


def _suite_membership(problems: list[specs.Problem], jobs: Iterable[Job]) -> dict[str, list[str]]:
    """Each suite's selected jobs, by the suite's capability (a member may also
    belong to a suite of another capability)."""
    members = specs.suite_members(problems)
    out: dict[str, list[str]] = {}
    for suite, ps in members.items():
        cap = specs.SUITES[suite][0]
        ids = {p.id for p in ps}
        chosen = [j.id for j in jobs if j.problem in ids and j.capability == cap]
        if chosen:
            out[suite] = chosen
    return out


def _hardware(records: list[dict[str, Any]]) -> dict[str, Any]:
    """The records' node types and hardware, without host names or scheduler ids."""
    node_types: list[str] = []
    hosts: list[dict[str, Any]] = []
    for rec in records:
        env = rec.get("environment") or {}
        nt = env.get("node_type")
        if nt and nt not in node_types:
            node_types.append(nt)
        host = {k: v for k, v in (env.get("host") or {}).items()
                if k not in ("hostname", "slurm_job_id")}
        if host and host not in hosts:
            hosts.append(host)
    return {"node_types": node_types, "hosts": hosts}


def _render_summary(manifest: dict[str, Any], records: list[tuple[Job, dict[str, Any]]]) -> str:
    bng = manifest["bngsim"]
    lines = [
        "# Result bundle", "",
        f"bngsim {bng.get('version')} (build `{bng.get('build_commit')}`), "
        f"{len(manifest['jobs'])} job results.", "",
        f"Created {manifest['created']}. Every result was current for this build when "
        "the bundle was made; `manifest.json` lists each file's SHA-256.", "",
    ]
    if manifest["suites"]:
        lines += ["## Suites", ""]
        lines += [f"- **{name}**: {len(ids)} jobs" for name, ids in manifest["suites"].items()]
        lines.append("")
    if manifest["sweeps"]:
        lines += ["## Sweeps", ""]
        lines += [f"- **{name}**: {len(ids)} jobs" for name, ids in manifest["sweeps"].items()]
        lines.append("")
    if manifest["hardware"].get("node_types"):
        lines += ["## Timing node types", ""]
        lines += [f"- {nt}" for nt in manifest["hardware"]["node_types"]]
        lines.append("")
    lines += ["## Jobs", "", "| job | kind | outcome |", "|---|---|---|"]
    for job, rec in records:
        lines.append(f"| `{job.id}` | {job.kind} | {rec.get('outcome', '')} |")
    lines.append("")
    return "\n".join(lines)


def _copy_reports(src: Path, dest: Path) -> None:
    if not src.is_dir():
        raise BundleError(f"reports directory {src} does not exist")
    for path in sorted(src.rglob("*")):
        if path.is_file():
            target = dest / path.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)


def create(jobs: list[Job], *, problems: list[specs.Problem], results_dir: Path,
           out_dir: Path, root: Path, sweep_jobs: Iterable[Job] = (),
           sweeps_results: Path | None = None, reports_dir: Path | None = None,
           fingerprints: dict[str, dict[str, Any]] | None = None,
           now: dt.datetime | None = None) -> Path:
    """Write a bundle of ``jobs`` (and, optionally, ``sweep_jobs``) and return it.

    Every selected job must have a current result, all results must be from one
    BNGsim build, and every stored trajectory must match its record. ``root`` is
    the checkout the results were made in (paths there are scrubbed to ``.``);
    ``reports_dir``, when given, is copied in place of generated gather reports.
    """
    from .gather import gather
    from .results import fingerprints_now

    jobs = list(jobs)
    sweep_jobs = list(sweep_jobs)
    if not jobs and not sweep_jobs:
        raise BundleError("no jobs selected")
    out_dir = Path(out_dir)
    if out_dir.exists():
        raise BundleError(f"{out_dir} exists: choose a new bundle directory")
    results_dir, root = Path(results_dir), Path(root)
    sweeps_results = Path(sweeps_results) if sweeps_results is not None \
        else results_dir / "sweeps"
    fps = fingerprints or fingerprints_now()
    groups = [("results", jobs, results_dir)]
    if sweep_jobs:
        groups.append(("sweeps", sweep_jobs, sweeps_results))

    # Read and judge every selected result before writing anything.
    entries: list[tuple[str, Job, dict[str, Any], Path]] = []
    missing: list[str] = []
    stale: list[str] = []
    builds: set[tuple[Any, Any]] = set()
    for group, group_jobs, rdir in groups:
        for job in group_jobs:
            rec = read_result(rdir, job)
            if rec is None:
                missing.append(f"{job.id}: no result")
                continue
            if rec.get("job_id") not in (None, job.id):
                stale.append(f"{job.id}: the record names {rec.get('job_id')}")
                continue
            fp = dict(fps[job.kind])
            if job.kind == TIMING:
                # A timing is current on the node type where it was measured, as
                # publishing judges it, not on the machine making the bundle.
                nt = (rec.get("environment") or {}).get("node_type")
                if nt:
                    fp["node_type"] = nt
            if rec.get("key") != freshness_key(job, fp):
                stale.append(f"{job.id}: result is stale")
                continue
            bng = (rec.get("environment") or {}).get("bngsim") or {}
            builds.add((bng.get("version"), bng.get("build_commit")))
            entries.append((group, job, rec, rdir))
    if missing or stale:
        raise BundleError("the selected results are not complete and current:\n  "
                          + "\n  ".join([*missing, *stale]))
    if len(builds) != 1:
        raise BundleError(f"the selected results come from {len(builds)} BNGsim builds; "
                          "a bundle holds one")
    version, build_commit = next(iter(builds))
    if not version or not build_commit:
        raise BundleError("the results do not name their BNGsim version and build")
    raw_records = [rec for _, _, rec, _ in entries]
    bngsim = {"version": version, "build_commit": build_commit,
              **publish.build_features(raw_records)}

    parent = out_dir.parent
    parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f".{out_dir.name}-", dir=parent))
    try:
        files: dict[str, dict[str, Any]] = {}

        def put(rel: str, path: Path, *, kind: str = "") -> None:
            files[rel] = {"sha256": _sha256(path), "bytes": path.stat().st_size,
                          **({"kind": kind} if kind else {})}

        def write_json(rel: str, obj: Any, *, kind: str = "") -> None:
            path = tmp / rel
            _write_json(path, obj)
            put(rel, path, kind=kind)

        # Scrub every result and check it before it enters the bundle.
        more = _checkouts(results_dir, sweeps_results)
        tokens = publish.forbidden_tokens(raw_records, publish.default_slurm_config(root))
        host_tokens = sorted({str((rec.get("environment") or {}).get("host", {}).get(k))
                              for rec in raw_records
                              for k in ("hostname", "slurm_job_id")
                              if (rec.get("environment") or {}).get("host", {}).get(k)})
        scrubbed: list[tuple[str, Job, dict[str, Any]]] = []
        for group, job, rec, rdir in entries:
            clean = publish.scrub(rec, root, *more)
            _check_clean(clean, tokens, job.id)
            rel_dir = "results" if group == "results" else "results/sweeps"
            rel = f"{rel_dir}/{job.id}.json"
            write_json(rel, clean, kind="result")
            scrubbed.append((job, clean))
            meta = rec.get("trajectories")
            if isinstance(meta, dict) and meta.get("file"):
                src = trajectories_path(rdir, job)
                if not src.is_file():
                    raise BundleError(f"{job.id}: its trajectory file is missing")
                if _sha256(src) != meta.get("sha256"):
                    raise BundleError(f"{job.id}: its trajectory file does not match "
                                      "the record's sha256")
                trel = (Path(rel_dir) / job.id).parent / Path(meta["file"])
                dest = tmp / trel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dest)
                put(trel.as_posix(), dest, kind="trajectories")

        # Gathered reports: the caller's, or generated from the selected jobs.
        if reports_dir is not None:
            _copy_reports(Path(reports_dir), tmp / "reports")
        else:
            for group, group_jobs, rdir in groups:
                if not group_jobs:
                    continue
                dest = tmp / "reports" / ("" if group == "results" else group)
                # Judge timings on the node type they were measured on, so the
                # gathered rows are current wherever the bundle is made.
                report_fps = fps
                node_types = {(rec.get("environment") or {}).get("node_type")
                              for g, j, rec, _ in entries
                              if g == group and j.kind == TIMING}
                node_types.discard(None)
                if len(node_types) == 1:
                    report_fps = {**fps, TIMING: {**fps[TIMING],
                                                  "node_type": next(iter(node_types))}}
                gather(group_jobs, rdir, dest, report_fps)
        for path in sorted((tmp / "reports").rglob("*")) if (tmp / "reports").exists() else []:
            if not path.is_file():
                continue
            rel = _rel(path, tmp)
            if path.suffix == ".json":
                obj = json.loads(path.read_text(encoding="utf-8"))
                clean = publish.scrub(obj, root, *more)
                _check_clean(clean, tokens, rel)
                _write_json(path, clean)
            elif path.suffix in _TEXT_SUFFIXES:
                text = _scrub_text(path.read_text(encoding="utf-8"), root, *more)
                if _ABSOLUTE_HOME.search(text) or publish.leaks(text, host_tokens, rel):
                    raise BundleError(f"{rel}: local information survived the scrub")
                path.write_text(text, encoding="utf-8")
            put(rel, path, kind="report")

        # Environment lock and hardware records.
        env_dir = tmp / "environment"
        env_dir.mkdir(parents=True, exist_ok=True)
        lock_files: dict[str, dict[str, str]] = {}
        for name in ("pixi.toml", "pixi.lock"):
            src = root / name
            if src.is_file():
                dest = env_dir / name
                text = _scrub_text(src.read_text(encoding="utf-8"), root, *more)
                if _ABSOLUTE_HOME.search(text) or publish.leaks(text, host_tokens, name):
                    raise BundleError(f"{name}: local information survived the scrub")
                dest.write_text(text, encoding="utf-8")
                lock_files[name] = {"path": f"environment/{name}",
                                    "sha256": _sha256(dest)}
                put(f"environment/{name}", dest, kind="environment")
        env = {
            "bngsim": bngsim,
            "fingerprints": fps,
            "engines": publish.engine_versions(raw_records),
            "lock_files": lock_files,
        }
        _check_clean(env, tokens, "environment/lock.json")
        write_json("environment/lock.json", env, kind="environment")
        hardware = _hardware(raw_records)
        _check_clean(hardware, tokens, "hardware.json")
        write_json("hardware.json", hardware, kind="hardware")

        suites = _suite_membership(problems, jobs)
        sweeps: dict[str, list[str]] = {}
        for job in sweep_jobs:
            sweeps.setdefault(job.capability, []).append(job.id)
        created = (now or dt.datetime.now(dt.UTC)).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest: dict[str, Any] = {
            "schema": SCHEMA, "kind": KIND, "created": created, "bngsim": bngsim,
            "jobs": [], "suites": suites, "sweeps": sweeps,
            "summary": "summary.md", "environment": "environment/lock.json",
            "hardware": "hardware.json", "files": files,
        }
        for group, job, rec, _ in entries:
            rel = f"{'results' if group == 'results' else 'results/sweeps'}/{job.id}.json"
            manifest["jobs"].append({
                "id": job.id, "kind": job.kind, "result": rel,
                "sha256": files[rel]["sha256"],
                "suites": [s for s, ids in suites.items() if job.id in ids],
                "sweep": job.capability if group == "sweeps" else None,
            })
        summary = _render_summary({**manifest, "hardware": hardware}, scrubbed)
        (tmp / "summary.md").write_text(summary, encoding="utf-8")
        put("summary.md", tmp / "summary.md", kind="summary")
        _write_json(tmp / MANIFEST, manifest)
        shutil.move(str(tmp), str(out_dir))
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return out_dir


def _forbidden_json(obj: Any, where: str = "") -> list[str]:
    """Host identifiers and local paths in a decoded JSON value."""
    found: list[str] = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key in ("hostname", "slurm_job_id"):
                found.append(f"{where}.{key}: host identifier")
            found += _forbidden_json(value, f"{where}.{key}")
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            found += _forbidden_json(value, f"{where}[{i}]")
    elif isinstance(obj, str) and _LOCAL_PATH.search(obj):
        found.append(f"{where}: local path {obj[:120]!r}")
    return found


def validate(bundle_dir: Path | str) -> dict[str, Any]:
    """Check a bundle without the results tree that made it; return its manifest.

    Verifies the manifest's schema, every listed file's size and SHA-256, that no
    file is missing or extra, that each job names its result, and that no host
    identifier or local path is in the bundle.
    """
    root = Path(bundle_dir)
    if not root.is_dir():
        raise BundleError(f"{root} is not a bundle directory")
    try:
        manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BundleError(f"{root / MANIFEST}: {exc}") from exc
    if manifest.get("schema") != SCHEMA or manifest.get("kind") != KIND:
        raise BundleError(f"{MANIFEST}: not a {KIND} manifest (schema {SCHEMA})")
    listed = manifest.get("files")
    if not isinstance(listed, dict):
        raise BundleError(f"{MANIFEST}: no files map")
    actual: set[str] = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise BundleError(f"{_rel(path, root)}: a symbolic link is not portable")
        if path.is_file():
            rel = _rel(path, root)
            if rel != MANIFEST:
                actual.add(rel)
    missing = sorted(set(listed) - actual)
    extra = sorted(actual - set(listed))
    if missing or extra:
        raise BundleError("the bundle's files do not match its manifest: "
                          + (", ".join(f"missing {m}" for m in missing[:5]) if missing else "")
                          + ("; " if missing and extra else "")
                          + (", ".join(f"extra {e}" for e in extra[:5]) if extra else ""))
    for rel, meta in sorted(listed.items()):
        if not _safe_rel(rel):
            raise BundleError(f"{MANIFEST}: unsafe file path {rel!r}")
        path = root / rel
        if not isinstance(meta, dict) or not path.is_file():
            raise BundleError(f"{rel}: missing")
        if _sha256(path) != meta.get("sha256"):
            raise BundleError(f"{rel}: sha256 differs from {MANIFEST}")
        if path.stat().st_size != meta.get("bytes"):
            raise BundleError(f"{rel}: size differs from {MANIFEST}")
        if path.suffix in _TEXT_SUFFIXES:
            text = path.read_text(encoding="utf-8", errors="replace")
            if path.suffix == ".json":
                try:
                    found = _forbidden_json(json.loads(text), rel)
                except ValueError as exc:
                    raise BundleError(f"{rel}: {exc}") from exc
                if found:
                    raise BundleError("; ".join(found[:5]))
            elif _ABSOLUTE_HOME.search(text):
                raise BundleError(f"{rel}: a local path survived the scrub")
    jobs = manifest.get("jobs")
    if not isinstance(jobs, list):
        raise BundleError(f"{MANIFEST}: no jobs list")
    job_ids = set()
    for entry in jobs:
        if not isinstance(entry, dict) or entry.get("result") not in listed:
            raise BundleError(f"{MANIFEST}: a job does not name its bundled result")
        if not entry.get("id"):
            raise BundleError(f"{MANIFEST}: a job has no id")
        if entry.get("sha256") != listed[entry["result"]].get("sha256"):
            raise BundleError(f"{MANIFEST}: {entry.get('id')} names the wrong result sha256")
        if entry.get("id") in job_ids:
            raise BundleError(f"{MANIFEST}: duplicate job {entry.get('id')}")
        job_ids.add(entry.get("id"))
    for key in ("suites", "sweeps"):
        groups = manifest.get(key)
        if not isinstance(groups, dict):
            raise BundleError(f"{MANIFEST}: no {key} map")
        for name, ids in groups.items():
            if not isinstance(ids, list):
                raise BundleError(f"{MANIFEST}: {key}.{name} is not a job list")
            unknown = [jid for jid in ids if jid not in job_ids]
            if unknown:
                raise BundleError(f"{MANIFEST}: {key}.{name} names jobs the bundle "
                                  f"does not hold: {', '.join(unknown[:3])}")
    for key in ("summary", "environment", "hardware"):
        if manifest.get(key) not in listed:
            raise BundleError(f"{MANIFEST}: {key} is not a bundled file")
    return manifest