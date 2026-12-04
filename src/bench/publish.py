"""Publish one suite's results as a machine-readable snapshot, to be committed.

    bench publish SUITE [--out published]

writes ``published/<suite>/<label>/``, where ``label`` names the BNGsim build the
results were measured on (``bngsim-<version>-<build commit>``):

    manifest.json        what was measured, on what, with which engines and harness,
                         and the suite's members with their provenance
    correctness.csv      one row per (problem, setting, reference engine)
    timing.csv           one row per (problem, setting, engine)
    README.md            the same for people, generated from the three files above
    jobs/<job id>.json   every job's full result record
    jobs/<job id>.npz    the trajectories a correctness job stored, when the suite's
                         total is at most TRAJECTORIES_LIMIT_BYTES

A snapshot is all or nothing. Every job of the suite must have a current result
(a timing judged on the node type it was measured on), so a published set never
mixes BNGsim builds or misses a model. The one exception is a timing its member's
correctness result does not let run (DIFF, EXCEPTION, BAD_TEST, TIMEOUT, ...): it is
not demanded, and the snapshot withholds it -- one timing.csv row with the reason,
no numbers and no record -- even where an earlier run left one. Records are scrubbed of where they ran --
host names, scheduler job ids, local paths -- and publishing refuses outright if
any of that survives the scrub, rather than leak it. The column meanings are in
docs/published_format.md.
"""

from __future__ import annotations

import csv
import datetime as dt
import getpass
import io
import json
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import attribution, specs
from .gather import (FD_SUFFIX, SENSITIVITY, WITHHELD, _errored_engines, _presim, _presim_total,
                     _sens_presim, _why, failed_check, reference_agreement, refuters,
                     timing_quantity)
from .jobs import CORRECTNESS, TIMING, Job
from .results import (_sha256, freshness_key, read_result, result_path, trajectories_path,
                      unmet_requirement)

SCHEMA = 1

# Fields that say where a job ran, not what it measured: dropped before publishing.
_DROP = (
    ("environment", "host", "hostname"),
    ("environment", "host", "slurm_job_id"),
    ("environment", "bionetgen", "bngpath"),
)

CORRECTNESS_COLUMNS = [
    "suite", "position", "problem", "setting", "species", "reactions", "outcome", "agreement",
    "engine", "engine_version", "status", "passed", "failed_check", "refuted_by",
    "max_err_over_peak", "max_rel", "n_cells", "cold_seconds", "error",
    "attributed_to", "attribution", "evidence", "issue", "bngsim_issue",
]
TIMING_COLUMNS = [
    "suite", "position", "problem", "setting", "species", "reactions", "outcome", "engine", "role",
    "quantity", "derived_from", "parameters", "status", "presim_seconds", "codegen_seconds",
    "load_seconds", "netgen_seconds", "xml_seconds", "backend", "sim_median_seconds", "sim_ci_low_seconds", "sim_ci_high_seconds",
    "rounds", "reproducible", "error",
]


# A suite's stored correctness trajectories go into its snapshot when they total at
# most this; otherwise each record says which file it stored, its size and sha256,
# and that the file is not in the snapshot (docs/published_format.md).
TRAJECTORIES_LIMIT_BYTES = 5_000_000

# The status of a reference that does not apply to the model: it was not run, and
# its row says why (the record's ``not_applicable``).
NOT_APPLICABLE = "not_applicable"


class PublishError(RuntimeError):
    """The suite cannot be published as asked; the message says why."""


# --------------------------------------------------------------------------- #
# Scrubbing
# --------------------------------------------------------------------------- #
def _replacements(root: Path) -> list[tuple[re.Pattern[str], str]]:
    """Local path prefixes and what each becomes, longest first."""
    user = re.escape(getpass.getuser())
    subs = [
        (re.compile(re.escape(str(root.resolve()))), "."),
        (re.compile(re.escape(str(Path.home().resolve()))), "~"),
        (re.compile(re.escape(str(Path.home()))), "~"),
        (re.compile(rf"(?:/ram)?/tmp/{user}(?=/|$)"), "$TMPDIR"),
        (re.compile(r"(?:/ram)?/tmp/bench-job-[A-Za-z0-9_]+"), "$TMPDIR/bench-job"),
    ]
    return subs


def _sweep(obj: Any, subs: list[tuple[re.Pattern[str], str]]) -> Any:
    if isinstance(obj, str):
        for pat, rep in subs:
            obj = pat.sub(rep, obj)
        return obj
    if isinstance(obj, dict):
        return {k: _sweep(v, subs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sweep(v, subs) for v in obj]
    return obj


def scrub(rec: dict[str, Any], root: Path) -> dict[str, Any]:
    """A copy of ``rec`` without the fields that say where it ran, and with local
    paths rewritten relative to the repository (``.``), home (``~``) or the job's
    scratch directory (``$TMPDIR``)."""
    rec = json.loads(json.dumps(rec, default=str))
    for path in _DROP:
        d: Any = rec
        for k in path[:-1]:
            d = d.get(k) if isinstance(d, dict) else None
        if isinstance(d, dict):
            d.pop(path[-1], None)
    return _sweep(rec, _replacements(root))


def forbidden_tokens(raw_records: list[dict[str, Any]], slurm_config: Path | None) -> list[str]:
    """What must never appear in a published file: the hosts and scheduler job ids
    the raw records name, this user, and the local scheduler settings."""
    tokens: set[str] = {getpass.getuser(), str(Path.home())}
    for rec in raw_records:
        host = (rec.get("environment") or {}).get("host") or {}
        for k in ("hostname", "slurm_job_id"):
            if host.get(k):
                tokens.add(str(host[k]))
    if slurm_config is not None and slurm_config.exists():
        import yaml

        data = yaml.safe_load(slurm_config.read_text(encoding="utf-8")) or {}
        for k in ("account", "partition", "qos", "constraint"):
            if data.get(k):
                tokens.add(str(data[k]))
    return sorted(t for t in tokens if t)


def leaks(obj: Any, tokens: list[str], where: str = "") -> list[str]:
    """Every place in ``obj`` (keys and string values) where a token appears as a
    whole word; numbers are not searched."""
    found: list[str] = []
    pats = [(t, re.compile(rf"(?<![A-Za-z0-9_]){re.escape(t)}(?![A-Za-z0-9_])")) for t in tokens]
    if isinstance(obj, str):
        found += [f"{where}: {t!r}" for t, p in pats if p.search(obj)]
    elif isinstance(obj, dict):
        for k, v in obj.items():
            found += leaks(k, tokens, f"{where}.{k} (key)")
            found += leaks(v, tokens, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            found += leaks(v, tokens, f"{where}[{i}]")
    return found


# --------------------------------------------------------------------------- #
# Rows
# --------------------------------------------------------------------------- #
def _size(rec: dict[str, Any], problem: specs.Problem) -> tuple[Any, Any]:
    net = (rec.get("measurements") or {}).get("network") or problem.size or {}
    return net.get("species"), net.get("reactions")


def _not_applicable(rec: dict[str, Any], *, besides: set[str]) -> dict[str, str]:
    """References that do not apply to the model (run_network on an SBML model with
    no faithful network), with the reason, that have no other row."""
    return {name: str(reason) for name, reason in sorted((rec.get("not_applicable") or {}).items())
            if name not in besides}


def correctness_rows(suite: str, problem: specs.Problem, rec: dict[str, Any],
                     setting: str | None = None,
                     notes: attribution.Notes | None = None) -> list[dict]:
    """One row per reference engine: its verdict, or why it has none -- including a
    reference that does not apply to the model, so no engine is left out. ``setting``
    is the job's (a member may have a job per setting: network-free ``nf_exact`` and
    ``nf_reject``); the record's own when not given. Each row carries the version of
    its engine that ran and what the reviewed ``notes`` (published/attributions.yaml)
    say about it (``attribution.annotate``); the verdict itself is the record's."""
    verdicts = rec.get("verdicts") or {}
    refs = (rec.get("measurements") or {}).get("references") or {}
    species, reactions = _size(rec, problem)
    base = {"suite": suite, "position": problem.suites[suite], "problem": problem.id,
            "setting": setting or rec.get("setting"),
            "species": species, "reactions": reactions, "outcome": rec.get("outcome"),
            "agreement": reference_agreement(rec)}
    rows = []
    refuted = refuters(rec)
    for engine in sorted(set(verdicts) | _errored_engines(rec)):
        v = verdicts.get(engine)
        if v is not None:
            status = "ok" if v.get("passed") else "DIFF"
        else:
            status = _why(rec, engine)
        rows.append({**base, "engine": engine,
                     "engine_version": attribution.engine_version(rec, engine),
                     "status": status,
                     "passed": None if v is None else bool(v.get("passed")),
                     # Which half of the ODE gate a DIFF failed (vendored, species, both).
                     "failed_check": None if v is None else failed_check(v),
                     # The references whose agreement with BNGsim refutes this one's
                     # disagreement: the status stays DIFF, the raw verdict.
                     "refuted_by": " ".join(refuted.get(engine) or []) or None,
                     "max_err_over_peak": (v or {}).get("max_err_over_peak"),
                     "max_rel": (v or {}).get("max_rel"),
                     "n_cells": (v or {}).get("n_cells"),
                     "cold_seconds": (refs.get(engine) or {}).get("cold_seconds"),
                     "error": rec.get(f"{engine}_error")})
    for engine, reason in _not_applicable(rec, besides={r["engine"] for r in rows}).items():
        rows.append({**base, "engine": engine,
                     "engine_version": attribution.engine_version(rec, engine),
                     "status": NOT_APPLICABLE, "error": reason})
    if not rows:  # the job failed before any engine ran
        rows.append({**base, "engine": None, "status": rec.get("outcome"),
                     "error": rec.get("error") or rec.get("bngsim_error")})
    notes = notes or attribution.Notes()
    return [attribution.annotate(notes, r) for r in rows]


def _quantity(capability: str, engine: str) -> str:
    """``timing_quantity``, refusing a sensitivity engine it does not know: a new one
    must say what it computes before it is published beside the others."""
    q = timing_quantity(capability, engine)
    if q is None:
        raise PublishError(f"no quantity for the {capability} engine {engine!r}: add it to "
                           "bench.gather.SENS_QUANTITIES")
    return q


def _fd_rows(base: dict, m: dict[str, Any], timed: list[dict]) -> list[dict]:
    """A central finite-difference gradient's cost, one row per timed plain solve that
    ``fd_baselines`` derives one from: 2N of its solves, N the parameters. Computed,
    not measured (``derived_from`` names the plain solve; the interval is its interval
    scaled by 2N); its pre-sim is the plain solve's, paid once."""
    by_engine = {r["engine"]: r for r in timed}
    rows = []
    for plain, b in sorted((m.get("fd_baselines") or {}).items()):
        src = by_engine.get(plain)
        n = (b or {}).get("parameters")
        if src is None or not isinstance(n, int) or n < 1:
            continue

        def scaled(x: Any, k: int = 2 * n) -> Any:
            return None if x is None else k * x

        engine, at, nc = plain.partition("@")
        name = f"{engine}{FD_SUFFIX}{at}{nc}"
        rows.append({**base, "engine": name,
                     "role": (f"computed, not measured: central differences, 2N plain solves "
                              f"by {plain} (N, the parameters)"),
                     "quantity": _quantity(base["capability"], name), "derived_from": plain,
                     "parameters": n, "status": "timed",
                     **{k: src.get(k) for k in ("presim_seconds", "codegen_seconds",
                                                "load_seconds", "netgen_seconds",
                                                "xml_seconds", "backend", "rounds",
                                                "reproducible")},
                     "sim_median_seconds": b.get("central_seconds"),
                     "sim_ci_low_seconds": scaled(src.get("sim_ci_low_seconds")),
                     "sim_ci_high_seconds": scaled(src.get("sim_ci_high_seconds")),
                     "error": None})
    return rows


def timing_rows(suite: str, problem: specs.Problem, rec: dict[str, Any],
                setting: str | None = None) -> list[dict]:
    """One row per engine: what it computed (``quantity``), its one-time pre-sim cost
    and per-solve time, or why it was not timed; for a sensitivity timing, also the
    central finite-difference gradient each plain solve gives (``_fd_rows``).
    ``setting`` as in ``correctness_rows``."""
    m = rec.get("measurements") or {}
    times = m.get("times") or {}
    capability = specs.SUITES[suite][0]
    presim = _sens_presim(m) if capability in SENSITIVITY else _presim(m)
    repro = m.get("reproducibility") or {}
    rounds = (m.get("repetitions") or {}).get("rounds")
    species, reactions = _size(rec, problem)
    base = {"suite": suite, "position": problem.suites[suite], "problem": problem.id,
            "setting": setting or rec.get("setting"),
            "species": species, "reactions": reactions, "outcome": rec.get("outcome")}
    rows = []
    for engine, t in times.items():
        p = presim.get(engine) or {}
        rows.append({**base, "engine": engine, "role": p.get("role"),
                     "quantity": _quantity(capability, engine), "status": "timed",
                     # The engine's own code generation + load; the shared input
                     # step (netgen, network-free xml) beside it, in no engine's.
                     "presim_seconds": _presim_total(p),
                     "codegen_seconds": p.get("codegen_seconds"),
                     "load_seconds": p.get("load_seconds"),
                     "netgen_seconds": p.get("netgen_seconds"),
                     "xml_seconds": p.get("xml_seconds"), "backend": p.get("backend"),
                     "sim_median_seconds": t.get("median_seconds"),
                     "sim_ci_low_seconds": t.get("ci_low"),
                     "sim_ci_high_seconds": t.get("ci_high"), "rounds": rounds,
                     "reproducible": (repro.get(engine) or {}).get("passed"),
                     "error": None})
    rows += _fd_rows({**base, "capability": capability}, m, rows)
    for row in rows:
        row.pop("capability", None)
    for engine in sorted(_errored_engines(rec) - set(times)):
        rows.append({**base, "engine": engine, "quantity": _quantity(capability, engine),
                     "status": _why(rec, engine), "error": rec.get(f"{engine}_error")})
    for engine, reason in _not_applicable(rec, besides={r["engine"] for r in rows}).items():
        rows.append({**base, "engine": engine, "quantity": _quantity(capability, engine),
                     "status": NOT_APPLICABLE, "error": reason})
    if not rows:
        rows.append({**base, "engine": None, "status": rec.get("outcome"),
                     "error": rec.get("error") or rec.get("bngsim_error")})
    return rows


def withheld_timing_row(suite: str, problem: specs.Problem, correctness: dict[str, Any],
                        reason: str, setting: str | None = None) -> dict:
    """The one row of a timing the snapshot withholds: the member, its setting and
    size, outcome WITHHELD, status ``withheld`` and the reason (e.g. ``correctness
    DIFF``) in ``error``; no engine, no numbers."""
    species, reactions = _size(correctness, problem)
    return {"suite": suite, "position": problem.suites[suite], "problem": problem.id,
            "setting": setting or correctness.get("setting"), "species": species,
            "reactions": reactions, "outcome": WITHHELD,
            "engine": None, "status": "withheld", "error": reason}


def csv_text(columns: list[str], rows: list[dict]) -> str:
    """The CSV a snapshot commits for ``rows``: every column, empty for None."""
    fh = io.StringIO()
    w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow({c: ("" if row.get(c) is None else row.get(c)) for c in columns})
    return fh.getvalue()


def _write_csv(path: Path, columns: list[str], rows: list[dict]) -> None:
    path.write_text(csv_text(columns, rows), encoding="utf-8", newline="")


def attributed_diff(suite: str, problem: Any, rec: dict[str, Any] | None,
                    setting: str | None, notes: attribution.Notes) -> bool:
    """Whether ``rec``, a correctness result, is a DIFF every disagreement of which
    the reviewed ``notes`` attribute to the reference: BNGsim is counted correct there
    (``summary.bngsim_result``), so its timing is not withheld."""
    if not rec or rec.get("outcome") != "DIFF":
        return False
    from .summary import bngsim_result

    rows = correctness_rows(suite, problem, rec, setting, notes)
    return bngsim_result(rows, [specs.SUITES[suite][0]]) == ("correct", "attributed")


def _attributed_suites(job: Job, notes: attribution.Notes) -> list[str]:
    """The suites of ``job``'s capability where ``notes`` attribute a disagreement on
    its problem."""
    return sorted({d.suite for d in notes.diffs if d.problem == job.problem
                   and specs.SUITES.get(d.suite, ("",))[0] == job.capability})


def attributed_job(job: Job, rec: dict[str, Any] | None, notes: attribution.Notes) -> bool:
    """Whether ``rec``, the result of the correctness job ``job``, is a DIFF every
    disagreement of which ``notes`` attribute, in a suite of its capability: BNGsim is
    counted correct there, so its timing may run (``results.unmet_requirement``)."""
    return any(attributed_diff(suite, _Member(job.problem, {suite: 0}, None), rec,
                               job.setting, notes)
               for suite in _attributed_suites(job, notes))


def blamed_references(job: Job, rec: dict[str, Any] | None,
                      notes: attribution.Notes) -> set[str]:
    """The references whose disagreement in ``rec`` (``job``'s correctness result, or
    that of the timing job ``job`` requires) ``notes`` put on the reference."""
    if not rec:
        return set()
    out: set[str] = set()
    for suite in _attributed_suites(job, notes):
        for r in correctness_rows(suite, _Member(job.problem, {suite: 0}, None), rec,
                                  job.setting, notes):
            if r.get("attributed_to") == "reference":
                out.add(r["engine"])
    return out


@dataclass(frozen=True)
class _Member:
    """A member as its snapshot's manifest records it: what the row functions read of
    a ``specs.Problem``."""
    id: str
    suites: dict[str, int]
    size: dict[str, Any] | None


def snapshot_tables(path: Path) -> tuple[list[dict], list[dict]]:
    """The rows of a snapshot's correctness.csv and timing.csv, rebuilt from its own
    manifest.json and job records, in the order ``publish`` writes them. Its CSVs are
    a function of the snapshot alone, as its README is, so a change to the rows
    reaches every committed snapshot without a rerun (``bench publish --index``)."""
    path = Path(path)
    manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
    notes = attribution.load(path.parent.parent)
    suite = manifest["suite"]
    members = {m["problem"]: _Member(m["problem"], {suite: m["position"]}, m.get("size"))
               for m in manifest.get("members") or []}
    corr_rows: list[dict] = []
    time_rows: list[dict] = []
    for entry in manifest.get("jobs") or []:
        parts = entry["job_id"].split("/")
        problem, setting = members[entry["problem"]], parts[3]
        if entry.get("withheld"):
            requires = "/".join([*parts[:-1], CORRECTNESS])
            rec = json.loads((path / "jobs" / f"{requires}.json").read_text(encoding="utf-8"))
            time_rows.append(withheld_timing_row(suite, problem, rec, entry["withheld"],
                                                 setting))
            continue
        rec = json.loads((path / entry["file"]).read_text(encoding="utf-8"))
        if entry["kind"] == CORRECTNESS:
            corr_rows += correctness_rows(suite, problem, rec, setting, notes)
        else:
            time_rows += timing_rows(suite, problem, rec, setting)
    return corr_rows, time_rows


# --------------------------------------------------------------------------- #
# Publish
# --------------------------------------------------------------------------- #
# Engines every manifest names, from each record's environment.
ENGINES = ("bionetgen", "roadrunner", "copasi", "amici")
# Engines a manifest names only where the suite uses them, after ENGINES.
USED_ENGINES = ("nfsim", "rulemonkey", "antimony", "petab")


def _used_engines(rec: dict[str, Any]) -> dict[str, Any]:
    """The USED_ENGINES one record's job used, with the version it ran: NFsim (the
    binary BioNetGen bundles) and RuleMonkey (rm_driver) where the job's engines name
    them, Antimony where its input was converted with it, PEtab where its definition
    keys on it."""
    parts = str(rec.get("job_id") or "").split("/")
    named = set(parts[2].split("-")) if len(parts) > 2 else set()
    definition = ((rec.get("key_parts") or {}).get("job") or {}).get("definition") or {}
    refs = definition.get("reference_versions") or {}
    environment = rec.get("environment") or {}
    out: dict[str, Any] = {}
    if "nfsim" in named:
        out["nfsim"] = (environment.get("nfsim") or {}).get("version")
    if "rulemonkey" in named or "rulemonkey" in refs:
        out["rulemonkey"] = ((environment.get("rulemonkey") or {}).get("version")
                             or (refs.get("rulemonkey") or {}).get("version"))
    conversion = definition.get("input")
    if isinstance(conversion, dict) and "antimony" in conversion:
        out["antimony"] = conversion["antimony"]
    if "petab" in refs:
        out["petab"] = refs["petab"]
    return out


def _engine_version(rec: dict[str, Any], name: str) -> Any:
    """The version a record's environment names engine ``name`` by: its ``label``
    where it has one (AMICI built from git, which reports the release's version:
    ``env.amici_identity``), else its ``version``."""
    e = (rec.get("environment") or {}).get(name)
    if not isinstance(e, dict):
        return None
    return e["label"] if "label" in e else e.get("version")


def engine_versions(records: list[dict[str, Any]]) -> dict[str, list[Any]]:
    """The manifest's ``engines``: each engine's versions across the records, for
    ENGINES always and for USED_ENGINES where a record's job used one."""
    out: dict[str, list[Any]] = {}
    for name in ENGINES:
        versions = out.setdefault(name, [])
        for rec in records:
            v = _engine_version(rec, name)
            if v is not None and v not in versions:
                versions.append(v)
    used: dict[str, list[Any]] = {}
    for rec in records:
        for name, version in _used_engines(rec).items():
            versions = used.setdefault(name, [])
            if version is not None and version not in versions:
                versions.append(version)
    out.update({name: used[name] for name in USED_ENGINES if name in used})
    return out


def _distinct(records: list[dict[str, Any]], *path: str) -> list[Any]:
    out: list[Any] = []
    for rec in records:
        d: Any = rec
        for k in path:
            d = d.get(k) if isinstance(d, dict) else None
        if d is not None and d not in out:
            out.append(d)
    return out


def publish(
    suite: str,
    problems: list[specs.Problem],
    jobs: list[Job],
    results_dir: Path,
    out_dir: Path,
    fingerprints: dict[str, dict[str, Any]],
    *,
    root: Path,
    slurm_config: Path | None = None,
    now: dt.datetime | None = None,
) -> Path:
    """Write the snapshot for ``suite`` and return its directory."""
    members = specs.suite_members(problems).get(suite)
    if not members:
        raise PublishError(f"no suite {suite!r}; known: {', '.join(specs.suite_members(problems))}")
    member_ids = {p.id for p in members}
    # The suite's capability only: a member may also sit in a suite of another.
    capability = specs.SUITES[suite][0]
    suite_jobs = [j for j in jobs if j.problem in member_ids and j.capability == capability]
    by_problem = {p.id: p for p in members}

    # A timing whose member's current correctness result blocks it is withheld: not
    # demanded, not read, not shipped. (One whose correctness result is missing or
    # stale is not withheld: the correctness job makes the snapshot incomplete.) The
    # exception is a DIFF every disagreement of which is attributed to the reference
    # (published/attributions.yaml): BNGsim is counted correct there, so its timing is
    # shown where a current one exists, and withheld, saying so, where none does.
    by_id = {j.id: j for j in jobs}
    notes = attribution.load(out_dir)
    withheld: dict[str, str] = {}
    beside_attributed: set[str] = set()
    for job in suite_jobs:
        unmet = (unmet_requirement(job, results_dir, fingerprints, by_id)
                 if job.kind == TIMING else None)
        if unmet is None or unmet[0] != "blocked":
            continue
        req = by_id[job.requires]
        if attributed_diff(suite, by_problem[job.problem], read_result(results_dir, req),
                           req.setting, notes):
            if read_result(results_dir, job) is not None:
                beside_attributed.add(job.id)
                continue
            withheld[job.id] = f"{unmet[1]}, attributed to the reference; no timing was run"
        else:
            withheld[job.id] = unmet[1]

    raw: dict[str, dict[str, Any]] = {}
    missing: list[str] = []
    for job in suite_jobs:
        if job.id in withheld:
            continue
        rec = read_result(results_dir, job)
        if rec is None:
            missing.append(f"{job.id}: no result")
        else:
            raw[job.id] = rec
    # A timing is current on the node type it was measured on: judge it there.
    # (A timing beside an attributed DIFF is not demanded, so it does not decide it.)
    node_types = sorted({r.get("environment", {}).get("node_type") for j, r in raw.items()
                         if r.get("kind") == TIMING and j not in beside_attributed} - {None})
    if len(node_types) > 1:
        raise PublishError("timing results come from more than one node type: "
                           + "; ".join(node_types))
    fps = dict(fingerprints)
    if node_types:
        fps[TIMING] = {**fps[TIMING], "node_type": node_types[0]}
    for job in suite_jobs:
        rec = raw.get(job.id)
        if rec is not None and rec.get("key") != freshness_key(job, fps[job.kind]):
            if job.id in beside_attributed:  # not demanded: withheld, saying why
                raw.pop(job.id)
                withheld[job.id] = ("correctness DIFF, attributed to the reference; its "
                                    "timing is not current")
                continue
            missing.append(f"{job.id}: result is stale")
    if missing:
        raise PublishError(f"suite {suite!r} is not complete and current:\n  "
                           + "\n  ".join(missing))

    # Stored trajectories: in the snapshot when the suite's total is small enough,
    # each checked against the sha256 its record names; otherwise named, not shipped.
    stored = {j.id: raw[j.id]["trajectories"] for j in suite_jobs if j.id in raw
              and isinstance(raw[j.id].get("trajectories"), dict)
              and raw[j.id]["trajectories"].get("file")}
    total = sum(int(meta.get("bytes") or 0) for meta in stored.values())
    ship = bool(stored) and total <= TRAJECTORIES_LIMIT_BYTES
    sources: dict[str, Path] = {}
    if ship:
        bad = []
        for job in suite_jobs:
            if job.id not in stored:
                continue
            src = trajectories_path(results_dir, job)
            if not src.exists():
                bad.append(f"{job.id}: {src.name} is missing")
            elif _sha256(src) != stored[job.id].get("sha256"):
                bad.append(f"{job.id}: {src.name} is not the file its record names")
            sources[job.id] = src
        if bad:
            raise PublishError("stored trajectories do not match their records:\n  "
                               + "\n  ".join(bad))

    records = list(raw.values())
    builds = _distinct(records, "environment", "bngsim")
    bngsim = {"version": builds[0].get("version"), "build_commit": builds[0].get("build_commit")}
    label = f"bngsim-{bngsim['version']}-{(bngsim['build_commit'] or 'unknown')[:12]}"
    dest = out_dir / suite / label

    tokens = forbidden_tokens(records, slurm_config)
    scrubbed = {jid: scrub(rec, root) for jid, rec in raw.items()}
    for jid in stored:
        meta = scrubbed[jid]["trajectories"]
        meta["in_snapshot"] = ship
        if not ship:
            meta["note"] = (f"not in this snapshot: the suite's stored trajectories total "
                            f"{total} bytes, over the {TRAJECTORIES_LIMIT_BYTES}-byte limit; "
                            "bytes and sha256 identify the file")
    found: list[str] = []
    for jid, rec in scrubbed.items():
        found += leaks(rec, tokens, jid)

    corr_rows: list[dict] = []
    time_rows: list[dict] = []
    job_entries = []
    for job in sorted(suite_jobs, key=lambda j: (by_problem[j.problem].suites[suite], j.kind)):
        p = by_problem[job.problem]
        if job.id in withheld:
            time_rows.append(withheld_timing_row(suite, p, scrubbed[job.requires],
                                                 withheld[job.id], job.setting))
            job_entries.append({"job_id": job.id, "problem": job.problem, "kind": job.kind,
                                "outcome": WITHHELD, "withheld": withheld[job.id]})
            continue
        rec = scrubbed[job.id]
        if job.kind == CORRECTNESS:
            corr_rows += correctness_rows(suite, p, rec, job.setting, notes)
        else:
            time_rows += timing_rows(suite, p, rec, job.setting)
        entry = {"job_id": job.id, "problem": job.problem, "kind": job.kind,
                 "outcome": rec.get("outcome"), "file": f"jobs/{job.id}.json"}
        if job.id in stored:
            entry["trajectories"] = {"file": f"jobs/{job.id}.npz", "in_snapshot": ship,
                                     "bytes": stored[job.id].get("bytes"),
                                     "sha256": stored[job.id].get("sha256")}
        job_entries.append(entry)

    manifest = {
        "schema": SCHEMA,
        "suite": suite,
        "capabilities": sorted({j.capability for j in suite_jobs}),
        "published": (now or dt.datetime.now(dt.UTC)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "bngsim": bngsim,
        "engines": engine_versions(records),
        "node_type": node_types[0] if node_types else None,
        "harness": {
            "bench": _distinct(records, "environment", "harness", "bench"),
            "parity_core": _distinct(records, "environment", "harness", "parity_core"),
            "source_commits": _distinct(records, "environment", "harness_source", "commit"),
        },
        "members": [{
            "position": p.suites[suite], "problem": p.id, "title": p.title,
            "source": p.source, "publications": list(p.publications),
            "verification": p.verification, "size": p.size,
        } for p in members],
        "jobs": job_entries,
        "trajectories": {"in_snapshot": ship, "files": len(stored), "total_bytes": total,
                         "limit_bytes": TRAJECTORIES_LIMIT_BYTES},
        "files": {"correctness": "correctness.csv", "timing": "timing.csv",
                  "columns": "docs/published_format.md"},
    }
    found += leaks(_sweep(manifest, _replacements(root)), tokens, "manifest")
    if found:
        raise PublishError("refusing to publish: local details survived the scrub:\n  "
                           + "\n  ".join(found[:40]))

    if dest.exists():
        shutil.rmtree(dest)
    (dest / "jobs").mkdir(parents=True)
    for job in suite_jobs:
        if job.id in withheld:
            continue
        path = result_path(dest / "jobs", job)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(scrubbed[job.id], indent=1, sort_keys=True) + "\n",
                        encoding="utf-8")
        if job.id in sources:
            shutil.copyfile(sources[job.id], trajectories_path(dest / "jobs", job))
    _write_csv(dest / "correctness.csv", CORRECTNESS_COLUMNS, corr_rows)
    _write_csv(dest / "timing.csv", TIMING_COLUMNS, time_rows)
    (dest / "manifest.json").write_text(
        json.dumps(_sweep(manifest, _replacements(root)), indent=1) + "\n", encoding="utf-8")
    # The snapshot's summary for people, from the three files just written (bench.summary).
    from .summary import README, read_snapshot, snapshot_readme

    (dest / README).write_text(snapshot_readme(read_snapshot(dest)), encoding="utf-8")
    return dest


def default_slurm_config(root: Path) -> Path | None:
    p = Path(os.environ.get("BENCH_SLURM_CONFIG", root / "slurm.yaml"))
    return p if p.exists() else None
