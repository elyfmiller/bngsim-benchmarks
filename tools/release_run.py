#!/usr/bin/env python3
"""Re-run every suite for a new bngsim release: check, bump, launch, status, publish.

    release_run.py check                is a bngsim release waiting? (exit 0: no; 10: a release
                                        to bump to; 11: the pinned release is measured nowhere
                                        yet; 12: only reference engines are behind a release)
    release_run.py go VERSION           every step up to a submitted run, picking up where it
                                        stopped: bump, push, PR, (CI, merge), launch
    release_run.py bump VERSION         pin it on a new branch: lock, install, doctor, commit
    release_run.py launch VERSION       once the bump is merged: freeze the code and submit the run
    release_run.py status VERSION       where the run's Slurm jobs and suites stand
    release_run.py publish VERSION      publish every complete suite on a new branch
    release_run.py estimate             what a run costs, from the jobs' estimates

A run is correctness on any node, then timing on the timing nodes, then a report:

    launch    -> correctness arrays (slurm.correctness.yaml; units too long for it in a
                 second array, slurm.correctness-long.yaml)
              -> chain job, after the correctness arrays (afterany)
    chain     -> timing arrays (slurm.yaml; slurm.timing-long.yaml for units too long)
              -> collect job, after the timing arrays (afterany)
    collect   -> bench rescore, bench gather, and the run report (release-run/REPORT.md)

Every array runs in the run worktree, a checkout of one main commit with its own
environment, so a merge to main during the run cannot change what a later array task
runs. Every Slurm job id goes in the run manifest, RUN.json, in that worktree. bump and
publish commit on a new branch and print the push and PR commands; only ``go`` pushes,
opens the bump's pull request and (``--merge-on-green``) merges it.

The timing arrays run on one CPU model, chosen at launch: the one with the most idle
nodes in the partitions the timing config allows (``pool_partitions``). The run gets
its own copy of the timing configs naming it. Every job is planned at its spec's
estimate, or at 1.25 times the wall time an earlier run measured for it when that is
more; a job planned longer than one allocation, or one an earlier round ran without
leaving a result, goes to the long config.

docs/release_run.md says when to run each step and what a human reviews. ``chain``,
``collect``, ``report`` and ``suites`` are internal: the run's own jobs (and ``status``
and ``publish``) run them.

The driver needs Python 3.11 and PyYAML (any python3 that has it, or the environment's:
``pixi run python tools/release_run.py``). ``estimate``, ``report`` and ``suites`` import
the harness, so they run in the environment; the other steps call it through ``pixi``.
On a login node, the steps that install or import the engines run on a compute node
(srun); inside an allocation they run where they are.
"""

from __future__ import annotations

import argparse
import ast
import datetime as dt
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
import tomllib
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
SCHEMA = 1

# Exit codes of `check` (a scheduler mails on any other than 0).
NOTHING_TO_DO, RELEASE_WAITING, RUN_WAITING, ENGINES_BEHIND, ERROR = 0, 10, 11, 12, 2
# Exit code of `go` when the bump's CI fails or does not finish in time.
CI_FAILED = 3

# The local Slurm settings, in the configs directory (git-ignored: they name local
# infrastructure). Each is a `bench submit --config` file (slurm.example.yaml,
# slurm.correctness.example.yaml); the two long ones are optional.
TIMING_CONFIG = "slurm.yaml"
TIMING_LONG_CONFIG = "slurm.timing-long.yaml"
CORRECTNESS_CONFIG = "slurm.correctness.yaml"
CORRECTNESS_LONG_CONFIG = "slurm.correctness-long.yaml"
CONFIGS = (TIMING_CONFIG, TIMING_LONG_CONFIG, CORRECTNESS_CONFIG, CORRECTNESS_LONG_CONFIG)

MANIFEST = "RUN.json"  # in the run worktree, beside the driver's own directory:
STATE = "release-run"  # scripts, logs, doctor output and the report (git-ignored)

PYPI_URL = "https://pypi.org/pypi/bngsim/json"
PYPI_JSON = "https://pypi.org/pypi/{}/json"
GITHUB_API = "https://api.github.com"
USER_AGENT = "bngsim-benchmarks-release-run"
PR_REPO = "lanl/bngsim-benchmarks"

# The reference engines `check` compares with their newest release: (name, the PyPI
# package pixi.toml pins, or pixi.lock locks when pixi.toml does not pin it).
PYPI_ENGINES = (("libRoadRunner", "libroadrunner"), ("COPASI", "python-copasi"),
                ("BASICO", "copasi-basico"), ("Antimony", "antimony"), ("PEtab", "petab"),
                ("libSBML", "python-libsbml"))
BIONETGEN_REPO = "RuleWorld/bionetgen"  # its releases bundle NFsim
# AMICI is pinned to a patched release on a fork (pixi.toml): it moves to an upstream
# release only once that release carries every fix the patched build backports
# (bench.env.AMICI_BACKPORTS; these at least).
AMICI_REPO = "AMICI-dev/AMICI"
AMICI_FIXES = (3566, 3615)

# The partitions a run's timing pool is chosen from when the timing config names none
# (``pool_partitions``): the ones this repository's runs have used.
DEFAULT_POOL_PARTITIONS = ("scaling", "general", "skylake-gold")
POOL_CONFIGURED = "configured"  # --timing-pool: the timing config as it is
NODE_TYPES = "node-types.json"  # in the runs home: each CPU model's node type, once probed
PROBE_MINUTES = 5
# A job is planned at no less than this many times the newest wall time measured for it.
HISTORY_FACTOR = 1.25
# go: how long to wait for the bump's CI, and how often to look.
CI_TIMEOUT_SECONDS = 2 * 3600
CI_POLL_SECONDS = 60
DEFAULT_BENCH = "pixi run --frozen bench"
DEFAULT_PYTHON = "pixi run --frozen python"

# Minutes for the short steps the driver runs on a compute node (srun), and for the
# chain and collect jobs (sbatch).
INSTALL_MINUTES = 120
DOCTOR_MINUTES = 20
STEP_MINUTES = 60
CHAIN_TIME = "1:00:00"
COLLECT_TIME = "4:00:00"

# What a runner's log says about a job that left no result (bench.runner), and what
# Slurm writes when it ends a task itself.
LOG_MARKERS = re.compile(
    r"WORKER-FAILED|PART-FAILED|LAUNCH-ERROR|CUT \(deadline\)|\] CUT |\] TIMEOUT |"
    r"deferred \d+ jobs|stopped \d+ jobs at the deadline|DUE TO TIME LIMIT|CANCELLED AT|"
    r"oom[-_ ]kill|Out Of Memory|Traceback \(most recent call last\)")


class DriverError(RuntimeError):
    pass


def now() -> str:
    return dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def say(msg: str = "") -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------- #
# Running commands
# --------------------------------------------------------------------------- #
@dataclass
class Done:
    returncode: int
    out: str = ""
    err: str = ""


class Shell:
    """Runs commands. The tests put a fake in its place (``SHELL``), which answers
    each command instead of running it."""

    def run(self, argv: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None,
            check: bool = True, timeout: float | None = None, log: Path | None = None,
            input: str | None = None) -> Done:
        try:
            p = subprocess.run([str(a) for a in argv], cwd=cwd, env=env, capture_output=True,
                               text=True, timeout=timeout, check=False, input=input)
        except FileNotFoundError as exc:
            raise DriverError(f"{argv[0]}: not found ({exc})") from exc
        done = Done(p.returncode, p.stdout, p.stderr)
        if log is not None:
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(f"$ {shlex.join(str(a) for a in argv)}\n{p.stdout}{p.stderr}",
                           encoding="utf-8")
        if check and p.returncode != 0:
            tail = "\n".join((p.stdout + p.stderr).strip().splitlines()[-15:])
            raise DriverError(f"`{shlex.join(str(a) for a in argv)}` failed "
                              f"({p.returncode}):\n{tail}")
        return done


SHELL = Shell()


def clean_env(extra: dict[str, str] | None = None, *, slurm: bool = False) -> dict[str, str]:
    """This process's environment without another pixi environment's activation or (unless
    ``slurm``) a Slurm allocation's variables, so a ``pixi run`` in another worktree, or an
    sbatch or srun from inside an allocation, starts clean."""
    keep = {"PIXI_HOME", "PIXI_CACHE_DIR"}
    drop = {"BNGPATH", "CC", "CXX", "PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV"}
    allocation = () if slurm else ("SLURM_", "SBATCH_", "SRUN_")
    env = {k: v for k, v in os.environ.items()
           if k not in drop and not k.startswith(("CONDA_", *allocation))
           and not (k.startswith("PIXI_") and k not in keep)}
    env["PATH"] = os.pathsep.join(p for p in env.get("PATH", "").split(os.pathsep)
                                  if "/.pixi/envs/" not in p)
    env["PYTHONNOUSERSITE"] = "1"
    env.update(extra or {})
    return env


def in_allocation() -> bool:
    return bool(os.environ.get("SLURM_JOB_ID"))


def srun_options(cfg: dict[str, Any], minutes: int) -> list[str]:
    """srun options for one short step on the nodes ``cfg`` (a slurm config) names."""
    opts = ["--nodes=1", "--ntasks=1", f"--time={minutes}", "--unbuffered"]
    for key in ("account", "partition", "qos", "constraint"):
        if cfg.get(key):
            opts.append(f"--{key}={cfg[key]}")
    return opts


def on_node(argv: list[str], cwd: Path, cfg: dict[str, Any], minutes: int) -> list[str]:
    """``argv``, run in ``cwd`` on a compute node of ``cfg``'s partition."""
    return ["srun", *srun_options(cfg, minutes), "bash", "-c",
            'cd "$1" && shift && exec "$@"', "_", str(cwd), *argv]


# The command line this process was given (main's argv), to run it again elsewhere.
_ARGV: list[str] = []


def reexec_on_node(args: argparse.Namespace, cfg: dict[str, Any], minutes: int) -> int:
    """Run this command again, unchanged, on a compute node (with ``--here``)."""
    argv = [sys.executable, str(Path(__file__).resolve()), *_ARGV, "--here"]
    say(f"on a login node: running this step on a compute node ({cfg.get('partition')})")
    p = subprocess.run(on_node(argv, Path.cwd(), cfg, minutes), env=clean_env(), check=False)
    return p.returncode


# --------------------------------------------------------------------------- #
# What the repository says
# --------------------------------------------------------------------------- #
def suite_names(root: Path) -> list[str]:
    """The suites ``bench.specs.SUITES`` defines, in order, read from the source (the
    driver does not import the harness)."""
    tree = ast.parse((root / "src" / "bench" / "specs.py").read_text(encoding="utf-8"))
    for node in tree.body:
        target = node.target if isinstance(node, ast.AnnAssign) else (
            node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else None)
        if isinstance(target, ast.Name) and target.id == "SUITES" and node.value is not None:
            return list(ast.literal_eval(node.value))
    raise DriverError(f"no SUITES in {root / 'src/bench/specs.py'}")


def pinned_bngsim(pixi_toml: str) -> str | None:
    """The bngsim version pixi.toml pins exactly (``bngsim = "==X"``), or None."""
    spec = (tomllib.loads(pixi_toml).get("pypi-dependencies") or {}).get("bngsim")
    if isinstance(spec, dict):
        spec = spec.get("version")
    m = re.fullmatch(r"\s*==\s*([^\s,;]+)\s*", spec or "")
    return m.group(1) if m else None


_PIN_LINE = re.compile(r'^(bngsim\s*=\s*")==([^"]+)(")', re.M)


def set_pin(pixi_toml: str, version: str) -> str:
    """pixi.toml with its bngsim pin, and only that line, set to ``==version``."""
    found = _PIN_LINE.findall(pixi_toml)
    if len(found) != 1:
        raise DriverError("expected one `bngsim = \"==...\"` line in pixi.toml, "
                          f"found {len(found)}")
    return _PIN_LINE.sub(rf"\g<1>=={version}\g<3>", pixi_toml)


def release_key(version: Any) -> tuple[int, ...] | None:
    """A final release as numbers (``0.19.0`` -> (0, 19, 0)); None for anything else.
    The same rule as ``bench.staleness.release_key``."""
    if not isinstance(version, str) or not re.fullmatch(r"\d+(\.\d+)*", version):
        return None
    return tuple(int(p) for p in version.split("."))


def final_releases(data: dict[str, Any]) -> list[str]:
    """Every final release in PyPI's JSON with a file not yanked, oldest first (as
    ``bench.staleness.final_releases``)."""
    found = [v for v, files in (data.get("releases") or {}).items()
             if release_key(v) is not None and any(not f.get("yanked") for f in files or [])]
    return sorted(found, key=release_key)


def pypi_releases(url: str = PYPI_URL) -> list[str]:
    req = urllib.request.Request(url, headers={"User-Agent": "bngsim-benchmarks-release-run",
                                               "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return final_releases(json.loads(r.read().decode("utf-8")))


def _version(text: str) -> str:
    if release_key(text) is None:
        raise DriverError(f"not a final release version: {text!r}")
    return text


def git(repo: Path, *argv: str, check: bool = True) -> str:
    return SHELL.run(["git", "-C", str(repo), *argv], env=clean_env(), check=check).out.strip()


def git_show(repo: Path, ref: str, path: str) -> str | None:
    done = SHELL.run(["git", "-C", str(repo), "show", f"{ref}:{path}"], env=clean_env(),
                     check=False)
    return done.out if done.returncode == 0 else None


def published_marks(index_json: str | None) -> tuple[list[str], dict[str, str]]:
    """The suites whose latest snapshot is partial (some jobs pending), and the bngsim
    releases whose published results are provisional, each with why, from
    published/index.json."""
    if not index_json:
        return [], {}
    idx = json.loads(index_json)
    return ([e["suite"] for e in idx.get("suites") or [] if e.get("partial")],
            dict(idx.get("provisional_releases") or {}))


def published_versions(index_json: str | None) -> dict[str, str | None]:
    """Each suite's latest published bngsim version, from published/index.json
    (``<suite>/bngsim-<version>-<commit>``); None for a suite not published."""
    if not index_json:
        return {}
    out: dict[str, str | None] = {}
    for e in json.loads(index_json).get("suites") or []:
        m = re.search(r"/bngsim-([^-/]+)-[^/]*$", e.get("snapshot") or "")
        out[e["suite"]] = m.group(1) if m else None
    return out


# --------------------------------------------------------------------------- #
# Local configs and the run
# --------------------------------------------------------------------------- #
def _in_an_environment_with_yaml() -> None:
    """Every step but ``check`` reads YAML. A Python without PyYAML runs this script again
    in the environment of the checkout it belongs to (``pixi run --as-is``, which never
    installs), keeping the allocation's variables, so it runs where it was going to."""
    try:
        import yaml  # noqa: F401
        return
    except ImportError:
        pass
    if os.environ.get("RELEASE_RUN_IN_ENV") or not (REPO / ".pixi").is_dir():
        return  # load_yaml says what is missing
    argv = ["pixi", "run", "--manifest-path", str(REPO / "pixi.toml"), "--as-is", "python",
            str(Path(__file__).resolve()), *_ARGV]
    os.execvpe("pixi", argv, clean_env({"RELEASE_RUN_IN_ENV": "1"}, slurm=True))


def load_yaml(path: Path) -> dict[str, Any]:
    try:
        import yaml
    except ImportError as exc:  # pragma: no cover - depends on the interpreter
        raise DriverError("PyYAML is needed: run with `pixi run --as-is python "
                          "tools/release_run.py`, or a python3 that has it") from exc
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise DriverError(f"{path}: not a mapping of settings")
    return data


def configs_in(directory: Path, *, require: tuple[str, ...] = (TIMING_CONFIG, CORRECTNESS_CONFIG)
               ) -> dict[str, Path]:
    """The local configs present in ``directory``, by file name; the required ones must be."""
    found = {name: directory / name for name in CONFIGS if (directory / name).is_file()}
    missing = [n for n in require if n not in found]
    if missing:
        raise DriverError(
            f"missing in {directory}: {', '.join(missing)} (copy slurm.example.yaml / "
            "slurm.correctness.example.yaml and fill them in; see docs/release_run.md)")
    for name, path in found.items():
        cfg = load_yaml(path)
        if not isinstance(cfg.get("time_limit"), str) or not cfg.get("cpus_per_task"):
            raise DriverError(f"{path}: needs a quoted time_limit and cpus_per_task")
        if name.startswith("slurm.timing") or name == TIMING_CONFIG:
            if not cfg.get("node_type"):
                raise DriverError(f"{path}: a timing config must name its node_type, so every "
                                  "timing result is judged on the node type it runs on")
    return found


# --------------------------------------------------------------------------- #
# The timing pool: one CPU model for every timing job of a run
# --------------------------------------------------------------------------- #
_USABLE = {"idle", "alloc", "mix", "comp", "plnd", "resv"}


def sinfo_nodes(partitions: list[str]) -> list[dict[str, Any]]:
    """Every node of ``partitions`` (once per partition), from sinfo: its state, CPU model
    (the ``cpu_model:X`` node feature; None without one), CPUs and physical cores."""
    done = SHELL.run(["sinfo", "-h", "-N", "-p", ",".join(partitions), "-o",
                      "%P|%N|%t|%f|%c|%X|%Y"], env=clean_env(), check=False)
    if done.returncode != 0:
        raise DriverError(f"sinfo failed ({done.returncode}): {(done.err or done.out).strip()}")
    out = []
    for ln in done.out.splitlines():
        parts = ln.strip().split("|")
        if len(parts) != 7:
            continue
        part, node, state, feats, cpus, sockets, cores = parts
        model = next((f.split(":", 1)[1] for f in feats.split(",")
                      if f.startswith("cpu_model:")), None)
        try:
            n_cpus, n_cores = int(cpus), int(sockets) * int(cores)
        except ValueError:
            continue
        out.append({"partition": part.rstrip("*"), "node": node, "state": state,
                    "cpu_model": model, "cpus": n_cpus, "cores": n_cores})
    return out


def pool_candidates(nodes: list[dict[str, Any]], allow: list[str]) -> list[dict[str, Any]]:
    """One row per CPU model and partition, best first: the most idle nodes (state idle,
    with the CPUs a task asks for: one per physical core), then the most nodes up."""
    groups: dict[tuple[str, str], list[dict]] = {}
    for n in nodes:
        if n["cpu_model"] and n["partition"] in allow:
            groups.setdefault((n["cpu_model"], n["partition"]), []).append(n)
    rows = []
    for (model, part), ns in groups.items():
        up = [n for n in ns if n["state"] in _USABLE]
        cores = min(n["cores"] for n in (up or ns))
        idle = [n for n in ns if n["state"] == "idle" and n["cpus"] >= cores]
        rows.append({"cpu_model": model, "partition": part, "nodes": len(ns), "up": len(up),
                     "idle": len(idle), "cpus_per_task": cores,
                     "node_names": sorted(n["node"] for n in ns)})
    rows.sort(key=lambda r: (-r["idle"], -r["up"], allow.index(r["partition"]), r["cpu_model"]))
    return rows


def choose_pool(rows: list[dict[str, Any]], model: str | None = None) -> dict[str, Any]:
    """The best row (``model``'s, when given)."""
    if model is not None:
        rows = [r for r in rows if r["cpu_model"] == model]
        if not rows:
            raise DriverError(f"no node with the feature cpu_model:{model} in the pool partitions")
    if not rows:
        raise DriverError("sinfo shows no node with a cpu_model:X feature in the pool partitions "
                          f"(--timing-pool {POOL_CONFIGURED} keeps the timing config as it is)")
    return rows[0]


def pool_partitions(cfg: dict[str, Any]) -> list[str]:
    """The partitions the pool is chosen from: the timing config's ``pool_partitions``,
    else DEFAULT_POOL_PARTITIONS, else the timing config's own partition."""
    allow = cfg.get("pool_partitions") or DEFAULT_POOL_PARTITIONS
    if not allow and cfg.get("partition"):
        allow = str(cfg["partition"]).split(",")
    if not allow:
        raise DriverError(f"no partition to choose a timing pool from: set pool_partitions in "
                          f"{TIMING_CONFIG}, or --timing-pool {POOL_CONFIGURED}")
    return list(allow)


def _constraint_model(constraint: Any) -> str | None:
    m = re.fullmatch(r"cpu_model:([A-Za-z0-9_.+-]+)", str(constraint or ""))
    return m.group(1) if m else None


def known_node_types(home: Path, cfgs: list[dict[str, Any]]) -> dict[str, str]:
    """Each CPU model's node type that is already known: probed before (NODE_TYPES in the
    runs home), or named beside its constraint in a timing config."""
    known: dict[str, str] = {}
    for cfg in cfgs:
        model = _constraint_model(cfg.get("constraint"))
        if model and cfg.get("node_type"):
            known[model] = str(cfg["node_type"])
    try:
        saved = json.loads((home / NODE_TYPES).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        saved = {}
    for model, e in saved.items():
        if isinstance(e, dict) and e.get("node_type"):
            known[model] = e["node_type"]
    return known


def node_type_from(text: str) -> str | None:
    """The node type (as bench.env.node_type writes it) from a node's ``model name``
    line of /proc/cpuinfo, then ``uname -m`` and ``uname -s``."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    name = next((ln.split(":", 1)[1].strip() for ln in lines
                 if re.match(r"model name\s*:", ln)), None)
    rest = [ln for ln in lines if not re.match(r"model name\s*:", ln)]
    if not name or len(rest) < 2:
        return None
    return f"{name} | {rest[-2]} | {rest[-1]}"


_PROBE = 'grep -m1 "^model name" /proc/cpuinfo; uname -m; uname -s'


def local_node_type(row: dict[str, Any]) -> str | None:
    """The node type read here, when this node is one of ``row``'s nodes."""
    if socket.gethostname().split(".")[0] not in row.get("node_names", []):
        return None
    try:
        cpuinfo = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    line = next((ln for ln in cpuinfo.splitlines() if re.match(r"model name\s*:", ln)), "")
    u = os.uname()
    return node_type_from(f"{line}\n{u.machine}\n{u.sysname}")


def probe_node_type(model: str, partition: str, cfg: dict[str, Any], home: Path) -> str:
    """The node type of ``model``'s nodes: read on one of them (a short srun), then kept in
    NODE_TYPES so it is read once."""
    opts = srun_options({**{k: cfg.get(k) for k in ("account", "qos")}, "partition": partition,
                         "constraint": f"cpu_model:{model}"}, PROBE_MINUTES)
    done = SHELL.run(["srun", *opts, "bash", "-c", _PROBE], env=clean_env(), check=False,
                     timeout=3600)
    nt = node_type_from(done.out)
    if done.returncode != 0 or nt is None:
        raise DriverError(f"could not read the node type of cpu_model:{model} on {partition} "
                          f"(srun exit {done.returncode}): {(done.err or done.out).strip()[-300:]}"
                          f"; give it in {NODE_TYPES} in {home}, or --timing-pool")
    path = home / NODE_TYPES
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        saved = {}
    saved[model] = {"node_type": nt, "partition": partition, "read": now()}
    home.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(saved, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)
    return nt


def pool_config_text(src: Path, pool: dict[str, Any]) -> str:
    """A timing config for the run: ``src``'s settings, with the pool's partition,
    constraint, node type and CPUs per task (one per physical core)."""
    data = load_yaml(src)
    data.pop("pool_partitions", None)
    data.update({"partition": pool["partition"], "constraint": pool["constraint"],
                 "node_type": pool["node_type"], "cpus_per_task": pool["cpus_per_task"]})
    import yaml

    head = [f"# Written by tools/release_run.py launch at {now()}: {src.name} with this run's",
            f"# timing pool, {pool['constraint']} on {pool['partition']} "
            f"({pool.get('idle', '?')} idle of {pool.get('nodes', '?')} nodes when chosen).",
            "# partition, constraint, node_type and cpus_per_task are the pool's; the rest is",
            f"# {src.name}'s. RUN.json's timing_pool records the choice.", ""]
    return "\n".join(head) + yaml.safe_dump(data, sort_keys=False)


def choose_timing_pool(args: argparse.Namespace, configs: dict[str, Path],
                       home: Path) -> dict[str, Any]:
    """The run's timing pool (``--timing-pool``, else the CPU model with the most idle
    nodes), as RUN.json's ``timing_pool`` records it. Chosen before the run worktree is
    made, so a survey or probe that fails leaves no run behind."""
    tcfg = load_yaml(configs[TIMING_CONFIG])
    want = getattr(args, "timing_pool", None)
    if want == POOL_CONFIGURED:
        return {"how": "the timing config as it is (--timing-pool configured)",
                "partition": tcfg.get("partition"), "constraint": tcfg.get("constraint"),
                "node_type": tcfg.get("node_type"), "cpus_per_task": tcfg.get("cpus_per_task"),
                "chosen": now()}
    model = None
    if want:
        model = _constraint_model(want)
        if model is None:
            raise DriverError(f"--timing-pool {want!r}: give cpu_model:X, or {POOL_CONFIGURED}")
    allow = pool_partitions(tcfg)
    rows = pool_candidates(sinfo_nodes(allow), allow)
    cfgs = [load_yaml(p) for n, p in configs.items() if n in (TIMING_CONFIG, TIMING_LONG_CONFIG)]
    # The best pool Slurm would take the timing arrays on (sbatch --test-only).
    refused = []
    for row in ([r for r in rows if r["cpu_model"] == model] if model else rows)[:5]:
        why = pool_refused(row, cfgs)
        if why is None:
            best = row
            break
        refused.append(f"cpu_model:{row['cpu_model']} on {row['partition']}: {why}")
    else:
        choose_pool(rows, model)  # says why when there is no candidate at all
        raise DriverError("sbatch --test-only refused every timing pool it was asked about: "
                          + "; ".join(refused))
    model = best["cpu_model"]
    nt = known_node_types(home, cfgs).get(model) or local_node_type(best)
    if nt is None and getattr(args, "dry_run", False):
        nt = f"(not read in a dry run: cpu_model:{model})"
    elif nt is None:
        nt = probe_node_type(model, best["partition"], tcfg, home)
    return {"how": f"--timing-pool cpu_model:{model}" if want else
            "the CPU model with the most idle nodes (sinfo)",
            "refused": refused,
            "cpu_model": model, "constraint": f"cpu_model:{model}",
            "partition": best["partition"], "node_type": nt,
            "cpus_per_task": best["cpus_per_task"], "idle": best["idle"],
            "nodes": best["nodes"], "partitions": allow, "chosen": now(),
            "candidates": [{k: r[k] for k in ("cpu_model", "partition", "idle", "up", "nodes",
                                               "cpus_per_task")} for r in rows[:8]]}


def pool_refused(row: dict[str, Any], cfgs: list[dict[str, Any]]) -> str | None:
    """Why sbatch --test-only refuses a one-node job on ``row``'s pool with each timing
    config's account, QOS and time limit; None when it takes them all."""
    for cfg in cfgs:
        argv = ["sbatch", "--test-only", f"--partition={row['partition']}",
                f"--constraint=cpu_model:{row['cpu_model']}", "--nodes=1", "--ntasks=1",
                f"--cpus-per-task={row['cpus_per_task']}", f"--time={cfg['time_limit']}",
                *[f"--{k}={cfg[k]}" for k in ("account", "qos") if cfg.get(k)],
                *(["--exclusive"] if cfg.get("exclusive") else []), "--wrap", "true"]
        done = SHELL.run(argv, env=clean_env(), check=False, timeout=120)
        if done.returncode != 0:
            text = (done.err or done.out).strip()
            return text.splitlines()[-1][:200] if text else f"exit {done.returncode}"
    return None


def apply_timing_pool(run: "Run", pool: dict[str, Any], configs: dict[str, Path]) -> None:
    """Write the run's timing configs for ``pool`` (unless it keeps them as they are)
    and record it in the manifest."""
    if "cpu_model" in pool:
        for name in (TIMING_CONFIG, TIMING_LONG_CONFIG):
            if name in configs:
                (run.path / name).write_text(pool_config_text(configs[name], pool),
                                             encoding="utf-8")
        run.event(f"timing pool: {pool['constraint']} on {pool['partition']}, {pool['idle']} "
                  f"idle of {pool['nodes']} nodes, {pool['cpus_per_task']} CPUs per task "
                  f"({pool['how']}); node type {pool['node_type']}")
    else:
        # As they are, less the driver's own key (a harness older than it refuses it).
        for name in (TIMING_CONFIG, TIMING_LONG_CONFIG):
            if name in configs and "pool_partitions" in load_yaml(configs[name]):
                import yaml

                data = {k: v for k, v in load_yaml(configs[name]).items()
                        if k != "pool_partitions"}
                (run.path / name).write_text(yaml.safe_dump(data, sort_keys=False),
                                             encoding="utf-8")
        run.event(f"timing pool: {pool['constraint'] or 'no constraint'} on "
                  f"{pool['partition']}, as {TIMING_CONFIG} says")
    run.manifest["timing_pool"] = pool


@dataclass
class Run:
    """One release run: its worktree, its manifest and how it calls the harness."""
    path: Path
    manifest: dict[str, Any] = field(default_factory=dict)
    dry: bool = False
    test_only: bool = False
    results: Path | None = None  # a results directory other than the worktree's own

    @property
    def state(self) -> Path:
        return self.path / STATE

    @property
    def bench(self) -> list[str]:
        return shlex.split(self.manifest.get("bench") or DEFAULT_BENCH)

    @property
    def python(self) -> list[str]:
        return shlex.split(self.manifest.get("python") or DEFAULT_PYTHON)

    @property
    def suites(self) -> list[str]:
        return list(self.manifest.get("suites") or suite_names(self.path))

    @property
    def round(self) -> int:
        return int(self.manifest.get("round") or 1)

    def config(self, name: str) -> Path | None:
        p = self.path / name
        return p if p.is_file() else None

    def load(self) -> "Run":
        path = self.path / MANIFEST
        if not path.is_file():
            raise DriverError(f"no {MANIFEST} in {self.path}: launch the run first")
        self.manifest = json.loads(path.read_text(encoding="utf-8"))
        return self

    def save(self) -> None:
        path = self.path / MANIFEST
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.manifest, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)

    def event(self, what: str) -> None:
        self.manifest.setdefault("events", []).append({"at": now(), "what": what})
        say(what)

    def run_bench(self, argv: list[str], *, check: bool = True, log: str | None = None,
                  timeout: float | None = None) -> Done:
        if self.results is not None and argv and argv[0] in ("submit", "rescore", "gather",
                                                             "plan", "publish"):
            argv = [argv[0], "--results", str(self.results), *argv[1:]]
        return SHELL.run([*self.bench, *argv], cwd=self.path, env=clean_env(), check=check,
                         timeout=timeout, log=self.state / "logs" / log if log else None)


def runs_home(args: argparse.Namespace) -> Path:
    return Path(args.home or os.environ.get("BENCH_RELEASE_HOME")
                or REPO.parent / "bngsim-release").expanduser().resolve()


def run_path(args: argparse.Namespace, version: str) -> Path:
    return Path(args.run).resolve() if getattr(args, "run", None) else \
        runs_home(args) / f"run-bngsim-{version}"


# --------------------------------------------------------------------------- #
# The reference engines' releases (check)
# --------------------------------------------------------------------------- #
def fetch_json(url: str) -> Any:
    """GET ``url`` as JSON (PyPI, or GitHub's API: through ``gh api`` when gh is logged
    in, which is not rate-limited as an anonymous client is)."""
    if url.startswith(GITHUB_API + "/") and shutil.which("gh"):
        done = SHELL.run(["gh", "api", url[len(GITHUB_API) + 1:]], env=clean_env(), check=False,
                         timeout=60)
        if done.returncode == 0:
            return json.loads(done.out)
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if url.startswith(GITHUB_API):
        headers["Accept"] = "application/vnd.github+json"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def _norm(name: str) -> str:
    return re.sub(r"[-_.]+", "_", name).lower()


def amici_backports(env_py: str) -> tuple[int, ...]:
    """The upstream AMICI pull requests the pinned build backports, from
    ``bench.env.AMICI_BACKPORTS`` (read from the source); AMICI_FIXES without it."""
    try:
        tree = ast.parse(env_py)
    except SyntaxError:
        return AMICI_FIXES
    for node in tree.body:
        target = node.target if isinstance(node, ast.AnnAssign) else (
            node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else None)
        if isinstance(target, ast.Name) and target.id == "AMICI_BACKPORTS" and node.value:
            try:
                refs = {r for v in ast.literal_eval(node.value).values() for r in v}
            except ValueError:
                return AMICI_FIXES
            nums = sorted({int(m.group(1)) for r in refs
                           if (m := re.fullmatch(rf"{re.escape(AMICI_REPO)}#(\d+)", r))})
            return tuple(sorted(set(nums) | set(AMICI_FIXES)))
    return AMICI_FIXES


def engine_pins(pixi_toml: str, pixi_lock: str, fetch_py: str,
                env_py: str = "") -> dict[str, Any]:
    """What the checkout runs of each reference engine ``check`` follows: the exact pin
    in pixi.toml (or, for a package it does not pin, the version pixi.lock locks), the
    AMICI fork tag and the fixes it backports (src/bench/env.py), and BioNetGen's
    version (src/bench/fetch.py)."""
    deps = tomllib.loads(pixi_toml).get("pypi-dependencies") or {}
    out: dict[str, Any] = {}
    for name, pkg in PYPI_ENGINES:
        spec = deps.get(pkg)
        spec = spec.get("version") if isinstance(spec, dict) else spec
        m = re.fullmatch(r"\s*==\s*([^\s,;]+)\s*", spec or "")
        if m:
            out[pkg] = {"engine": name, "version": m.group(1), "how": "pinned in pixi.toml"}
            continue
        found = sorted({v for v in re.findall(
            rf"/{re.escape(_norm(pkg))}-(\d+(?:\.\d+)*)[-.]", pixi_lock, re.I)},
            key=lambda v: release_key(v) or ())
        out[pkg] = {"engine": name, "version": found[-1] if found else None,
                    "how": "locked in pixi.lock, not pinned"}
    amici = deps.get("amici")
    if isinstance(amici, dict) and amici.get("tag"):
        m = re.match(r"v?(\d+(?:\.\d+)*)", amici["tag"])
        out["amici"] = {"engine": "AMICI", "version": m.group(1) if m else None,
                        "how": f"fork tag {amici['tag']} of {amici.get('git', '?')}",
                        "fixes": list(amici_backports(env_py))}
    elif isinstance(amici, str):
        m = re.fullmatch(r"\s*==\s*([^\s,;]+)\s*", amici)
        out["amici"] = {"engine": "AMICI", "version": m.group(1) if m else None,
                        "how": "pinned in pixi.toml"}
    m = re.search(r'^BIONETGEN_VERSION\s*=\s*"([^"]+)"', fetch_py, re.M)
    out["bionetgen"] = {"engine": "BioNetGen (with NFsim)", "version": m.group(1) if m else None,
                        "how": "src/bench/fetch.py"}
    return out


def _includes(fetch, repo: str, pr: int, tag: str) -> bool | None:
    """Whether release ``tag`` of ``repo`` contains pull request ``pr``'s merge (None: the
    pull request is not merged)."""
    info = fetch(f"{GITHUB_API}/repos/{repo}/pulls/{pr}")
    sha = info.get("merge_commit_sha") if info.get("merged_at") else None
    if not sha:
        return None
    cmp = fetch(f"{GITHUB_API}/repos/{repo}/compare/{sha}...{tag}")
    return cmp.get("status") in ("ahead", "identical")


def engine_report(pins: dict[str, Any], fetch=None) -> list[dict[str, Any]]:
    """Each reference engine against its newest release: ``behind`` when a newer one
    is out (for AMICI, only once that release carries AMICI_FIXES, which its patched
    build backports). A lookup that fails says so in ``error`` and is not behind."""
    fetch = fetch or fetch_json
    rows = []
    for pkg, pin in pins.items():
        row = {"package": pkg, **pin, "latest": None, "behind": False, "note": "",
               "error": None}
        try:
            if pkg == "bionetgen":
                tag = fetch(f"{GITHUB_API}/repos/{BIONETGEN_REPO}/releases/latest")["tag_name"]
                m = re.search(r"(\d+(?:\.\d+)+)", tag)
                row["latest"] = m.group(1) if m else tag
                row["note"] = f"GitHub release {tag} of {BIONETGEN_REPO}"
            else:
                found = final_releases(fetch(PYPI_JSON.format(pkg)))
                row["latest"] = found[-1] if found else None
            newer = (release_key(row["latest"]) is not None and release_key(pin["version"])
                     is not None and release_key(row["latest"]) > release_key(pin["version"]))
            if pkg == "amici" and row["latest"]:
                tag = f"v{row['latest']}"
                have = {pr: _includes(fetch, AMICI_REPO, pr, tag)
                        for pr in pin.get("fixes") or AMICI_FIXES}
                row["fixes"] = {f"#{pr}": v for pr, v in have.items()}
                says = ", ".join(f"{AMICI_REPO}#{pr} {'yes' if v else 'no'}"
                                 for pr, v in have.items())
                row["behind"] = newer and all(have.values())
                row["note"] = (f"the pin is a patched release; newest upstream {row['latest']} "
                               f"carries {says}: " + (
                                   "move to it" if row["behind"] else "keep the patched build"))
            else:
                row["behind"] = newer
        except Exception as exc:  # noqa: BLE001 - one engine's lookup never stops check
            row["error"] = f"{type(exc).__name__}: {exc}"[:300]
        rows.append(row)
    return rows


def engine_lines(rows: list[dict[str, Any]]) -> list[str]:
    out = []
    for r in rows:
        if r["error"]:
            out.append(f"{r['engine']}: could not check ({r['error']})")
        elif r["behind"]:
            out.append(f"{r['engine']} {r['latest']} is out; the suite runs {r['version']} "
                       f"({r['how']})" + (f"; {r['note']}" if r["note"] else ""))
        elif r["package"] == "amici":
            out.append(f"{r['engine']} {r['version']} ({r['how']}): {r['note']}")
    return out


# --------------------------------------------------------------------------- #
# check
# --------------------------------------------------------------------------- #
def cmd_check(args: argparse.Namespace, releases=None, fetch=None) -> int:
    """Whether a bngsim release is waiting: on PyPI, newer than main's pin and not
    skipped on purpose (10); or pinned on main but in no published snapshot (11). Then
    the reference engines: one behind its newest release is reported, and when nothing
    else waits, the exit is 12."""
    repo = Path(args.repo).resolve()
    lines: list[str] = []
    try:
        if not args.no_fetch:
            git(repo, "fetch", "--quiet", args.remote)
        ref = f"{args.remote}/{args.branch}"
        toml = git_show(repo, ref, "pixi.toml")
        if toml is None:
            raise DriverError(f"no pixi.toml at {ref} in {repo}")
        pin = pinned_bngsim(toml)
        skipped = json.loads(git_show(repo, ref, "published/skipped-releases.json") or "{}")
        found = releases if releases is not None else pypi_releases()
    except (DriverError, OSError, ValueError) as exc:
        print(f"release_run check: {exc}", file=sys.stderr)
        return ERROR
    engines: list[dict[str, Any]] = []
    if not getattr(args, "no_engines", False):
        try:
            pins = engine_pins(toml, git_show(repo, ref, "pixi.lock") or "",
                               git_show(repo, ref, "src/bench/fetch.py") or "",
                               git_show(repo, ref, "src/bench/env.py") or "")
        except ValueError as exc:
            pins = {}
            print(f"release_run check: could not read the engine pins: {exc}", file=sys.stderr)
        engines = engine_report(pins, fetch)
    if not found:
        print("release_run check: PyPI lists no final bngsim release", file=sys.stderr)
        return ERROR
    newer = [v for v in found if pin is None or release_key(v) > release_key(pin)]
    waiting = [v for v in newer if v not in skipped]
    for v in newer:
        if v in skipped:
            lines.append(f"bngsim {v} is skipped on purpose: {skipped[v]}")
    if waiting:
        target = waiting[-1]
        lines.insert(0, f"bngsim {target} is on PyPI; main pins {pin}. Next: "
                        f"`tools/release_run.py bump {target}` (docs/release_run.md)")
        code = RELEASE_WAITING
    else:
        index_json = git_show(repo, ref, "published/index.json")
        measured = published_versions(index_json)
        partial, provisional = published_marks(index_json)
        at_pin = sorted(s for s, v in measured.items() if v == pin)
        if pin is not None and not at_pin:
            lines.insert(0, f"main pins bngsim {pin}, but no published suite measured it. "
                            f"Next: `tools/release_run.py launch {pin}` (docs/release_run.md)")
            code = RUN_WAITING
        else:
            behind = sorted(s for s, v in measured.items() if v != pin)
            lines.insert(0, f"nothing to do: main pins bngsim {pin}, the newest release on "
                            f"PyPI ({found[-1]})" if pin == found[-1] else
                         f"nothing to do: main pins bngsim {pin}; PyPI's newest is {found[-1]}")
            if behind:
                lines.append(f"not published at {pin}: {', '.join(behind)}")
            if partial:
                lines.append(f"partial (jobs pending; publish again when they finish): "
                             f"{', '.join(partial)}")
            for version, why in provisional.items():
                lines.append(f"bngsim {version}'s results are provisional: {why}")
            code = NOTHING_TO_DO
    late = [r for r in engines if r["behind"]]
    if late:
        lines.append(f"reference engines behind their newest release: "
                     f"{', '.join(r['engine'] for r in late)} (bump them in pixi.toml / "
                     "src/bench/fetch.py; docs/release_run.md)")
        if code == NOTHING_TO_DO:
            code = ENGINES_BEHIND
    lines += engine_lines(engines)
    if code != NOTHING_TO_DO or not args.quiet:
        for ln in lines:
            say(ln)
    return code


# --------------------------------------------------------------------------- #
# bump
# --------------------------------------------------------------------------- #
def lock_changes(old: str, new: str) -> list[str]:
    """The package files pixi.lock gains and loses, by file name: ``+ name`` / ``- name``."""
    def files(text: str) -> set[str]:
        return {m.group(1).rsplit("/", 1)[-1]
                for m in re.finditer(r"^\s*- (?:pypi|conda): (\S+)$", text, re.M)}
    a, b = files(old), files(new)
    return [f"- {n}" for n in sorted(a - b)] + [f"+ {n}" for n in sorted(b - a)]


def mentions(root: Path, text: str) -> list[str]:
    """Tracked files outside the generated ones that still name ``text`` (the old pin),
    as ``path:line``, for the bump's reviewer."""
    done = SHELL.run(["git", "-C", str(root), "grep", "-n", "-F", "-e", text, "--",
                      ".", ":!pixi.lock", ":!published", ":!src/bench/_vendor", ":!tests"],
                     env=clean_env(), check=False)
    return [ln.split(":", 2)[0] + ":" + ln.split(":", 2)[1] for ln in done.out.splitlines()
            if ln.count(":") >= 2]


def _bump_script(partition: str) -> str:
    return "\n".join([
        "set -uo pipefail",
        f"S={STATE}",
        "pixi --version > $S/pixi-version.txt",
        'echo "== pixi lock"; pixi lock || exit 3',
        'echo "== pixi install"; pixi install --locked || exit 4',
        'echo "== fetch-bionetgen"; pixi run --frozen bench fetch-bionetgen || exit 5',
        f'echo "== doctor ({partition})"',
        f"pixi run --frozen bench doctor > $S/doctor-{partition}.txt 2>&1",
        'echo "== unit tests"',
        "pixi run --frozen test > $S/tests.txt 2>&1; echo $? > $S/tests.rc",
        'echo "== published index"',
        "pixi run --frozen bench publish --index > $S/publish-index.txt 2>&1 || "
        "pixi run --frozen bench publish --index --offline >> $S/publish-index.txt 2>&1",
        "exit 0", ""])


def timing_doctor_file(cpart: str, tpart: str) -> str:
    """Where bump keeps doctor's output on a timing node: ``doctor-<partition>.txt``,
    unless the correctness doctor already writes that name (one partition for both)."""
    return f"doctor-{tpart}.txt" if tpart != cpart else f"doctor-{tpart}-timing.txt"


def cmd_bump(args: argparse.Namespace, releases=None) -> int:
    version = _version(args.version)
    repo = Path(args.repo).resolve()
    configs = configs_in(Path(args.configs or repo).resolve())
    ccfg, tcfg = load_yaml(configs[CORRECTNESS_CONFIG]), load_yaml(configs[TIMING_CONFIG])
    if not args.no_fetch:
        git(repo, "fetch", "--quiet", args.remote)
    base = args.base or f"{args.remote}/main"
    old_toml = git_show(repo, base, "pixi.toml") or ""
    pin = pinned_bngsim(old_toml)
    if pin == version:
        say(f"{base} already pins bngsim {version}: nothing to bump")
        return 0
    if pin is not None and release_key(version) <= release_key(pin):
        raise DriverError(f"{version} is not newer than the pin, {pin}")
    skipped = json.loads(git_show(repo, base, "published/skipped-releases.json") or "{}")
    if version in skipped:
        raise DriverError(f"bngsim {version} is skipped on purpose: {skipped[version]}")
    found = releases if releases is not None else pypi_releases()
    if version not in found:
        raise DriverError(f"bngsim {version} is not a final release on PyPI yet "
                          f"(newest: {found[-1] if found else 'none'})")

    home = runs_home(args)
    wt, branch = home / f"bump-bngsim-{version}", f"bump-bngsim-{version}"
    if wt.exists():
        raise DriverError(f"{wt} exists: finish or remove that bump first")
    git(repo, "worktree", "add", "--quiet", "-b", branch, str(wt), base)
    (wt / ".cache").symlink_to((repo / ".cache").resolve())
    state = wt / STATE
    (state / "logs").mkdir(parents=True, exist_ok=True)
    old_lock = (wt / "pixi.lock").read_text(encoding="utf-8")
    (wt / "pixi.toml").write_text(set_pin(old_toml, version), encoding="utf-8")
    say(f"pinned bngsim {version} in {wt / 'pixi.toml'} (was {pin})")

    vendored = None
    if not args.no_vendor:
        done = SHELL.run([sys.executable, "tools/vendor_parity_core.py", "--ref", f"v{version}"],
                         cwd=wt, env=clean_env(), log=state / "logs" / "vendor.txt", check=False)
        if done.returncode != 0:
            raise DriverError(f"could not vendor parity_core at v{version} (see "
                              f"{state / 'logs/vendor.txt'}); is the tag on lanl/bngsim? "
                              f"`git worktree remove {wt}`, then retry, or bump with --no-vendor")
        vendored = json.loads((wt / "src/bench/_vendor/VENDOR.json").read_text(encoding="utf-8"))
        say(f"re-vendored parity_core at v{version} ({vendored.get('commit', '')[:12]})")

    # Lock, install, doctor and the unit tests on a correctness node; doctor again on a
    # timing node. The outputs stay in the bump worktree's release-run/ (git-ignored).
    script = state / "bump-node.sh"
    script.write_text(_bump_script(ccfg.get("partition") or "correctness"), encoding="utf-8")
    SHELL.run(on_node(["bash", str(script)], wt, ccfg, INSTALL_MINUTES), cwd=wt,
              env=clean_env(), log=state / "logs" / "bump-node.txt", check=False)
    doctor = ["pixi", "run", "--frozen", "bench", "doctor"]
    cpart = ccfg.get("partition") or "correctness"
    tpart = tcfg.get("partition") or "timing"
    tfile = state / timing_doctor_file(cpart, tpart)
    if args.no_timing_doctor:
        tfile.write_text("not run (--no-timing-doctor)\n", encoding="utf-8")
    else:
        tdoc = SHELL.run(on_node(doctor, wt, tcfg, DOCTOR_MINUTES), cwd=wt, env=clean_env(),
                         check=False)
        tfile.write_text(tdoc.out + tdoc.err, encoding="utf-8")

    new_lock = (wt / "pixi.lock").read_text(encoding="utf-8")
    changes = lock_changes(old_lock, new_lock)
    ready = {}
    for part, p in ((cpart, state / f"doctor-{cpart}.txt"), (tpart, tfile)):
        text = p.read_text(encoding="utf-8") if p.exists() else ""
        key = part if part not in ready else f"{part} (timing)"
        ready[key] = ("READY" if re.search(r"^READY$", text, re.M) else
                      text.strip() if text.startswith("not run") else "NOT READY")
    rc_file = state / "tests.rc"
    tests_rc = rc_file.read_text().strip() if rc_file.exists() else "not run"
    tests_tail = ((state / "tests.txt").read_text(encoding="utf-8").strip().splitlines()[-1:]
                  if (state / "tests.txt").exists() else ["not run"])
    if new_lock == old_lock:
        raise DriverError(f"pixi lock did not change pixi.lock; see {state / 'logs/bump-node.txt'}")

    others = [c for c in changes if not re.search(r"[-+] bngsim-", c)]
    pixi_v = (state / "pixi-version.txt").read_text().strip() if (
        state / "pixi-version.txt").exists() else "pixi"
    body = [f"Bump the pinned build under test from {pin} to {version} and regenerate the",
            f"lock with `pixi lock` ({pixi_v}). " + (
                "Only bngsim's entries change." if not others else
                f"Besides bngsim, {len(others)} package files change: "
                + ", ".join(others[:8]) + (" ..." if len(others) > 8 else "") + "."), ""]
    paths = ["pixi.toml", "pixi.lock"]
    if vendored is not None:
        changed = git(wt, "status", "--porcelain", "--", "src/bench/_vendor").splitlines()
        names = sorted({Path(ln[3:]).name for ln in changed} - {"VENDOR.json"})
        body += [f"Re-vendor the parity comparison core at the release tag v{version} (commit",
                 f"{vendored.get('commit', '')[:12]}). " + (
                     "No copied file differs." if not names else
                     "Copied files that differ: " + ", ".join(names) + "."), ""]
        paths.append("src/bench/_vendor")
    body += [f"bench doctor: {', '.join(f'{v} on a {k} node' for k, v in ready.items())}.",
             f"Unit tests: {tests_tail[0] if tests_tail else '?'} (exit {tests_rc})."]
    git(wt, "add", "--", *paths)
    staged = git(wt, "diff", "--cached", "--stat")
    say(staged)
    _commit(wt, f"Move to bngsim {version}", body)
    git(wt, "add", "--", "published")
    if git(wt, "diff", "--cached", "--name-only"):
        _commit(wt, f"Record bngsim {version} as the newest release in the published index", [
            "Regenerate published/README.md and index.json with bench publish --index, so",
            f"the index records the PyPI lookup that finds {version}. Every snapshot now also",
            f"gives bngsim {version} as a reason it is out of date, until the release run",
            "publishes it (docs/release_run.md)."])
    review = mentions(wt, pin) if pin else []
    pr = state / "PR.md"
    pr.write_text("\n".join([
        f"Move the build under test to bngsim {version}.", "", *body, "",
        "After merge: `tools/release_run.py launch " + version + "` (docs/release_run.md).",
        *(["", f"Still naming {pin} (review; change those that describe the pin):",
           *[f"- {r}" for r in review]] if review else []), ""]), encoding="utf-8")
    say("")
    say(f"bump-bngsim-{version} committed in {wt}. Review, then:")
    say(f"  git -C {wt} push -u origin {branch}")
    say(f"  gh pr create --repo {PR_REPO} --base main --head {branch} "
        f"--title 'Move to bngsim {version}' --body-file {pr}")
    bad = ([f"doctor on {k}" for k, v in ready.items() if v == "NOT READY"]
           + (["tests"] if tests_rc != "0" else []))
    if bad:
        say(f"WARNING: not clean: {', '.join(bad)}; see {state}")
        return 1
    return 0


def _commit(wt: Path, subject: str, body: list[str]) -> None:
    msg = subject + "\n\n" + "\n".join(body).strip() + "\n"
    SHELL.run(["git", "-C", str(wt), "commit", "--quiet", "-F", "-"], env=clean_env(), input=msg)


# --------------------------------------------------------------------------- #
# Submitting the arrays
# --------------------------------------------------------------------------- #
def history_dirs(args: argparse.Namespace, own_results: Path, repo: Path) -> list[Path]:
    """Where earlier wall times are read (``--history``; by default every run's results
    in the runs home, this run's own too, and the checkout's)."""
    if getattr(args, "history", None):
        dirs = [Path(h).expanduser().resolve() for h in args.history]
    else:
        home = runs_home(args)
        dirs = sorted(home.glob("run-bngsim-*/results")) + [own_results, repo / "results"]
    seen: list[Path] = []
    for d in dirs:
        if d.resolve() not in seen:
            seen.append(d.resolve())
    return seen


def measured_seconds(dirs: list[Path]) -> dict[str, dict[str, Any]]:
    """Each job's newest measured wall time in the result records under ``dirs``, of any
    bngsim version (a record's job id names the job, not the build): ``{job id:
    {seconds, started, record}}``. Synthetic records (``estimate --assume-pass``) and
    records without a wall time are left out."""
    best: dict[str, dict[str, Any]] = {}
    for d in dirs:
        if not d.is_dir():
            continue
        for kind in ("correctness", "timing"):
            for path in d.rglob(f"{kind}.json"):
                try:
                    rec = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    continue
                if not isinstance(rec, dict):
                    continue
                jid, wall = rec.get("job_id"), rec.get("wall_seconds")
                if (not isinstance(jid, str) or rec.get("synthetic") or isinstance(wall, bool)
                        or not isinstance(wall, (int, float)) or wall <= 0):
                    continue
                when = rec.get("started") or dt.datetime.fromtimestamp(
                    path.stat().st_mtime, dt.UTC).isoformat()
                if jid not in best or str(when) > str(best[jid]["started"]):
                    best[jid] = {"seconds": float(wall), "started": str(when),
                                 "record": str(path)}
    return best


def planning_estimates(measured: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """What ``bench submit --estimates`` reads: each measured job at HISTORY_FACTOR times
    its newest wall time (bench plans the larger of that and its spec's estimate)."""
    return {jid: {"seconds": round(HISTORY_FACTOR * m["seconds"], 1),
                  "measured_seconds": round(m["seconds"], 1), "started": m["started"],
                  "record": m["record"]} for jid, m in sorted(measured.items())}


def _bench_reads_estimates(root: Path) -> bool:
    """Whether the harness at ``root`` has ``bench submit --estimates`` (a run frozen at a
    commit from before it does not)."""
    try:
        return '"--estimates"' in (root / "src" / "bench" / "cli.py").read_text(encoding="utf-8")
    except OSError:
        return False


def estimates_file(run: "Run", role: str, kind: str) -> Path | None:
    """This round's planning estimates for ``kind`` (release-run/estimates-<role>-rN.json),
    from the run's history directories; None when there is none to give, or the run's
    harness cannot read them."""
    if not _bench_reads_estimates(run.path):
        return None
    dirs = [Path(d) for d in run.manifest.get("history") or []]
    est = {j: e for j, e in planning_estimates(measured_seconds(dirs)).items()
           if j.endswith("/" + kind)}
    if not est:
        return None
    path = run.state / f"estimates-{role}-r{run.round}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(est, indent=1) + "\n", encoding="utf-8")
    return path


# sacct states of a job that has not ended.
ACTIVE_STATES = {"PENDING", "RUNNING", "REQUEUED", "REQUEUE_HOLD", "REQUEUE_FED", "SUSPENDED",
                 "CONFIGURING", "COMPLETING", "RESIZING", "SIGNALING", "STAGE_OUT", "STOPPED"}


def active_submissions(run: "Run") -> list[str]:
    """The run's Slurm jobs (any round) with a task that has not ended, by sacct."""
    ids = [e["job_id"] for e in run.manifest.get("submissions") or [] if e.get("job_id")]
    active = set()
    for r in _slurm_states(ids):
        if r["state"].split()[0] in ACTIVE_STATES:
            active.add(r["id"].split("_", 1)[0].split(".", 1)[0])
    return [i for i in ids if i in active]


def ran_before(run: "Run", role: str) -> dict[str, str]:
    """The jobs an earlier round of this run submitted for ``role`` (or its long config)
    in an array that has ended, by job id, each with what happened (cut at the
    deadline, as the array log says, or only listed): a job among them with no current
    result goes to the long config. An array still pending or running is left out: its
    jobs may yet store their results."""
    out: dict[str, str] = {}
    active = set(active_submissions(run))
    for e in run.manifest.get("submissions") or []:
        if (e.get("role") not in (role, f"{role}-long") or not e.get("job_id")
                or e["job_id"] in active or not e.get("dir")
                or int(e.get("round") or 1) >= run.round):
            continue
        d = Path(e["dir"]) if Path(e["dir"]).is_absolute() else run.path / e["dir"]
        for t in sorted((d / "tasks").glob("*.txt")):
            for ln in t.read_text(encoding="utf-8").splitlines():
                if ln.strip():
                    out.setdefault(ln.strip().split("#", 1)[0],
                                   f"ran in round {e.get('round', 1)} ({e['role']}, job "
                                   f"{e['job_id']}) and left no result")
        for log in sorted((d / "logs").glob("*.out")):
            for ln in log.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.search(r"\] CUT (?:\(deadline\) )?(\S+)", ln)
                if m:
                    out[m.group(1).split("#", 1)[0]] = (
                        f"cut at the deadline in round {e.get('round', 1)} ({e['role']}, job "
                        f"{e['job_id']})")
    return out


def parse_submit(text: str) -> dict[str, Any]:
    """What `bench submit` printed: the submission directory it wrote, the Slurm job id,
    and how many timing jobs it left waiting."""
    out: dict[str, Any] = {"directory": None, "job_id": None, "waiting": 0, "too_long": 0}
    for ln in text.splitlines():
        if m := re.match(r"^wrote (\S+)$", ln):
            out["directory"] = m.group(1)
        elif m := re.match(r"^submitted Slurm job (\S+);", ln):
            out["job_id"] = m.group(1)
        elif m := re.match(r"^not submitted: (\d+) timing jobs", ln):
            out["waiting"] = int(m.group(1))
        elif m := re.match(r"^nothing to run: .*\((\d+) too long for one allocation", ln):
            out["too_long"] = int(m.group(1))
    return out


def _seconds(limit: str) -> int:
    m = re.fullmatch(r"(?:(\d+)-)?(\d+)(?::(\d+))?(?::(\d+))?", limit.strip())
    if not m:
        raise DriverError(f"not a Slurm time limit: {limit!r}")
    d, a, b, c = m.groups()
    if d is not None:
        return int(d) * 86400 + int(a) * 3600 + int(b or 0) * 60 + int(c or 0)
    if c is not None:
        return int(a) * 3600 + int(b) * 60 + int(c)
    return int(a) * 60 + int(b or 0)


def summarize_plan(sub_dir: Path) -> dict[str, Any]:
    plan = json.loads((sub_dir / "plan.json").read_text(encoding="utf-8"))
    cfg = plan.get("config") or {}
    est = [t["est_seconds"] for t in plan["tasks"]]
    listed = [tid for t in plan["tasks"] for tid in t["jobs"]]
    return {"tasks": len(est), "jobs": len({tid.split("#", 1)[0] for tid in listed}),
            "entries": len(listed),
            "est_node_hours": round(sum(est) / 3600, 2),
            "alloc_node_hours": round(len(est) * _seconds(cfg.get("time_limit", "0")) / 3600, 2),
            "longest_task_hours": round(max(est) / 3600, 2) if est else 0.0,
            "partition": cfg.get("partition"), "qos": cfg.get("qos"),
            "time_limit": cfg.get("time_limit"), "long": plan.get("long") or [],
            "waiting": len(plan.get("waiting") or [])}


def test_only(script: Path, extra: list[str] | None = None) -> str:
    """sbatch's verdict on ``script`` without submitting it: its first line of output
    (``Job N to start at ...``), or the error, and the options it was given."""
    done = SHELL.run(["sbatch", "--test-only", *(extra or []), str(script)], env=clean_env(),
                     check=False)
    text = (done.err + done.out).strip().splitlines()
    first = (text[0] if text else "") + (f" [{' '.join(extra)}]" if extra else "")
    return ("accepted: " if done.returncode == 0 else f"REFUSED ({done.returncode}): ") + first


def _submit(run: Run, *, kind: str, role: str, config: Path, patterns: list[str],
            estimates: Path | None = None) -> dict:
    out = run.path / "slurm" / role
    argv = ["submit", "--kind", kind, "--skip-long", "--config", str(config), "--out", str(out),
            *(["--estimates", str(estimates)] if estimates else []), *patterns]
    if run.dry:
        argv.insert(1, "--dry-run")
    done = run.run_bench(argv, log=f"submit-{role}-r{run.round}.txt")
    got = parse_submit(done.out)
    entry: dict[str, Any] = {"role": role, "round": run.round, "kind": kind,
                             "config": config.name, "submitted": now(),
                             "job_id": got["job_id"], "waiting": got["waiting"]}
    if got["directory"] is None:
        entry["nothing"] = True
        return entry
    sub_dir = Path(got["directory"])
    entry["dir"] = str(sub_dir.relative_to(run.path)) if sub_dir.is_relative_to(run.path) \
        else str(sub_dir)
    entry.update(summarize_plan(sub_dir))
    if run.dry:
        entry["job_id"] = None
        if run.test_only:
            entry["test_only"] = test_only(sub_dir / "submit.sbatch")
    return entry


def submit_phase(run: Run, *, kind: str, role: str, config: Path, long_config: Path | None,
                 patterns: list[str]) -> list[dict]:
    """Submit one kind of job: one array on ``config``, and the units too long for it in
    a second array on ``long_config`` (a job split into parts goes there whole, so no
    part of it runs twice). Units too long for both are recorded in ``cannot_fit``.

    Every job is planned at its spec's estimate or at HISTORY_FACTOR times the newest
    wall time measured for it (``estimates_file``), whichever is more, so a job that
    took longer than its estimate before is planned as long. On a resumed round, a job
    an earlier round ran that still has no current result (cut at the deadline, or its
    task ended without it) goes to ``long_config`` too, whatever its estimate. Each
    submission is in the manifest (saved) as soon as it is made."""
    est = estimates_file(run, role, kind)
    plan_out = run.path / "slurm" / "plan" / role
    done = run.run_bench(["submit", "--kind", kind, "--dry-run", "--skip-long", "--config",
                          str(config), "--out", str(plan_out),
                          *(["--estimates", str(est)] if est else []), *patterns],
                         log=f"plan-{role}-r{run.round}.txt")
    got = parse_submit(done.out)
    entries: list[dict] = []

    def add(e: dict) -> None:
        entries.append(e)
        run.manifest.setdefault("submissions", []).append(e)
        run.save()
        what = "nothing to run" if e.get("nothing") else (
            f"{e['jobs']} jobs ({e['entries']} task entries) in {e['tasks']} tasks, "
            f"est {e['est_node_hours']} node-h "
            f"({e['partition']}, qos {e['qos']}), job {e['job_id'] or 'not submitted'}")
        run.event(f"{e['role']} (round {run.round}): {what}")

    def cannot_fit(units: list, limit: Path) -> None:
        run.manifest.setdefault("cannot_fit", []).append(
            {"role": role, "round": run.round, "units": units,
             "why": f"longer than one allocation of {limit.name}"})

    if got["directory"] is None:
        # Nothing fits the normal config. Whatever is too long for it is all that is left.
        if got["too_long"] and long_config is not None:
            e = _submit(run, kind=kind, role=f"{role}-long", config=long_config,
                        patterns=patterns, estimates=est)
            add(e)
            if e.get("long"):
                cannot_fit(e["long"], long_config)
        else:
            if got["too_long"]:
                cannot_fit([[f"{got['too_long']} units (bench submit --dry-run lists them)"]],
                           config)
            add({"role": role, "round": run.round, "kind": kind, "config": config.name,
                 "nothing": True, "waiting": got["waiting"], "submitted": now()})
        return entries
    plan = json.loads((Path(got["directory"]) / "plan.json").read_text(encoding="utf-8"))
    raised = plan.get("estimates") or {}
    if raised:
        run.event(f"{role} (round {run.round}): {len(raised)} jobs planned at "
                  f"{HISTORY_FACTOR:g} x an earlier run's wall time, more than their estimate")
    long_units = plan.get("long") or []
    long_ids = sorted({t.split("#", 1)[0] for u in long_units for t in u})
    planned = sorted({t.split("#", 1)[0] for task in plan["tasks"] for t in task["jobs"]})
    again = ran_before(run, role) if run.round > 1 and long_config is not None else {}
    forced = [j for j in planned if j in again]
    if forced:
        long_ids = sorted(set(long_ids) | set(forced))
        run.manifest.setdefault("sent_long", []).extend(
            {"role": role, "round": run.round, "job": j, "why": again[j]} for j in forced)
        run.event(f"{role} (round {run.round}): {len(forced)} jobs an earlier round ran without "
                  f"a result go to {long_config.name}: " + "; ".join(
                      f"{j} ({again[j]})" for j in forced))
    normal = patterns if not long_ids else [j for j in planned if j not in set(long_ids)]
    if normal:
        add(_submit(run, kind=kind, role=role, config=config, patterns=normal, estimates=est))
    if long_ids and long_config is not None:
        e = _submit(run, kind=kind, role=f"{role}-long", config=long_config, patterns=long_ids,
                    estimates=est)
        add(e)
        if e.get("long"):
            cannot_fit(e["long"], long_config)
    elif long_units:
        cannot_fit(long_units, config)
    return entries


def job_script(path: Path, *, name: str, cfg: dict[str, Any], time_limit: str, log: Path,
               lines: list[str], mail: str | None, what: str,
               mail_user: str | None = None) -> Path:
    """A small sbatch script (the chain or collect job) on ``cfg``'s nodes."""
    sb = [f"--job-name={name}", f"--time={time_limit}", "--nodes=1", "--ntasks=1",
          "--cpus-per-task=4", f"--output={log}"]
    for key in ("partition", "account", "qos", "constraint"):
        if cfg.get(key):
            sb.append(f"--{key}={cfg[key]}")
    if mail:
        sb.append(f"--mail-type={mail}")
        if mail_user:
            sb.append(f"--mail-user={mail_user}")
    body = ["#!/bin/bash", *(f"#SBATCH {x}" for x in sb), f"# {what}",
            f"# Written by tools/release_run.py at {now()}.", "set -euo pipefail",
            *[str(x) for x in cfg.get("setup") or []], *lines, ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(body), encoding="utf-8")
    return path


def sbatch(run: Run, script: Path, depends: list[str], role: str) -> dict[str, Any]:
    """Submit (or, dry, only check) a chain or collect job, after ``depends``."""
    dep = [f"--dependency=afterany:{':'.join(depends)}"] if depends else []
    entry: dict[str, Any] = {"role": role, "round": run.round, "script": str(
        script.relative_to(run.path)), "dependency": dep[0].split("=", 1)[1] if dep else None,
        "submitted": now(), "job_id": None}
    if run.dry:
        if run.test_only:
            # A dry run has no arrays to depend on; this allocation stands in for them.
            stand_in = os.environ.get("SLURM_JOB_ID")
            entry["test_only"] = test_only(script, [f"--dependency=afterany:{stand_in}"]
                                           if depends and stand_in else [])
    else:
        done = SHELL.run(["sbatch", "--parsable", *dep, str(script)], env=clean_env())
        m = re.match(r"^(\d+)", done.out.strip())
        if not m:
            raise DriverError(f"could not read a job id from sbatch: {done.out!r}")
        entry["job_id"] = m.group(1)
    run.manifest.setdefault("submissions", []).append(entry)
    run.event(f"{role} (round {run.round}): job {entry['job_id'] or 'not submitted'}"
              + (f", after {entry['dependency']}" if dep else ""))
    return entry


def _ids(run: Run, roles: tuple[str, ...], round_: int | None = None) -> list[str]:
    """The Slurm job ids of ``roles``' submissions (of round ``round_``); in a dry run,
    ``DRY`` for each that would have been submitted."""
    out = []
    for e in run.manifest.get("submissions") or []:
        if e["role"] not in roles or (round_ is not None and e.get("round") != round_):
            continue
        if e.get("job_id"):
            out.append(e["job_id"])
        elif run.dry and e.get("dir"):
            out.append("DRY")
    return out


def _driver(run: Run, *argv: str) -> list[str]:
    cmd = [*run.python, "tools/release_run.py", *argv, "--run", str(run.path)]
    if run.results is not None:
        cmd += ["--results", str(run.results)]
    return cmd


# --------------------------------------------------------------------------- #
# launch
# --------------------------------------------------------------------------- #
def cmd_launch(args: argparse.Namespace) -> int:
    version = _version(args.version)
    repo = Path(args.repo).resolve()
    configs = configs_in(Path(args.configs or repo).resolve())
    if not in_allocation() and not args.here:
        return reexec_on_node(args, load_yaml(configs[CORRECTNESS_CONFIG]), INSTALL_MINUTES)
    run = Run(run_path(args, version), dry=args.dry_run, test_only=args.test_only,
              results=Path(args.results).resolve() if args.results else None)
    if (run.path / MANIFEST).exists():
        if not args.resume:
            raise DriverError(f"{run.path / MANIFEST} exists: `launch {version} --resume` submits "
                              "what is left of that run")
        run.load()
        head = git(run.path, "rev-parse", "HEAD")
        if head != run.manifest["commit"]:
            raise DriverError(f"{run.path} is at {head}, not the run's {run.manifest['commit']}")
        kept = (run.manifest.get("timing_pool") or {}).get("constraint")
        if args.timing_pool and args.timing_pool not in (kept, POOL_CONFIGURED):
            raise DriverError(f"the run's timing pool is {kept or 'its timing config'}: every "
                              "timing job of a run runs on one CPU model, so --resume keeps it")
        if not run.dry:
            active = active_submissions(run)
            if active and not args.allow_running:
                raise DriverError(
                    f"jobs of this run are still pending or running ({', '.join(active)}): "
                    "resume once they end (`status` shows them), or give --allow-running to "
                    "submit what has no result yet alongside them (it may then run twice)")
        run.manifest["round"] = run.round + 1
        run.event(f"resume: round {run.round}")
        # A launch that stopped before its environment was ready installs it now.
        ready = run.manifest.get("prepared") or any(
            e.get("job_id") for e in run.manifest.get("submissions") or [])
        _prepare_env(run, args, install=not ready)
        run.manifest["prepared"] = run.manifest.get("prepared") or now()
    else:
        if args.resume:
            raise DriverError(f"no run to resume at {run.path}")
        if not args.no_fetch:
            git(repo, "fetch", "--quiet", args.remote)
        ref = args.commit or f"{args.remote}/main"
        commit = git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}")
        pin = pinned_bngsim(git_show(repo, commit, "pixi.toml") or "")
        if pin != version and not args.any_pin:
            raise DriverError(f"{commit[:12]} pins bngsim {pin}, not {version}: merge the bump "
                              "first (or give --commit)")
        if run.path.exists():
            raise DriverError(f"{run.path} exists but holds no {MANIFEST}; move it away")
        pool = choose_timing_pool(args, configs, runs_home(args))
        git(repo, "worktree", "add", "--quiet", "--detach", str(run.path), commit)
        (run.path / ".cache").symlink_to((repo / ".cache").resolve())
        for name, src in configs.items():
            shutil.copyfile(src, run.path / name)
        run.manifest = {
            "schema": SCHEMA, "version": version, "commit": commit, "worktree": str(run.path),
            "results": str(run.results or run.path / "results"), "created": now(),
            "dry_run": run.dry, "round": 1, "suites": suite_names(run.path),
            "configs": sorted(configs), "bench": args.bench or DEFAULT_BENCH,
            "python": args.python or DEFAULT_PYTHON, "mail": not args.no_mail,
            "mail_user": args.mail_user,
            "history": [str(d) for d in history_dirs(args, run.results or run.path / "results",
                                                     repo)],
            "submissions": [], "cannot_fit": [], "events": []}
        run.state.mkdir(parents=True, exist_ok=True)
        run.save()
        run.event(f"run worktree {run.path} at {commit[:12]} (bngsim {version})")
        apply_timing_pool(run, pool, configs)
        run.save()
        _prepare_env(run, args)
        run.manifest["prepared"] = now()
    run.save()
    try:
        submit_phase(run, kind="correctness", role="correctness",
                     config=run.config(CORRECTNESS_CONFIG),
                     long_config=run.config(CORRECTNESS_LONG_CONFIG), patterns=run.suites)
        _submit_chain(run)
    finally:
        run.save()
    _print_launch(run)
    return 0


def _prepare_env(run: Run, args: argparse.Namespace, *, install: bool = True) -> None:
    """The run worktree's own environment, from its lock (``install``), and the downloads
    every job reads; then bench doctor, which must say READY."""
    part = (os.environ.get("SLURM_JOB_PARTITION")
            or load_yaml(run.config(CORRECTNESS_CONFIG)).get("partition") or "node")
    if not install:
        pass
    elif args.no_install:
        run.event("environment: not installed (--no-install); using " + " ".join(run.bench))
    else:
        SHELL.run(["pixi", "install", "--locked"], cwd=run.path, env=clean_env(),
                  log=run.state / "logs" / "install.txt")
        run.event("environment: pixi install --locked")
    run.run_bench(["fetch-bionetgen"], log="fetch-bionetgen.txt")
    run.run_bench(["fetch-models", *run.suites], log="fetch-models.txt")
    doc = run.run_bench(["doctor"], check=False)
    (run.state / f"doctor-{part}.txt").write_text(doc.out + doc.err, encoding="utf-8")
    ready = bool(re.search(r"^READY$", doc.out, re.M))
    run.event(f"bench doctor on {part}: {'READY' if ready else 'NOT READY'}")
    if not ready and not args.allow_not_ready:
        raise DriverError(f"bench doctor is NOT READY; see {run.state / f'doctor-{part}.txt'}")


def _submit_chain(run: Run) -> None:
    cfg = load_yaml(run.config(CORRECTNESS_CONFIG))
    script = job_script(
        run.state / f"chain-r{run.round}.sbatch", name=f"bngsim-{run.manifest['version']}-chain",
        cfg=cfg, time_limit=CHAIN_TIME, log=run.state / "logs" / "chain-%j.out",
        lines=[f"cd {shlex.quote(str(run.path))}", shlex.join(_driver(run, "chain"))],
        mail="FAIL" if run.manifest.get("mail") else None,
        mail_user=run.manifest.get("mail_user"),
        what="After the correctness arrays: submit the timing arrays, then the collect job.")
    sbatch(run, script, _ids(run, ("correctness", "correctness-long"), run.round), "chain")


def _print_launch(run: Run) -> None:
    say("")
    say(f"run manifest: {run.path / MANIFEST}")
    for c in run.manifest.get("cannot_fit") or []:
        if c.get("round") == run.round:
            say(f"CANNOT FIT ({c['role']}, {c['why']}): " + "; ".join(
                " + ".join(u) for u in c["units"]))
    say(f"status:  tools/release_run.py status {run.manifest['version']} --run {run.path}")


# --------------------------------------------------------------------------- #
# chain and collect (the run's own jobs)
# --------------------------------------------------------------------------- #
def _attach(args: argparse.Namespace) -> Run:
    run = Run(Path(args.run).resolve(), results=Path(args.results).resolve()
              if getattr(args, "results", None) else None).load()
    run.dry = bool(run.manifest.get("dry_run")) or bool(getattr(args, "dry_run", False))
    run.test_only = bool(getattr(args, "test_only", False))
    return run


def cmd_chain(args: argparse.Namespace) -> int:
    """After the correctness arrays: rescore, submit the timing arrays on the timing
    nodes, then the collect job after them. The collect job is submitted even when a
    step before it fails, so the run always ends in a report."""
    run = _attach(args)
    ok = True
    try:
        run.run_bench(["rescore", *run.suites], log=f"rescore-chain-r{run.round}.txt")
        submit_phase(run, kind="timing", role="timing", config=run.config(TIMING_CONFIG),
                     long_config=run.config(TIMING_LONG_CONFIG), patterns=run.suites)
    except Exception as exc:  # noqa: BLE001 - recorded, then the report still runs
        ok = False
        run.event(f"chain: {type(exc).__name__}: {exc}")
    finally:
        cfg = load_yaml(run.config(CORRECTNESS_CONFIG))
        script = job_script(
            run.state / f"collect-r{run.round}.sbatch",
            name=f"bngsim-{run.manifest['version']}-collect", cfg=cfg, time_limit=COLLECT_TIME,
            log=run.state / "logs" / "collect-%j.out",
            lines=[f"cd {shlex.quote(str(run.path))}", shlex.join(_driver(run, "collect"))],
            mail="END,FAIL" if run.manifest.get("mail") else None,
            mail_user=run.manifest.get("mail_user"),
            what="After the timing arrays: rescore, gather and write the run report.")
        sbatch(run, script, _ids(run, ("timing", "timing-long"), run.round), "collect")
        run.save()
    return 0 if ok else 1


def cmd_collect(args: argparse.Namespace) -> int:
    run = _attach(args)
    run.run_bench(["rescore", *run.suites], log=f"rescore-collect-r{run.round}.txt", check=False)
    run.run_bench(["gather", "--reports", str(run.path / "reports")],
                  log=f"gather-r{run.round}.txt", check=False)
    report = write_report(run)
    run.manifest["collected"] = now()
    run.event(f"collect (round {run.round}): report {run.state / 'REPORT.md'}")
    run.save()
    if run.manifest.get("mail") and not run.dry and shutil.which("mail"):
        subject = (f"bngsim {run.manifest['version']} release run: "
                   f"{report['complete']} of {len(report['suites'])} suites complete, "
                   f"{len(report['needs_human'])} disagreements to review")
        with open(run.state / "REPORT.md", encoding="utf-8") as f:
            subprocess.run(["mail", "-s", subject,
                            run.manifest.get("mail_user") or os.environ.get("USER", "")], stdin=f,
                           check=False)
    say((run.state / "REPORT.md").read_text(encoding="utf-8"))
    return 0


# --------------------------------------------------------------------------- #
# The run report (imports the harness: run in the environment)
# --------------------------------------------------------------------------- #
def _harness(run_root: Path):
    src = str(run_root / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    from bench import attribution, jobs, publish, results, slurm, specs, summary

    return attribution, jobs, publish, results, slurm, specs, summary


def suite_states(run: Run) -> dict[str, Any]:
    """Each suite's jobs by state (``bench plan``'s states, timing judged on the timing
    config's node type), whether it is complete, and its jobs without a current result."""
    attribution, jobs_mod, publish, results, slurm, specs, _ = _harness(run.path)
    problems = specs.load_all(run.path / "problems")
    all_jobs = jobs_mod.jobs_for(problems)
    by_id = {j.id: j for j in all_jobs}
    fps = results.fingerprints_now()
    tcfg = run.config(TIMING_CONFIG)
    if tcfg is not None:
        nt = slurm.load_config(tcfg).node_type
        if nt:
            fps = {**fps, jobs_mod.TIMING: {**fps[jobs_mod.TIMING], "node_type": nt}}
    res = run.results or run.path / "results"
    notes = attribution.beside(run.path / "problems")
    members = specs.suite_members(problems)
    out: dict[str, Any] = {}
    for suite in run.suites:
        cap = specs.SUITES[suite][0]
        ids = {p.id: p for p in members.get(suite, [])}
        sj = [j for j in all_jobs if j.problem in ids and j.capability == cap]
        counts: dict[str, int] = {}
        open_jobs = []
        for j in sj:
            st = results.status(j, res, fps, by_id, attributions=notes)
            state = st.state
            if j.kind == jobs_mod.TIMING and state in ("missing", "stale"):
                req = by_id[j.requires]
                if publish.attributed_diff(suite, ids[j.problem], results.read_result(res, req),
                                           req.setting, notes):
                    state = "withheld"  # publish withholds it, saying so
            counts[state] = counts.get(state, 0) + 1
            if state not in ("fresh", "blocked", "withheld"):
                open_jobs.append({"job": j.id, "state": state, "reason": st.reason})
        out[suite] = {"jobs": len(sj), "states": counts, "complete": not open_jobs,
                      "open": open_jobs}
    return out


def _known_failures(published: Path) -> set[tuple]:
    try:
        led = json.loads((published / "reference-failures.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return {(e.get("suite"), e.get("problem"), e.get("engine"), e.get("kind"))
            for e in (led.get("published") or []) + (led.get("screening") or [])}


def _slurm_states(ids: list[str]) -> list[dict[str, str]]:
    """sacct's record of every task of the jobs ``ids``: id, state, exit code, elapsed."""
    if not ids:
        return []
    done = SHELL.run(["sacct", "-X", "-n", "-P", "--format=JobID,JobName,State,ExitCode,Elapsed",
                      "-j", ",".join(ids)], env=clean_env(), check=False)
    rows = []
    for ln in done.out.splitlines():
        parts = ln.split("|")
        if len(parts) >= 5:
            rows.append(dict(zip(("id", "name", "state", "exit", "elapsed"), parts)))
    return rows


def _log_findings(run: Run) -> list[str]:
    """The lines of the arrays' logs that say a job left no result, or a task died."""
    out = []
    for log in sorted((run.path / "slurm").glob("*/*/logs/*.out")):
        if "/plan/" in log.as_posix():
            continue
        for ln in log.read_text(encoding="utf-8", errors="replace").splitlines():
            if LOG_MARKERS.search(ln):
                out.append(f"{log.relative_to(run.path)}: {ln.strip()[:300]}")
    return out


def build_report(run: Run) -> dict[str, Any]:
    attribution, jobs_mod, publish, results, slurm, specs, summary = _harness(run.path)
    problems = specs.load_all(run.path / "problems")
    all_jobs = jobs_mod.jobs_for(problems)
    members = specs.suite_members(problems)
    res = run.results or run.path / "results"
    notes = attribution.beside(run.path / "problems")
    known = _known_failures(run.path / "published")
    states = suite_states(run)
    rep: dict[str, Any] = {"version": run.manifest.get("version"),
                           "commit": run.manifest.get("commit"), "generated": now(),
                           "results": str(res), "suites": {}, "needs_human": [],
                           "bngsim_wrong": [], "bngsim_declines": [], "new_reference_failures": [],
                           "timeouts": [], "slurm": [], "logs": []}
    for suite in run.suites:
        cap = specs.SUITES[suite][0]
        by_problem = {p.id: p for p in members.get(suite, [])}
        tally = {"jobs": 0, "correct": 0, "wrong": 0, "declines": 0, "not_judged": 0,
                 "no_result": 0}
        for j in all_jobs:
            if j.problem not in by_problem or j.capability != cap or j.kind != jobs_mod.CORRECTNESS:
                continue
            p = by_problem[j.problem]
            where = f"{suite} #{p.suites[suite]} {p.id} ({j.setting})"
            tally["jobs"] += 1
            rec = results.read_result(res, j)
            not_current = any(o["job"] == j.id for o in states[suite]["open"])
            if rec is None or not_current:
                tally["no_result"] += 1
                continue
            rows = publish.correctness_rows(suite, p, rec, j.setting, notes)
            word, how = summary.bngsim_result(rows, [cap])
            tally[word if word != summary.NOT_JUDGED else "not_judged"] += 1
            path = str(results.result_path(res, j))
            if rec.get("outcome") == "TIMEOUT" or any(r.get("status") == "timeout" for r in rows):
                rep["timeouts"].append({"where": where, "job": j.id, "outcome": rec.get("outcome"),
                                        "engines": [r["engine"] for r in rows
                                                    if r.get("status") == "timeout"]})
            if word == summary.WRONG and how == "DIFF":
                standing = [r for r in rows if summary._standing(r)]
                rep["needs_human"].append({
                    "where": where, "job": j.id, "record": path,
                    "diffs": [summary._diff_detail(r) for r in standing] or [
                        "BNGsim's own checks (no reference row stands; see the record)"]})
            elif word == summary.WRONG:
                rep["bngsim_wrong"].append({"where": where, "job": j.id, "outcome": how,
                                            "error": summary.one_line(
                                                str(rec.get("error") or rec.get("bngsim_error")
                                                    or ""))})
            elif word == summary.DECLINES:
                rep["bngsim_declines"].append({"where": where, "job": j.id,
                                               "error": summary.one_line(
                                                   str(rec.get("bngsim_error") or rec.get("error")
                                                       or ""))})
            for f in summary.collapse(summary.reference_failures(rows)):
                key = (suite, p.id, attribution.family(f["engine"]), f["kind"])
                if key not in known:
                    rep["new_reference_failures"].append({
                        "where": where, "engine": f["engine"],
                        "version": f.get("engine_version"), "kind": f["kind"],
                        "symptom": f.get("symptom"), "record": path})
        rep["suites"][suite] = {**states[suite], "bngsim": tally}
    rep["complete"] = sum(1 for s in rep["suites"].values() if s["complete"])
    ids = [e["job_id"] for e in run.manifest.get("submissions") or [] if e.get("job_id")]
    rep["slurm"] = [r for r in _slurm_states(ids) if r["state"] not in ("COMPLETED", "PENDING",
                                                                        "RUNNING")]
    rep["logs"] = _log_findings(run)
    rep["cannot_fit"] = run.manifest.get("cannot_fit") or []
    return rep


def report_markdown(rep: dict[str, Any]) -> str:
    v = rep["version"]
    L = [f"# bngsim {v} release run", "",
         f"Commit {str(rep['commit'])[:12]}, results in `{rep['results']}`, report written "
         f"{rep['generated']}.", "",
         "## Suites", "",
         "| suite | jobs | complete | BNGsim correct | wrong | declines | not judged | "
         "no result | open jobs |", "|---|---:|---|---:|---:|---:|---:|---:|---|"]
    for name, s in rep["suites"].items():
        t = s["bngsim"]
        open_states = ", ".join(f"{k} {n}" for k, n in sorted(s["states"].items())
                                if k not in ("fresh", "blocked", "withheld"))
        L.append(f"| {name} | {s['jobs']} | {'yes' if s['complete'] else '**no**'} | "
                 f"{t['correct']} of {t['jobs']} | {t['wrong']} | {t['declines']} | "
                 f"{t['not_judged']} | {t['no_result']} | {open_states or '-'} |")
    L += ["", f"{rep['complete']} of {len(rep['suites'])} suites complete: "
          f"`tools/release_run.py publish {v}` publishes those."]

    def section(title: str, items: list, fmt) -> None:
        L.extend(["", f"## {title} ({len(items)})", ""])
        L.extend([fmt(x) for x in items] or ["None."])

    section("Disagreements that stand: a human needs to look", rep["needs_human"],
            lambda x: f"- {x['where']}: " + "; ".join(x["diffs"]) + f" (`{x['record']}`)")
    if rep["needs_human"]:
        L += ["", "For each: get BNGsim-independent evidence (docs/DESIGN.md section 4.1), then "
              "attribute it in published/attributions.yaml or file it against lanl/bngsim."]
    section("BNGsim wrong otherwise (error, timeout)", rep["bngsim_wrong"],
            lambda x: f"- {x['where']}: {x['outcome']} {x['error']}".rstrip())
    section("BNGsim declines", rep["bngsim_declines"],
            lambda x: f"- {x['where']}: {x['error'] or 'unsupported'}")
    section("New reference failures (not in published/reference-failures.json)",
            rep["new_reference_failures"],
            lambda x: f"- {x['where']}: {x['engine']} {x['version'] or ''} {x['kind']}: "
                      f"{x['symptom']} (`{x['record']}`)")
    section("Timed out (a job's own budget)", rep["timeouts"],
            lambda x: f"- {x['where']}: {x['outcome']}" + (
                f"; reference timeouts: {', '.join(x['engines'])}" if x["engines"] else ""))
    section("Slurm tasks that did not complete", rep["slurm"],
            lambda x: f"- {x['id']} {x['name']}: {x['state']} (exit {x['exit']}, {x['elapsed']})")
    section("Jobs that left no result, from the array logs", rep["logs"], lambda x: f"- {x}")
    section("Units that cannot fit any allocation (not submitted)", rep["cannot_fit"],
            lambda x: f"- {x['role']}: " + "; ".join(" + ".join(u) for u in x["units"])
                      + f" ({x['why']})")
    open_jobs = [(n, o) for n, s in rep["suites"].items() for o in s["open"]]
    section("Jobs without a current result", open_jobs,
            lambda x: f"- {x[0]}: {x[1]['state']} {x[1]['job']}"
                      + (f" ({x[1]['reason']})" if x[1]["reason"] else ""))
    if open_jobs:
        L += ["", f"`tools/release_run.py launch {v} --resume` submits what is left."]
    return "\n".join(L) + "\n"


def write_report(run: Run) -> dict[str, Any]:
    rep = build_report(run)
    run.state.mkdir(parents=True, exist_ok=True)
    (run.state / "report.json").write_text(json.dumps(rep, indent=1) + "\n", encoding="utf-8")
    (run.state / "REPORT.md").write_text(report_markdown(rep), encoding="utf-8")
    return rep


def cmd_report(args: argparse.Namespace) -> int:
    run = _attach(args)
    write_report(run)
    say((run.state / "REPORT.md").read_text(encoding="utf-8"))
    return 0


def cmd_suites(args: argparse.Namespace) -> int:
    print(json.dumps(suite_states(_attach(args))))
    return 0


# --------------------------------------------------------------------------- #
# status
# --------------------------------------------------------------------------- #
def _array_size(jid: str) -> int:
    """How many array tasks one sacct line stands for: ``123_[0-4%2]`` is five."""
    m = re.search(r"_\[([^\]]+)\]$", jid)
    if not m:
        return 1
    n = 0
    for part in m.group(1).split("%")[0].split(","):
        a, _, b = part.partition("-")
        n += (int(b) - int(a) + 1) if b else 1
    return n


def cmd_status(args: argparse.Namespace) -> int:
    version = _version(args.version)
    run = Run(run_path(args, version)).load()
    m = run.manifest
    say(f"bngsim {m['version']} run at {m['commit'][:12]} in {run.path} "
        f"(round {run.round}{', dry run' if m.get('dry_run') else ''})")
    pool = m.get("timing_pool")
    if pool:
        say(f"timing pool: {pool.get('constraint') or 'no constraint'} on "
            f"{pool.get('partition')}, node type {pool.get('node_type')}"
            + (f" ({pool['idle']} idle of {pool['nodes']} nodes when chosen)"
               if pool.get("nodes") else ""))
    for e in m.get("sent_long") or []:
        if e.get("round") == run.round:
            say(f"sent to the long config: {e['job']} ({e['why']})")
    ids = [e["job_id"] for e in m.get("submissions") or [] if e.get("job_id")]
    states: dict[str, dict[str, int]] = {}
    for r in _slurm_states(ids):
        parent = r["id"].split("_", 1)[0].split(".", 1)[0]
        states.setdefault(parent, {})
        states[parent][r["state"]] = states[parent].get(r["state"], 0) + _array_size(r["id"])
    pending = {}
    if ids:
        q = SHELL.run(["squeue", "-h", "-j", ",".join(ids), "-o", "%i|%T|%r"], env=clean_env(),
                      check=False)
        for ln in q.out.splitlines():
            parts = ln.split("|")
            if len(parts) == 3 and parts[1] == "PENDING":
                pending[parts[0].split("_", 1)[0]] = parts[2]
    say("")
    say(f"{'round':<6}{'role':<17}{'job':<10}{'tasks':>6}{'est node-h':>12}  state")
    for e in m.get("submissions") or []:
        jid = e.get("job_id") or "-"
        st = ", ".join(f"{k} {n}" for k, n in sorted(states.get(jid, {}).items())) or (
            "nothing to run" if e.get("nothing") else "not submitted" if jid == "-" else "?")
        if jid in pending:
            st += f" ({pending[jid]})"
        say(f"{e.get('round', 1):<6}{e['role']:<17}{jid:<10}{e.get('tasks', ''):>6}"
            f"{e.get('est_node_hours', ''):>12}  {st}")
    if args.plan == "none":
        return 0
    cmd = _driver(run, "suites")
    if not in_allocation() and args.plan == "node":
        cmd = on_node(cmd, run.path, load_yaml(run.config(CORRECTNESS_CONFIG)), STEP_MINUTES)
    done = SHELL.run(cmd, cwd=run.path, env=clean_env(), check=False)
    try:
        suites = json.loads(done.out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        say(f"\nbench plan: could not read the suites' states:\n{(done.out + done.err)[-800:]}")
        return 1
    say("")
    order = ("fresh", "missing", "stale", "waiting", "blocked", "withheld")
    say(f"{'suite':<20}{'jobs':>5}  " + "".join(f"{k:>9}" for k in order) + "  complete")
    for name, s in suites.items():
        say(f"{name:<20}{s['jobs']:>5}  " + "".join(f"{s['states'].get(k, 0):>9}" for k in order)
            + f"  {'yes' if s['complete'] else 'no'}")
    return 0


# --------------------------------------------------------------------------- #
# publish
# --------------------------------------------------------------------------- #
def cmd_publish(args: argparse.Namespace) -> int:
    version = _version(args.version)
    run = Run(run_path(args, version)).load()
    if not in_allocation() and not args.here:
        return reexec_on_node(args, load_yaml(run.config(CORRECTNESS_CONFIG)), STEP_MINUTES)
    home = runs_home(args)
    pub, branch = home / f"publish-bngsim-{version}", f"publish-bngsim-{version}"
    if pub.exists():
        raise DriverError(f"{pub} exists: finish or remove that publication first")
    repo = Path(git(run.path, "rev-parse", "--path-format=absolute", "--git-common-dir")).parent
    git(repo, "worktree", "add", "--quiet", "-b", branch, str(pub), run.manifest["commit"])
    done, skipped = [], []
    for suite in run.suites:
        r = run.run_bench(["publish", suite, "--offline", "--out", str(pub / "published")],
                          check=False, log=f"publish-{suite}.txt")
        if r.returncode == 0:
            done.append(suite)
            say(f"published {suite}")
        else:
            # pixi prints its own WARN lines first; the reason is what bench said.
            why = [ln for ln in (r.err or r.out).strip().splitlines()
                   if ln.strip() and not ln.lstrip().startswith("WARN ")]
            skipped.append((suite, " ".join(why[:2])[:300]))
            say(f"NOT published {suite}: {why[0] if why else r.returncode}")
    run.run_bench(["publish", "--index", "--out", str(pub / "published")], log="publish-index.txt")
    rep = {}
    if (run.state / "report.json").exists():
        rep = json.loads((run.state / "report.json").read_text(encoding="utf-8"))
        rep = rep.get("suites") or {}
    if not done:
        say("no suite is complete: nothing published")
        return 1
    git(pub, "add", "--", "published")

    def tally(s: str) -> str:
        t = (rep.get(s) or {}).get("bngsim")
        return (f": BNGsim correct {t['correct']} of {t['jobs']}, wrong {t['wrong']}, "
                f"declines {t['declines']}" if t else "")
    body = [f"bench publish on the results of the bngsim {version} release run (commit",
            f"{run.manifest['commit'][:12]}; docs/release_run.md), then bench publish --index.", "",
            *[f"- {s}{tally(s)}" for s in done]]
    if skipped:
        body += ["", "Not published, not complete and current:",
                 *[f"- {s}: {w}" for s, w in skipped]]
    _commit(pub, f"Publish the bngsim {version} results of {len(done)} "
                 f"suite{'s' if len(done) != 1 else ''}", body)
    pr = run.state / "PUBLISH-PR.md"
    pr.write_text("\n".join(body) + "\n", encoding="utf-8")
    say("")
    say(f"{branch} committed in {pub}. Review, then:")
    say(f"  git -C {pub} push -u origin {branch}")
    say(f"  gh pr create --repo {PR_REPO} --base main --head {branch} "
        f"--title 'Publish the bngsim {version} results' --body-file {pr}")
    main_now = git(repo, "rev-parse", "origin/main", check=False)
    if main_now and main_now != run.manifest["commit"]:
        say(f"note: origin/main has moved past the run's commit; if the PR conflicts in "
            f"published/, rebase it and run `bench publish --index` again there")
    return 0


# --------------------------------------------------------------------------- #
# go: every step up to a submitted run
# --------------------------------------------------------------------------- #
def find_pr(branch: str) -> dict[str, Any] | None:
    """The newest pull request on PR_REPO from ``branch`` (any state), or None."""
    done = SHELL.run(["gh", "pr", "list", "--repo", PR_REPO, "--head", branch, "--state", "all",
                      "--json", "number,state,url,headRefOid", "--limit", "5"], env=clean_env())
    prs = json.loads(done.out or "[]")
    return max(prs, key=lambda p: p["number"]) if prs else None


def pr_checks(number: int) -> list[dict[str, Any]]:
    """The pull request's checks (name, state, bucket, link); [] while none is reported."""
    done = SHELL.run(["gh", "pr", "checks", str(number), "--repo", PR_REPO, "--json",
                      "name,state,bucket,link"], env=clean_env(), check=False)
    text = done.out.strip()
    if text.startswith("["):
        return json.loads(text)
    if "no checks reported" in (done.err + done.out):
        return []
    raise DriverError(f"gh pr checks {number} failed ({done.returncode}): "
                      f"{(done.err or done.out).strip()}")


def wait_for_checks(number: int, *, timeout: float = CI_TIMEOUT_SECONDS,
                    poll: float = CI_POLL_SECONDS, sleep=time.sleep,
                    clock=time.monotonic) -> tuple[str, list[dict[str, Any]]]:
    """Poll the pull request's checks until they have all ended: ("pass", checks) when
    every one passed (or was skipped) on two looks in a row, so a check that registers
    late is not missed; ("fail", the failed ones) as soon as one fails or is cancelled;
    ("timeout", checks) after ``timeout`` seconds."""
    start, passed_once = clock(), None
    while True:
        checks = pr_checks(number)
        failed = [c for c in checks if c.get("bucket") in ("fail", "cancel")]
        if failed:
            return "fail", failed
        names = sorted(c.get("name", "") for c in checks)
        if checks and all(c.get("bucket") in ("pass", "skipping") for c in checks):
            if passed_once == names:
                return "pass", checks
            passed_once = names
        else:
            passed_once = None
        if clock() - start >= timeout:
            return "timeout", checks
        sleep(poll)


def _bump_clean(wt: Path, ccfg: dict[str, Any]) -> list[str]:
    """What the bump worktree's records say was not clean (doctor, tests)."""
    state = wt / STATE
    bad = []
    part = ccfg.get("partition") or "correctness"
    doc = state / f"doctor-{part}.txt"
    if not (doc.exists() and re.search(r"^READY$", doc.read_text(encoding="utf-8"), re.M)):
        bad.append(f"bench doctor on {part} ({doc})")
    rc = state / "tests.rc"
    if not (rc.exists() and rc.read_text().strip() == "0"):
        bad.append(f"the unit tests ({state / 'tests.txt'})")
    return bad


def _is_ancestor(repo: Path, a: str, b: str) -> bool:
    return SHELL.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", a, b],
                     env=clean_env(), check=False).returncode == 0


def push_bump(wt: Path, remote: str, branch: str, pr_head: str | None) -> bool:
    """Push the bump branch when the worktree is ahead of the pull request (or there is
    none yet). True when it pushed. A PR ahead of the worktree (a reviewer's commit) is
    left as it is; one that has diverged from it stops go."""
    local = git(wt, "rev-parse", "HEAD")
    if pr_head == local:
        return False
    if pr_head is not None:
        git(wt, "fetch", "--quiet", remote, branch, check=False)
        if _is_ancestor(wt, local, pr_head):
            say(f"the pull request has commits {wt} lacks; its head ({pr_head[:12]}) is used")
            return False
        if not _is_ancestor(wt, pr_head, local):
            raise DriverError(f"{branch} in {wt} and the pull request's head ({pr_head[:12]}) "
                              "have diverged: bring them together by hand, then go again")
    say(f"== push {branch}")
    git(wt, "push", "--quiet", "-u", remote, branch)
    return True


def wait_for_head(branch: str, sha: str, *, timeout: float = 300, poll: float = 10,
                  sleep=time.sleep, clock=time.monotonic) -> dict[str, Any] | None:
    """The pull request once GitHub shows ``sha`` as its head (right after a push it may
    still show the previous one, and that commit's checks)."""
    start = clock()
    while True:
        pr = find_pr(branch)
        if pr is not None and pr.get("headRefOid") == sha:
            return pr
        if clock() - start >= timeout:
            return pr
        sleep(poll)


def _mail_user(args: argparse.Namespace, repo: Path) -> str | None:
    if args.mail_user:
        return args.mail_user
    done = SHELL.run(["git", "-C", str(repo), "config", "user.email"], env=clean_env(),
                     check=False)
    return done.out.strip() or None


def _pull_main(repo: Path, remote: str) -> None:
    """Bring the checkout's main up to the merge, when it is on main with no changes."""
    git(repo, "fetch", "--quiet", remote)
    branch = git(repo, "branch", "--show-current", check=False)
    dirty = git(repo, "status", "--porcelain", "--untracked-files=no", check=False)
    if branch == "main" and not dirty:
        git(repo, "pull", "--quiet", "--ff-only", remote, "main")
        say(f"pulled main in {repo}")
    else:
        say(f"not pulling {repo} (on {branch or 'a detached HEAD'}"
            f"{', with local changes' if dirty else ''}); launch runs {remote}/main")


def _go_launch(args: argparse.Namespace, version: str, repo: Path, *,
               resume: bool = False) -> int:
    argv = ["launch", version, "--repo", str(repo), "--remote", args.remote,
            "--home", str(runs_home(args)), "--no-fetch", *(["--resume"] if resume else [])]
    if args.configs:
        argv += ["--configs", args.configs]
    mail = _mail_user(args, repo)
    if args.no_mail:
        argv.append("--no-mail")
    elif mail:
        argv += ["--mail-user", mail]
    if args.timing_pool:
        argv += ["--timing-pool", args.timing_pool]
    for h in args.history or []:
        argv += ["--history", h]
    if args.no_install:
        argv.append("--no-install")
    for opt in ("bench", "python"):
        if getattr(args, opt):
            argv += [f"--{opt}", getattr(args, opt)]
    say(f"go: release_run.py {shlex.join(argv)}")
    return main(argv)  # on a login node, launch runs itself on a compute node


def _go_show(args: argparse.Namespace, version: str, run: Path) -> None:
    ns = argparse.Namespace(version=version, run=str(run), home=args.home, plan="none")
    cmd_status(ns)
    say("")
    say(f"{run / MANIFEST}:")
    say((run / MANIFEST).read_text(encoding="utf-8"))


def cmd_go(args: argparse.Namespace, releases=None, fetch=None) -> int:
    """check -> bump -> push -> PR -> (CI -> merge, with --merge-on-green) -> launch ->
    status. Each step looks at what is there first, so running go again picks up where
    it stopped: a run already launched is shown, not launched again."""
    version = _version(args.version)
    repo = Path(args.repo).resolve()
    home = runs_home(args)
    branch, wt = f"bump-bngsim-{version}", home / f"bump-bngsim-{version}"
    run = home / f"run-bngsim-{version}"
    if (run / MANIFEST).exists():
        m = json.loads((run / MANIFEST).read_text(encoding="utf-8"))
        if m.get("dry_run"):
            raise DriverError(f"{run} holds a dry run: `git worktree remove --force {run}`, then "
                              "go again (a dry run belongs in `launch --dry-run --run DIR`)")
        if any(e.get("job_id") for e in m.get("submissions") or []):
            say(f"go: the bngsim {version} run is launched ({run}); "
                f"`launch {version} --resume` submits what is left of it")
            _go_show(args, version, run)
            return 0
        if args.dry_run:
            say(f"go --dry-run: the launch at {run} submitted nothing; next would be "
                f"`launch {version} --resume`")
            return 0
        say(f"go: the launch at {run} submitted nothing (its RUN.json events say why); "
            "trying again")
        rc = _go_launch(args, version, repo, resume=True)
        if rc != 0:
            say(f"go: launch exited {rc}")
            return rc
        _go_show(args, version, run)
        return 0
    if not args.no_fetch:
        git(repo, "fetch", "--quiet", args.remote)
    main_ref = f"{args.remote}/main"
    if pinned_bngsim(git_show(repo, main_ref, "pixi.toml") or "") != version:
        pr = find_pr(branch)
        if pr is not None and pr["state"] == "CLOSED":
            raise DriverError(f"{pr['url']} was closed without being merged: reopen it (or, to "
                              f"bump again, `git worktree remove {wt}` and delete the branch "
                              f"{branch} here and on {args.remote})")
        if args.dry_run and pr is not None and pr["state"] == "MERGED":
            say(f"go --dry-run: {pr['url']} is merged; next would be pulling main, then "
                f"`launch {version}`")
            return 0
        if pr is None or pr["state"] == "OPEN":
            if args.dry_run:
                say("go --dry-run: next would be " + (
                    f"the bump of bngsim {version} ({wt})" if pr is None and not wt.exists()
                    else f"the pull request of {branch}" if pr is None
                    else f"waiting for {pr['url']}"))
                return 0
            if pr is None:
                say("== check")
                cmd_check(argparse.Namespace(repo=str(repo), remote=args.remote, branch="main",
                                             no_fetch=True, quiet=False,
                                             no_engines=args.no_engines),
                          releases=releases, fetch=fetch)
                ccfg = load_yaml(configs_in(Path(args.configs or repo).resolve())[
                    CORRECTNESS_CONFIG])
                if wt.exists():
                    ahead = git(wt, "rev-list", "--count", f"{main_ref}..HEAD", check=False)
                    if ahead in ("", "0"):
                        raise DriverError(
                            f"{wt} holds no bump commit (an interrupted bump?): "
                            f"`git worktree remove --force {wt}` and `git branch -D {branch}`, "
                            "then go again")
                    say(f"== bump: {wt} exists; using its commits")
                else:
                    say(f"== bump {version}")
                    cmd_bump(argparse.Namespace(
                        version=version, repo=str(repo), configs=args.configs, remote=args.remote,
                        no_fetch=True, home=args.home, base=None, no_vendor=args.no_vendor,
                        no_timing_doctor=not args.timing_doctor), releases=releases)
                bad = _bump_clean(wt, ccfg)
                if bad and not args.allow_unclean_bump:
                    say(f"go: stopped: the bump is not clean: {'; '.join(bad)}. Fix the cause, "
                        f"then bump again (`git worktree remove --force {wt}`, `git branch -D "
                        f"{branch}`, go), or go again with --allow-unclean-bump to open the PR "
                        "as it is")
                    return 1
                push_bump(wt, args.remote, branch, None)
                say("== pull request")
                body = wt / STATE / "PR.md"
                SHELL.run(["gh", "pr", "create", "--repo", PR_REPO, "--base", "main", "--head",
                           branch, "--title", f"Move to bngsim {version}", "--body-file",
                           str(body)], env=clean_env())
                pr = find_pr(branch)
                if pr is None:
                    raise DriverError(f"gh pr create made no pull request for {branch}")
            elif wt.exists() and push_bump(wt, args.remote, branch, pr["headRefOid"]):
                pr = wait_for_head(branch, git(wt, "rev-parse", "HEAD")) or pr
            say(f"pull request: {pr['url']}")
            if not args.merge_on_green:
                say(f"go: stopped at the pull request. Next: review and merge {pr['url']}, then "
                    f"`tools/release_run.py go {version}` launches the run (or "
                    f"`go {version} --merge-on-green` waits for its CI and merges it)")
                return 0
            say(f"== CI of {pr['url']} (polling every {args.ci_poll:g} s, for at most "
                f"{args.ci_timeout / 3600:g} h)")
            verdict, checks = wait_for_checks(pr["number"], timeout=args.ci_timeout,
                                              poll=args.ci_poll)
            if verdict == "fail":
                say("go: stopped: CI failed: " + "; ".join(
                    f"{c.get('name')} ({c.get('state')}, {c.get('link')})" for c in checks))
                return CI_FAILED
            if verdict == "timeout":
                pend = [c.get("name") for c in checks if c.get("bucket") not in ("pass",
                                                                                  "skipping")]
                say(f"go: stopped: CI did not finish in {args.ci_timeout / 3600:g} h"
                    + (f" (still running: {', '.join(pend)})" if pend else
                       " (no check reported)") + ". Run go again to keep waiting.")
                return CI_FAILED
            say(f"CI passed: {', '.join(c.get('name', '?') for c in checks)}")
            say(f"== merge {pr['url']}")
            SHELL.run(["gh", "pr", "merge", str(pr["number"]), "--repo", PR_REPO, "--merge"],
                      env=clean_env())
        _pull_main(repo, args.remote)
        if pinned_bngsim(git_show(repo, main_ref, "pixi.toml") or "") != version:
            raise DriverError(f"{main_ref} does not pin bngsim {version} after the merge of "
                              f"{branch}")
    if args.dry_run:
        say(f"go --dry-run: {main_ref} pins bngsim {version}; next would be "
            f"`launch {version}` (try `launch {version} --dry-run --test-only --run DIR`)")
        return 0
    say(f"== launch {version}")
    rc = _go_launch(args, version, repo)
    if rc != 0 or not (run / MANIFEST).exists():
        say(f"go: launch exited {rc}")
        return rc or ERROR
    _go_show(args, version, run)
    return 0


# --------------------------------------------------------------------------- #
# estimate (imports the harness: run in the environment)
# --------------------------------------------------------------------------- #
def cmd_estimate(args: argparse.Namespace) -> int:
    """What a run would submit: each phase's tasks, node-hours and longest unit, from the
    jobs' estimates, against ``--results`` (none: everything runs). Timing is packed as
    the chain packs it once every correctness job passed. Units too long for a phase's
    config go to its long config whole, as ``submit_phase`` sends them. ``--assume-pass
    DIR`` also writes that assumption as records, for a dry run of the chain."""
    root = Path(args.root).resolve()
    attribution, jobs_mod, publish, results, slurm, specs, _ = _harness(root)
    configs = configs_in(Path(args.configs or root).resolve())
    problems = specs.load_all(root / "problems")
    all_jobs = jobs_mod.jobs_for(problems)
    members = specs.suite_members(problems)
    chosen: dict[str, Any] = {}
    for suite in suite_names(root):
        cap = specs.SUITES[suite][0]
        ids = {p.id for p in members.get(suite, [])}
        chosen.update({j.id: j for j in all_jobs if j.problem in ids and j.capability == cap})
    fps = results.fingerprints_now()
    if args.results:
        corr = slurm.to_run(list(chosen.values()), Path(args.results).resolve(), fps,
                            attribution.beside(root / "problems"), kind=jobs_mod.CORRECTNESS)
    else:
        corr = [j for j in chosen.values() if j.kind == jobs_mod.CORRECTNESS]
    timing = [j for j in chosen.values() if j.kind == jobs_mod.TIMING]
    if args.history:
        est = {j: e["seconds"] for j, e in planning_estimates(measured_seconds(
            [Path(h).resolve() for h in args.history])).items()}
        spec = {j.id: j.est_seconds for j in corr + timing}
        corr, timing = slurm.with_estimates(corr, est), slurm.with_estimates(timing, est)
        chosen.update({j.id: j for j in corr + timing})
        raised = [j for j in corr + timing if j.est_seconds > spec[j.id]]
        say(f"{sum(1 for j in corr + timing if j.id in est)} jobs measured before; {len(raised)} "
            f"planned at {HISTORY_FACTOR:g} x their newest wall time, more than their estimate")
        for j in sorted(raised, key=lambda j: -j.est_seconds)[:10]:
            say(f"  {j.id}: {spec[j.id] / 3600:.2f} h -> {j.est_seconds / 3600:.2f} h")

    def bound(unit, cfg) -> float:
        return slurm.Task().bound_with(unit, cfg)

    def longest_unit(js, cfg):
        grouped: dict[str, list] = {}
        for j in js:
            grouped.setdefault(j.requires or j.id, []).append(j)
        units = []
        for u in grouped.values():
            split = (slurm.split_unit(u) if bound(u, cfg) > slurm.SPLIT_FRACTION
                     * cfg.capacity_seconds else None)
            units.extend(split or [u])
        return max(units, key=lambda u: bound(u, cfg)) if units else []

    say(f"{'phase':<17}{'partition':<14}{'qos':<8}{'limit':<12}{'jobs':>5}{'serial h':>10}"
        f"{'tasks':>7}{'est node-h':>12}{'alloc node-h':>14}{'longest unit h':>16}")

    def show(label: str, cfg, js) -> Any:
        p = slurm.pack(js, cfg)
        lu = longest_unit(js, cfg)
        est = sum(t.bound(cfg) for t in p.tasks) / 3600
        say(f"{label:<17}{str(cfg.partition):<14}{str(cfg.qos):<8}{cfg.time_limit:<12}"
            f"{len(js):>5}{sum(j.est_seconds for j in js) / 3600:>10.1f}{len(p.tasks):>7}"
            f"{est:>12.1f}{len(p.tasks) * cfg.time_limit_seconds / 3600:>14.1f}"
            f"{(bound(lu, cfg) / 3600 if lu else 0):>16.2f}")
        if lu:
            say(f"{'':<17}longest unit: {' + '.join(j.task_id for j in lu)}")
        for u in p.long:
            say(f"{'':<17}too long for {cfg.time_limit}: {u[0].task_id} "
                f"({bound(u, cfg) / 3600:.2f} h)")
        return p

    for label, js, name, long_name in (
            ("correctness", corr, CORRECTNESS_CONFIG, CORRECTNESS_LONG_CONFIG),
            ("timing", timing, TIMING_CONFIG, TIMING_LONG_CONFIG)):
        cfg = slurm.load_config(configs[name])
        p = slurm.pack(js, cfg)
        long_ids = {t.task_id.split(jobs_mod.PART_SEP, 1)[0] for u in p.long for t in u}
        show(label, cfg, [j for j in js if j.id not in long_ids])
        if not long_ids:
            continue
        whole = [chosen[i] for i in sorted(long_ids)]
        if long_name not in configs:
            say(f"{label + '-long':<17}no {long_name}: CANNOT FIT {len(whole)} jobs: "
                + ", ".join(sorted(long_ids)))
            continue
        lp = show(f"{label}-long", slurm.load_config(configs[long_name]), whole)
        for u in lp.long:
            say(f"{'':<17}CANNOT FIT any allocation: {u[0].task_id}")
    if args.assume_pass:
        dest = Path(args.assume_pass).resolve()
        fp = fps[jobs_mod.CORRECTNESS]
        for j in chosen.values():
            if j.kind == jobs_mod.CORRECTNESS:
                results.write_result(dest, j, {
                    "schema": 1, "job_id": j.id, "kind": j.kind, "outcome": "PASS",
                    "key": results.freshness_key(j, fp), "key_parts": results.key_parts(j, fp),
                    "synthetic": "release_run.py estimate --assume-pass: not a measurement"})
        say(f"wrote synthetic PASS records for every correctness job to {dest}")
    return 0


# --------------------------------------------------------------------------- #
# The command line
# --------------------------------------------------------------------------- #
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="release_run.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, *, home=True, configs=False):
        p.add_argument("--repo", default=str(REPO),
                       help="the checkout to release from (default: this script's)")
        p.add_argument("--remote", default="origin")
        p.add_argument("--no-fetch", action="store_true", help="do not git fetch first")
        if home:
            p.add_argument("--home", help="where the bump, run and publish worktrees go "
                                          "(default: $BENCH_RELEASE_HOME, else ../bngsim-release)")
        if configs:
            p.add_argument("--configs", help="the directory holding the local slurm configs "
                                             "(default: the repo)")

    p = sub.add_parser("check", help="is a bngsim release waiting?")
    common(p, home=False)
    p.add_argument("--branch", default="main")
    p.add_argument("--quiet", action="store_true", help="print only when there is something to do")
    p.add_argument("--no-engines", action="store_true",
                   help="do not compare the reference engines with their newest releases")
    p.set_defaults(fn=cmd_check)

    p = sub.add_parser("go", help="every step up to a submitted run, from where it stopped")
    common(p, configs=True)
    p.add_argument("version")
    p.add_argument("--merge-on-green", action="store_true",
                   help="wait for the bump PR's CI and merge it when every check passed (without "
                        "it, go stops at the open PR; run it again once the PR is merged)")
    p.add_argument("--ci-timeout", type=float, default=CI_TIMEOUT_SECONDS,
                   help=f"seconds to wait for CI (default {CI_TIMEOUT_SECONDS})")
    p.add_argument("--ci-poll", type=float, default=CI_POLL_SECONDS,
                   help=f"seconds between looks at CI (default {CI_POLL_SECONDS})")
    p.add_argument("--allow-unclean-bump", action="store_true",
                   help="open the PR of a bump whose doctor or tests failed")
    p.add_argument("--no-vendor", action="store_true", help="as bump --no-vendor")
    p.add_argument("--no-install", action="store_true", help="as launch --no-install")
    p.add_argument("--bench", help="as launch --bench")
    p.add_argument("--python", help="as launch --python")
    p.add_argument("--timing-doctor", action="store_true",
                   help="run the bump's bench doctor on a timing node too (srun on slurm.yaml's "
                        "partition; off by default, since launch chooses the timing pool)")
    p.add_argument("--timing-pool", help="as launch --timing-pool")
    p.add_argument("--history", action="append", help="as launch --history")
    p.add_argument("--mail-user", help="where the run's mail goes (default: git config "
                                       "user.email)")
    p.add_argument("--no-mail", action="store_true")
    p.add_argument("--no-engines", action="store_true",
                   help="skip the reference engines' release check")
    p.add_argument("--dry-run", action="store_true",
                   help="say what the next step would be, and do nothing")
    p.set_defaults(fn=cmd_go)

    p = sub.add_parser("bump", help="pin a new bngsim on a new branch")
    common(p, configs=True)
    p.add_argument("version")
    p.add_argument("--base", help="the commit to branch from (default: origin/main)")
    p.add_argument("--no-vendor", action="store_true",
                   help="do not re-vendor parity_core at the release tag")
    p.add_argument("--no-timing-doctor", action="store_true",
                   help="skip bench doctor on a timing node (when that partition has no "
                        "node free soon); the commit and PR body say it was not run")
    p.set_defaults(fn=cmd_bump)

    p = sub.add_parser("launch", help="freeze the code and submit the run")
    common(p, configs=True)
    p.add_argument("version")
    p.add_argument("--run", help="the run worktree (default: <home>/run-bngsim-VERSION)")
    p.add_argument("--commit", help="the commit to run (default: origin/main)")
    p.add_argument("--resume", action="store_true",
                   help="submit what is left of an existing run (a new round)")
    p.add_argument("--dry-run", action="store_true",
                   help="write every submission, submit nothing")
    p.add_argument("--test-only", action="store_true",
                   help="with --dry-run: ask sbatch --test-only about every script")
    p.add_argument("--results", help="a results directory other than the run worktree's")
    p.add_argument("--no-install", action="store_true",
                   help="do not pixi install (with --bench naming an environment)")
    p.add_argument("--bench", help=f"how to call bench in the run worktree ({DEFAULT_BENCH!r})")
    p.add_argument("--python", help=f"how the run's jobs call this script ({DEFAULT_PYTHON!r})")
    p.add_argument("--any-pin", action="store_true",
                   help="run a commit whose pin is not VERSION (dry runs)")
    p.add_argument("--allow-not-ready", action="store_true")
    p.add_argument("--no-mail", action="store_true", help="no Slurm mail, no mailed report")
    p.add_argument("--mail-user", help="where Slurm mail and the report go (default: the "
                                       "submitting user, as Slurm resolves it)")
    p.add_argument("--timing-pool",
                   help="cpu_model:X: time on that CPU model (in the pool partition with the "
                        f"most idle nodes of it); {POOL_CONFIGURED}: on slurm.yaml's nodes as "
                        "it says. Default: the CPU model with the most idle nodes. A resumed "
                        "run keeps its pool")
    p.add_argument("--history", action="append",
                   help="a results directory whose wall times plan the jobs (repeatable; "
                        "default: every run's in the runs home, and the checkout's)")
    p.add_argument("--allow-running", action="store_true",
                   help="with --resume: submit even while some of the run's jobs are still "
                        "pending or running")
    p.add_argument("--here", action="store_true", help=argparse.SUPPRESS)
    p.set_defaults(fn=cmd_launch)

    for name, fn, helptext in (("chain", cmd_chain, "the chain job: submit timing, then collect"),
                               ("collect", cmd_collect, "the collect job: rescore, gather, report"),
                               ("report", cmd_report, "write the run report again"),
                               ("suites", cmd_suites, "each suite's jobs by state, as JSON")):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--run", required=True)
        p.add_argument("--results")
        if name == "chain":
            p.add_argument("--dry-run", action="store_true")
            p.add_argument("--test-only", action="store_true")
        p.set_defaults(fn=fn)

    p = sub.add_parser("status", help="the run's Slurm jobs and suites")
    common(p)
    p.add_argument("version")
    p.add_argument("--run")
    p.add_argument("--plan", choices=("node", "here", "none"), default="node",
                   help="where to judge the suites' jobs: a compute node (srun, the default "
                        "on a login node), here, or not at all")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("publish", help="publish every complete suite on a new branch")
    common(p)
    p.add_argument("version")
    p.add_argument("--run")
    p.add_argument("--here", action="store_true", help=argparse.SUPPRESS)
    p.set_defaults(fn=cmd_publish)

    p = sub.add_parser("estimate", help="what a run costs, from the jobs' estimates")
    p.add_argument("--root", default=str(REPO), help="the checkout whose jobs to estimate")
    p.add_argument("--configs", help="the local slurm configs (default: the root)")
    p.add_argument("--results", help="judge against these results (default: none)")
    p.add_argument("--assume-pass", help="write synthetic PASS correctness records here")
    p.add_argument("--history", action="append",
                   help="plan with the wall times measured in this results directory "
                        "(repeatable), as launch does")
    p.set_defaults(fn=cmd_estimate)

    args = ap.parse_args(argv)
    _ARGV[:] = sys.argv[1:] if argv is None else list(argv)
    if args.cmd != "check":
        _in_an_environment_with_yaml()
    try:
        return args.fn(args)
    except DriverError as exc:
        print(f"release_run {args.cmd}: {exc}", file=sys.stderr)
        return ERROR


if __name__ == "__main__":
    sys.exit(main())
