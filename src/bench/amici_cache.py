"""Compiled AMICI models, stored once and reused by every later job.

AMICI turns a model into C++ and compiles it into a Python extension
(``sbml2amici``) before it can solve anything: seconds for a small model, a day
for the largest ``.net`` exports. What it builds depends only on what it is
given, so a build is stored under a key of exactly those inputs and any later
job with the same key imports it instead of building it again:

- the sha256 of each input file's bytes (the SBML; for a PEtab problem, every
  PEtab table too),
- the AMICI build (``env.amici_version()``: a release by its version, a build from
  git by its source and commit),
- every option the adapter passes to the importer (``generate_sensitivity_code``,
  ``compute_conservation_laws``, the observation model, fixed parameters, the
  module name, ...),
- the C++ compiler (the first line of ``$CXX --version``),
- every environment variable AMICI's import or its model build reads that changes
  what it makes (``BUILD_ENV``: compiler and linker flags, AMICI's debug, coverage
  and common-subexpression switches, its experimental conservation-law algorithm,
  and ``GITHUB_ACTIONS``, which AMICI's SBML importer treats as that switch),
  each as set or unset,
- the tools that generate and build the code (``TOOLS``: sympy and libSBML, whose
  versions a lock update can move without moving AMICI's; SWIG and CMake, by their
  ``--version``),
- the Python ABI the extension is built for (its ``EXT_SUFFIX``).

Every build here imports serially (``AMICI_IMPORT_NPROCS=1``, ``serial_import``),
whatever the caller's environment sets. A parallel import is not the same build: AMICI
patches sympy's derivative of a power in the importing process only, so its import
pool's workers differentiate with sympy's own rule, which can divide by a base that
is zero (docs/BUILD_NOTES.md). The setting is recorded in BUILD.json's
``parallelism``; it is not a key part, since every build has it.

A cached build is the same binary a fresh one would be, so a hit changes no
trajectory and no verdict. It changes what a job spends before its first solve,
which the result says: the AMICI ``config`` records ``codegen_cache_hit``, and on a
hit ``codegen_seconds`` is the cold compile's seconds *measured when the build was
made* (``BUILD.json``), with ``codegen_seconds_source = "cache"`` and the build's CPU,
date and compile parallelism in ``codegen_build``; ``load_seconds`` is still the
import measured in this job. A miss compiles as before (``codegen_seconds_source =
"measured"``), stores the build and imports it. In a correctness job the engine's
wall budget then covers only what it ran: the import and the solves on a hit, the
compile too on a miss. What the store itself costs a job (computing the key, waiting
for another job's lock, copying a build in) is ``codegen_build.harness_seconds``, which
an adapter's ``cold_seconds`` leaves out (``cold_seconds``).

A timing job's own build is the one exception (``timing_build``): the job's timed
AMICI engine compiles the model again on the timing node, in a forked child under a
bound (``TIMING_COMPILE_BUDGET_SECONDS``), so its pre-sim is that node's, unless the
stored compile took longer than ``TIMING_RECOMPILE_SECONDS`` (the largest exports:
the 0.19.0 sweeps' five such builds took 718-1,167 s, ode-net's Fröhlich 2023 a day).
Such a build, or one whose compile here failed, is imported, and its compile seconds,
measured where it was built, are not published as part of a timing's
``presim_seconds``.

The store, under the job's cache directory (``bench run --cache``) unless
``$BENCH_AMICI_BUILDS`` names another (``off`` turns it off)::

    amici-builds/<key>/
        amici_model/<module>/   the model's package: what importing it needs
        model.xml               the SBML it was built from
        BUILD.json              the key's parts, the compile's measured seconds, its
                                parallelism, CPU, date
    amici-builds/<key>.lock      held by the job building <key>
    amici-builds/.tmp-<key>-*    a build being stored
    amici-builds/.old-<key>-*    a broken entry being replaced

A job builds in its own node-local scratch, as without the store (the compile
seconds are the compile's, not the shared filesystem's), then copies the package
into a temporary directory of the store and renames it to ``<key>`` in one step,
so a reader sees either no entry or a complete one. ``<key>.lock`` (``flock``,
which an NFS client passes to the server's lock manager) is held from the check
through the store, so two jobs do not build one key at once: the second waits and
then finds the first one's build, a hit. While it holds the lock, a small process of
its own touches the lock file (``LOCK_HEARTBEAT_SECONDS``; a process, so that a long C
call holding the holder's GIL, libsbml's validation of a large model, cannot stop it),
and a waiter waits as long as it does, bounded by its own budget (its stage then says it
was waiting). The wait ends when the holder's build does, so it is no longer than this
job's own compile would be -- unless the holder runs out of its own budget first (a
sweep job's 1200 s, say, holding a build that a suite job's 3600 s could finish): the
waiter then compiles after it, with that much less of its budget left. A lock its
holder has stopped touching for ``LOCK_STALE_SECONDS`` (a node that died may never
release it), or one held past ``$BENCH_AMICI_LOCK_WAIT`` seconds when that is set, is
given up on: the job builds without the lock, which is safe, since only one rename can
win. A holder running the harness from before the heartbeat never touches its lock, so
while such jobs share the store (a run launched from an older checkout), a waiter gives
up on a live one after ``LOCK_STALE_SECONDS`` and both compile; no result changes. A job
killed while building leaves its temporary directory behind, which the next builder of
that key removes. A stored build that no longer imports (its extension's run path names
the environment it was built in, which may be gone), or an entry left incomplete (no
``BUILD.json``, or no package), is a miss: the job builds it again and puts its build
in that entry's place, moving the old one aside first.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import errno
import fcntl
import hashlib
import json
import os
import platform
import shutil
import stat
import subprocess
import sys
import sysconfig
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any

SCHEMA = 2
SUBDIR = "amici-builds"
ENV_VAR = "BENCH_AMICI_BUILDS"
# How long a job waits for another job's lock before building without it: as long as
# the holder is alive (its heartbeat process touches the lock every
# LOCK_HEARTBEAT_SECONDS; one that has not for LOCK_STALE_SECONDS is taken for dead: 20
# beats, and four times a beat plus an NFS client's longest attribute cache, 60 s), and
# no longer than $BENCH_AMICI_LOCK_WAIT seconds where that is set.
LOCK_ENV_VAR = "BENCH_AMICI_LOCK_WAIT"
LOCK_WAIT_SECONDS = float("inf")
LOCK_POLL_SECONDS = 1.0
LOCK_HEARTBEAT_SECONDS = 15.0
LOCK_STALE_SECONDS = 300.0
# What a waiting job's stage says (run_isolated's stage file, $BENCH_STAGE_FILE), so a
# TIMEOUT while it waits is named as the wait, not as AMICI's compile.
STAGE_ENV_VAR = "BENCH_STAGE_FILE"
WAIT_STAGE = "waiting for another job's build of this AMICI model (bench.amici_cache)"
# A timing job's timed AMICI build compiles again on the timing node when the stored
# compile took at most this long (half the sweeps' 1200 s engine budget), so its pre-sim
# is the timing node's; a longer one is imported from the store (timing_build). The
# compile runs in a forked child, so a crash in it cannot take the timing job with it,
# under three times the stored compile's seconds (at least 120 s, at most 1200 s); one
# that fails or overruns leaves the job to import the stored build.
TIMING_RECOMPILE_SECONDS = 600.0
TIMING_COMPILE_BUDGET_SECONDS = (120.0, 3.0, 1200.0)  # floor, factor, ceiling
MODULE_DIR = "amici_model"
BUILD_FILE = "BUILD.json"
SBML_FILE = "model.xml"
# What a stored package leaves out: the static library CMake installs beside the
# extension (the extension is linked already) and bytecode the import rewrites.
NOT_STORED = ("lib64", "lib", "__pycache__")
# The environment variables AMICI reads that change what it generates or compiles:
# AMICI_CXXFLAGS/AMICI_LDFLAGS and the compiler's and linker's own flags (CMake
# reads these); a debug or coverage build (setup.template.py); common-subexpression
# extraction (cxxcodeprinter.py); the conservation-law algorithm for non-constant
# species, which AMICI's SBML importer (1.2.0 and 1.3.0) also switches on under
# GITHUB_ACTIONS.
BUILD_ENV = ("AMICI_CXXFLAGS", "AMICI_LDFLAGS", "CXXFLAGS", "CPPFLAGS", "LDFLAGS",
             "ENABLE_AMICI_DEBUGGING", "ENABLE_GCOV_COVERAGE", "AMICI_EXTRACT_CSE",
             "AMICI_EXPERIMENTAL_SBML_NONCONST_CLS", "GITHUB_ACTIONS")
# Python packages whose versions decide the code AMICI generates (the symbolic
# derivatives, the SBML it reads); SWIG and CMake are named by their executables.
PACKAGES = ("sympy", "python-libsbml")
TOOLS = (*PACKAGES, "swig", "cmake")
# How many processes AMICI's model import differentiates in (amici._symbolic.sympy_utils;
# unset is 1). Every build here is serial: AMICI 1.2.0's import pool's workers did not
# apply its patch of sympy's Pow derivative (``_monkeypatch_sympy`` patched the importing
# process only), so a parallel import generated other code, which could divide by a base
# that is zero: with 8 processes, one of three small models built different derivatives
# (dwdw) and its simulation failed where the serial build's ran (docs/BUILD_NOTES.md).
# 1.3.0's workers apply the patch; builds stay serial until a parallel import is checked
# to make the same builds.
IMPORT_NPROCS_VAR = "AMICI_IMPORT_NPROCS"
IMPORT_NPROCS = "1"

_root: Path | None = None
# The timing job this process belongs to (timing_build): the pid of the process whose
# builds are its timed ones, and the job's token, which a build it stores records.
_timing: dict[str, Any] | None = None


def configure(cache_dir: str | Path | None) -> None:
    """Use ``<cache_dir>/amici-builds`` as the store (None: no store). The worker
    calls this with the job's cache directory."""
    global _root
    _root = None if cache_dir is None else Path(cache_dir) / SUBDIR


def timing_build(on: bool = True) -> None:
    """Make this process's AMICI builds a timing job's timed ones (the worker calls it
    for a timing job, and only then): a build the store holds is compiled again on the
    timing node, in a forked child, when its stored compile took at most
    ``TIMING_RECOMPILE_SECONDS``, so the timed pre-sim is this node's compile and
    import. A trial in a forked child (a timing job's ``isolated_trial``) still imports
    the stored build: only the process that called this compiles again. A build this
    job stores (its trial's, on a miss) records the job, and the timed build takes it
    as compiled in this job, on this node, rather than compiling it a second time."""
    global _timing
    _timing = {"pid": os.getpid(), "job": os.urandom(8).hex()} if on else None


def _timed_here() -> bool:
    return _timing is not None and _timing["pid"] == os.getpid()


def _timing_job() -> str | None:
    return _timing["job"] if _timing is not None else None


def root() -> Path | None:
    """The store in use: ``$BENCH_AMICI_BUILDS`` when set (``off``, ``0`` or empty:
    none), else the configured one."""
    value = os.environ.get(ENV_VAR)
    if value is not None:
        return None if value.strip().lower() in ("", "0", "off", "no", "false") \
            else Path(value).expanduser()
    return _root


def lock_wait_seconds() -> float:
    """The longest a job waits for another job's lock, even a live holder's:
    ``$BENCH_AMICI_LOCK_WAIT``, else ``LOCK_WAIT_SECONDS`` (no bound but the job's
    own budget)."""
    try:
        return max(0.0, float(os.environ.get(LOCK_ENV_VAR, LOCK_WAIT_SECONDS)))
    except ValueError:
        return LOCK_WAIT_SECONDS


# --------------------------------------------------------------------------- #
# The key
# --------------------------------------------------------------------------- #
def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


@lru_cache(maxsize=16)
def _first_line(argv: tuple[str, ...]) -> str | None:
    """The first non-empty line ``argv`` prints, or None when it cannot run."""
    try:
        out = subprocess.run(list(argv), capture_output=True, text=True, timeout=60,
                             check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    lines = [ln.strip() for ln in (out.stdout or "").splitlines() if ln.strip()]
    return lines[0] if out.returncode == 0 and lines else None


def compiler_identity() -> str | None:
    """The first line of ``$CXX --version`` (``c++`` when CXX is unset): the
    compiler's name and version, not its path, so the same compiler in another
    environment of the same lock gives the same key. None when it cannot run."""
    return _first_line((os.environ.get("CXX") or "c++", "--version"))


def _swig() -> str | None:
    """The SWIG AMICI builds a model with: ``$SWIG``, else the interpreter's own
    (its scripts directory), else the first on PATH (as ``amici.exporters.sundials
    .compile`` finds it)."""
    return (os.environ.get("SWIG") or shutil.which("swig", path=sysconfig.get_path("scripts"))
            or shutil.which("swig"))


def tool_versions() -> dict[str, str | None]:
    """The versions of what generates and builds a model's code (``TOOLS``): a
    package's from its metadata, SWIG's and CMake's from their ``--version``."""
    from importlib.metadata import PackageNotFoundError, version

    out: dict[str, str | None] = {}
    for name in PACKAGES:
        try:
            out[name] = version(name)
        except PackageNotFoundError:
            out[name] = None
    swig = _swig()
    out["swig"] = _first_line((swig, "-version")) if swig else None
    cmake = shutil.which("cmake")
    out["cmake"] = _first_line((cmake, "--version")) if cmake else None
    return out


def build_env() -> dict[str, str | None]:
    """Each of ``BUILD_ENV`` as set (its value) or unset (None)."""
    return {k: os.environ.get(k) for k in BUILD_ENV}


def python_abi() -> str:
    """The extension ABI the build is for, e.g. ``.cpython-312-x86_64-linux-gnu.so``."""
    return str(sysconfig.get_config_var("EXT_SUFFIX") or
               f"{sys.implementation.cache_tag}-{platform.machine()}")


def key_parts(inputs: dict[str, str | Path], options: dict[str, Any], *,
              amici: str | None = None, compiler: str | None = None,
              abi: str | None = None, tools: dict[str, str | None] | None = None,
              environment: dict[str, str | None] | None = None) -> dict[str, Any]:
    """What a build depends on. ``inputs`` names each input file (its sha256 is
    taken); ``options`` is every keyword the importer is given, the module name
    included, as plain JSON. ``amici``, ``compiler``, ``abi``, ``tools`` and
    ``environment`` default to this environment's (``env.amici_version()``,
    ``compiler_identity()``, ``python_abi()``, ``tool_versions()``, ``build_env()``)."""
    if amici is None:
        from . import env

        amici = env.amici_version()
    return {
        "schema": SCHEMA,
        "inputs": {name: sha256_file(p) for name, p in sorted(inputs.items())},
        "options": plain(options),
        "amici": amici,
        "compiler": compiler if compiler is not None else compiler_identity(),
        "build_env": environment if environment is not None else build_env(),
        "tools": tools if tools is not None else tool_versions(),
        "python_abi": abi if abi is not None else python_abi(),
    }


def plain(value: Any) -> Any:
    """``value`` as plain JSON, for a key: an object (an AMICI MeasurementChannel) by
    its type and fields, anything else unknown by its ``repr``."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in sorted(value.items(), key=lambda kv: str(kv[0]))}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, Path):
        return str(value)
    if hasattr(value, "__dict__"):
        return {"type": type(value).__name__,
                **{k: plain(v) for k, v in sorted(vars(value).items())}}
    return repr(value)


def key_of(parts: dict[str, Any]) -> str:
    """The store's name for a build: the sha256 of its key parts (first 32 hex)."""
    text = json.dumps(parts, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(text.encode()).hexdigest()[:32]


def unusable(parts: dict[str, Any]) -> str | None:
    """Why a build with these parts cannot be stored or reused, or None: an AMICI
    or a compiler the harness cannot name would key builds that differ alike."""
    if not parts.get("amici"):
        return "the AMICI build cannot be identified (env.amici_version() is None)"
    if not parts.get("compiler"):
        return "the C++ compiler cannot be identified ($CXX --version failed)"
    return None


def diff_parts(a: dict[str, Any], b: dict[str, Any], prefix: str = "") -> list[str]:
    """The key parts that differ between ``a`` and ``b``, as ``path: a != b`` lines."""
    out = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k), b.get(k)
        if isinstance(x, dict) and isinstance(y, dict):
            out += diff_parts(x, y, f"{prefix}{k}.")
        elif x != y:
            out.append(f"{prefix}{k}: {x!r} != {y!r}")
    return out


def parallelism() -> dict[str, Any]:
    """How a compile here runs in parallel, for BUILD.json: AMICI_PARALLEL_COMPILE
    (CMake's build jobs; empty means every hardware thread, unset one job), the
    processes AMICI's import differentiates in (always IMPORT_NPROCS here:
    ``serial_import``), the CPUs this process may use and the one the worker pinned
    it to, if any."""
    usable = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None
    return {"amici_parallel_compile": os.environ.get("AMICI_PARALLEL_COMPILE"),
            "amici_import_nprocs": IMPORT_NPROCS,
            "usable_cpus": usable, "logical_cpus": os.cpu_count(),
            "pinned_cpu": os.environ.get("BENCH_CPU")}


@contextlib.contextmanager
def serial_import():
    """``AMICI_IMPORT_NPROCS`` set to IMPORT_NPROCS for the block (a build), and put
    back after it: a parallel import makes another model (IMPORT_NPROCS)."""
    before = os.environ.get(IMPORT_NPROCS_VAR)
    os.environ[IMPORT_NPROCS_VAR] = IMPORT_NPROCS
    try:
        yield
    finally:
        if before is None:
            os.environ.pop(IMPORT_NPROCS_VAR, None)
        else:
            os.environ[IMPORT_NPROCS_VAR] = before


def parallel_import(nprocs: Any) -> bool:
    """Whether a stated ``AMICI_IMPORT_NPROCS`` (a number, or its text) is a parallel
    import; unset (None) is AMICI's default, serial. Text that is no number counts as
    parallel, since it cannot be shown to be serial."""
    if nprocs is None or str(nprocs).strip() == "":
        return False
    try:
        return int(str(nprocs).strip()) != 1
    except ValueError:
        return True


# --------------------------------------------------------------------------- #
# The store
# --------------------------------------------------------------------------- #
def entry(store: Path, key: str) -> Path:
    return store / key


def read_build(path: Path) -> dict[str, Any] | None:
    """An entry's BUILD.json, when the entry is complete (its BUILD.json and its
    package directory are there); else None."""
    try:
        build = json.loads((path / BUILD_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    module = build.get("module")
    if not module or not (path / MODULE_DIR / module / "__init__.py").is_file():
        return None
    return build


def _signature(path: Path) -> tuple[int, int] | None:
    """What changes when a lock's holder touches it (its mtime and inode), or None.
    Read through a fresh open, which makes an NFS client revalidate the attributes
    it caches (close-to-open consistency) rather than return a minute-old mtime."""
    try:
        fd = os.open(path, os.O_RDONLY)
    except OSError:
        return None
    try:
        st = os.fstat(fd)
    finally:
        os.close(fd)
    return (st.st_mtime_ns, st.st_ino)


# The heartbeat: a process of its own, which touches the lock while its parent lives,
# and needs nothing from the parent (no import of the harness, no GIL it shares).
_HEARTBEAT = ("import os, sys, time\n"
              "path, every, parent = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])\n"
              "while os.getppid() == parent:\n"
              "    try:\n"
              "        os.utime(path)\n"
              "    except OSError:\n"
              "        pass\n"
              "    time.sleep(every)\n")


@contextlib.contextmanager
def _heartbeat(path: Path, every: float):
    """Touch ``path`` every ``every`` seconds for the block, so a job waiting for its
    lock can tell a live holder from a dead one (``locked``). The touching is done by
    a child process, not a thread: a long C call in this process that holds the GIL
    (libsbml validating a model of 17,516 reactions holds it for a minute) would stop a
    thread. The child holds no descriptor of ours, so the lock dies with this process,
    and the child ends when it sees its parent gone."""
    proc = subprocess.Popen([sys.executable, "-I", "-c", _HEARTBEAT, str(path), repr(every),
                             str(os.getpid())], stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            close_fds=True)
    try:
        yield proc
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


@contextlib.contextmanager
def _stage(text: str):
    """Name the block as the job's stage, where the job runs in ``run_isolated``'s
    child ($BENCH_STAGE_FILE), and put the stage back after it."""
    f = Path(os.environ[STAGE_ENV_VAR]) if os.environ.get(STAGE_ENV_VAR) else None
    before = None
    if f is not None:
        with contextlib.suppress(OSError):
            before = f.read_text(encoding="utf-8")
        with contextlib.suppress(OSError):
            f.write_text(text, encoding="utf-8")
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            if f is not None and before is not None:
                f.write_text(before, encoding="utf-8")
            elif f is not None:
                f.unlink(missing_ok=True)


@contextlib.contextmanager
def locked(path: Path, wait: float | None = None):
    """``flock`` on ``path`` for the block, touched while held (``_heartbeat``).
    Waits for another holder as long as that holder keeps touching it, giving up
    on one that has not for ``LOCK_STALE_SECONDS``, and after at most ``wait``
    seconds (``lock_wait_seconds()``). Yields ``{"waited": seconds, "held": bool,
    "note": why not held}``: after giving up, or on a filesystem that cannot lock,
    the block runs without the lock."""
    wait = lock_wait_seconds() if wait is None else wait
    path.parent.mkdir(parents=True, exist_ok=True)
    state: dict[str, Any] = {"waited": 0.0, "held": False, "note": None}
    with open(path, "a+") as f, contextlib.ExitStack() as waiting:
        t0 = time.perf_counter()
        seen, seen_at, began = _signature(path), t0, False
        while True:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                state["held"] = True
                break
            except BlockingIOError:
                pass
            except OSError as exc:
                if exc.errno not in (errno.ENOLCK, errno.EOPNOTSUPP, errno.EINVAL):
                    raise
                state["note"] = f"the store cannot lock ({_why(exc)}): built without the lock"
                break
            if not began:
                waiting.enter_context(_stage(WAIT_STAGE))
                began = True
            now = time.perf_counter()
            sig = _signature(path)
            if sig != seen:
                seen, seen_at = sig, now
            if now - t0 >= wait:
                state["note"] = (f"another job held the lock past {wait:g} s: built "
                                 "without it")
                break
            if now - seen_at >= LOCK_STALE_SECONDS:
                state["note"] = (f"the job holding the lock had not touched it for "
                                 f"{LOCK_STALE_SECONDS:g} s: built without it")
                break
            time.sleep(min(LOCK_POLL_SECONDS, max(0.0, wait - (now - t0))))
        waiting.close()
        state["waited"] = time.perf_counter() - t0
        try:
            with _heartbeat(path, LOCK_HEARTBEAT_SECONDS) if state["held"] \
                    else contextlib.nullcontext():
                yield state
        finally:
            if state["held"]:
                fcntl.flock(f, fcntl.LOCK_UN)


def _clean_stale(store: Path, key: str) -> None:
    """The temporary directories of earlier builders of ``key`` (killed before they
    stored it): only the lock holder calls this, so no one is writing them."""
    for p in [*store.glob(f".tmp-{key}-*"), *store.glob(f".old-{key}-*")]:
        shutil.rmtree(p, ignore_errors=True)


def _cpu_model() -> str | None:
    from . import env

    return env.host_identity().get("cpu_model")


def _owner_writable(tree: Path) -> None:
    """Every file and directory under ``tree`` writable by its owner: a copy of a
    build kept read-only would otherwise be, and could not be removed or replaced."""
    for d, dirs, files in os.walk(tree):
        for name in [*dirs, *files]:
            p = Path(d) / name
            if not p.is_symlink():
                p.chmod(p.stat().st_mode | stat.S_IWUSR)
    tree.chmod(tree.stat().st_mode | stat.S_IWUSR)


def store(store_dir: Path, key: str, parts: dict[str, Any], built: Path, sbml: Path, *,
          module: str, compile_seconds: float, label: str | None = None,
          record: dict[str, Any] | None = None, replace: bool = False) -> Path:
    """Copy the build in ``built`` (an importer's output directory) into the store as
    ``<key>``, atomically: its package ``built/<module>`` only (what importing it
    needs, without ``NOT_STORED``) into a temporary directory, then one rename. If
    another job stored ``key`` first, its entry stands and this copy is dropped,
    unless ``replace``: then the entry there (a broken one) is moved aside first and
    removed after. ``record`` adds to (or, for a build made elsewhere, corrects:
    ``cpu_model``, ``built``, ``parallelism``) what BUILD.json says of the build, which
    by default is this process's CPU, parallelism and the time now."""
    final = entry(store_dir, key)
    store_dir.mkdir(parents=True, exist_ok=True)
    tag = f"{os.getpid()}-{os.urandom(4).hex()}"
    tmp = store_dir / f".tmp-{key}-{tag}"
    old = store_dir / f".old-{key}-{tag}"
    try:
        shutil.copytree(Path(built) / module, tmp / MODULE_DIR / module,
                        ignore=shutil.ignore_patterns(*NOT_STORED))
        shutil.copyfile(sbml, tmp / SBML_FILE)
        _owner_writable(tmp)
        record = {
            "schema": SCHEMA, "key": key, "key_parts": parts, "module": module,
            "label": label, "compile_seconds": compile_seconds,
            "cpu_model": _cpu_model(), "machine": platform.machine(),
            "parallelism": parallelism(),
            "built": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
            "amici": parts.get("amici"), "compiler": parts.get("compiler"),
            # The timing job that stored it, if one did (timing_build).
            **({"job": _timing_job()} if _timing_job() else {}),
            **(record or {}),
        }
        (tmp / BUILD_FILE).write_text(json.dumps(record, indent=1, sort_keys=True,
                                                 default=str) + "\n",
                                      encoding="utf-8")
        if replace and final.exists():
            os.rename(final, old)
        try:
            os.rename(tmp, final)
        except OSError as exc:
            if exc.errno not in (errno.EEXIST, errno.ENOTEMPTY) or read_build(final) is None:
                raise
    finally:
        for p in (tmp, old):
            if p.exists():
                shutil.rmtree(p, ignore_errors=True)
    return final


def _no_paths(text: str) -> str:
    """``text`` without the words that are paths (a record is published; a path is
    local)."""
    return " ".join(w for w in str(text).split() if "/" not in w)


def _why_any(exc: BaseException) -> str:
    """Any error without the paths it may name: its type and the words of its message
    that are not paths."""
    return f"{type(exc).__name__}: {_no_paths(str(exc))}"[:300]


def _why(exc: OSError) -> str:
    """An OS error without the path it names (a record is published; a path is local)."""
    return f"{type(exc).__name__}: {getattr(exc, 'strerror', None) or exc}"[:200]


# --------------------------------------------------------------------------- #
# What an adapter calls
# --------------------------------------------------------------------------- #
@dataclass
class Build:
    """One adapter's model build: where it was imported from, what it cost, and what
    the result records about it (``fields``). ``loaded`` is what the load function
    returned (the model's module, or a model)."""
    module_dir: Path
    module: str
    hit: bool
    compile_seconds: float
    source: str  # "cache" (BUILD.json's seconds) or "measured" (this job's)
    loaded: Any = None
    load_seconds: float = 0.0
    info: dict[str, Any] = field(default_factory=dict)

    @property
    def harness_seconds(self) -> float:
        """What the store cost this job: computing the build's key, waiting for a
        lock, copying a build in, a stored build's failed import. Not AMICI's work,
        so not in ``cold_seconds``."""
        return float(self.info.get("harness_seconds") or 0.0)

    def fields(self) -> dict[str, Any]:
        return {"codegen_seconds": self.compile_seconds, "codegen_cache_hit": self.hit,
                "codegen_seconds_source": self.source, "codegen_build": dict(self.info)}


def module_name(prefix: str, parts: dict[str, Any]) -> str:
    """A module name of its own for each build: ``prefix`` and a hash of the build's
    parts (without the name), so two models in one process never share one."""
    return prefix + key_of(parts)[:10]


def timing_compile_seconds(record: dict[str, Any] | None) -> float:
    """Planning only: what a timing job will spend compiling AMICI again on the timing
    node (``timing_build``), from its correctness job's record: the longest AMICI
    compile the record names, where it is one a timing job repeats (at most
    ``TIMING_RECOMPILE_SECONDS``); 0 otherwise, and for a record from before the store
    (whose AMICI configs do not say where their compile came from)."""
    found: list[float] = []

    def walk(d: Any) -> None:
        if isinstance(d, dict):
            c = d.get("codegen_seconds")
            if "codegen_seconds_source" in d and isinstance(c, (int, float)):
                found.append(float(c))
            for v in d.values():
                walk(v)
        elif isinstance(d, list):
            for v in d:
                walk(v)

    walk((record or {}).get("measurements"))
    c = max(found, default=0.0)
    return c if c <= TIMING_RECOMPILE_SECONDS else 0.0


def cold_seconds(t0: float, engine: Any) -> float:
    """An engine's cold build + first solve since ``t0``, without what the store of
    compiled models cost it (``Build.harness_seconds``; 0 for an engine without one)."""
    build = getattr(engine, "build", None)
    spent = build.harness_seconds if isinstance(build, Build) else 0.0
    return time.perf_counter() - t0 - spent


def build(*, inputs: dict[str, str | Path], sbml: str | Path, options: dict[str, Any],
          module: str, outdir: Path, compile: Callable[[str, Path], Any],
          load: Callable[[str, Path], Any], label: str | None = None,
          unique_module: bool = False) -> Build:
    """The model's build, imported: from the store when it holds the key, else
    compiled by ``compile(module, outdir)`` into ``outdir`` (the job's scratch),
    stored, and imported from ``outdir``. ``load(module, directory)`` imports it
    (timed as ``load_seconds``); a stored build whose import fails, or an entry left
    incomplete, is built again and replaces it. A timing job's timed build compiles
    a stored build again here unless its compile was long (``timing_build``).
    ``options`` are the importer's keywords (not the module name, which is added);
    with ``unique_module``, ``module`` is a prefix completed by a hash of the other
    parts (``module_name``). Without a store, or for a build that cannot be keyed
    (``unusable``), it compiles as it always did and stores nothing."""
    store_dir = root()
    info: dict[str, Any] = {}
    spent = [0.0]  # the store's own cost to this job: harness_seconds

    def loaded(out: Build, where: Path) -> Build:
        t0 = time.perf_counter()
        out.loaded = load(out.module, where)
        out.load_seconds = time.perf_counter() - t0
        return out

    def finish(out: Build) -> Build:
        if spent[0]:
            out.info["harness_seconds"] = spent[0]
        return out

    def compile_here(why: str | None) -> Build:
        t0 = time.perf_counter()
        with serial_import():
            compile(module, outdir)
        seconds = time.perf_counter() - t0
        out = Build(outdir, module, False, seconds, "measured", info=info)
        if why:
            info["stored"] = False
            info["not_stored"] = why
        return out

    if store_dir is None and not unique_module:
        # As without the store: no key at all.
        return loaded(compile_here("no store configured"), outdir)
    # The key (the input files' sha256, the tools' versions: subprocesses) is the
    # store's cost, not AMICI's.
    t0 = time.perf_counter()
    base = key_parts(inputs, options)
    spent[0] += time.perf_counter() - t0
    info["key_seconds"] = spent[0]
    if unique_module:
        module = module_name(module, base)
    parts = {**base, "options": {**base["options"], "module": module}}
    key = key_of(parts)
    info["key"] = key
    why = unusable(parts) if store_dir is not None else "no store configured"
    if why:
        return finish(loaded(compile_here(why), outdir))

    # What identifies an entry a stored build of which did not import: its BUILD.json's
    # date and the entry directory's inode (every store makes a new directory, so a
    # rebuild, or a re-import of the same record, has a new one).
    broken: list[tuple[Any, int | None]] = []

    def identity(path: Path, rec: dict[str, Any]) -> tuple[Any, int | None]:
        try:
            return (rec.get("built"), os.stat(path).st_ino)
        except OSError:
            return (rec.get("built"), None)

    def try_hit(path: Path, rec: dict[str, Any]) -> Build | None:
        """The stored build, imported; None (and why, recorded) when it does not import."""
        out = Build(path / MODULE_DIR, module, True, float(rec["compile_seconds"]), "cache",
                    info=info)
        ident = identity(path, rec)  # before the import: another job may replace it
        t0 = time.perf_counter()
        try:
            loaded(out, path / MODULE_DIR)
        except Exception as exc:  # noqa: BLE001 - a broken entry is a miss, recorded
            spent[0] += time.perf_counter() - t0
            info["broken_entry"] = f"{type(exc).__name__}: {exc}"[:300]
            broken.append(ident)
            return None
        if "broken_entry" in info:  # an earlier entry did not import; this one did
            info["broken_entry_then_rebuilt"] = info.pop("broken_entry")
        info.update({k: rec.get(k) for k in ("built", "cpu_model", "compile_seconds", "label",
                                             "parallelism")})
        return out

    def timing_compile(rec: dict[str, Any]) -> Build | None:
        """A timing job's timed build of a stored model: compiled again on this node in
        a forked child under a bound, and imported from this job's scratch; None, with
        why, when the compile fails or overruns, so the stored build is imported."""
        import numpy as np

        from .capabilities._common import run_isolated

        stored = float(rec.get("compile_seconds") or 0.0)
        floor, factor, ceiling = TIMING_COMPILE_BUDGET_SECONDS
        budget = min(ceiling, max(floor, factor * stored))
        note = {"stored_build_not_used": {k: rec.get(k) for k in ("built", "cpu_model",
                                                                  "compile_seconds")},
                "budget_seconds": budget}

        def fn(stage):
            stage("AMICI compile on the timing node (bench.amici_cache)")
            t0 = time.perf_counter()
            compile(module, outdir)
            return np.zeros(0), {"seconds": time.perf_counter() - t0}

        res = run_isolated(fn, budget, Path(outdir).parent / f".timing-compile-{module}")
        if "error" in res:
            # A compiler's error names scratch and environment paths: left out.
            info["timing_compile_failed"] = {**note, "error": _no_paths(res["error"])[:300]}
            return None
        out = Build(outdir, module, False, float(res["config"]["seconds"]), "measured",
                    info=info)
        try:
            loaded(out, outdir)
        except Exception as exc:  # noqa: BLE001 - import the stored build instead
            info["timing_compile_failed"] = {**note, "error": f"import: {_why_any(exc)}"}
            return None
        info["compiled_for_timing"] = note
        return out

    def use(path: Path, rec: dict[str, Any], *, recompile: bool = True) -> Build | None:
        """A complete entry of this key, for this job: compiled again for a timing job's
        timed build (``timing_build``) where ``recompile``, else imported; None when it
        does not import."""
        if _timing_job() is not None and rec.get("job") == _timing_job():
            # This timing job's own trial compiled it, on this node: its seconds are
            # this job's compile.
            got = try_hit(path, rec)
            if got is not None:
                got.source = "measured"
                info["compiled_in_this_job"] = True
            return got
        if _timed_here() and float(rec.get("compile_seconds") or 0.0) <= \
                TIMING_RECOMPILE_SECONDS:
            if not recompile:
                info["timing_compile_skipped"] = (
                    "the entry was stored while this job waited for its lock: imported, "
                    "since a compile under the lock would hold up every job waiting on it")
                return try_hit(path, rec)
            got = timing_compile(rec)
            if got is not None:
                return got
        return try_hit(path, rec)

    path = entry(store_dir, key)
    rec = read_build(path)
    if rec is not None and rec.get("key") == key:
        got = use(path, rec)
        if got is not None:
            return finish(got)
    with contextlib.ExitStack() as stack:
        try:
            lock = stack.enter_context(locked(store_dir / f"{key}.lock"))
        except OSError as exc:  # a store it cannot write: build here, store nothing
            return finish(loaded(compile_here(f"the store cannot be locked: {_why(exc)}"),
                                 outdir))
        spent[0] += lock["waited"]
        info["lock_waited_seconds"] = lock["waited"]
        if lock["note"]:
            info["lock"] = lock["note"]
        # Another job may have stored it while this one waited for the lock, or have
        # replaced the broken entry this one found.
        rec = read_build(path)
        if rec is not None and rec.get("key") == key and identity(path, rec) not in broken:
            got = use(path, rec, recompile=False)
            if got is not None:
                return finish(got)
        # An entry there that is not a complete build of this key (no BUILD.json, no
        # package: an interrupted copy or removal) would refuse every later store.
        if path.exists() and (rec is None or rec.get("key") != key):
            info["incomplete_entry"] = True
        replace = "broken_entry" in info or "incomplete_entry" in info
        if lock["held"]:
            _clean_stale(store_dir, key)
        out = compile_here(None)
        t0 = time.perf_counter()
        try:
            store(store_dir, key, parts, outdir, Path(sbml), module=module,
                  compile_seconds=out.compile_seconds, label=label, replace=replace)
            info["stored"] = True
            if "broken_entry" in info:
                info["replaced_broken_entry"] = True
            if "incomplete_entry" in info:
                info["replaced_incomplete_entry"] = True
        except OSError as exc:  # a full or read-only store: the build still stands
            info["stored"] = False
            info["not_stored"] = _why(exc)
        spent[0] += time.perf_counter() - t0
        info["store_seconds"] = time.perf_counter() - t0
        return finish(loaded(out, outdir))
