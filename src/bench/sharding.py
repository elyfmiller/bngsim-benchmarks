"""Publish the parameter-sharding study as a scrubbed, machine-readable snapshot.

    bench sharding publish [--results results] [--out published] [--root .]

writes ``published/sharding/<label>/``, where ``label`` names the BNGsim build:

    manifest.json        bngsim identity, host/node, members, protocol, jobs, hashes
    sharding.csv         one row per (problem, setting, shard configuration)
    README.md            the best wall configuration and speedup per member
    jobs/<job id>.json   every job's full scrubbed result record

The study is BNGsim-only (``sens_shard``): six single-phase ``sens-net`` members,
an ``auto`` and, where it selects another parameter set, a ``fitted`` setting, a
correctness and a whole-node timing job each. It is not a core suite, so it is
published beside ``standards/`` and ``sweeps/`` rather than as one. A snapshot is
all or nothing: every defined sharding job must have a current result, all from
one BNGsim build and one timing node type, and a missing or stale result refuses
the snapshot. Records are scrubbed with the suite publisher's rules (host names,
scheduler job ids, local paths), and publishing refuses if anything of that kind
survives.

``bench publish --index`` lists the snapshots in ``published/index.json``
(``sharding``) and renders their section of ``published/README.md``; it does not
re-run or re-render a snapshot.
"""

from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path
from typing import Any

from . import specs
from .capabilities import sens_shard
from .jobs import CORRECTNESS, TIMING, Job
from .publish import (
    PublishError,
    build_features,
    csv_text,
    forbidden_tokens,
    home_paths,
    leaks,
    results_checkout,
    scrub,
)
from .results import _sha256, freshness_key, read_result, result_path

NAME = "sharding"
CSV = "sharding.csv"
README = "README.md"
MANIFEST = "manifest.json"

SHARDING_COLUMNS = [
    "position", "problem", "setting", "parameters",
    "correctness_job_id", "timing_job_id",
    "requested_workers", "chunk_size", "n_chunks", "n_workers",
    "serial_s", "base_s", "band_s", "wall_s", "cpu_s",
    "wall_ci_low_s", "wall_ci_high_s", "cpu_ci_low_s", "cpu_ci_high_s",
    "speedup_vs_serial", "best_wall",
    "correctness_outcome", "correctness_passed", "correctness_max_error",
    "correctness_error", "timing_outcome", "timing_error",
]


def _distinct(records: list[dict[str, Any]], *path: str) -> list[Any]:
    """Every distinct non-None value at ``path`` across ``records``, in order."""
    out: list[Any] = []
    for rec in records:
        value: Any = rec
        for key in path:
            value = value.get(key) if isinstance(value, dict) else None
        if value is not None and value not in out:
            out.append(value)
    return out


def _jobs(problems: list[specs.Problem], jobs: list[Job] | None = None) -> list[Job]:
    """Every sharding job the specs define (or the given job list holds)."""
    if jobs is None:
        from .jobs import jobs_for

        jobs = jobs_for(problems)
    return [j for j in jobs if j.capability == sens_shard.CAPABILITY]


def _member_order(problems: list[specs.Problem], jobs: list[Job]) -> list[specs.Problem]:
    """The sharded problems, in their sens-net position order where they have one."""
    wanted = {j.problem for j in jobs}
    members = [p for p in problems if p.id in wanted]
    return sorted(members, key=lambda p: (p.suites.get("sens-net") is None,
                                          p.suites.get("sens-net") or 0, p.id))


def _points(rec: dict[str, Any] | None) -> list[dict[str, Any]]:
    """The distinct shard configurations a job measured, with its timing.

    A timing record has ``shard_points`` (the actual configurations with wall/CPU
    medians); an older one, or one that failed before its first point, may have
    only the plan and the per-engine times. Both are read, so a failed job still
    names its configurations and its error.
    """
    if not rec:
        return []
    m = rec.get("measurements") or {}
    plan = { (int(p["chunk_size"]), int(p["n_chunks"])): dict(p)
             for p in (m.get("shard_plan") or [])
             if isinstance(p, dict) and p.get("chunk_size") is not None
             and p.get("n_chunks") is not None }
    measured = m.get("shard_points")
    if not isinstance(measured, list) or not measured:
        times = m.get("times") or {}
        cpu_times = m.get("cpu_times") or {}
        measured = []
        for key, point in plan.items():
            name = f"shard_{key[1]}"
            t = times.get(name) or {}
            cpu = cpu_times.get(name) or {}
            measured.append({**point,
                             "wall_s": t.get("median_seconds"),
                             "cpu_s": t.get("cpu_median_seconds",
                                            cpu.get("median_seconds")),
                             "wall_ci_low": t.get("ci_low"),
                             "wall_ci_high": t.get("ci_high"),
                             "cpu_ci_low": cpu.get("ci_low"),
                             "cpu_ci_high": cpu.get("ci_high")})
    # Every planned configuration gets a row, even one the timing never reached
    # (its timing cells stay empty and the error says why); a measured point not
    # in the plan is appended.
    out = [dict(p) for p in (m.get("shard_plan") or []) if isinstance(p, dict)]
    where = {(p.get("chunk_size"), p.get("n_chunks")): i
             for i, p in enumerate(out)}
    for point in measured:
        if not isinstance(point, dict):
            continue
        key = (point.get("chunk_size"), point.get("n_chunks"))
        if key in where:
            out[where[key]] = {**out[where[key]], **point}
        else:
            where[key] = len(out)
            out.append(dict(point))
    return out


def _verdicts(rec: dict[str, Any] | None) -> dict[str, Any]:
    """The correctness job's per-shard verdicts, from its top level or measurements."""
    if not rec:
        return {}
    verdicts = rec.get("verdicts")
    if isinstance(verdicts, dict) and verdicts:
        return verdicts
    return (rec.get("measurements") or {}).get("shard_verdicts") or {}


def _job_error(rec: dict[str, Any] | None, shard: str | None = None) -> str | None:
    """A job's error, or the one it records for ``shard`` (its ``<name>_error``)."""
    if not rec:
        return None
    if shard and rec.get(f"{shard}_error"):
        return str(rec[f"{shard}_error"])
    return rec.get("error") or rec.get("bngsim_error")


def _number(value: Any) -> float | None:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) \
        else None


def shard_rows(problems: list[specs.Problem], jobs: list[Job],
               raw: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (problem, setting, shard configuration), timing joined to its
    correctness job. A configuration's speedup is the serial coupled solve over
    its wall time; ``best_wall`` marks the fastest measured configuration of the
    member/setting whose timing passed."""
    by_pair: dict[tuple[str, str], dict[str, Job]] = {}
    for job in jobs:
        by_pair.setdefault((job.problem, job.setting), {})[job.kind] = job
    positions = {p.id: i for i, p in enumerate(_member_order(problems, jobs), 1)}
    for p in problems:
        if p.id in positions and p.suites.get("sens-net") is not None:
            positions[p.id] = p.suites["sens-net"]

    rows: list[dict[str, Any]] = []
    for (problem, setting), pair in sorted(
            by_pair.items(), key=lambda kv: (positions.get(kv[0][0], 0), kv[0])):
        corr_job, timing_job = pair.get(CORRECTNESS), pair.get(TIMING)
        corr = raw.get(corr_job.id) if corr_job else None
        timing = raw.get(timing_job.id) if timing_job else None
        corr_m = (corr or {}).get("measurements") or {}
        timing_m = (timing or {}).get("measurements") or {}
        corr_verdicts = _verdicts(corr)
        points = _points(timing) or _points(corr)
        if not points:
            # Both jobs exist (the snapshot is complete), but neither measured a
            # configuration: one row keeps the job and its error visible.
            requested = ((timing_job or corr_job).definition.get("shard") or {}).get(
                "requested_workers") if (timing_job or corr_job) else None
            points = [{"requested_workers": list(requested or []),
                       "chunk_size": None, "n_chunks": None, "n_workers": None}]
        serial_s = _number(timing_m.get("serial_coupled_s"))
        base_s = _number(timing_m.get("base_solve_s"))
        band_s = _number(timing_m.get("band_s"))
        if band_s is None and serial_s is not None and base_s is not None:
            band_s = serial_s - base_s
        pair_rows = []
        for point in points:
            n_chunks = point.get("n_chunks")
            name = f"shard_{n_chunks}" if n_chunks is not None else None
            verdict = corr_verdicts.get(name) or {}
            wall = _number(point.get("wall_s"))
            speedup = serial_s / wall if serial_s is not None and wall else None
            requested = point.get("requested_workers")
            if isinstance(requested, int):
                requested = [requested]
            row = {
                "position": positions.get(problem),
                "problem": problem, "setting": setting,
                "parameters": (timing_m.get("parameters") or corr_m.get("parameters")
                               or {}).get("n"),
                "correctness_job_id": corr_job.id if corr_job else None,
                "timing_job_id": timing_job.id if timing_job else None,
                "requested_workers": " ".join(str(n) for n in (requested or [])) or None,
                "chunk_size": point.get("chunk_size"), "n_chunks": n_chunks,
                "n_workers": point.get("n_workers"),
                "serial_s": serial_s, "base_s": base_s, "band_s": band_s,
                "wall_s": wall, "cpu_s": _number(point.get("cpu_s")),
                "wall_ci_low_s": _number(point.get("wall_ci_low")),
                "wall_ci_high_s": _number(point.get("wall_ci_high")),
                "cpu_ci_low_s": _number(point.get("cpu_ci_low")),
                "cpu_ci_high_s": _number(point.get("cpu_ci_high")),
                "speedup_vs_serial": speedup,
                "best_wall": False,
                "correctness_outcome": (corr or {}).get("outcome"),
                "correctness_passed": verdict.get("passed"),
                "correctness_max_error": _number(verdict.get("max_error")),
                "correctness_error": _job_error(corr, name),
                "timing_outcome": (timing or {}).get("outcome"),
                "timing_error": _job_error(timing, name),
            }
            pair_rows.append(row)
        timed = [r for r in pair_rows if r["timing_outcome"] == "PASS"
                 and isinstance(r["wall_s"], (int, float))]
        if timed:
            best = min(timed, key=lambda r: r["wall_s"])
            best["best_wall"] = True
        rows.extend(pair_rows)
    return rows


def _protocol(jobs: list[Job]) -> dict[str, Any]:
    """What the jobs measured, from their definitions: the shard grid, the
    serial/base references, the correctness verdict and the timing protocol."""
    defs = [j.definition for j in jobs if j.definition]

    def values(key: str) -> list[Any]:
        out: list[Any] = []
        for d in defs:
            v = d.get(key)
            if v is not None and v not in out:
                out.append(v)
        return out

    shard = next((d.get("shard") for d in defs if isinstance(d.get("shard"), dict)), {})
    requested = sorted({n for d in defs for n in
                        ((d.get("shard") or {}).get("requested_workers") or [])})
    return {
        "capability": sens_shard.CAPABILITY,
        "harness": values("harness"),
        "max_shards": max(requested) if requested else sens_shard.MAX_SHARDS,
        "requested_workers": requested,
        "chunk_rule": shard.get("chunk_rule"),
        "n_workers_rule": shard.get("n_workers_rule"),
        "deduplicate": shard.get("deduplicate"),
        "serial_reference": shard.get("serial_reference"),
        "baseline": shard.get("baseline"),
        "verdict": values("verdict"),
        "timing": values("timing"),
        "timing_check": values("timing_check"),
    }


def _member_entries(problems: list[specs.Problem], jobs: list[Job],
                    raw: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """The members in position order, with their settings and each setting's
    protocol, parameter count and shard grid."""
    out = []
    for position, p in enumerate(_member_order(problems, jobs), 1):
        position = p.suites.get("sens-net", position)
        settings = []
        for job in sorted((j for j in jobs if j.problem == p.id),
                          key=lambda j: (j.setting, j.kind)):
            if job.kind != CORRECTNESS:
                continue
            rec = raw.get(job.id) or {}
            m = rec.get("measurements") or {}
            params = m.get("parameters") or {}
            settings.append({
                "setting": job.setting,
                "protocol": job.definition.get("protocol"),
                "parameters": params.get("n"),
                "parameter_names": params.get("names"),
                "shard_plan": m.get("shard_plan"),
                "max_shards": (job.definition.get("shard") or {}).get(
                    "requested_workers"),
            })
        out.append({
            "position": position, "problem": p.id, "title": p.title,
            "source": p.source, "publications": list(p.publications),
            "verification": p.verification, "size": p.size,
            "settings": settings,
        })
    return out


def _job_entries(jobs: list[Job], raw: dict[str, dict[str, Any]],
                 problems: list[specs.Problem]) -> list[dict[str, Any]]:
    """Every job, with the path of its record in the snapshot."""
    order = {p.id: i for i, p in enumerate(_member_order(problems, jobs), 1)}
    entries = []
    for job in sorted(jobs, key=lambda j: (order.get(j.problem, 0), j.setting,
                                           j.kind != CORRECTNESS, j.id)):
        rec = raw[job.id]
        entries.append({
            "job_id": job.id, "problem": job.problem, "setting": job.setting,
            "kind": job.kind, "outcome": rec.get("outcome"),
            "requires": job.requires,
            "file": f"jobs/{job.id}.json",
        })
    return entries


def _hosts(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The distinct scrubbed host descriptions (host names and scheduler ids are
    already dropped by ``scrub``)."""
    out: list[dict[str, Any]] = []
    for rec in records:
        host = (rec.get("environment") or {}).get("host")
        if isinstance(host, dict) and host not in out:
            out.append(host)
    return out


def _hash_files(dest: Path, names: list[str]) -> dict[str, dict[str, Any]]:
    """SHA-256 and size of each written file, by its path relative to ``dest``."""
    out = {}
    for name in names:
        path = dest / name
        out[name] = {"sha256": _sha256(path), "bytes": path.stat().st_size}
    return out


def snapshot_readme(manifest: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    """A snapshot's README: the best wall configuration and speedup per member,
    then every measured configuration, generated from its manifest and CSV."""
    from . import summary

    b = manifest.get("bngsim") or {}
    members = manifest.get("members") or []
    jobs = manifest.get("jobs") or []
    n_corr = sum(j.get("kind") == CORRECTNESS for j in jobs)
    n_timing = sum(j.get("kind") == TIMING for j in jobs)
    protocol = manifest.get("protocol") or {}
    lines = [
        f"# Parameter sharding: bngsim {b.get('version')} ({b.get('build_commit')})",
        "",
        ("BNGsim's `compute_all_sensitivities` partitions one forward-sensitivity "
        "solve into parameter chunks, integrates each on a clone of the model and "
        "stitches the tensors. Each configuration is checked against the coupled "
        "serial solve (the correctness oracle) and timed against it; the plain "
        "solve is the floor every shard repeats. This is a BNGsim-only study, not "
        "a core suite."),
        "",
        f"- BNGsim: {b.get('version')}, build {b.get('build_commit')}",
        f"- Timing node: {manifest.get('node_type') or 'none (no timing)'}",
        f"- Published: {summary._when(manifest.get('published'))}",
        (f"- Jobs: {len(jobs)} ({n_corr} correctness, {n_timing} timing) on "
        f"{len(members)} problems; {len(rows)} shard configurations"),
        (f"- Shard grid: requested workers {protocol.get('requested_workers') or []}, "
        f"`chunk_size = {protocol.get('chunk_rule') or 'ceil(N_p/requested)'}`, "
        f"`n_workers = {protocol.get('n_workers_rule') or 'n_chunks'}`; duplicate "
        "configurations are measured once with their requested counts as aliases"),
        "",
        ("`serial` is the coupled forward-sensitivity solve, `base` the same solve "
        "without sensitivities, and `band` is serial minus base. Wall and CPU are "
        "medians over the interleaved rounds; CPU includes every worker thread. A "
        "configuration is timed only where its stitched tensor reproduced the "
        "serial tensor; speedup is serial wall over the configuration's wall."),
        "",
    ]
    from . import plots

    # The figures ``bench publish --index`` draws from the newest snapshot's CSV.
    lines += [f"**{plots.SHARDING_BENEFIT_TITLE}** (members with a wall-clock speedup "
              f"of at least {plots.SHARDING_BENEFIT:g}× on two or more workers)", "",
              f"![{plots.SHARDING_BENEFIT_TITLE}](../{plots.FIGURE_DIR}/"
              f"{plots.SHARDING_BENEFIT_FIGURE})", "",
              f"**{plots.SHARDING_TITLE}** (every member)", "",
              f"![{plots.SHARDING_TITLE}](../{plots.FIGURE_DIR}/{plots.SHARDING_FIGURE})", "",
              "## Best wall configuration per member", ""]
    groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in rows:
        groups.setdefault((row.get("problem") or "", row.get("setting") or ""),
                          []).append(row)
    best_rows = []
    for (problem, setting), group in groups.items():
        timed = [r for r in group if summary_seconds(r.get("wall_s")) is not None
                 and (r.get("timing_outcome") in (None, "PASS"))]
        if not timed:
            best_rows.append([problem, setting, "–", "–", "–", "–", "–", "–",
                              group[0].get("timing_outcome") or
                              group[0].get("correctness_outcome") or "–"])
            continue
        best = min(timed, key=lambda r: summary_seconds(r.get("wall_s")) or 0.0)
        speedup = summary_seconds(best.get("speedup_vs_serial"))
        best_rows.append([
            problem, setting, str(best.get("n_chunks") or "–"),
            str(best.get("chunk_size") or "–"), str(best.get("n_workers") or "–"),
            _sec(best.get("serial_s")), _sec(best.get("wall_s")),
            _sec(best.get("cpu_s")),
            f"{summary._ratio(speedup)}×" if speedup else "–",
        ])
    lines += summary._table(
        ["problem", "setting", "chunks", "chunk size", "workers", "serial s",
         "best wall s", "CPU s", "speedup"],
        "llrrrrrrr", best_rows)
    lines += ["", "## Every shard configuration", "",
              ("`requested` lists every worker count that maps to the measured "
              "`(chunk_size, chunks)`; `best` marks the fastest configuration of "
              "its member and setting."), ""]
    all_rows = []
    for row in rows:
        wall = summary_seconds(row.get("wall_s"))
        speedup = summary_seconds(row.get("speedup_vs_serial"))
        outcome = row.get("correctness_outcome") or ""
        if row.get("correctness_passed") is False or (
                isinstance(row.get("correctness_passed"), str)
                and row["correctness_passed"].lower() == "false"):
            outcome += " (shard DIFF)"
        if row.get("timing_outcome") not in (None, "PASS"):
            outcome += f"; timing {row.get('timing_outcome')}"
        all_rows.append([
            row.get("problem") or "", row.get("setting") or "",
            str(row.get("requested_workers") or "–"),
            str(row.get("chunk_size") or "–"), str(row.get("n_chunks") or "–"),
            str(row.get("n_workers") or "–"),
            _sec(wall) if wall is not None else "–",
            _sec(row.get("cpu_s")),
            f"{summary._ratio(speedup)}×" if speedup else "–",
            "best" if _truthy(row.get("best_wall")) else "", outcome,
        ])
    lines += summary._table(
        ["problem", "setting", "requested", "chunk size", "chunks", "workers",
         "wall s", "CPU s", "speedup", "best", "correctness"],
        "llrrrrrrrll", all_rows)
    lines += ["", ("The full scrubbed job records are in `jobs/`; the machine-readable "
              "rows are `sharding.csv`, and `manifest.json` names the build, host, "
              "protocol and every file's SHA-256."), ""]
    return "\n".join(lines)


def summary_seconds(value: Any) -> float | None:
    """A numeric seconds value from an in-memory row or a CSV string."""
    if isinstance(value, bool) or value in (None, ""):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _truthy(value: Any) -> bool:
    return value is True or (isinstance(value, str) and value.lower() == "true")


def _sec(value: Any) -> str:
    """Seconds at four significant figures, for an in-memory number or a CSV string."""
    from . import summary

    number = summary_seconds(value)
    return "" if number is None else summary._sig(number, 4)


def publish(problems: list[specs.Problem], jobs: list[Job], results_dir: Path,
            out_dir: Path, fingerprints: dict[str, dict[str, Any]], *,
            root: Path, slurm_config: Path | None = None,
            now: dt.datetime | None = None) -> Path:
    """Write ``published/sharding/<label>/`` and return it.

    Every sharding job must have a current result. A missing or stale one refuses
    the snapshot, as does more than one BNGsim build or timing node type.
    """
    results_dir, out_dir, root = Path(results_dir), Path(out_dir), Path(root)
    shard_jobs = _jobs(problems, jobs)
    if not shard_jobs:
        raise PublishError("no sens_shard jobs are defined")

    raw: dict[str, dict[str, Any]] = {}
    missing: list[str] = []
    for job in shard_jobs:
        rec = read_result(results_dir, job)
        if rec is None:
            missing.append(f"{job.id}: no result")
        else:
            raw[job.id] = rec
    if missing:
        raise PublishError("parameter sharding is not complete and current:\n  "
                           + "\n  ".join(missing))

    # A timing is current on the node type it was measured on, as for a suite.
    timing_ids = {j.id for j in shard_jobs if j.kind == TIMING}
    node_types = sorted({(raw[jid].get("environment") or {}).get("node_type")
                         for jid in timing_ids} - {None})
    if len(node_types) > 1:
        raise PublishError("sharding timing results come from more than one node type: "
                           + "; ".join(node_types))
    fps = dict(fingerprints)
    if node_types:
        fps[TIMING] = {**fps[TIMING], "node_type": node_types[0]}
    stale = [f"{job.id}: result is stale" for job in shard_jobs
             if raw[job.id].get("key") != freshness_key(job, fps[job.kind])]
    if stale:
        raise PublishError("parameter sharding is not complete and current:\n  "
                           + "\n  ".join(stale))

    records = list(raw.values())
    builds = {(b.get("version"), b.get("build_commit")) for b in
              ((rec.get("environment") or {}).get("bngsim") or {} for rec in records)}
    if len(builds) != 1:
        raise PublishError(f"sharding results come from {len(builds)} BNGsim builds; "
                           "a snapshot is one build")
    version, build_commit = next(iter(builds))
    if not version or not build_commit:
        raise PublishError("sharding results do not name their BNGsim version and build")
    bngsim = {"version": version, "build_commit": build_commit,
              **build_features(records)}
    label = f"bngsim-{version}-{str(build_commit)[:12]}"
    dest = out_dir / NAME / label

    made_in = results_checkout(results_dir)
    scrubbed = {jid: scrub(rec, root, *made_in) for jid, rec in raw.items()}
    tokens = forbidden_tokens(records, slurm_config)
    found: list[str] = []
    for jid, rec in scrubbed.items():
        found += leaks(rec, tokens, jid) + home_paths(rec, jid)

    rows = shard_rows(problems, shard_jobs, raw)
    text = csv_text(SHARDING_COLUMNS, rows)
    found += leaks(text, tokens, CSV)
    members = _member_entries(problems, shard_jobs, raw)
    hosts = _hosts(list(scrubbed.values()))
    manifest: dict[str, Any] = {
        "schema": 1,
        "kind": NAME,
        "name": NAME,
        "published": (now or dt.datetime.now(dt.UTC)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bngsim": bngsim,
        "host": hosts[0] if hosts else None,
        "hosts": hosts,
        "node_type": node_types[0] if node_types else None,
        "harness": {
            "bench": _distinct(records, "environment", "harness", "bench"),
            "parity_core": _distinct(records, "environment", "harness", "parity_core"),
            "source_commits": _distinct(records, "environment", "harness_source",
                                        "commit"),
        },
        "members": members,
        "protocol": _protocol(shard_jobs),
        "jobs": _job_entries(shard_jobs, raw, problems),
        "files": {},
    }
    check = _sweep_manifest(manifest, root, made_in)
    found += leaks(check, tokens, "manifest") + home_paths(check, "manifest")
    if found:
        raise PublishError("refusing to publish: local details survived the scrub:\n  "
                           + "\n  ".join(found[:40]))
    manifest = check

    if dest.exists():
        shutil.rmtree(dest)
    (dest / "jobs").mkdir(parents=True)
    written = []
    for job in shard_jobs:
        path = result_path(dest / "jobs", job)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(scrubbed[job.id], indent=1, sort_keys=True) + "\n",
                        encoding="utf-8")
        written.append(f"jobs/{job.id}.json")
    (dest / CSV).write_text(text, encoding="utf-8", newline="")
    written.append(CSV)
    readme = snapshot_readme(manifest, rows)
    (dest / README).write_text(readme, encoding="utf-8")
    written.append(README)
    manifest["files"] = _hash_files(dest, written)
    (dest / MANIFEST).write_text(json.dumps(manifest, indent=1, default=str) + "\n",
                                 encoding="utf-8")
    from .publish import replace_older

    replace_older(dest)
    return dest


def _sweep_manifest(manifest: dict[str, Any], root: Path,
                    more: list[Path]) -> dict[str, Any]:
    """The manifest with the same local-path rewriting as a record. The manifest
    is built from scrubbed records, so this is belt and braces for paths in a
    member's source or publication metadata."""
    from .publish import _replacements, _sweep

    return _sweep(manifest, _replacements(root, *more))


def index(published: Path | str) -> list[dict[str, Any]]:
    """Every published sharding snapshot, for ``published/index.json``.

    Empty when there is no ``published/sharding`` directory, which keeps the
    landing page and index exactly as they are before the first snapshot.
    """
    published = Path(published)
    root = published / NAME
    out = []
    if not root.is_dir():
        return out
    import csv

    for path in sorted(root.glob(f"*/{MANIFEST}")):
        snap = path.parent
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        rows: list[dict[str, str]] = []
        try:
            with (snap / CSV).open(newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
        except (OSError, csv.Error):
            pass
        # Outcome tallies are per job (the manifest's), not per configuration row.
        corr = [j.get("outcome") or "" for j in manifest.get("jobs") or []
                if j.get("kind") == CORRECTNESS]
        timing = [j.get("outcome") or "" for j in manifest.get("jobs") or []
                  if j.get("kind") == TIMING]
        best: list[dict[str, Any]] = []
        groups: dict[tuple[str, str], list[dict[str, str]]] = {}
        for row in rows:
            groups.setdefault((row.get("problem") or "", row.get("setting") or ""),
                              []).append(row)
        for (problem, setting), group in groups.items():
            timed = [r for r in group if summary_seconds(r.get("wall_s")) is not None
                     and r.get("timing_outcome") == "PASS"]
            if not timed:
                continue
            win = min(timed, key=lambda r: summary_seconds(r.get("wall_s")) or 0.0)
            best.append({
                "problem": problem, "setting": setting,
                "n_chunks": _int(win.get("n_chunks")),
                "chunk_size": _int(win.get("chunk_size")),
                "n_workers": _int(win.get("n_workers")),
                "wall_s": summary_seconds(win.get("wall_s")),
                "speedup_vs_serial": summary_seconds(win.get("speedup_vs_serial")),
            })
        out.append({
            "name": NAME,
            "snapshot": snap.relative_to(published).as_posix(),
            "bngsim": manifest.get("bngsim"),
            "node_type": manifest.get("node_type"),
            "published": manifest.get("published"),
            "problems": len(manifest.get("members") or []),
            "jobs": len(manifest.get("jobs") or []),
            "settings": sorted({s.get("setting") for m in manifest.get("members") or []
                                for s in m.get("settings") or [] if s.get("setting")}),
            "configurations": len(rows),
            "correctness": dict(sorted(_counts(corr).items())),
            "timing": dict(sorted(_counts(timing).items())),
            "best": best,
            "best_speedup": max((b["speedup_vs_serial"] for b in best
                                  if b["speedup_vs_serial"] is not None), default=None),
            "csv": f"{snap.relative_to(published).as_posix()}/{CSV}",
            "readme": f"{snap.relative_to(published).as_posix()}/{README}",
        })
    return sorted(out, key=lambda e: (e.get("published") or "", e["snapshot"]))


def _counts(values: list[str]) -> dict[str, int]:
    out: dict[str, int] = {}
    for value in values:
        if value:
            out[value] = out.get(value, 0) + 1
    return out


def _int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


__all__ = [
    "CSV",
    "MANIFEST",
    "NAME",
    "README",
    "SHARDING_COLUMNS",
    "index",
    "publish",
    "shard_rows",
    "snapshot_readme",
]