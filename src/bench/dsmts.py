"""The Discrete Stochastic Models Test Suite (DSMTS), as a standards set.

The 39 DSMTS-proper cases (Evans, Gillespie & Wilkinson 2008) are the
stochastic members of the SBML Test Suite's ``cases/stochastic`` directory.
They are not representative models and are not a core suite: each case is a
small SBML model with published mean/standard-deviation trajectories and the
suite's own Z/Y acceptance ranges. The other 61 stochastic cases use the SBML
``distrib`` package and are out of scope for an exact-SSA conformance set.

The corpus is pinned at ``sbmlteam/sbml-test-suite@473e119d`` and vendored
under ``standards/_vendor/dsmts/`` with its upstream per-file SHA-256 manifest
and LGPL licenses, so a run is hermetic. ``fetch`` additionally checks out the
pinned upstream tree and verifies every vendored byte against it.

Problem specs are generated from the pinned index/manifest by
``tools/build_dsmts_specs.py`` into ``problems/standards/``; each carries its
case's settings, Z/Y ranges, published moments and source hashes. The ``dsmts``
capability runs one case per job (opt-in, so an ordinary ``bench run`` leaves
them out), ``bench gather`` reports them, and ``bench standards dsmts publish``
writes a scrubbed snapshot under ``published/standards/dsmts/``.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

import yaml

NAME = "dsmts"
TITLE = "Discrete Stochastic Models Test Suite (DSMTS), 39 stochastic cases"
SOURCE = "sbmlteam/sbml-test-suite"
SUITE_COMMIT = "473e119dd57226c3a7a729d598f9007f06f781c3"
SUITE_DESCRIBE = "3.4.0-36-g473e119dd"
SUITE_LICENSE = "LGPL-2.1-or-later"
N_CASES = 39
N_FILES = 156
# 2: the suite's seed_base + replicate schedule, with online mean/variance.
# 3: the failure records carry the case's actual time, not its index.
HARNESS_VERSION = "3"
LEVEL_PREFERENCE = ["l3v2", "l3v1", "l2v5", "l2v4", "l2v3", "l2v2", "l2v1"]
DEFAULT_REPLICATES = 10_000
DEFAULT_SEED = 1000
CITATION = (
    "Evans TW, Gillespie CS, Wilkinson DJ (2008). The SBML discrete "
    "stochastic models test suite. Bioinformatics 24(2):285-286."
)
DOI = "10.1093/bioinformatics/btm575"

VENDOR = Path(__file__).resolve().parent / "standards" / "_vendor" / "dsmts"
CASES = VENDOR / "cases"
INDEX = VENDOR / "dsmts_index.json"
MANIFEST = VENDOR / "dsmts_manifest.json"


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_index() -> dict[str, Any]:
    return json.loads(INDEX.read_text(encoding="utf-8"))


def load_manifest() -> dict[str, Any]:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def proper_cases(index: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    """The 39 DSMTS-proper cases, in case-id order."""
    index = index or load_index()
    return {
        cid: case for cid, case in sorted(index["cases"].items()) if case.get("is_dsmts_proper")
    }


def manifest_records(manifest: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    """The vendored manifest's records, keyed by their case-relative id."""
    manifest = manifest or load_manifest()
    return {r["id"]: r for r in manifest["records"]}


def _level(case: dict[str, Any]) -> str:
    return next(level for level in LEVEL_PREFERENCE if level in case.get("sbml_levels_present", []))


def _origin(record: dict[str, Any]) -> dict[str, str]:
    origin = record["origin"]
    return {
        "repo": origin["repo"],
        "commit": origin["commit"],
        "path": origin["path"],
        "sha256": record["sha256"],
    }


def case_spec(
    cid: str, index: dict[str, Any] | None = None, manifest: dict[str, Any] | None = None
) -> dict[str, Any]:
    """The generated Problem spec for one DSMTS case."""
    index = index or load_index()
    records = manifest_records(manifest)
    case = index["cases"][cid]
    settings = case["settings"]
    level = _level(case)
    sbml = records[f"{cid}/{cid}-sbml-{level}.xml"]
    mean = records[case["dsmts_mean_csv"]]
    sd = records[case["dsmts_sd_csv"]]
    protocol: dict[str, Any] = {
        "t_end": settings["duration"],
        "n_steps": settings["steps"],
        "variables": list(settings["variables"]),
        "mean_range": list(settings["mean_range"]),
        "sd_range": list(settings["sd_range"]),
        "replicates": DEFAULT_REPLICATES,
        "seed": DEFAULT_SEED,
        "moments": {
            "kind": "table",
            "repo": SOURCE,
            "commit": SUITE_COMMIT,
            "mean": {"path": mean["origin"]["path"], "sha256": mean["sha256"]},
            "sd": {"path": sd["origin"]["path"], "sha256": sd["sha256"]},
        },
    }
    if settings.get("start", 0):
        protocol["t_start"] = settings["start"]
    for key in ("y_test_noise_dominates", "z_test_oracle_offset"):
        if case.get(key):
            protocol[key] = True
    return {
        "id": f"{NAME}_{cid}",
        "layer": "standards",
        "title": f"DSMTS {cid}: {case.get('synopsis', '').strip()}",
        "source": {**_origin(sbml), "format": "sbml"},
        "publications": [{"citation": CITATION, "doi": DOI}],
        "verification": {
            "kind": "author_file",
            "evidence": (
                f"DSMTS case {cid} ({case.get('synopsis', '').strip()}); published "
                f"mean/sd CSVs {case['dsmts_mean_csv']} and {case['dsmts_sd_csv']} "
                f"at {SUITE_DESCRIBE}; settings meanRange={settings['mean_range']}, "
                f"sdRange={settings['sd_range']}."
            ),
        },
        "capabilities": [NAME],
        "protocol": {NAME: protocol},
    }


def _spec_text(spec: dict[str, Any]) -> str:
    header = (
        f"# Generated by tools/build_dsmts_specs.py from the pinned DSMTS index/manifest\n"
        f"# ({SOURCE}@{SUITE_COMMIT[:12]}, {SUITE_DESCRIBE}). Do not edit by hand.\n"
    )
    return header + yaml.safe_dump(spec, sort_keys=False, width=100)


def generate_specs(out_dir: str | Path) -> list[Path]:
    """Write every generated DSMTS spec into ``out_dir``; return the paths."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    index, manifest = load_index(), load_manifest()
    paths = []
    for cid in proper_cases(index):
        path = out / f"{NAME}_{cid}.yaml"
        path.write_text(_spec_text(case_spec(cid, index, manifest)), encoding="utf-8")
        paths.append(path)
    return paths


def _case_relative(path: str) -> str:
    """An upstream ``cases/stochastic/...`` path relative to the corpus root."""
    prefix = "cases/stochastic/"
    return path.removeprefix(prefix)


def case_file(corpus_root: str | Path, source: dict[str, Any]) -> Path:
    """A pinned corpus file, checked against its sha256 before use."""
    path = Path(corpus_root) / _case_relative(source["path"])
    if not path.is_file():
        raise FileNotFoundError(f"DSMTS corpus file missing: {path}")
    got = sha256_file(path)
    if got != source["sha256"]:
        raise RuntimeError(
            f"DSMTS corpus file {path} has sha256 {got}, expected {source['sha256']}"
        )
    return path


def verify_corpus(
    corpus_root: str | Path, manifest: dict[str, Any] | None = None
) -> dict[str, Any]:
    """Verify every vendored/upstream file against the pinned per-file manifest."""
    root = Path(corpus_root)
    records = (manifest or load_manifest())["records"]
    missing, mismatched = [], []
    for rec in records:
        path = root / rec["id"]
        if not path.is_file():
            missing.append(rec["id"])
        elif sha256_file(path) != rec["sha256"]:
            mismatched.append(rec["id"])
    return {
        "root": str(root),
        "files": len(records),
        "missing": missing,
        "mismatched": mismatched,
        "ok": not missing and not mismatched,
    }


def corpus_dir(cache_dir: str | Path, override: str | Path | None = None) -> Path:
    """The DSMTS corpus root: an override, ``DSMTS_SUITE_DIR``, a fetched
    checkout, or the vendored copy."""
    if override is not None:
        return Path(override)
    env = os.environ.get("DSMTS_SUITE_DIR")
    if env:
        return Path(env)
    fetched = Path(cache_dir) / "sbml-test-suite" / "cases" / "stochastic"
    return fetched if fetched.is_dir() else CASES


def fetch(cache_dir: str | Path, *, force: bool = False) -> Path:
    """Fetch the pinned upstream stochastic corpus and verify every file."""
    from . import standards

    standards.fetch(cache_dir, force=force)
    root = Path(cache_dir) / "sbml-test-suite" / "cases" / "stochastic"
    info = verify_corpus(root)
    if not info["ok"]:
        raise RuntimeError(
            f"DSMTS corpus verification failed at {root}: "
            f"missing={info['missing'][:3]}, mismatched={info['mismatched'][:3]}"
        )
    return root


def index(published: str | Path) -> list[dict[str, Any]]:
    """Every published DSMTS snapshot, for ``published/index.json``."""
    root = Path(published) / "standards" / NAME
    out = []
    if not root.is_dir():
        return out
    for path in sorted(root.iterdir()):
        try:
            man = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        out.append(
            {
                "name": NAME,
                "snapshot": path.relative_to(published).as_posix(),
                "bngsim": man.get("bngsim"),
                "standard": man.get("standard"),
                "counts": man.get("counts") or {},
                "published": man.get("published"),
            }
        )
    return out


# --------------------------------------------------------------------------- #
# Publishing
# --------------------------------------------------------------------------- #
def _current_records(problems_dir: Path, results_dir: Path):
    """Every DSMTS job's current result, or raise naming what is missing/stale."""
    from . import env, specs
    from . import jobs as jobs_mod
    from .results import freshness_key, read_result

    problems = [p for p in specs.load_all(problems_dir) if NAME in p.capabilities]
    jobs = [j for j in jobs_mod.jobs_for(problems) if j.capability == NAME]
    if len(jobs) != N_CASES:
        raise RuntimeError(f"expected {N_CASES} DSMTS jobs, found {len(jobs)}")
    fp = env.fingerprint(timing=False)
    records, missing = [], []
    for job in jobs:
        rec = read_result(results_dir, job)
        if rec is None:
            missing.append(f"{job.id} (missing)")
        elif rec.get("key") != freshness_key(job, fp):
            missing.append(f"{job.id} (stale)")
        else:
            records.append((job, rec))
    if missing:
        raise RuntimeError(
            "DSMTS results are not complete and current: "
            + ", ".join(missing[:5])
            + (" ..." if len(missing) > 5 else "")
        )
    return records


def _case_row(job, rec: dict[str, Any]) -> dict[str, Any]:
    m = rec.get("measurements") or {}
    return {
        "case": m.get("case") or job.problem.removeprefix(f"{NAME}_"),
        "problem": job.problem,
        "synopsis": m.get("synopsis") or "",
        "outcome": rec.get("outcome"),
        "strict_pass": m.get("strict_pass"),
        "replicates": m.get("replicates"),
        "seed": m.get("seed"),
        "n_z_failures": m.get("n_z_failures"),
        "n_y_failures": m.get("n_y_failures"),
        "z_max": m.get("z_max"),
        "y_max": m.get("y_max"),
        "elapsed_sec": m.get("elapsed_sec"),
        "error": rec.get("error") or "",
        "annotations": m.get("annotations") or {},
        "per_variable": m.get("per_variable") or {},
    }


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    import csv

    columns = [
        "case",
        "problem",
        "synopsis",
        "outcome",
        "strict_pass",
        "replicates",
        "seed",
        "n_z_failures",
        "n_y_failures",
        "z_max",
        "y_max",
        "elapsed_sec",
        "error",
    ]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(row)


def _readme(manifest: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    counts = manifest.get("counts") or {}
    outcomes = counts.get("outcomes") or {}
    bng = manifest.get("bngsim") or {}
    standard = manifest.get("standard") or {}
    reps = counts.get("replicates") or []
    rep_text = (
        ", ".join(str(x) for x in reps) if isinstance(reps, list) and reps else "the recorded"
    )
    lines = [
        f"# {NAME}",
        "",
        (
            f"{TITLE}. BNGsim {bng.get('version')} ({bng.get('build_commit')}), "
            f"suite {standard.get('describe')} at `{str(standard.get('commit'))[:12]}`."
        ),
        "",
        (
            "The 39 DSMTS-proper stochastic cases, used whole. Each case's SBML and "
            "published mean/sd CSVs are pinned by SHA-256; BNGsim draws "
            f"{rep_text} exact-SSA replicates per case. "
            "The verdict is the suite's own Z/Y test with each case's settings ranges; "
            "`strict_pass` requires no exceedances beyond those covered by a "
            "recorded annotation."
        ),
        "",
        "## Outcomes",
        "",
        "| outcome | cases |",
        "|---|---:",
    ]
    lines += [
        f"| {k} | {outcomes.get(k, 0)} |"
        for k in ("PASS", "DIFF", "UNSUPPORTED", "BAD_TEST", "EXCEPTION", "SKIP")
    ]
    lines += [
        "",
        f"Strict pass: {counts.get('strict_pass', 0)} / {len(rows)}.",
        "",
        "## Cases",
        "",
        "| case | synopsis | outcome | strict | Z failures | Y failures |",
        "|---|---|---|---|---:|---:|",
    ]
    for r in rows:
        lines.append(
            f"| {r['case']} | {r['synopsis']} | {r['outcome']} | "
            f"{'yes' if r.get('strict_pass') else 'no'} | "
            f"{r.get('n_z_failures', '')} | {r.get('n_y_failures', '')} |"
        )
    lines += [
        "",
        (
            "Files: `conformance.csv` (one row per case), `cases.json` "
            "(per-variable Z/Y detail), `record.json` (provenance), "
            "`manifest.json` (hashes)."
        ),
        "",
        (
            "Re-run: `bench standards dsmts fetch && bench submit 'dsmts/' && "
            "bench standards dsmts publish`."
        ),
        "",
    ]
    return "\n".join(lines)


def publish(args) -> Path:
    """Write a scrubbed DSMTS snapshot under ``published/standards/dsmts``."""
    import datetime as dt

    from . import env
    from .jobs import digest
    from .publish import forbidden_tokens, home_paths, leaks, scrub

    results = Path(args.results)
    problems = Path(args.problems)
    records = _current_records(problems, results)
    rows = [_case_row(job, rec) for job, rec in records]
    outcomes: dict[str, int] = {}
    for row in rows:
        outcomes[row["outcome"]] = outcomes.get(row["outcome"], 0) + 1
    counts = {
        "cases": len(rows),
        "outcomes": dict(sorted(outcomes.items())),
        "strict_pass": sum(1 for r in rows if r.get("strict_pass")),
        "replicates": sorted(
            {r["replicates"] for r in rows if isinstance(r.get("replicates"), int)}
        ),
        "seed": sorted({r["seed"] for r in rows if isinstance(r.get("seed"), int)}),
        "z_failures": sum(r.get("n_z_failures") or 0 for r in rows),
        "y_failures": sum(r.get("n_y_failures") or 0 for r in rows),
    }
    bng = env.bngsim_identity()
    environment = env.environment()
    # Tool paths are local; the tool's name is the provenance (as in the
    # standards/sens-conformance publishers).
    for tool in ("bionetgen", "nfsim", "rulemonkey"):
        entry = environment.get(tool) or {}
        if isinstance(entry, dict) and entry.get("path"):
            entry["path"] = "$TOOL/" + Path(str(entry["path"])).name
    record = {
        "schema": 1,
        "kind": "standard",
        "name": NAME,
        "harness": {"version": HARNESS_VERSION, "bench": env.harness_identity().get("bench")},
        "bngsim": bng,
        "environment": environment,
        "standard": {
            "source": SOURCE,
            "commit": SUITE_COMMIT,
            "describe": SUITE_DESCRIBE,
            "license": SUITE_LICENSE,
        },
        "selection": {
            "cases": len(rows),
            "replicates": counts["replicates"],
            "seed": counts["seed"],
        },
        "counts": counts,
        "key": digest(
            {
                "standard": NAME,
                "suite_commit": SUITE_COMMIT,
                "harness": HARNESS_VERSION,
                "bngsim": bng,
                "selection": {
                    "cases": len(rows),
                    "replicates": counts["replicates"],
                    "seed": counts["seed"],
                },
            }
        ),
        "created": dt.datetime.now(dt.UTC).isoformat(),
    }
    label = (
        f"bngsim-{bng.get('version')}-{str(bng.get('build_commit'))[:12]}-dsmts-{SUITE_COMMIT[:8]}"
    )
    dest = Path(args.out) / "standards" / NAME / label
    dest.mkdir(parents=True, exist_ok=True)
    repo_root = Path(__file__).resolve().parents[2]
    tokens = forbidden_tokens([record], None)
    payloads = {"record.json": record, "cases.json": rows}
    clean_payloads = {}
    for name, obj in payloads.items():
        clean = scrub(obj, Path(args.root), results.parent, repo_root)
        found = leaks(clean, tokens) + home_paths(clean)
        if found:
            raise RuntimeError(f"{name}: local information survived scrubbing: {found[:3]}")
        (dest / name).write_text(json.dumps(clean, indent=1, default=str) + "\n", encoding="utf-8")
        clean_payloads[name] = clean
    csv_path = dest / "conformance.csv"
    _write_csv(csv_path, clean_payloads["cases.json"])
    found = leaks(csv_path.read_text(encoding="utf-8"), tokens, "conformance.csv")
    if found:
        raise RuntimeError(f"conformance.csv: local information survived scrubbing: {found[:3]}")
    manifest = {
        "schema": 1,
        "kind": "standard",
        "name": NAME,
        "published": dt.datetime.now(dt.UTC).isoformat(),
        "bngsim": bng,
        "standard": record["standard"],
        "counts": counts,
        "selection": record["selection"],
        "harness": record["harness"],
    }
    (dest / "README.md").write_text(_readme(manifest, rows), encoding="utf-8")
    manifest["files"] = {
        p.name: {"sha256": sha256_file(p)}
        for p in dest.iterdir()
        if p.is_file() and p.name != "manifest.json"
    }
    (dest / "manifest.json").write_text(
        json.dumps(manifest, indent=1, default=str) + "\n", encoding="utf-8"
    )
    from .publish import replace_older

    replace_older(dest)
    print(f"published {NAME} -> {dest}")
    return dest
