"""Compiled AMICI models, stored once and reused by every later job.

AMICI turns a model into C++ and compiles it into a Python extension
(``sbml2amici``) before it can solve anything: seconds for a small model, a day
for the largest ``.net`` exports. What it builds depends only on what it is
given, so a build is stored under a key of exactly those inputs and any later
job with the same key imports it instead of building it again:

- the sha256 of each input file's bytes (the SBML; for a PEtab problem, every
  PEtab table too),
- the AMICI build (``env.amici_version()``, which names a patched build by its
  fork commit),
- every option the adapter passes to the importer (``generate_sensitivity_code``,
  ``compute_conservation_laws``, the observation model, fixed parameters, the
  module name, ...),
- the C++ compiler (the first line of ``$CXX --version``) and the AMICI_CXXFLAGS /
  AMICI_LDFLAGS it is given,
- the Python ABI the extension is built for (its ``EXT_SUFFIX``).

A cached build is the same binary a fresh one would be, so a hit changes no
trajectory and no verdict. It changes what a job spends before its first solve,
which the result says: the AMICI ``config`` records ``codegen_cache_hit``, and on a
hit ``codegen_seconds`` is the cold compile's seconds *measured when the build was
made* (``BUILD.json``), with ``codegen_seconds_source = "cache"`` and the build's CPU
and date in ``codegen_build``; ``load_seconds`` is still the import measured in this
job. A miss compiles as before (``codegen_seconds_source = "measured"``) and stores
the build. In a correctness job the engine's wall budget then covers only what it
ran: the import and the solves on a hit, the compile too on a miss.

The store, under the job's cache directory (``bench run --cache``) unless
``$BENCH_AMICI_BUILDS`` names another (``off`` turns it off)::

    amici-builds/<key>/
        amici_model/     the model's package directory (import_model_module's path)
        model.xml        the SBML it was built from
        BUILD.json       the key's parts, the compile's measured seconds, CPU, date
    amici-builds/<key>.lock      held by the job building <key>
    amici-builds/.tmp-<key>-*    a build being stored

A job builds in its own node-local scratch, as without the store (the compile
seconds are the compile's, not the shared filesystem's), then copies the build
into a temporary directory of the store and renames it to ``<key>`` in one step,
so a reader sees either no entry or a complete one. ``<key>.lock`` (``flock``,
which an NFS client passes to the server's lock manager) is held from the check
through the store, so two jobs never build one key at once: the second waits and
then finds the first one's build, a hit. A job killed while building leaves its
temporary directory behind, which the next builder of that key removes. The
CMake build tree (``build_model_ext``) is not stored: the import needs only the
package directory.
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

SCHEMA = 1
SUBDIR = "amici-builds"
ENV_VAR = "BENCH_AMICI_BUILDS"
MODULE_DIR = "amici_model"
BUILD_FILE = "BUILD.json"
SBML_FILE = "model.xml"
# What a stored build leaves out: CMake's build tree, a copy of what the package holds.
NOT_STORED = ("build_model_ext",)
# Build flags AMICI reads from the environment, which change what it compiles.
BUILD_ENV = ("AMICI_CXXFLAGS", "AMICI_LDFLAGS")

_root: Path | None = None


def configure(cache_dir: str | Path | None) -> None:
    """Use ``<cache_dir>/amici-builds`` as the store (None: no store). The worker
    calls this with the job's cache directory."""
    global _root
    _root = None if cache_dir is None else Path(cache_dir) / SUBDIR


def root() -> Path | None:
    """The store in use: ``$BENCH_AMICI_BUILDS`` when set (``off``, ``0`` or empty:
    none), else the configured one."""
    value = os.environ.get(ENV_VAR)
    if value is not None:
        return None if value.strip().lower() in ("", "0", "off", "no", "false") \
            else Path(value).expanduser()
    return _root


# --------------------------------------------------------------------------- #
# The key
# --------------------------------------------------------------------------- #
def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


@lru_cache(maxsize=8)
def _compiler_identity(cxx: str) -> str | None:
    try:
        out = subprocess.run([cxx, "--version"], capture_output=True, text=True, timeout=60,
                             check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    first = (out.stdout or "").strip().splitlines()
    return first[0].strip() if out.returncode == 0 and first else None


def compiler_identity() -> str | None:
    """The first line of ``$CXX --version`` (``c++`` when CXX is unset): the
    compiler's name and version, not its path, so the same compiler in another
    environment of the same lock gives the same key. None when it cannot run."""
    return _compiler_identity(os.environ.get("CXX") or "c++")


def python_abi() -> str:
    """The extension ABI the build is for, e.g. ``.cpython-312-x86_64-linux-gnu.so``."""
    return str(sysconfig.get_config_var("EXT_SUFFIX") or
               f"{sys.implementation.cache_tag}-{platform.machine()}")


def key_parts(inputs: dict[str, str | Path], options: dict[str, Any], *,
              amici: str | None = None, compiler: str | None = None,
              abi: str | None = None) -> dict[str, Any]:
    """What a build depends on. ``inputs`` names each input file (its sha256 is
    taken); ``options`` is every keyword the importer is given, the module name
    included, as plain JSON. ``amici``, ``compiler`` and ``abi`` default to this
    environment's (``env.amici_version()``, ``compiler_identity()``,
    ``python_abi()``)."""
    if amici is None:
        from . import env

        amici = env.amici_version()
    return {
        "schema": SCHEMA,
        "inputs": {name: sha256_file(p) for name, p in sorted(inputs.items())},
        "options": json.loads(json.dumps(options, sort_keys=True, default=str)),
        "amici": amici,
        "compiler": compiler if compiler is not None else compiler_identity(),
        "build_env": {k: os.environ[k] for k in BUILD_ENV if os.environ.get(k)},
        "python_abi": abi if abi is not None else python_abi(),
    }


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


@contextlib.contextmanager
def locked(path: Path):
    """``flock`` on ``path`` for the block, waiting for another holder. The time
    spent waiting is yielded (seconds, set when the lock is taken)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    waited = [0.0]
    with open(path, "a+") as f:
        t0 = time.perf_counter()
        try:
            fcntl.flock(f, fcntl.LOCK_EX)
        except OSError as exc:  # a filesystem that cannot lock: build unlocked
            if exc.errno not in (errno.ENOLCK, errno.EOPNOTSUPP, errno.EINVAL):
                raise
            waited[0] = -1.0
            yield waited
            return
        waited[0] = time.perf_counter() - t0
        try:
            yield waited
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def _clean_stale(store: Path, key: str) -> None:
    """The temporary directories of earlier builders of ``key`` (killed before they
    stored it): only the lock holder calls this, so no one is writing them."""
    for p in store.glob(f".tmp-{key}-*"):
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
          record: dict[str, Any] | None = None) -> Path:
    """Copy the build in ``built`` (an importer's output directory) into the store as
    ``<key>``, atomically: into a temporary directory first, then one rename. If
    another job stored ``key`` first, its entry stands and this copy is dropped.
    ``record`` adds to (or, for a build made elsewhere, corrects: ``cpu_model``,
    ``built``) what BUILD.json says of the build, which by default is this process's
    CPU and the time now."""
    final = entry(store_dir, key)
    store_dir.mkdir(parents=True, exist_ok=True)
    tmp = store_dir / f".tmp-{key}-{os.getpid()}-{os.urandom(4).hex()}"
    try:
        shutil.copytree(built, tmp / MODULE_DIR, ignore=shutil.ignore_patterns(*NOT_STORED))
        shutil.copyfile(sbml, tmp / SBML_FILE)
        _owner_writable(tmp)
        record = {
            "schema": SCHEMA, "key": key, "key_parts": parts, "module": module,
            "label": label, "compile_seconds": compile_seconds,
            "cpu_model": _cpu_model(), "machine": platform.machine(),
            "built": dt.datetime.now(dt.UTC).isoformat(timespec="seconds"),
            "amici": parts.get("amici"), "compiler": parts.get("compiler"),
            **(record or {}),
        }
        (tmp / BUILD_FILE).write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                                      encoding="utf-8")
        try:
            os.rename(tmp, final)
        except OSError as exc:
            if exc.errno not in (errno.EEXIST, errno.ENOTEMPTY) or read_build(final) is None:
                raise
    finally:
        if tmp.exists():
            shutil.rmtree(tmp, ignore_errors=True)
    return final


# --------------------------------------------------------------------------- #
# What an adapter calls
# --------------------------------------------------------------------------- #
def _why(exc: OSError) -> str:
    """An OS error without the path it names (a record is published; a path is local)."""
    return f"{type(exc).__name__}: {exc.strerror or exc}"[:200]


@dataclass
class Build:
    """One adapter's model build: where to import it from, what it cost, and what
    the result records about it (``fields``)."""
    module_dir: Path
    module: str
    hit: bool
    compile_seconds: float
    source: str  # "cache" (BUILD.json's seconds) or "measured" (this job's)
    value: Any = None  # what the build function returned (a miss only)
    info: dict[str, Any] = field(default_factory=dict)

    def fields(self) -> dict[str, Any]:
        return {"codegen_seconds": self.compile_seconds, "codegen_cache_hit": self.hit,
                "codegen_seconds_source": self.source, "codegen_build": dict(self.info)}


def module_name(prefix: str, parts: dict[str, Any]) -> str:
    """A module name of its own for each build: ``prefix`` and a hash of the build's
    parts (without the name), so two models in one process never share one."""
    return prefix + key_of(parts)[:10]


def build(*, inputs: dict[str, str | Path], sbml: str | Path, options: dict[str, Any],
          module: str, outdir: Path, compile: Callable[[str, Path], Any],
          label: str | None = None, unique_module: bool = False) -> Build:
    """The model's build: imported from the store when it holds the key, else
    compiled by ``compile(module, outdir)`` into ``outdir`` (the job's scratch) and
    stored. ``options`` are the importer's keywords (not the module name, which is
    added); with ``unique_module``, ``module`` is a prefix completed by a hash of the
    other parts (``module_name``). Without a store, or for a build that cannot be
    keyed (``unusable``), it compiles as it always did and stores nothing."""
    store_dir = root()
    info: dict[str, Any] = {}

    def compile_here(why: str | None) -> Build:
        t0 = time.perf_counter()
        value = compile(module, outdir)
        seconds = time.perf_counter() - t0
        out = Build(outdir, module, False, seconds, "measured", value, {**info})
        if why:
            out.info["stored"] = False
            out.info["not_stored"] = why
        return out

    if store_dir is None and not unique_module:
        return compile_here("no store configured")  # as without the store: no key at all
    base = key_parts(inputs, options)
    if unique_module:
        module = module_name(module, base)
    parts = {**base, "options": {**base["options"], "module": module}}
    key = key_of(parts)
    info["key"] = key
    why = unusable(parts) if store_dir is not None else "no store configured"
    if why:
        return compile_here(why)

    def hit(path: Path, rec: dict[str, Any], waited: float | None) -> Build:
        info.update({"built": rec.get("built"), "cpu_model": rec.get("cpu_model"),
                     "compile_seconds": rec.get("compile_seconds"),
                     "label": rec.get("label")})
        if waited and waited > 0:
            info["waited_seconds"] = waited
        return Build(path / MODULE_DIR, module, True, float(rec["compile_seconds"]), "cache",
                     None, info)

    path = entry(store_dir, key)
    rec = read_build(path)
    if rec is not None and rec.get("key") == key:
        return hit(path, rec, None)
    with contextlib.ExitStack() as stack:
        try:
            waited = stack.enter_context(locked(store_dir / f"{key}.lock"))[0]
        except OSError as exc:  # a store it cannot write: build here, store nothing
            return compile_here(f"the store cannot be locked: {_why(exc)}")
        # Another job may have stored it while this one waited for the lock.
        rec = read_build(path)
        if rec is not None and rec.get("key") == key:
            return hit(path, rec, waited)
        if waited >= 0:
            _clean_stale(store_dir, key)
        out = compile_here(None)
        try:
            store(store_dir, key, parts, outdir, Path(sbml), module=module,
                  compile_seconds=out.compile_seconds, label=label)
            out.info["stored"] = True
        except OSError as exc:  # a full or read-only store: the build still stands
            out.info["stored"] = False
            out.info["not_stored"] = _why(exc)
        return out
