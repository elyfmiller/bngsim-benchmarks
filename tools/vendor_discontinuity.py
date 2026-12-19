#!/usr/bin/env python3
"""Copy bngsim's discontinuity suite (parity_checks/discontinuity) into src/bench/_vendor.

The suite's cases are models whose rate laws switch on time or on the state, with
events, pulses, clocks and slides, each with a reference written by hand. Its
judge scores a run against that reference, and its AMICI arm runs the same points
in AMICI. ``bench discontinuity`` runs it as a standards set. bngsim does not ship
the suite in its wheel, so it is copied here verbatim from one pinned commit of
lanl/bngsim: every module (``_*.py``), the ``_cases`` package and the README. The
suite's own command-line scripts (``discontinuity_*.py``) and its recorded data
(``amici-verdicts/``) are bngsim's tools and are left out. VENDOR.json records the
sha256 of every file. tests/test_discontinuity.py fails if a copied file is edited,
or (with network access) if it no longer matches the pinned commit.

    python tools/vendor_discontinuity.py --ref v0.20.0

Re-run it when the pinned bngsim release changes, and commit the result.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import urllib.request
from pathlib import Path

REPO = "lanl/bngsim"
UPSTREAM_DIR = "parity_checks/discontinuity"
CASES_DIR = "_cases"
ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "src" / "bench" / "_vendor" / "discontinuity"
USER_AGENT = "bngsim-benchmarks"


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def resolve_commit(ref: str) -> str:
    data = json.loads(_get(f"https://api.github.com/repos/{REPO}/commits/{ref}"))
    return data["sha"]


def _entries(commit: str, sub: str) -> list[dict]:
    path = f"{UPSTREAM_DIR}/{sub}" if sub else UPSTREAM_DIR
    url = f"https://api.github.com/repos/{REPO}/contents/{path}?ref={commit}"
    return json.loads(_get(url))


def wanted(name: str, sub: str) -> bool:
    """Whether a file of the suite is copied: in ``_cases`` every ``.py``; at the top
    every module (``_*.py``) and the README."""
    if sub == CASES_DIR:
        return name.endswith(".py")
    return name == "README.md" or (name.startswith("_") and name.endswith(".py"))


def list_files(commit: str) -> list[str]:
    """The suite's files to copy, as paths relative to its directory."""
    out = []
    for sub in ("", CASES_DIR):
        for e in _entries(commit, sub):
            if e["type"] == "file" and wanted(e["name"], sub):
                out.append(f"{sub}/{e['name']}" if sub else e["name"])
    return sorted(out)


def raw_url(commit: str, rel: str) -> str:
    return f"https://raw.githubusercontent.com/{REPO}/{commit}/{UPSTREAM_DIR}/{rel}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--ref", required=True, help="tag, branch or commit of lanl/bngsim")
    args = ap.parse_args()

    commit = resolve_commit(args.ref)
    names = list_files(commit)
    for need in ("_sweep.py", "_judge.py", "_amici.py", f"{CASES_DIR}/__init__.py"):
        if need not in names:
            print(f"{UPSTREAM_DIR} at {commit} has no {need}", file=sys.stderr)
            return 1
    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / CASES_DIR).mkdir(parents=True)
    files = {}
    for rel in names:
        body = _get(raw_url(commit, rel))
        (DEST / rel).write_bytes(body)
        files[rel] = hashlib.sha256(body).hexdigest()
    record = {
        "upstream": REPO,
        "path": UPSTREAM_DIR,
        "ref": args.ref,
        "commit": commit,
        "license": "MIT (same terms and copyright as this repository; see LICENSE)",
        "note": "Copied verbatim. Do not edit: re-run tools/vendor_discontinuity.py instead.",
        "files": files,
    }
    (DEST / "VENDOR.json").write_text(json.dumps(record, indent=2) + "\n")
    print(f"vendored {len(files)} files from {REPO}@{commit[:12]} ({args.ref}) into {DEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
