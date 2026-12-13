#!/usr/bin/env python3
"""Create or refresh the separate PyBNF interpreter the fit-net suite drives.

PyBNF is not in the pixi environment: it has its own dependency set and resolves
engines more loosely than the suite does. This creates ``.venv-pybnf/`` from
``fitting/pybnf-requirements.txt`` (released wheels) and probes it. The bngsim
and libroadrunner pins must match ``pixi.toml``; ``bench doctor`` reports the
child's versions and build commit.

    python tools/provision_pybnf.py            # create or refresh
    python tools/provision_pybnf.py --check    # report only
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV = ROOT / ".venv-pybnf"
REQS = ROOT / "fitting" / "pybnf-requirements.txt"
PROBE = (
    "import json,importlib.metadata as m,bngsim;"
    "from bngsim import _build_provenance as bp;"
    "print(json.dumps({'pybnf':m.version('pybnf'),"
    "'bngsim':bngsim.__version__,'bngsim_build':bp.gather().build_commit,"
    "'roadrunner':m.version('libroadrunner')}))"
)


def python_path() -> Path:
    return VENV / ("Scripts" if sys.platform == "win32" else "bin") / "python"


def probe(py: Path) -> dict | None:
    try:
        proc = subprocess.run([str(py), "-c", PROBE], capture_output=True, text=True,
                              timeout=180, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    try:
        return json.loads(proc.stdout.strip().splitlines()[-1])
    except ValueError:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="report only; change nothing")
    args = ap.parse_args()
    py = python_path()
    if args.check:
        if not py.exists():
            print(f"NOT PROVISIONED: {py} does not exist")
            return 1
    else:
        if not py.exists():
            print(f"creating {VENV.relative_to(ROOT)}/")
            venv.EnvBuilder(with_pip=True, clear=False).create(VENV)
        print(f"installing {REQS.relative_to(ROOT)} into {VENV.relative_to(ROOT)}/")
        proc = subprocess.run([str(py), "-m", "pip", "install", "--quiet",
                               "--disable-pip-version-check", "--upgrade",
                               "-r", str(REQS)], check=False)
        if proc.returncode:
            return proc.returncode
    got = probe(py)
    if got is None:
        print(f"FAILED: {py} cannot import pybnf/bngsim")
        return 1
    print(f"  interpreter    {py}")
    for key in ("pybnf", "bngsim", "bngsim_build", "roadrunner"):
        print(f"  {key:15s} {got.get(key)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())