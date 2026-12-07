#!/usr/bin/env python3
"""Put an AMICI model compiled outside a job into the store of compiled models.

    pixi run python tools/amici_cache_import.py BUILD_DIR --problem PROBLEM [--capability ode]

The largest models take AMICI a day or more to compile, far past any job's per-engine
budget, so they are compiled once on their own (a long allocation, no budget) and then
imported here, where every later job finds them (``bench.amici_cache``). BUILD_DIR holds
what that compile made and how:

    BUILD_DIR/amici_model/   the output directory sbml2amici wrote (its package inside)
    BUILD_DIR/model.xml      the SBML it compiled
    BUILD_DIR/BUILD.json     how: ``compile_seconds``, ``sbml2amici`` (``model_name`` and
                             the other keywords), ``amici`` (the build's label),
                             ``host_cpu``, ``built``

The import is refused unless the build is the one a job would make now: the problem is
prepared as the capability prepares it (for a ``.net`` model, BNG2.pl's network and its
SBML export) and the SBML must be byte for byte BUILD_DIR's, and every other part of the
key (the importer's keywords, the module name, the AMICI build, the compiler, the Python
ABI) must match the environment this runs in. A refusal prints the parts that differ.
BUILD.json's ``amici`` label is trusted as written: the build itself checks only AMICI's
release number when it is imported, so a label for another commit of the same release
would not be caught. The compiler is the one the build's CMake cache names; the tools'
versions and the build environment (``bench.amici_cache.TOOLS``, ``BUILD_ENV``), unless
BUILD.json gives them (``tools``, ``build_env``), are taken from the environment this
runs in, and the stored BUILD.json lists them under ``assumed_from_import_environment``.
How the compile ran in parallel is BUILD.json's ``parallelism``, else what
``--parallelism`` states, else unknown. A build whose BUILD.json, or ``--parallelism``,
says its import ran in parallel (``AMICI_IMPORT_NPROCS`` above 1), as does a long
compile's ``result.json`` beside it, is refused: that is another model than the serial
import every job makes (``bench.amici_cache.IMPORT_NPROCS``); so is one for which
nothing says how its import ran.
The store is the one jobs use: ``--cache``'s
``amici-builds/``, or ``$BENCH_AMICI_BUILDS``. The source directory is only read: the
store gets a copy of the model's package (what importing it needs), written to a
temporary directory and renamed in. ``--dry-run`` checks without copying.

Supported: the ``ode`` capability (``.net``, SBML) and ``steady_state`` (``.net``, SBML),
whose AMICI builds take the options in ``bench.capabilities.ode`` and ``steady``.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))


class ImportRefused(RuntimeError):
    pass


def wanted(capability: str, problem, ctx: dict) -> tuple[Path, str, dict]:
    """The SBML a job of ``capability`` compiles for ``problem`` now, its module name
    and the importer's keywords, prepared as the job prepares them."""
    if capability == "ode":
        from bench.capabilities import ode

        if problem.input_format == "antimony":
            raise ImportRefused("an Antimony member's SBML is written inside AMICI's own "
                                "build (libantimony): not supported here")
        prep = ode._prepare(problem, ctx)
        if prep.get("format") == "sbml":
            return Path(prep["sbml"]), ode.AMICI_MODULE, ode.amici_sbml_options(prep["proto"])
        return Path(prep["sbml"]), ode.AMICI_MODULE, dict(ode.AMICI_NET_OPTIONS)
    if capability == "steady_state":
        from bench.capabilities import steady

        prep = steady._prepare(problem, ctx)
        return Path(prep["sbml"]), steady.AMICI_STEADY_MODULE, dict(steady.AMICI_STEADY_OPTIONS)
    raise ImportRefused(f"capability {capability!r}: not supported (ode, steady_state)")


def build_compiler(src: Path) -> str | None:
    """The compiler the source build used: CMake's CMAKE_CXX_COMPILER, asked for its
    ``--version`` (None when the build tree or the compiler is gone)."""
    cache = src / "amici_model" / "build_model_ext" / "CMakeCache.txt"
    try:
        text = cache.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    m = re.search(r"^CMAKE_CXX_COMPILER:\w+=(.+)$", text, re.M)
    if not m:
        return None
    try:
        out = subprocess.run([m.group(1).strip(), "--version"], capture_output=True, text=True,
                             timeout=60, check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    lines = out.stdout.strip().splitlines()
    return lines[0].strip() if out.returncode == 0 and lines else None


def build_abi(src: Path, module: str) -> str | None:
    """The extension ABI of the source build's package: its ``_<module>`` file's suffix."""
    for so in sorted((src / "amici_model" / module).glob(f"_{module}*.so")):
        return so.name[len(f"_{module}"):]
    return None


def source_parts(src: Path, record: dict) -> tuple[dict, str]:
    """The key parts the source build was made with, from its BUILD.json and its
    files, and its module name."""
    from bench import amici_cache

    opts = dict(record.get("sbml2amici") or {})
    module = opts.pop("model_name", None) or record.get("module")
    if not module:
        raise ImportRefused(f"{src / 'BUILD.json'} names no model_name (sbml2amici.model_name)")
    # The AMICI label is the BUILD.json's own, trusted as written (the build itself
    # checks only AMICI's release number, 1.2.0, at import); the compiler is the one
    # its CMake cache names, asked for its version; the ABI its extension's suffix.
    # The tools' versions and the build environment are not in a hand-made BUILD.json:
    # this environment's stand for them (ASSUMED), and the stored BUILD.json says so.
    parts = amici_cache.key_parts({"sbml": src / "model.xml"}, opts,
                                  amici=record.get("amici") or "",
                                  compiler=build_compiler(src) or "",
                                  abi=build_abi(src, module) or "",
                                  tools=record.get("tools"),
                                  environment=record.get("build_env"))
    return {**parts, "options": {**parts["options"], "module": module}}, module


# The key parts a hand-made BUILD.json does not give, taken from this environment.
ASSUMED = ("tools", "build_env")


def import_nprocs(src: Path, record: dict, stated: dict | None) -> list[tuple[str, object]]:
    """Every statement of ``AMICI_IMPORT_NPROCS`` for the build, with where it is made:
    BUILD.json's ``parallelism.amici_import_nprocs`` or ``settings``, ``--parallelism``,
    and the ``settings`` of a long compile's ``result.json`` in BUILD_DIR or beside it."""
    out: list[tuple[str, object]] = []
    for where, d, key in (("BUILD.json parallelism", record.get("parallelism"),
                           "amici_import_nprocs"),
                          ("BUILD.json settings", record.get("settings"), "AMICI_IMPORT_NPROCS"),
                          ("--parallelism", stated, "amici_import_nprocs")):
        if isinstance(d, dict) and d.get(key) is not None:
            out.append((where, d[key]))
    for res in (src / "result.json", src.parent / "result.json"):
        try:
            settings = (json.loads(res.read_text(encoding="utf-8")) or {}).get("settings")
        except (OSError, ValueError, AttributeError):
            continue
        if isinstance(settings, dict) and settings.get("AMICI_IMPORT_NPROCS") is not None:
            out.append((str(res.name), settings["AMICI_IMPORT_NPROCS"]))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="amici_cache_import.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("build_dir", type=Path, help="amici_model/, model.xml and BUILD.json")
    ap.add_argument("--problem", required=True, help="the problem id the build is of")
    ap.add_argument("--capability", default="ode", choices=("ode", "steady_state"))
    ap.add_argument("--problems", type=Path, default=ROOT / "problems")
    ap.add_argument("--cache", type=Path, default=ROOT / ".cache",
                    help="the cache directory jobs use (the store is its amici-builds/, "
                         "unless $BENCH_AMICI_BUILDS names another, as for a job)")
    ap.add_argument("--parallelism", type=json.loads, default=None, metavar="JSON",
                    help="how the compile ran in parallel, when its BUILD.json does not say "
                         "(e.g. '{\"amici_parallel_compile\": \"\", \"pinned_cpu\": null, "
                         "\"exclusive_node\": true}'); recorded as stated")
    ap.add_argument("--dry-run", action="store_true", help="check the key, copy nothing")
    ap.add_argument("--no-load", action="store_true",
                    help="do not import the stored model afterwards to check it loads")
    args = ap.parse_args(argv)

    from bench import amici_cache, specs

    src = args.build_dir.resolve()
    try:
        record = json.loads((src / "BUILD.json").read_text(encoding="utf-8"))
        for need in ("model.xml", "amici_model"):
            if not (src / need).exists():
                raise ImportRefused(f"{src / need}: missing")
        if not isinstance(record.get("compile_seconds"), (int, float)):
            raise ImportRefused(f"{src / 'BUILD.json'}: no compile_seconds")
        problem = next((p for p in specs.load_all(args.problems) if p.id == args.problem), None)
        if problem is None:
            raise ImportRefused(f"no problem {args.problem!r} under {args.problems}")
        have, module = source_parts(src, record)
        said = import_nprocs(src, record, args.parallelism)
        parallel = [f"{where}: {v}" for where, v in said if amici_cache.parallel_import(v)]
        if parallel:
            raise ImportRefused(f"its import ran in parallel (AMICI_IMPORT_NPROCS from "
                                f"{'; '.join(parallel)}), which makes another model than a "
                                "job's serial import (bench.amici_cache.IMPORT_NPROCS)")
        if not said:
            raise ImportRefused("nothing says how its import ran: state it, e.g. --parallelism "
                                "'{\"amici_import_nprocs\": \"1\", ...}' (a parallel import "
                                "makes another model; bench.amici_cache.IMPORT_NPROCS)")
        with tempfile.TemporaryDirectory(prefix="amici-import-") as work:
            ctx = {"cache_dir": str(args.cache), "workdir": work, "subprocess_timeout": 7200.0}
            print(f"preparing {problem.id} as the {args.capability} capability does ...",
                  flush=True)
            sbml, want_module, options = wanted(args.capability, problem, ctx)
            want = amici_cache.key_parts({"sbml": sbml}, options)
            want = {**want, "options": {**want["options"], "module": want_module}}
            differ = amici_cache.diff_parts(have, want)
            if differ:
                raise ImportRefused("the build is not the one a job would make now "
                                    "(source != now):\n  " + "\n  ".join(differ))
            why = amici_cache.unusable(want)
            if why:
                raise ImportRefused(why)
            key = amici_cache.key_of(want)
            amici_cache.configure(args.cache)
            store_dir = amici_cache.root()
            if store_dir is None:
                raise ImportRefused(f"the store is off (${amici_cache.ENV_VAR})")
            dest = amici_cache.entry(store_dir, key)
            print(f"key {key}: matches (SBML sha256 {want['inputs']['sbml'][:12]}, "
                  f"module {module}, {want['amici']})")
            if amici_cache.read_build(dest) is not None:
                print(f"already stored: {dest}")
                return 0
            if args.dry_run:
                print(f"dry run: would store it as {dest}")
                return 0
            par = record.get("parallelism") or args.parallelism
            par = ({**par, "source": "BUILD.json" if record.get("parallelism") else
                    "stated at import"} if par else {"known": False})
            with amici_cache.locked(store_dir / f"{key}.lock"):
                if amici_cache.read_build(dest) is None:
                    # An entry there now is incomplete (no BUILD.json or package): it
                    # is moved aside, or it would refuse the store.
                    amici_cache.store(
                        store_dir, key, want, src / "amici_model", src / "model.xml",
                        module=module, compile_seconds=float(record["compile_seconds"]),
                        label=f"{problem.id} ({args.capability})", replace=dest.exists(),
                        record={"cpu_model": record.get("host_cpu") or record.get("cpu_model"),
                                "built": record.get("built"), "parallelism": par,
                                "imported_from": record,
                                "assumed_from_import_environment": [
                                    k for k in ASSUMED if record.get(k) is None]})
        print(f"stored {dest}")
    except ImportRefused as exc:
        print(f"amici_cache_import: refused: {exc}", file=sys.stderr)
        return 1
    if not args.no_load:
        import amici

        model = amici.import_model_module(module, str(dest / amici_cache.MODULE_DIR)).get_model()
        print(f"loads: {model.nx_rdata} states, {len(model.get_free_parameter_ids())} "
              "free parameters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
