#!/usr/bin/env python3
"""Re-run every suite for a new bngsim release: check, bump, launch, status, publish.

    release_run.py check                is a bngsim release waiting? (exit 0: no; 10: a release
                                        to bump to; 11: the pinned release is measured nowhere yet)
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
runs. Every Slurm job id goes in the run manifest, RUN.json, in that worktree. Nothing is
pushed: bump and publish commit on a new branch and print the push and PR commands.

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
import subprocess
import sys
import tomllib
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[1]
SCHEMA = 1

# Exit codes of `check` (a scheduler mails on any other than 0).
NOTHING_TO_DO, RELEASE_WAITING, RUN_WAITING, ERROR = 0, 10, 11, 2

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
PR_REPO = "lanl/bngsim-benchmarks"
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
# check
# --------------------------------------------------------------------------- #
def cmd_check(args: argparse.Namespace, releases=None) -> int:
    """Whether a bngsim release is waiting: on PyPI, newer than main's pin and not
    skipped on purpose (10); or pinned on main but in no published snapshot (11)."""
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
        measured = published_versions(git_show(repo, ref, "published/index.json"))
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
            code = NOTHING_TO_DO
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
    tpart = tcfg.get("partition") or "timing"
    if args.no_timing_doctor:
        (state / f"doctor-{tpart}.txt").write_text("not run (--no-timing-doctor)\n",
                                                   encoding="utf-8")
    else:
        tdoc = SHELL.run(on_node(doctor, wt, tcfg, DOCTOR_MINUTES), cwd=wt, env=clean_env(),
                         check=False)
        (state / f"doctor-{tpart}.txt").write_text(tdoc.out + tdoc.err, encoding="utf-8")

    new_lock = (wt / "pixi.lock").read_text(encoding="utf-8")
    changes = lock_changes(old_lock, new_lock)
    ready = {}
    for part in (ccfg.get("partition") or "correctness", tpart):
        p = state / f"doctor-{part}.txt"
        text = p.read_text(encoding="utf-8") if p.exists() else ""
        ready[part] = ("READY" if re.search(r"^READY$", text, re.M) else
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
def parse_submit(text: str) -> dict[str, Any]:
    """What `bench submit` printed: the submission directory it wrote, the Slurm job id,
    and how many timing jobs it left waiting."""
    out: dict[str, Any] = {"directory": None, "job_id": None, "waiting": 0}
    for ln in text.splitlines():
        if m := re.match(r"^wrote (\S+)$", ln):
            out["directory"] = m.group(1)
        elif m := re.match(r"^submitted Slurm job (\S+);", ln):
            out["job_id"] = m.group(1)
        elif m := re.match(r"^not submitted: (\d+) timing jobs", ln):
            out["waiting"] = int(m.group(1))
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


def _submit(run: Run, *, kind: str, role: str, config: Path, patterns: list[str]) -> dict:
    out = run.path / "slurm" / role
    argv = ["submit", "--kind", kind, "--skip-long", "--config", str(config), "--out", str(out),
            *patterns]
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
    part of it runs twice). Units too long for both are recorded in ``cannot_fit``."""
    plan_out = run.path / "slurm" / "plan" / role
    done = run.run_bench(["submit", "--kind", kind, "--dry-run", "--skip-long", "--config",
                          str(config), "--out", str(plan_out), *patterns],
                         log=f"plan-{role}-r{run.round}.txt")
    got = parse_submit(done.out)
    entries: list[dict] = []
    if got["directory"] is None:
        entries.append({"role": role, "round": run.round, "kind": kind, "config": config.name,
                        "nothing": True, "waiting": got["waiting"], "submitted": now()})
        run.manifest.setdefault("submissions", []).extend(entries)
        return entries
    plan = json.loads((Path(got["directory"]) / "plan.json").read_text(encoding="utf-8"))
    long_units = plan.get("long") or []
    long_ids = sorted({t.split("#", 1)[0] for u in long_units for t in u})
    planned = sorted({t.split("#", 1)[0] for task in plan["tasks"] for t in task["jobs"]})
    normal = patterns if not long_ids else [j for j in planned if j not in set(long_ids)]
    if normal:
        entries.append(_submit(run, kind=kind, role=role, config=config, patterns=normal))
    cannot = long_units
    if long_ids and long_config is not None:
        e = _submit(run, kind=kind, role=f"{role}-long", config=long_config, patterns=long_ids)
        entries.append(e)
        cannot = e.get("long") or []
    if cannot:
        limit = (long_config or config).name
        run.manifest.setdefault("cannot_fit", []).append(
            {"role": role, "round": run.round, "units": cannot,
             "why": f"longer than one allocation of {limit}"})
    run.manifest.setdefault("submissions", []).extend(entries)
    for e in entries:
        what = "nothing to run" if e.get("nothing") else (
            f"{e['jobs']} jobs ({e['entries']} task entries) in {e['tasks']} tasks, "
            f"est {e['est_node_hours']} node-h "
            f"({e['partition']}, qos {e['qos']}), job {e['job_id'] or 'not submitted'}")
        run.event(f"{e['role']} (round {run.round}): {what}")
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
        run.manifest["round"] = run.round + 1
        run.event(f"resume: round {run.round}")
        _prepare_env(run, args, install=False)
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
            "submissions": [], "cannot_fit": [], "events": []}
        run.state.mkdir(parents=True, exist_ok=True)
        run.save()
        run.event(f"run worktree {run.path} at {commit[:12]} (bngsim {version})")
        _prepare_env(run, args)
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
    p.set_defaults(fn=cmd_check)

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
