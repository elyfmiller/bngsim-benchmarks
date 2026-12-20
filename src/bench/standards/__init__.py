"""Standards-layer conformance sets, kept out of the 10-member core suites.

The SBML Test Suite is used whole, as its maintainers publish it. It is a
conformance set, not a representative model suite: 1,823 case directories, one
pinned git commit, one result artifact with per-case outcomes. This module
vendors bngsim 0.20.0's fair runner and official-equivalent scorer (the code
the pinned wheel does not ship), fetches the suite at its pin, runs it, records
provenance/freshness, and publishes a scrubbed conformance snapshot.

BNGsim runs here in the SBML Test Suite's conventions (``CONVENTIONS``), not at
its defaults: the one place in the bench that does so, because this track tests
conformance to the SBML specification and the suite's expected values follow the
spec's constants.

Nothing here is a ``Problem`` or a core ``SUITES`` entry: ``bench list``,
``bench run`` and the core suites are unchanged. The commands are
``bench standards ...``; results live under ``results/standards/`` and
published snapshots under ``published/standards/``.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from .. import env
from ..jobs import canonical_json, digest

NAME = "sbml-semantic"
TITLE = "SBML Test Suite semantic cases (TimeCourse), in the suite's conventions"
SOURCE = "sbmlteam/sbml-test-suite"
URL = "https://github.com/sbmlteam/sbml-test-suite"
SUITE_COMMIT = "473e119dd57226c3a7a729d598f9007f06f781c3"
SUITE_DESCRIBE = "3.4.0-36-g473e119dd"
SUITE_LICENSE = "LGPL-2.1-or-later"
# The pinned tree has 1,823 numeric case directories (00001..01823). The
# upstream SUITE_PIN.json's "cases": 1824 is an off-by-one; the runners and
# the tree itself agree on 1,823.
N_CASE_DIRS = 1823
N_IN_SCOPE = 1789
N_OUT_OF_SCOPE = N_CASE_DIRS - N_IN_SCOPE
HARNESS_SOURCE = "lanl/bngsim"
HARNESS_REF = "v0.20.0"
HARNESS_COMMIT = "ffa0ddc5ec437847fc1930d5a5e821580dc19a83"
# The conventions BNGsim loads every case in. "sbml-test-suite" is bngsim's
# SBML Test Suite conventions mode (`Model.from_sbml(..., sbml_test_suite=True)`,
# the runners' `--sbml-test-suite`): the `avogadro` csymbol reads as the SBML
# spec's 6.02214179e23 rather than the SI 6.02214076e23, and an empty
# AlgebraicRule is refused, as the suite's tag-level declaration says. It is a
# deliberate non-default mode. Every other track runs each engine at its own
# defaults; this one measures conformance to the spec, whose constants the
# suite's expected values follow. "bngsim" (BNGsim's own defaults) is what the
# 0.19.0 snapshot recorded, before the mode existed.
CONVENTIONS = "sbml-test-suite"
CONVENTIONS_TEXT = {
    "sbml-test-suite": (
        "BNGsim ran in its SBML Test Suite conventions mode (`sbml_test_suite=True`, "
        "the runners' `--sbml-test-suite`), not at its defaults. This is a deliberate "
        "non-default mode: every other track in this repository runs each engine at "
        "its own defaults, but this one tests conformance to the SBML specification, "
        "and the suite's expected values follow the spec's constants. In this mode the "
        "`avogadro` csymbol reads as the spec's 6.02214179e23 instead of BNGsim's "
        "default, the SI value 6.02214076e23 (cases 00960, 00961 and 01323), and an "
        "empty `AlgebraicRule` is refused, as the suite's tag-level `AlgebraicRule` "
        "declaration says (case 01244). Nothing else about the load or the run "
        "changes."),
    "bngsim": (
        "BNGsim ran at its own defaults (`bngsim` conventions), not in the SBML Test "
        "Suite's conventions mode: the `avogadro` csymbol is the SI 6.02214076e23 and "
        "an empty `AlgebraicRule` is a no-op."),
}
SBML_PREF = ["l3v2", "l3v1", "l2v5", "l2v4", "l2v3", "l2v2", "l2v1", "l1v2"]
STANDARDS = {
    NAME: {"title": TITLE, "source": SOURCE, "commit": SUITE_COMMIT,
           "describe": SUITE_DESCRIBE, "license": SUITE_LICENSE},
    "sens-conformance": {
        "title": "AMICI sensitivity edge cases (analytic oracles + AMICI fixtures)",
        "source": "AMICI-dev/AMICI",
        "commit": "5dd7069c62d4550e5da9c95b04e95122780edf97",
        "describe": "6 analytic oracles + 7 AMICI fixtures",
        "license": "AMICI's own test models"},
    "dsmts": {
        "title": "Discrete Stochastic Models Test Suite (39 DSMTS-proper cases)",
        "source": SOURCE,
        "commit": SUITE_COMMIT,
        "describe": SUITE_DESCRIBE,
        "license": SUITE_LICENSE},
}
VENDOR = Path(__file__).resolve().parent / "_vendor"
MANIFEST = VENDOR / "bngsim-unsupported-tags.txt"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def checkout_dir(cache_dir: Path | str) -> Path:
    return Path(cache_dir) / "sbml-test-suite"


def _semantic_of(path: Path) -> Path:
    """``path`` as the directory of numeric case directories."""
    path = Path(path)
    if path.name == "semantic" and path.parent.name == "cases":
        return path
    candidate = path / "cases" / "semantic"
    return candidate if candidate.is_dir() else path


def suite_dir(cache_dir: Path | str, override: Path | str | None = None) -> Path:
    """The pinned suite's ``cases/semantic`` directory: an explicit override,
    ``SBML_TEST_SUITE_DIR``, or the bench cache."""
    if override is not None:
        return _semantic_of(Path(override))
    if os.environ.get("SBML_TEST_SUITE_DIR"):
        return _semantic_of(Path(os.environ["SBML_TEST_SUITE_DIR"]))
    return checkout_dir(cache_dir) / "cases" / "semantic"


def _git(root: Path, *args: str, timeout: float = 120.0) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k not in ("GIT_DIR", "GIT_WORK_TREE")}
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                          timeout=timeout, check=False, env=env)


def checkout_commit(path: Path) -> str | None:
    """The checkout's HEAD, or None when ``path`` is not a git checkout."""
    root = Path(path)
    if root.name == "semantic" and root.parent.name == "cases":
        root = root.parent.parent
    try:
        out = _git(root, "rev-parse", "HEAD", timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = out.stdout.strip()
    return text if out.returncode == 0 and len(text) == 40 else None


def verify_pin(path: Path | str, *, allow_unpinned: bool = False) -> dict[str, Any]:
    """The suite directory's pin, checked against ``SUITE_COMMIT``.

    Raises ValueError for a missing/empty directory, a checkout at another
    commit, or (unless ``allow_unpinned``) a directory that is not the pinned
    git checkout.
    """
    suite = _semantic_of(Path(path))
    if not suite.is_dir():
        raise ValueError(f"SBML Test Suite not found at {suite}; run `bench standards fetch`")
    cases = [d for d in suite.iterdir() if d.is_dir() and d.name.isdigit()]
    if not cases:
        raise ValueError(f"{suite} holds no numbered SBML Test Suite cases")
    commit = checkout_commit(suite)
    pinned = commit == SUITE_COMMIT
    if not pinned and not allow_unpinned:
        raise ValueError(
            f"{suite} is at {commit or 'no git commit'}, not the pinned {SUITE_COMMIT} "
            f"({SUITE_DESCRIBE}); run `bench standards fetch` or pass --allow-unpinned")
    return {"source": SOURCE, "commit": commit, "pinned": pinned,
            "expected_commit": SUITE_COMMIT, "describe": SUITE_DESCRIBE,
            "license": SUITE_LICENSE, "path": str(suite), "case_dirs": len(cases)}


def fetch(cache_dir: Path | str, *, force: bool = False) -> Path:
    """A sparse checkout of the suite's ``cases/semantic`` at the pin."""
    dest = checkout_dir(cache_dir)
    if dest.exists() and not force:
        try:
            verify_pin(dest)
            # A checkout made before the stochastic corpus was included still
            # needs it; fall through to the sparse-checkout update.
            if (dest / "cases" / "stochastic").is_dir():
                # A valid checkout whose manifest was deleted or never written
                # still needs the per-file baseline `run` and `score` verify against.
                if read_manifest(dest) is None:
                    write_manifest(dest)
                return _semantic_of(dest)
        except ValueError:
            pass
    if dest.exists() and not (dest / ".git").is_dir():
        raise RuntimeError(f"{dest} exists and is not a git checkout; move it aside")
    if not (dest / ".git").is_dir():
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout", "--sparse",
                        URL, str(dest)], check=True)
    subprocess.run(["git", "-C", str(dest), "sparse-checkout", "set",
                    "cases/semantic", "cases/stochastic"], check=True)
    subprocess.run(["git", "-C", str(dest), "fetch", "--depth", "1", "origin",
                    SUITE_COMMIT], check=False)
    subprocess.run(["git", "-C", str(dest), "checkout", SUITE_COMMIT], check=True)
    info = verify_pin(dest)
    marker = {"source": SOURCE, "commit": SUITE_COMMIT, "describe": SUITE_DESCRIBE,
              "fetched": dt.datetime.now(dt.UTC).isoformat(),
              "recipe": "sparse cases/semantic + cases/stochastic"}
    (dest / ".bench-fetch.json").write_text(json.dumps(marker, indent=2) + "\n",
                                            encoding="utf-8")
    info["manifest"] = write_manifest(dest)
    return _semantic_of(dest)


def case_files(suite: Path | str) -> list[dict[str, Any]]:
    """Every case's model/settings/results and selected SBML, with sha256."""
    suite = _semantic_of(Path(suite))
    records = []
    for case in sorted(d for d in suite.iterdir() if d.is_dir() and d.name.isdigit()):
        cid = case.name
        sbml = next((case / f"{cid}-sbml-{level}.xml" for level in SBML_PREF
                     if (case / f"{cid}-sbml-{level}.xml").exists()), None)
        files = {}
        for kind, path in (("model", case / f"{cid}-model.m"),
                           ("settings", case / f"{cid}-settings.txt"),
                           ("results", case / f"{cid}-results.csv"),
                           ("sbml", sbml)):
            if path is not None and path.exists():
                files[kind] = {"path": path.relative_to(suite).as_posix(),
                               "bytes": path.stat().st_size, "sha256": sha256_file(path)}
        records.append({"case": cid, "files": files})
    return records


def manifest_digest(records: list[dict[str, Any]]) -> str:
    return digest(records)


def write_manifest(suite: Path | str) -> dict[str, Any]:
    """Hash the pinned case files and write the manifest beside the checkout."""
    suite = _semantic_of(Path(suite))
    records = case_files(suite)
    payload = {"schema": 1, "source": SOURCE, "commit": SUITE_COMMIT,
               "describe": SUITE_DESCRIBE, "case_dirs": len(records),
               "sha256": manifest_digest(records), "cases": records}
    root = suite.parent.parent if suite.name == "semantic" else suite
    path = root / ".bench-manifest.json"
    path.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    return {"path": str(path), "sha256": payload["sha256"], "case_dirs": len(records)}


def read_manifest(suite: Path | str) -> dict[str, Any] | None:
    suite = _semantic_of(Path(suite))
    root = suite.parent.parent if suite.name == "semantic" else suite
    path = root / ".bench-manifest.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def verify_manifest(suite: Path | str) -> dict[str, Any]:
    """Recompute the case-file digest and compare it with the stored manifest."""
    records = case_files(suite)
    actual = manifest_digest(records)
    stored = read_manifest(suite)
    if stored is not None and stored.get("sha256") != actual:
        raise ValueError(f"{suite}: case files do not match the stored manifest "
                         f"({stored.get('sha256')} != {actual})")
    return {"sha256": actual, "case_dirs": len(records),
            "stored": stored is not None}


def _load_fair():
    from ._vendor import fair

    return fair


def _load_score():
    from ._vendor import score

    return score


def _selection(args) -> dict[str, Any]:
    return {"effort": getattr(args, "effort", "high"),
            "quick": getattr(args, "quick", 0) or 0,
            "case": getattr(args, "case", "") or "",
            "tag_prefix": getattr(args, "tag_prefix", "") or ""}


def payload_conventions(payload: dict[str, Any]) -> str:
    """The conventions a runner payload says BNGsim ran in: its
    ``sbml_test_suite`` flag, which the v0.20.0 runners write. A payload without
    it comes from an older runner, which had only BNGsim's own conventions."""
    return "sbml-test-suite" if payload.get("sbml_test_suite") is True else "bngsim"


def _key(suite: dict[str, Any], manifest: dict[str, Any], selection: dict[str, Any],
         conventions: str) -> str:
    bng = env.bngsim_identity()
    return digest({
        "standard": NAME, "suite_commit": suite["expected_commit"],
        "suite_commit_actual": suite.get("commit"),
        "manifest_sha256": manifest["sha256"],
        "harness": {"source": HARNESS_SOURCE, "ref": HARNESS_REF,
                    "commit": HARNESS_COMMIT},
        "bngsim": {"version": bng.get("version"), "build_commit": bng.get("build_commit")},
        "conventions": conventions, "selection": selection,
    })


def _record(path: Path, *, suite: dict[str, Any], manifest: dict[str, Any],
            selection: dict[str, Any], conventions: str,
            fair: dict[str, Any] | None = None,
            official: dict[str, Any] | None = None,
            files: dict[str, Any] | None = None) -> dict[str, Any]:
    old = {}
    if path.exists():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            old = {}
    rec = {
        "schema": 1, "kind": "standard", "name": NAME,
        "standard": {k: suite[k] for k in ("source", "expected_commit", "describe",
                                            "license")},
        "conventions": conventions,
        "harness": {"source": HARNESS_SOURCE, "ref": HARNESS_REF,
                    "commit": HARNESS_COMMIT, "bench": env.harness_identity().get("bench")},
        "bngsim": env.bngsim_identity(),
        "environment": env.environment(),
        "selection": selection,
        "manifest": manifest,
        "key": _key(suite, manifest, selection, conventions),
        "files": {**(old.get("files") or {}), **(files or {})},
        "summary": {**(old.get("summary") or {})},
    }
    rec["standard"]["commit"] = rec["standard"].pop("expected_commit")
    rec["standard"]["actual_commit"] = suite.get("commit")
    if fair is not None:
        rec["summary"]["fair"] = {k: fair.get(k) for k in
                                  ("n_cases", "n_in_scope", "n_out_of_scope", "summary")}
    if official is not None:
        rec["summary"]["official"] = {k: official.get(k) for k in
                                      ("counts", "attempted", "match", "timecourse_total",
                                       "timecourse_match")}
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".tmp-{path.name}")
    tmp.write_text(json.dumps(rec, indent=2, default=str) + "\n", encoding="utf-8")
    os.replace(tmp, path)
    return rec


def _verified_manifest(suite_path: Path, args) -> dict[str, Any]:
    """The case-file digest, requiring a fetched baseline unless the caller
    deliberately allowed an unpinned checkout."""
    manifest = verify_manifest(suite_path)
    if not getattr(args, "allow_unpinned", False) and not manifest["stored"]:
        raise ValueError(f"{suite_path} has no stored case-file manifest; "
                         "run `bench standards fetch` first")
    return manifest


def run(args) -> int:
    """Run the fair harness (BNGsim by default) and write its record."""
    suite_path = suite_dir(args.cache, getattr(args, "suite_dir", None))
    suite = verify_pin(suite_path, allow_unpinned=getattr(args, "allow_unpinned", False))
    manifest = _verified_manifest(suite_path, args)
    out = Path(args.results)
    out.mkdir(parents=True, exist_ok=True)
    os.environ["SBML_TEST_SUITE_DIR"] = str(suite_path)
    os.environ.setdefault("BENCH_SBML_AMICI_CACHE", str(Path(args.cache) / "sbml-amici"))
    fair = _load_fair()
    fair.SUITE_DIR = suite_path
    argv = ["run.py", "--engines", args.engines, "--mode", args.mode,
            "--effort", args.effort, "--results-dir", str(out), "--sbml-test-suite"]
    if args.quick:
        argv += ["--quick", str(args.quick)]
    if args.case:
        argv += ["--case", args.case]
    if args.tag_prefix:
        argv += ["--tag-prefix", args.tag_prefix]
    old = sys.argv
    try:
        sys.argv = argv
        fair.main()
    finally:
        sys.argv = old
    payload_path = out / "sbml_test_suite_results.json"
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    if "bngsim" in (payload.get("engines") or []) and \
            payload_conventions(payload) != CONVENTIONS:
        raise RuntimeError(f"{payload_path}: the fair runner did not record the "
                           f"{CONVENTIONS} conventions")
    files = {"fair": {"path": payload_path.name, "sha256": sha256_file(payload_path)}}
    rec = _record(out / "record.json", suite=suite, manifest=manifest,
                  selection=_selection(args), conventions=CONVENTIONS, fair=payload,
                  files=files)
    print(f"record: {out / 'record.json'} (key {rec['key'][:12]})")
    return 0


def score(args) -> int:
    """Run the official-equivalent scorer and add its payload to the record."""
    suite_path = suite_dir(args.cache, getattr(args, "suite_dir", None))
    suite = verify_pin(suite_path, allow_unpinned=getattr(args, "allow_unpinned", False))
    manifest = _verified_manifest(suite_path, args)
    out = Path(args.results)
    out.mkdir(parents=True, exist_ok=True)
    json_path = out / "score_results.json"
    score = _load_score()
    argv = ["score.py", "--suite-dir", str(suite_path), "--manifest", str(MANIFEST),
            "--json", str(json_path), "--effort", args.effort, "--sbml-test-suite"]
    if args.quick:
        argv += ["--quick", str(args.quick)]
    if args.case:
        argv += ["--case", args.case]
    old = sys.argv
    try:
        sys.argv = argv
        rc = score.main()
    finally:
        sys.argv = old
    if rc:
        return int(rc or 1)
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    if payload_conventions(payload) != CONVENTIONS:
        raise RuntimeError(f"{json_path}: the scorer did not record the "
                           f"{CONVENTIONS} conventions")
    bng = env.bngsim_identity()
    payload["_meta"] = {
        "bngsim_version": bng.get("version"),
        "bngsim_build_commit": bng.get("build_commit"),
        "suite_describe": SUITE_DESCRIBE,
        "suite_commit": SUITE_COMMIT,
        "n_case_dirs": len(payload.get("cases") or []),
        "n_case_dirs_total": N_CASE_DIRS,
        "date": dt.datetime.now(dt.UTC).strftime("%Y-%m-%d %H:%M UTC"),
        "conventions": CONVENTIONS,
    }
    json_path.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    files = {"official": {"path": json_path.name, "sha256": sha256_file(json_path)}}
    rec = _record(out / "record.json", suite=suite, manifest=manifest,
                  selection=_selection(args), conventions=CONVENTIONS,
                  official=payload, files=files)
    print(f"record: {out / 'record.json'} (key {rec['key'][:12]})")
    return 0


def index(published: Path | str) -> list[dict[str, Any]]:
    """Every published standards snapshot, for ``published/index.json``."""
    root = Path(published) / "standards" / NAME
    out = []
    if root.is_dir():
        for path in sorted(root.iterdir()):
            try:
                man = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            out.append({"name": NAME, "snapshot": path.relative_to(published).as_posix(),
                        "bngsim": man.get("bngsim"), "standard": man.get("standard"),
                        "conventions": man.get("conventions"),
                        "counts": man.get("counts") or {},
                        "published": man.get("published")})
    # The AMICI sensitivity edge set is a standards artifact too.
    from ..sens_conformance import index as sens_conformance_index

    out.extend(sens_conformance_index(published))
    # The 39 DSMTS-proper stochastic cases are a standards set too.
    from ..dsmts import index as dsmts_index

    out.extend(dsmts_index(published))
    # bngsim's discontinuity suite: 102 switch/event cases on bngsim and AMICI.
    from ..discontinuity.publish import index as discontinuity_index

    out.extend(discontinuity_index(published))
    return out


OFFICIAL_OUTCOME = {
    "Match": "PASS", "NoMatch": "DIFF", "Unsupported": "UNSUPPORTED",
    "CannotSolve": "UNSUPPORTED", "Error": "EXCEPTION",
    "Unavailable": "BAD_TEST", "Skipped": "SKIP",
}


def conformance_rows(fair: dict[str, Any], official: dict[str, Any]) -> list[dict[str, Any]]:
    """One row per case, in both the fair and official vocabularies."""
    score = {c["case"]: c for c in (official.get("cases") or [])}
    rows = []
    for case in fair.get("cases") or []:
        cid = case["case"]
        off = score.get(cid) or {}
        outcome = off.get("outcome")
        rows.append({
            "suite": NAME, "case": cid, "test_type": case.get("test_type"),
            "tags": " ".join(case.get("tags") or []),
            "status": case.get("bngsim_status", case.get("status")),
            "error": case.get("bngsim_error", case.get("error") or ""),
            "max_err": case.get("bngsim_max_err", case.get("max_err")),
            "wall_s": case.get("bngsim_wall_s"),
            "official_outcome": outcome,
            "official_max_err": off.get("max_err"),
            "official_detail": off.get("detail"),
            "bench_outcome": OFFICIAL_OUTCOME.get(outcome),
        })
    return rows


def publish(args) -> Path:
    """Write a scrubbed standards snapshot under ``published/standards``."""
    from ..publish import forbidden_tokens, home_paths, leaks, scrub

    results = Path(args.results)
    record = json.loads((results / "record.json").read_text(encoding="utf-8"))
    # Tool paths are local; the tool's name is the provenance. (The core
    # publisher rewrites them relative to the checkout that produced the
    # results; a standards result may come from a different checkout.)
    for tool in ("bionetgen", "nfsim"):
        entry = (record.get("environment") or {}).get(tool)
        if isinstance(entry, dict) and entry.get("path"):
            entry["path"] = "$TOOL/" + Path(str(entry["path"])).name
    fair_path = results / "sbml_test_suite_results.json"
    official_path = results / "score_results.json"
    if not fair_path.exists() or not official_path.exists():
        raise RuntimeError("both `bench standards run` and `bench standards score` "
                           "must have written results before publishing")
    fair = json.loads(fair_path.read_text(encoding="utf-8"))
    official = json.loads(official_path.read_text(encoding="utf-8"))
    # One conventions mode for the whole snapshot: the record's, which both
    # payloads must say they ran in, so a fair run and a score from different
    # modes (or an older runner) are never published together.
    said = {"record.json": record.get("conventions") or "bngsim",
            fair_path.name: payload_conventions(fair),
            official_path.name: payload_conventions(official)}
    if len(set(said.values())) != 1:
        raise RuntimeError(f"the results disagree on BNGsim's conventions: {said}; "
                           "re-run `bench standards run` and `bench standards score`")
    # The scorer records where its inputs were. Those are local paths, not
    # provenance a reader needs; replace them with stable names before the
    # generic scrub, so a cache outside the checkout cannot leave a
    # home-relative path behind.
    official["suite_dir"] = "$SBML_TEST_SUITE"
    official["manifest"] = "bngsim-unsupported-tags.txt"
    bng = record.get("bngsim") or {}
    label = (f"bngsim-{bng.get('version')}-{str(bng.get('build_commit'))[:12]}"
             f"-sbml-{SUITE_COMMIT[:8]}")
    dest = Path(args.out) / "standards" / NAME / label
    dest.mkdir(parents=True, exist_ok=True)
    raw = [record, fair, official]
    tokens = forbidden_tokens(raw, None)
    repo_root = Path(__file__).resolve().parents[3]
    for name, obj in (("record.json", record), ("sbml_test_suite_results.json", fair),
                      ("score_results.json", official)):
        clean = scrub(obj, Path(args.root), results.parent, repo_root)
        found = leaks(clean, tokens) + home_paths(clean)
        if found:
            raise RuntimeError(f"{name}: local information survived scrubbing: {found[:3]}")
        (dest / name).write_text(json.dumps(clean, indent=1, default=str) + "\n",
                                encoding="utf-8")
    rows = conformance_rows(fair, official)
    counts = {"fair": (record.get("summary") or {}).get("fair"),
              "official": (record.get("summary") or {}).get("official")}
    manifest = {
        "schema": 1, "kind": "standard", "name": NAME,
        "published": dt.datetime.now(dt.UTC).isoformat(),
        "bngsim": bng, "standard": record.get("standard"),
        "conventions": record.get("conventions"), "counts": counts,
        "harness": record.get("harness"), "selection": record.get("selection"),
        "manifest": record.get("manifest"),
        "files": {p.name: {"sha256": sha256_file(p)} for p in dest.iterdir()
                  if p.is_file()},
    }
    (dest / "manifest.json").write_text(json.dumps(manifest, indent=1, default=str) + "\n",
                                        encoding="utf-8")
    _write_csv(dest / "conformance.csv", rows)
    (dest / "README.md").write_text(_readme(manifest, rows), encoding="utf-8")
    from ..publish import replace_older

    replace_older(dest)
    print(f"published {NAME} -> {dest}")
    return dest


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    import csv

    columns = ["suite", "case", "test_type", "tags", "status", "error", "max_err",
               "wall_s", "official_outcome", "official_max_err", "official_detail",
               "bench_outcome"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        for row in rows:
            w.writerow(row)


def _readme(manifest: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    from collections import Counter

    official = Counter(r["official_outcome"] for r in rows)
    fair = Counter(r["status"] for r in rows)
    bng = manifest.get("bngsim") or {}
    standard = manifest.get("standard") or {}
    conventions = manifest.get("conventions") or "bngsim"
    lines = [
        f"# {NAME}",
        "",
        f"{TITLE}. BNGsim {bng.get('version')} ({bng.get('build_commit')}), "
        f"suite {standard.get('describe')} at `{str(standard.get('commit'))[:12]}`.",
        "",
        "This is a standards conformance artifact, not a core suite. The suite is "
        "used whole at its pinned commit; the per-case rows are in "
        "`conformance.csv`.",
        "",
        f"## Conventions: `{conventions}`",
        "",
        CONVENTIONS_TEXT.get(conventions, f"BNGsim ran in the `{conventions}` conventions."),
        "",
        "## Official-equivalent score",
        "",
        "| outcome | cases |", "|---|---:",
    ]
    lines += [f"| {k} | {official.get(k, 0)} |" for k in
              ("Match", "NoMatch", "CannotSolve", "Unsupported", "Error",
               "Unavailable", "Skipped")]
    lines += ["", "## Fair harness (shared grading)", "",
              "| status | cases |", "|---|---:"]
    lines += [f"| {k} | {v} |" for k, v in sorted(fair.items())]
    lines += ["", "Files: `sbml_test_suite_results.json` (fair), "
              "`score_results.json` (official-equivalent, with `_meta`), "
              "`record.json` (bench provenance/freshness), `conformance.csv`.",
              "",
              "Re-run: `bench standards fetch && bench standards run && "
              "bench standards score && bench standards publish`.",
              ""]
    return "\n".join(lines)


__all__ = ["NAME", "STANDARDS", "SUITE_COMMIT", "SUITE_DESCRIBE", "N_CASE_DIRS",
           "N_IN_SCOPE", "N_OUT_OF_SCOPE", "HARNESS_COMMIT", "CONVENTIONS",
           "payload_conventions", "MANIFEST", "suite_dir",
           "verify_pin", "fetch", "case_files", "manifest_digest", "write_manifest",
           "verify_manifest", "run", "score", "publish", "index",
           "conformance_rows", "OFFICIAL_OUTCOME"]


def _current(record: dict[str, Any]) -> bool:
    """Whether ``record`` is what this environment and the pinned corpus would
    produce now (its key is recomputed from the record's own selection)."""
    standard = record.get("standard") or {}
    suite = {"source": standard.get("source"), "expected_commit": standard.get("commit"),
             "describe": standard.get("describe"), "license": standard.get("license"),
             "commit": standard.get("actual_commit", standard.get("commit"))}
    try:
        return record.get("key") == _key(suite, record.get("manifest") or {},
                                         record.get("selection") or {},
                                         record.get("conventions") or "bngsim")
    except Exception:  # noqa: BLE001 - an unreadable record is not current
        return False


def gather(results_root: Path | str) -> list[dict[str, Any]]:
    """Every standards record under ``results/standards``, as report rows."""
    base = Path(results_root) / "standards"
    rows = []
    if not base.is_dir():
        return rows
    for path in sorted(base.glob("*/record.json")):
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        name = rec.get("name")
        if name == NAME:
            current = _current(rec)
        elif name == "sens-conformance":
            from ..sens_conformance import current as sens_current
            current = sens_current(rec)
        else:
            # Another standard's record (DSMTS, discontinuity): its own publisher
            # judges freshness. It is not an SBML-suite record.
            current = False
        rows.append({
            "name": name,                        "path": str(path.parent),
            "current": current,
            "bngsim": rec.get("bngsim"),
            "standard": rec.get("standard"),
            "conventions": rec.get("conventions"),
            "selection": rec.get("selection"),
            "summary": rec.get("summary") or {},
        })
    return rows


def render_markdown(rows: list[dict[str, Any]]) -> str:
    lines = ["# Standards conformance", "",
             "Whole published conformance sets, outside the 10-member core suites.", "",
             "| standard | BNGsim | suite | conventions | current | official Match | fair pass |",
             "|---|---|---|---|---|---:|---:|"]
    for r in rows:
        bng = r.get("bngsim") or {}
        std = r.get("standard") or {}
        summ = r.get("summary") or {}
        official = summ.get("official") or {}
        fair = (summ.get("fair") or {}).get("summary") or {}
        fair_bngsim = (fair.get("bngsim") or {}).get("pass")
        lines.append(
            f"| {r.get('name')} | {bng.get('version')} ({bng.get('build_commit')}) | "
            f"{std.get('describe')} | {r.get('conventions')} | "
            f"{'yes' if r.get('current') else 'no'} | {official.get('match', '')} | "
            f"{fair_bngsim if fair_bngsim is not None else ''} |")
    lines.append("")
    return "\n".join(lines)
