"""The cross-suite ledger of reference-engine failures (published/reference-failures.*)."""

from __future__ import annotations

import json

from conftest import BNGSIM, REPO

from bench import attribution, ledger, summary

PUBLISHED = REPO / "published"


def _snap(tmp_path, suite, rows, members=("m1",)):
    path = tmp_path / "published" / suite / BNGSIM.snapshot
    manifest = {"suite": suite, "published": "2026-12-01T00:00:00Z",
                "members": [{"problem": m, "position": i + 1,
                             "source": {"repo": "o/r", "commit": "c" * 40, "path": f"{m}.xml"}}
                            for i, m in enumerate(members)],
                "jobs": [{"job_id": f"ode/{m}/bngsim-vs-x/auto/correctness", "problem": m,
                          "kind": "correctness", "file": f"jobs/ode/{m}/x/auto/correctness.json"}
                         for m in members]}
    return path, summary.Snapshot(path, manifest, rows, [])


def _row(**kw):
    return {"suite": "ode-sbml", "position": "1", "problem": "m1", "setting": "auto",
            "outcome": "REFERENCE_FAILED", "engine": "copasi",
            "engine_version": "4.48.311 (BASICO 0.92)", "status": "crash",
            "error": "KeyError: \"['EGF'] not in index\"", **kw}


def test_every_failure_has_an_issue_or_says_not_filed_yet(tmp_path):
    notes = attribution.parse({"schema": 1, "screening": [
        {"suite": "ode-sbml", "problem": "gone", "model": "https://x/gone.xml",
         "engine": "amici", "version": "1.1.0", "kind": "crash", "symptom": "status -1",
         "evidence": "ran 0-100", "issue": "https://github.com/AMICI-dev/AMICI/issues/1"},
        # A model still in a published snapshot is shown with that snapshot's rows.
        {"suite": "ode-sbml", "problem": "m1", "model": "https://x/m1.xml", "engine": "copasi",
         "version": "4.48.311", "kind": "missing output", "symptom": "s", "evidence": "e"},
        {"suite": "ode-sbml", "problem": "bad", "model": "https://x/bad.xml",
         "engine": "bngsim", "version": "0.17.2", "kind": "crash", "symptom": "renames null",
         "evidence": "e"}]})
    path, snap = _snap(tmp_path, "ode-sbml", [
        _row(), _row(engine="amici", engine_version="1.1.0", status="ok", error=None),
        _row(engine="run_network", engine_version="2.9.3", attributed_to="harness",
             error="edgepop: X")])
    led = ledger.ledger(tmp_path / "published", {path: snap}, notes)
    [pub] = led["published"]
    assert (pub["label"], pub["kind"], pub["issue"]) == (
        "COPASI 4.48.311 (BASICO 0.92)", "missing output", ["not filed yet"])
    assert pub["evidence"] == [
        f"ode-sbml/{BNGSIM.snapshot}/jobs/ode/m1/x/auto/correctness.json"]
    [scr] = led["screening"]
    assert scr["problem"] == "gone" and scr["issue"] == ["https://github.com/AMICI-dev/AMICI/issues/1"]
    assert [e["problem"] for e in led["bngsim_own"]] == ["bad"]
    assert led["engines"] == [
        {"label": "COPASI 4.48.311 (BASICO 0.92)", "failures": 1, "not_filed": 1, "to_check": 0},
        {"label": "AMICI 1.1.0", "failures": 1, "not_filed": 0, "to_check": 0}]
    text = ledger.markdown(led)
    assert "| COPASI 4.48.311 (BASICO 0.92) | 1 | 1 | 0 |" in text
    assert "edgepop" not in text  # our harness's failure is not the engine's
    assert "[AMICI-dev/AMICI#1](https://github.com/AMICI-dev/AMICI/issues/1)" in text
    assert "one release below the latest, on purpose" in text
    assert "## BNGsim's own failures" in text


def test_the_committed_ledger_never_leaves_an_issue_blank():
    led = json.loads((PUBLISHED / ledger.JSON).read_text())
    entries = led["published"] + led["screening"]
    assert entries
    for e in entries:
        assert e["issue"] and all(u == attribution.NOT_FILED or u.startswith("https://")
                                  or u.startswith(attribution.CHECK) for u in e["issue"])
        assert e["kind"] in attribution.KINDS and attribution.is_external(e["engine"])
    assert sum(e["failures"] for e in led["engines"]) == len(entries)
    text = (PUBLISHED / ledger.MARKDOWN).read_text()
    assert "not filed yet" in text
    # Linked from the index and from every snapshot's own section.
    assert f"]({ledger.MARKDOWN})" in (PUBLISHED / "README.md").read_text()
    for paths in summary.snapshots(PUBLISHED).values():
        for p in paths:
            assert f"](../../{ledger.MARKDOWN})" in (p / "README.md").read_text()


def test_rm_driver_failures_are_bngsims_own_not_a_reference_engines(tmp_path):
    path, snap = _snap(tmp_path, "nf-xml-signaling", [
        _row(suite="nf-xml-signaling", engine="rulemonkey", engine_version="3.13.0",
             status="crash", error="RuntimeError: rm_driver failed")])
    led = ledger.ledger(tmp_path / "published", {path: snap}, attribution.Notes())
    assert led["published"] == [] and led["engines"] == []
    [own] = led["bngsim_own"]
    assert own["label"].startswith("rm_driver 3.13.0 (RuleMonkey's own driver")


def test_a_failure_to_check_first_says_so_instead_of_not_filed(tmp_path):
    notes = attribution.parse({"schema": 1, "issues": [
        {"about": "copasi", "error": "not in index", "summary": "s",
         "status": "check: BASICO or our column selection"}]})
    from bench import publish

    rows = [attribution.annotate(notes, _row())]
    path, snap = _snap(tmp_path, "ode-sbml", rows)
    led = ledger.ledger(tmp_path / "published", {path: snap}, notes)
    assert led["published"][0]["issue"] == ["check: BASICO or our column selection"]
    assert led["engines"][0]["to_check"] == 1 and led["engines"][0]["not_filed"] == 0
    assert "| check: BASICO or our column selection |" in ledger.markdown(led)
    assert publish  # the CSV carries it in `issue`
