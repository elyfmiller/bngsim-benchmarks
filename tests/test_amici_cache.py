"""bench.amici_cache, the store of compiled AMICI models, and
tools/amici_cache_import.py, which puts a build made outside a job into it.

Builds here are stand-ins: a "compile" writes a package directory the way sbml2amici
does (``<outdir>/<module>/__init__.py``). One test, marked integration, compiles a real
model with AMICI.
"""

from __future__ import annotations

import importlib.util
import json
import threading
import time
from pathlib import Path

import numpy as np
import pytest

from bench import amici_cache, env, gather
from bench.capabilities import sens_sbml

REPO = Path(__file__).resolve().parents[1]
SBML = "<sbml><model id='m'/></sbml>\n"


@pytest.fixture(autouse=True)
def _fixed_identity(monkeypatch):
    """A fixed AMICI label and compiler, so keys do not depend on the environment."""
    monkeypatch.setattr(env, "amici_version", lambda: "1.2.0 + test")
    monkeypatch.setattr(amici_cache, "compiler_identity", lambda: "g++ (test) 14.2.0")
    monkeypatch.delenv(amici_cache.ENV_VAR, raising=False)
    amici_cache.configure(None)
    yield
    amici_cache.configure(None)


@pytest.fixture
def sbml(tmp_path) -> Path:
    p = tmp_path / "job" / "model.xml"
    p.parent.mkdir(parents=True)
    p.write_text(SBML, encoding="utf-8")
    return p


class Compiler:
    """A stand-in for sbml2amici: writes the package, counts its calls."""

    def __init__(self, seconds: float = 0.0, fail: bool = False):
        self.calls = 0
        self.seconds, self.fail = seconds, fail

    def __call__(self, module: str, outdir: Path):
        self.calls += 1
        time.sleep(self.seconds)
        if self.fail:
            raise RuntimeError("compile failed")
        (outdir / module).mkdir(parents=True, exist_ok=True)
        (outdir / module / "__init__.py").write_text("", encoding="utf-8")
        (outdir / "build_model_ext").mkdir(exist_ok=True)
        (outdir / "build_model_ext" / "libmodel.a").write_bytes(b"x" * 10)
        return f"model {module}"


def _build(sbml: Path, compiler, **kw):
    kw.setdefault("options", {"generate_sensitivity_code": False})
    return amici_cache.build(inputs={"sbml": sbml}, sbml=sbml,
                             module=kw.pop("module", "bench_model"),
                             outdir=sbml.parent / "amici_model", compile=compiler, **kw)


# --------------------------------------------------------------------------- #
# The key
# --------------------------------------------------------------------------- #
def test_the_key_moves_with_every_part_and_nothing_else(sbml, tmp_path):
    base = amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False})
    assert base["amici"] == "1.2.0 + test" and base["compiler"] == "g++ (test) 14.2.0"
    assert base["inputs"]["sbml"] == amici_cache.sha256_file(sbml)
    key = amici_cache.key_of(base)
    # The same inputs from another path give the same key.
    other = tmp_path / "elsewhere.xml"
    other.write_text(SBML, encoding="utf-8")
    assert amici_cache.key_of(amici_cache.key_parts(
        {"sbml": other}, {"generate_sensitivity_code": False})) == key
    changed = tmp_path / "changed.xml"
    changed.write_text(SBML + " ", encoding="utf-8")
    variants = [
        amici_cache.key_parts({"sbml": changed}, {"generate_sensitivity_code": False}),
        amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": True}),
        amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False,
                                               "compute_conservation_laws": False}),
        amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False},
                              amici="1.2.0 + other"),
        amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False},
                              compiler="g++ (test) 15.1.0"),
        amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False},
                              abi=".cpython-313-x86_64-linux-gnu.so"),
    ]
    assert len({key, *(amici_cache.key_of(v) for v in variants)}) == 1 + len(variants)
    assert amici_cache.diff_parts(base, variants[3]) == [
        "amici: '1.2.0 + test' != '1.2.0 + other'"]


def test_compiler_flags_are_part_of_the_key(sbml, monkeypatch):
    plain = amici_cache.key_of(amici_cache.key_parts({"sbml": sbml}, {}))
    monkeypatch.setenv("AMICI_CXXFLAGS", "-O0")
    assert amici_cache.key_of(amici_cache.key_parts({"sbml": sbml}, {})) != plain


def test_a_build_named_by_nothing_is_not_stored(sbml, tmp_path):
    parts = amici_cache.key_parts({"sbml": sbml}, {}, amici="", compiler="g++")
    assert "AMICI build cannot be identified" in amici_cache.unusable(parts)
    parts = amici_cache.key_parts({"sbml": sbml}, {}, amici="1.2.0", compiler="")
    assert "compiler cannot be identified" in amici_cache.unusable(parts)


def test_a_unique_module_name_comes_from_the_other_parts(sbml, tmp_path):
    amici_cache.configure(tmp_path / "cache")
    a = _build(sbml, Compiler(), module="bench_sens_model_", unique_module=True)
    b = _build(sbml, Compiler(), module="bench_sens_model_", unique_module=True,
               options={"generate_sensitivity_code": True})
    prefix = "bench_sens_model_"
    assert a.module.startswith(prefix) and len(a.module) == len(prefix) + 10
    assert a.module != b.module
    assert _build(sbml, Compiler(), module=prefix, unique_module=True).module == a.module


# --------------------------------------------------------------------------- #
# Hit and miss
# --------------------------------------------------------------------------- #
def test_a_miss_compiles_and_stores_and_the_next_job_imports_it(sbml, tmp_path):
    amici_cache.configure(tmp_path / "cache")
    first = Compiler(seconds=0.05)
    miss = _build(sbml, first)
    assert first.calls == 1 and not miss.hit and miss.source == "measured"
    assert miss.module_dir == sbml.parent / "amici_model" and miss.value == "model bench_model"
    assert miss.compile_seconds >= 0.05
    assert miss.fields()["codegen_build"]["stored"] is True
    entry = tmp_path / "cache" / amici_cache.SUBDIR / miss.info["key"]
    rec = json.loads((entry / "BUILD.json").read_text())
    assert rec["compile_seconds"] == miss.compile_seconds and rec["module"] == "bench_model"
    assert rec["key_parts"]["options"] == {"generate_sensitivity_code": False,
                                           "module": "bench_model"}
    assert (entry / "model.xml").read_text() == SBML
    assert (entry / "amici_model" / "bench_model" / "__init__.py").is_file()
    assert not (entry / "amici_model" / "build_model_ext").exists()  # not stored

    again = Compiler()
    hit = _build(sbml, again)
    assert again.calls == 0 and hit.hit and hit.source == "cache"
    assert hit.module_dir == entry / "amici_model"
    f = hit.fields()
    assert f["codegen_cache_hit"] is True and f["codegen_seconds_source"] == "cache"
    assert f["codegen_seconds"] == rec["compile_seconds"]  # the measured cold compile
    assert f["codegen_build"]["built"] == rec["built"]
    assert f["codegen_build"]["cpu_model"] == rec["cpu_model"]


def test_without_a_store_every_job_compiles(sbml):
    c = Compiler()
    for _ in range(2):
        b = _build(sbml, c)
        assert not b.hit and b.fields()["codegen_build"]["stored"] is False
        assert b.fields()["codegen_build"]["not_stored"] == "no store configured"
    assert c.calls == 2


def test_the_environment_names_or_turns_off_the_store(sbml, tmp_path, monkeypatch):
    amici_cache.configure(tmp_path / "configured")
    monkeypatch.setenv(amici_cache.ENV_VAR, str(tmp_path / "elsewhere"))
    assert amici_cache.root() == tmp_path / "elsewhere"
    _build(sbml, Compiler())
    assert list((tmp_path / "elsewhere").iterdir()) and not (tmp_path / "configured").exists()
    monkeypatch.setenv(amici_cache.ENV_VAR, "off")
    assert amici_cache.root() is None


def test_an_unidentified_amici_compiles_and_stores_nothing(sbml, tmp_path, monkeypatch):
    amici_cache.configure(tmp_path / "cache")
    monkeypatch.setattr(env, "amici_version", lambda: None)
    b = _build(sbml, Compiler())
    assert not b.hit and "cannot be identified" in b.fields()["codegen_build"]["not_stored"]
    assert not (tmp_path / "cache").exists()


def test_a_failed_compile_leaves_no_entry(sbml, tmp_path):
    amici_cache.configure(tmp_path / "cache")
    with pytest.raises(RuntimeError, match="compile failed"):
        _build(sbml, Compiler(fail=True))
    store = tmp_path / "cache" / amici_cache.SUBDIR
    assert [p.name for p in store.iterdir() if not p.name.endswith(".lock")] == []


def test_an_incomplete_entry_is_no_hit_and_a_stale_copy_is_cleared(sbml, tmp_path):
    amici_cache.configure(tmp_path / "cache")
    parts = amici_cache.key_parts({"sbml": sbml}, {"generate_sensitivity_code": False})
    parts["options"]["module"] = "bench_model"
    key = amici_cache.key_of(parts)
    store = tmp_path / "cache" / amici_cache.SUBDIR
    stale = store / f".tmp-{key}-123-dead"  # a builder killed mid-copy
    (stale / "amici_model").mkdir(parents=True)
    c = Compiler()
    b = _build(sbml, c)
    assert c.calls == 1 and not b.hit and b.info["key"] == key
    assert not stale.exists()
    # An entry without its BUILD.json (none is ever renamed in so) is not complete.
    (store / key / "BUILD.json").unlink()
    assert amici_cache.read_build(store / key) is None


def test_storing_a_key_another_job_stored_first_keeps_theirs(sbml, tmp_path):
    store = tmp_path / "store"
    built = tmp_path / "built"
    Compiler()("bench_model", built)
    parts = {"options": {"module": "bench_model"}}
    first = amici_cache.store(store, "k", parts, built, sbml, module="bench_model",
                              compile_seconds=1.0)
    again = amici_cache.store(store, "k", parts, built, sbml, module="bench_model",
                              compile_seconds=2.0)
    assert first == again
    assert json.loads((first / "BUILD.json").read_text())["compile_seconds"] == 1.0
    assert [p.name for p in store.iterdir()] == ["k"]  # no temporary copy left


def test_a_read_only_build_is_stored_writable(sbml, tmp_path):
    built = tmp_path / "built"
    Compiler()("bench_model", built)
    for p in sorted(built.rglob("*"), reverse=True):
        p.chmod(0o555 if p.is_dir() else 0o444)
    built.chmod(0o555)
    try:
        e = amici_cache.store(tmp_path / "store", "k", {}, built, sbml, module="bench_model",
                              compile_seconds=1.0)
        assert (e / "amici_model" / "bench_model").stat().st_mode & 0o200
    finally:
        for p in [built, *built.rglob("*")]:
            p.chmod(0o755)


def test_a_job_waits_for_the_one_building_its_key_then_imports_it(sbml, tmp_path):
    amici_cache.configure(tmp_path / "cache")
    builder = Compiler(seconds=0.5)
    out: dict = {}
    t = threading.Thread(target=lambda: out.setdefault("first", _build(sbml, builder)))
    t.start()
    time.sleep(0.2)  # the first job holds the lock, compiling
    second = Compiler()
    b = _build(sbml, second)
    t.join()
    assert builder.calls == 1 and second.calls == 0
    assert not out["first"].hit and b.hit
    assert b.info["waited_seconds"] > 0.1


# --------------------------------------------------------------------------- #
# What results and reports say about it
# --------------------------------------------------------------------------- #
def test_chunks_of_one_build_count_its_compile_once():
    measured = {"codegen_seconds": 100.0, "codegen_cache_hit": False,
                "codegen_seconds_source": "measured", "load_seconds": 1.0}
    cached = {"codegen_seconds": 100.0, "codegen_cache_hit": True,
              "codegen_seconds_source": "cache", "load_seconds": 2.0}
    out = sens_sbml._first_config([measured, cached, cached])
    assert out["codegen_seconds"] == 100.0 and out["codegen_cache_hit"] is False
    assert out["codegen_seconds_source"] == "measured" and out["load_seconds"] == 5.0
    out = sens_sbml._first_config([cached, cached])
    assert out["codegen_seconds"] == 100.0 and out["codegen_cache_hit"] is True
    assert out["codegen_seconds_source"] == "cache"
    # Without the store's fields (every chunk compiled), the chunks' compiles add up.
    plain = {"codegen_seconds": 10.0, "load_seconds": 1.0}
    assert sens_sbml._first_config([plain, plain])["codegen_seconds"] == 20.0


def test_a_report_marks_a_stored_build(tmp_path):
    m = {"references": {"amici": {
        "codegen_seconds": 80000.0, "load_seconds": 2.0, "codegen_seconds_source": "cache",
        "codegen_build": {"cpu_model": "Some CPU"}}, "roadrunner": {
        "codegen_seconds": 3.0, "load_seconds": 1.0}}}
    pre = gather._presim(m)
    assert pre["amici"]["codegen_from"] == "stored build, built on Some CPU"
    assert "codegen_from" not in pre["roadrunner"]
    total, parts = gather._presim_cells(pre["amici"])
    assert "[stored build, built on Some CPU]" in parts and total
    assert "[" not in gather._presim_cells(pre["roadrunner"])[1]


# --------------------------------------------------------------------------- #
# tools/amici_cache_import.py
# --------------------------------------------------------------------------- #
def _tool():
    spec = importlib.util.spec_from_file_location("amici_cache_import",
                                                  REPO / "tools" / "amici_cache_import.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def long_build(tmp_path) -> Path:
    """A build made outside a job, as the long compiles leave one."""
    src = tmp_path / "long-build"
    Compiler()("bench_model", src / "amici_model")
    (src / "amici_model" / "bench_model" / "_bench_model.cpython-312-x86_64-linux-gnu.so"
     ).write_bytes(b"\x7fELF")
    (src / "model.xml").write_text(SBML, encoding="utf-8")
    (src / "BUILD.json").write_text(json.dumps({
        "sbml2amici": {"model_name": "bench_model", "generate_sensitivity_code": False},
        "amici": "1.2.0 + test", "compile_seconds": 80872.7, "host_cpu": "Long CPU",
        "built": "2026-12-05T13:51:08-0700"}), encoding="utf-8")
    return src


def _point_tool_at(tool, monkeypatch, sbml: Path, options: dict):
    monkeypatch.setattr(tool, "wanted", lambda cap, problem, ctx: (sbml, "bench_model", options))
    monkeypatch.setattr(tool, "build_compiler", lambda src: "g++ (test) 14.2.0")
    monkeypatch.setattr(amici_cache, "python_abi", lambda: ".cpython-312-x86_64-linux-gnu.so")


def test_the_import_tool_stores_a_matching_long_build(long_build, sbml, tmp_path,
                                                      monkeypatch, capsys):
    tool = _tool()
    _point_tool_at(tool, monkeypatch, sbml, {"generate_sensitivity_code": False})
    cache = tmp_path / "cache"
    args = [str(long_build), "--problem", "kinetic_proofreading_hlavacek2001",
            "--problems", str(REPO / "problems"), "--cache", str(cache), "--no-load"]
    assert tool.main([*args, "--dry-run"]) == 0
    assert "would store it" in capsys.readouterr().out and not cache.exists()
    assert tool.main(args) == 0
    (entry,) = [p for p in (cache / amici_cache.SUBDIR).iterdir() if p.is_dir()]
    rec = json.loads((entry / "BUILD.json").read_text())
    assert rec["compile_seconds"] == 80872.7 and rec["cpu_model"] == "Long CPU"
    assert rec["built"] == "2026-12-05T13:51:08-0700" and rec["imported_from"]["host_cpu"]
    assert not (entry / "amici_model" / "build_model_ext").exists()
    # A job with this SBML and these options now hits it, with the long compile's seconds.
    amici_cache.configure(cache)
    monkeypatch.setattr(amici_cache, "python_abi", lambda: ".cpython-312-x86_64-linux-gnu.so")
    b = _build(sbml, Compiler())
    assert b.hit and b.compile_seconds == 80872.7 and b.module_dir == entry / "amici_model"


def test_the_import_tool_refuses_a_build_a_job_would_not_make(long_build, tmp_path,
                                                              monkeypatch, capsys):
    tool = _tool()
    other = tmp_path / "now.xml"
    other.write_text(SBML.replace("m", "n"), encoding="utf-8")
    _point_tool_at(tool, monkeypatch, other, {"generate_sensitivity_code": False,
                                              "compute_conservation_laws": False})
    rc = tool.main([str(long_build), "--problem", "kinetic_proofreading_hlavacek2001",
                    "--problems", str(REPO / "problems"), "--cache", str(tmp_path / "cache"),
                    "--no-load"])
    err = capsys.readouterr().err
    assert rc == 1 and "refused" in err
    assert "inputs.sbml:" in err and "options.compute_conservation_laws: None != False" in err
    assert not (tmp_path / "cache").exists()


# --------------------------------------------------------------------------- #
# A real AMICI build, stored and imported again
# --------------------------------------------------------------------------- #
@pytest.mark.integration
def test_a_real_amici_build_is_reused(tmp_path, monkeypatch):
    pytest.importorskip("amici")
    monkeypatch.undo()  # this environment's own AMICI and compiler
    from bench.capabilities import ode
    from bench.cli import _AMICI_SELFTEST

    text = _AMICI_SELFTEST.split('SBML = """', 1)[1].split('"""', 1)[0]
    amici_cache.configure(tmp_path / "cache")
    proto = {"t_start": 0.0, "t_end": 1.0, "n_steps": 2, "rtol": 1e-8, "atol": 1e-10}
    runs = []
    for job in ("a", "b"):
        sbml = tmp_path / job / "model.xml"
        sbml.parent.mkdir()
        sbml.write_text(text, encoding="utf-8")
        eng = ode.AmiciODE(sbml, ["A", "B"], {"A": "A", "B": "B"}, proto)
        runs.append((eng.config(), eng.run()))
    (first, x1), (second, x2) = runs
    assert first["codegen_cache_hit"] is False and second["codegen_cache_hit"] is True
    assert second["codegen_seconds"] == first["codegen_seconds"]
    assert second["codegen_seconds_source"] == "cache"
    np.testing.assert_array_equal(x1, x2)
    amici_cache.configure(None)


def test_a_store_it_cannot_write_still_builds_and_names_no_path(sbml, tmp_path):
    store = tmp_path / "cache" / amici_cache.SUBDIR
    store.mkdir(parents=True)
    store.chmod(0o555)
    try:
        amici_cache.configure(tmp_path / "cache")
        b = _build(sbml, Compiler())
        assert not b.hit and b.fields()["codegen_build"]["stored"] is False
        why = b.fields()["codegen_build"]["not_stored"]
        assert "PermissionError" in why and str(tmp_path) not in why
    finally:
        store.chmod(0o755)
