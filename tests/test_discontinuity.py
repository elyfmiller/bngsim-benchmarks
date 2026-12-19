"""The discontinuity standards set: the vendored suite is bngsim's, byte for
byte; the points are the ones the set promises; each run is classed as its
record says; and a slice runs on both engines."""

from __future__ import annotations

import json
import re
import types
import urllib.request
from pathlib import Path

import pytest

from bench import discontinuity as D
from bench.fetch import sha256_file

# ── The vendored suite ──────────────────────────────────────────────────────


def test_record_names_the_release_and_a_full_commit():
    rec = D.suite_record()
    assert re.fullmatch(r"[0-9a-f]{40}", rec["commit"])
    assert rec["upstream"] == "lanl/bngsim"
    assert rec["path"] == "parity_checks/discontinuity"
    assert rec["ref"] == "v0.20.0"


def test_every_vendored_file_matches_its_recorded_sha256():
    rec = D.suite_record()
    on_disk = sorted(str(p.relative_to(D.SUITE)) for p in D.SUITE.rglob("*")
                     if p.is_file() and p.name != "VENDOR.json" and "__pycache__" not in p.parts)
    assert on_disk == sorted(rec["files"]), "a file was added to or removed from the copy"
    for name, want in rec["files"].items():
        assert sha256_file(D.SUITE / name) == want, f"discontinuity/{name} was edited"


@pytest.mark.network
def test_vendored_files_match_upstream_at_the_recorded_commit():
    rec = D.suite_record()
    for name in rec["files"]:
        url = (f"https://raw.githubusercontent.com/{rec['upstream']}/{rec['commit']}/"
               f"{rec['path']}/{name}")
        req = urllib.request.Request(url, headers={"User-Agent": "bngsim-benchmarks"})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        assert (D.SUITE / name).read_bytes() == body, f"{name} differs from {url}"


# ── The points ──────────────────────────────────────────────────────────────


def test_the_set_holds_every_case_and_its_ode_time_courses():
    cases = D.cases()
    assert len(cases) == 102
    assert len({c.name for c in cases}) == len(cases)
    total = sum(len(D.points(c)) for c in cases)
    assert total == 15326
    for c in cases:
        for p in D.points(c):
            assert p.engine == "ode"
            assert type(p.grid).__name__ != "SteadyState"


def test_the_points_keep_what_the_suite_leaves_out():
    """The suite's nightly drops the points whose outcome turns on the step
    sequence; the set keeps them, and their rows say why the suite drops them."""
    kept = 0
    for c in D.cases():
        keys = {c.key(p) for p in D.points(c)}
        for key in c.exclude:
            kept += key in keys
    assert kept > 0


def test_a_slice_is_drawn_from_the_cases_points():
    for c in D.cases():
        keys = {c.key(p) for p in D.points(c)}
        assert all(c.key(p) in keys for p in D.slice_points(c))


def test_select_by_name_family_and_shard():
    names = [c.name for c in D.select("step_state")]
    assert "step_state" in names and all("step_state" in n for n in names)
    assert {c.family for c in D.select(family="slide")} == {"slide"}
    shards = [{c.name for c in D.select(shard=f"{i}/3")} for i in (1, 2, 3)]
    assert set().union(*shards) == {c.name for c in D.cases()}
    assert sum(len(s) for s in shards) == len(D.cases())
    with pytest.raises(ValueError):
        D.select(shard="4/3")


# ── Classing a run ──────────────────────────────────────────────────────────


def rec(outcome: str, **kw) -> dict:
    return {"outcome": outcome, "note": "", "subclass": None, "warnings": [],
            "logged": [], "notices": [], "owes_refusal": False, **kw}


@pytest.mark.parametrize(("row", "want"), [
    (rec("PASS"), "right"),
    (rec("PASS", note="refused as owed (no answer): x"), "refused_as_owed"),
    (rec("PASS", note="refused as permitted (slide): x"), "refused"),
    (rec("DIFF", owes_refusal=True), "answered_where_none_exists"),
    (rec("DIFF"), "wrong_silent"),
    (rec("DIFF", warnings=["DeprecationWarning"]), "wrong_silent"),
    (rec("DIFF", warnings=["RuntimeWarning"]), "wrong_warned"),
    (rec("UNSUPPORTED", subclass="amici:cannot_express"), "cannot_express"),
    (rec("UNSUPPORTED", subclass="SensitivityUnsupportedError"), "refused"),
    (rec("TIMEOUT"), "timeout"),
    (rec("REFERENCE_FAILED"), "reference_failed"),
    (rec("EXCEPTION", subclass="crashed"), "crashed"),
    (rec("EXCEPTION", subclass="harness:child"), "harness_error"),
    (rec("EXCEPTION", subclass="solver"), "solver_failure"),
    (rec("EXCEPTION", subclass="amici:AMICI_TOO_MUCH_WORK"), "solver_failure"),
    (rec("SOMETHING_NEW"), "harness_error"),
])
def test_classify(row, want):
    assert D.classify(row) == want
    assert want in D.CLASSES


def notice(code: str, category: str = "log") -> dict:
    return {"code": code, "category": category, "message": "m"}


def test_a_notice_whose_code_says_the_numbers_stand_is_no_warning():
    row = rec("DIFF", notices=[notice("jacobian.difference_quotient_retry")],
              logged=[{"logger": "bngsim", "level": "WARNING", "message": "retried"}])
    assert D.warned_by(row) == []
    assert D.classify(row) == "wrong_silent"


def test_a_notice_that_warns_of_the_result_is_a_warning():
    row = rec("DIFF", notices=[notice("solver.roundoff_steps", "RoundoffStepWarning")],
              warnings=["RoundoffStepWarning"])
    assert D.warned_by(row) == ["notice:solver.roundoff_steps"]
    assert D.classify(row) == "wrong_warned"


def test_the_declined_sensitivity_rhs_is_a_warning():
    """bngsim's advice for this code says the columns stand, but it gives the
    same code where its message says every column is wrong after a crossing."""
    assert "sens.rhs_difference_quotient" not in D.NUMBERS_STAND
    row = rec("DIFF", notices=[notice("sens.rhs_difference_quotient")])
    assert D.classify(row) == "wrong_warned"


def test_a_warning_no_notice_accounts_for_counts():
    row = rec("DIFF", notices=[notice("codegen.failed", "CodegenWarning")],
              warnings=["CodegenWarning", "RuntimeWarning"])
    assert D.warned_by(row) == ["warning:RuntimeWarning"]


def test_a_line_amici_logs_is_a_warning():
    row = rec("DIFF", logged=[{"logger": "amici.sim.sundials._swig_wrappers",
                               "level": "WARNING", "message": "[CVODES] slow"}])
    assert D.warned_by(row) == ["log:amici.sim.sundials._swig_wrappers"]
    assert D.classify(row) == "wrong_warned"


def test_numbers_stand_codes_are_bngsims_and_say_so():
    notices = pytest.importorskip("bngsim._notices")
    for code in D.NUMBERS_STAND:
        assert code in notices.CODES, f"{code} is not one of bngsim's notice codes"
        advice = notices.ACTIONS[code]
        assert advice.startswith(("Nothing to fix", "The numbers stand", "Where the message",
                                  "Fix or unset")), f"{code}: {advice}"


def test_record_keeps_what_a_reader_needs():
    case = D.by_name()["step_state"]
    p = D.points(case)[0]
    r = D.record(case, p, "bngsim", "DIFF", note="n", seconds=0.5,
                 extra={"warnings": ["RuntimeWarning"], "state_ratio": 3.0})
    for k in ("case", "family", "key", "engine", "row", "rtol", "grid", "sens", "reference",
              "outcome", "note", "seconds", "warnings", "logged", "notices", "state_ratio",
              "owes_refusal", "known", "left_out_by_suite", "warned_by", "class"):
        assert k in r
    assert r["class"] == "wrong_warned"
    json.dumps(r, default=str)


# ── The watchdog ────────────────────────────────────────────────────────────


def test_watch_reports_a_clean_child(tmp_path):
    def fn(stage):
        stage("a")
        print("to the log, not the console")

    assert D._watch(fn, tmp_path, point_budget=30) == {"ok": True}
    assert "to the log" in (tmp_path / "child.log").read_text()


def test_watch_kills_a_stage_past_its_budget(tmp_path):
    def fn(stage):
        import time

        stage("fast")
        stage("slow")
        time.sleep(60)

    assert D._watch(fn, tmp_path, point_budget=1.0, poll=0.05) == {"timeout": "slow"}


def test_watch_reports_an_error_and_a_crash(tmp_path):
    def boom(stage):
        stage("x")
        raise RuntimeError("no")

    def die(stage):
        import os
        import signal

        stage("y")
        os.kill(os.getpid(), signal.SIGKILL)

    got = D._watch(boom, tmp_path / "a", point_budget=30)
    assert got["stage"] == "x" and "RuntimeError: no" in got["error"]
    got = D._watch(die, tmp_path / "b", point_budget=30)
    assert got["stage"] == "y" and "signal 9" in got["crashed"]


def test_run_case_records_a_timeout_and_goes_on(tmp_path, monkeypatch):
    """A point the watchdog kills is recorded as a time-out, and the next child
    starts from the point after it."""
    case = D.by_name()["step_state"]
    keys = [case.key(p) for p in D.points(case)[:3]]

    def fake_job(case_name, engine, rows, amici_cache, todo):
        def fn(stage):
            import time

            for key in todo:
                stage(key)
                if key == keys[1]:
                    time.sleep(60)
                p = {case.key(q): q for q in D.points(case)}[key]
                with rows.open("a") as fh:
                    fh.write(json.dumps(D.record(case, p, engine, "PASS"), default=str) + "\n")
        return fn

    monkeypatch.setattr(D, "_case_job", fake_job)
    got = D.run_case(case, "bngsim", keys, tmp_path, tmp_path / "cache", point_budget=1.0,
                     log=lambda s: None)
    assert [D.classify(r) for r in sorted(got, key=lambda r: keys.index(r["key"]))] == [
        "right", "timeout", "right"]


def test_summarize_counts_by_engine_and_family(tmp_path):
    case = D.by_name()["step_state"]
    p = D.points(case)[0]
    for engine, outcome in (("bngsim", "PASS"), ("amici", "DIFF")):
        path = D.rows_path(tmp_path, engine, case.name)
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(D.record(case, p, engine, outcome), default=str) + "\n")
    out = D.summarize(types.SimpleNamespace(results=tmp_path))
    assert out["counts"] == {"bngsim": {"right": 1}, "amici": {"wrong_silent": 1}}
    assert out["by_family"]["amici"] == {case.family: {"wrong_silent": 1}}
    assert out["suite"]["ref"] == "v0.20.0"
    assert json.loads((tmp_path / "record.json").read_text())["name"] == "discontinuity"


# ── A slice on both engines ─────────────────────────────────────────────────


@pytest.mark.integration
def test_a_slice_runs_on_both_engines(tmp_path, monkeypatch):
    pytest.importorskip("bngsim")
    pytest.importorskip("amici")
    monkeypatch.setenv("BNGSIM_CODEGEN_CACHE_DIR", str(tmp_path / "codegen"))
    args = types.SimpleNamespace(
        case="step_state,table_step_switch_time", family="", shard="", engine="both",
        slice=True, cache=tmp_path / "cache", results=tmp_path / "results",
        point_budget=D.DEFAULT_POINT_BUDGET, fresh=True)
    assert D.run(args) == 0
    rows = {e: D.read_rows(D.rows_path(args.results, e, "step_state")) for e in D.ENGINES}
    for e in D.ENGINES:
        assert rows[e], f"{e} recorded no run"
        assert {D.classify(r) for r in rows[e]} == {"right"}, rows[e]
    # AMICI cannot be given a table function; bngsim says its columns are wrong.
    table = {e: D.read_rows(D.rows_path(args.results, e, "table_step_switch_time"))
             for e in D.ENGINES}
    assert {D.classify(r) for r in table["amici"]} == {"cannot_express"}
    wrong = [r for r in table["bngsim"] if r["outcome"] == "DIFF"]
    assert wrong and all(D.classify(r) == "wrong_warned" for r in wrong)
    assert all("notice:sens.rhs_difference_quotient" in r["warned_by"] for r in wrong)
    rec_ = json.loads((Path(args.results) / "record.json").read_text())
    assert set(rec_["counts"]) == set(D.ENGINES)
