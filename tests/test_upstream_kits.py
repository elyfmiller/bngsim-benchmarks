"""The issue-kit tool (tools/upstream_kits.py): grouping the ledger, kits, record, file."""

from __future__ import annotations

import json
import subprocess
import sys

import pytest
import yaml
from conftest import REPO

from bench import attribution, upstream

sys.path.insert(0, str(REPO / "tools"))
import upstream_kits as uk  # noqa: E402

UPSTREAM = REPO / "upstream"


def _ledger_rows():
    def row(section, engine, problem, kind, error, issue=None, suite="ode-net"):
        e = {"suite": suite, "problem": problem, "setting": "auto", "engine": engine,
             "engine_version": "4.48.311 (BASICO 0.92)", "kind": kind,
             "symptom": error, "error": error if section == "published" else None,
             "issue": issue or ["not filed yet"]}
        return {**e, "section": section, "id": uk.row_id(section, e),
                "text": uk.row_text(section, e)}
    return [row("published", "copasi", "a", "missing output", "KeyError: \"['I'] not in index\""),
            row("published", "copasi", "b", "missing output", "KeyError: \"['X'] not in index\""),
            row("screening", "copasi", "c", "missing output", "has no column for S13 not in index"),
            row("published", "copasi", "d", "timeout", "TIMEOUT: no result", suite="sens-net"),
            row("published", "amici", "e", "crash", "status -1",
                issue=["https://github.com/AMICI-dev/AMICI/issues/1"])]


def test_rows_are_grouped_by_root_cause_and_nothing_is_lost():
    rows = _ledger_rows()
    groups = [{"id": "copasi/missing-columns", "match": {"engine": "copasi",
                                                         "kinds": ["missing output"]}},
              {"id": "copasi/sens-slow", "match": {"engine": "copasi", "suites": ["sens-net"],
                                                   "error": "TIMEOUT"}},
              {"id": "copasi/also-d", "match": {"problems": ["d"]}}]
    by_group, loose, twice = uk.assign(rows, groups)
    assert [r["problem"] for r in by_group["copasi/missing-columns"]] == ["a", "b", "c"]
    assert [r["problem"] for r in by_group["copasi/sens-slow"]] == ["d"]
    assert [r["problem"] for r in loose] == ["e"]
    assert twice == {rows[3]["id"]: ["copasi/sens-slow", "copasi/also-d"]}
    assert rows[0]["id"] == "published:ode-net:a:auto:copasi:missing output"
    assert uk.is_unfiled(rows[0]) and not uk.is_unfiled(rows[4])
    assert uk.is_unfiled({"issue": ["check: BASICO or our column selection"]})
    # A filed issue's covers match as the ledger's do, by version without the wrapper.
    assert uk.matches({"versions": ["4.48.311"], "error": "not in index"}, rows[2],
                      about="copasi")
    assert not uk.matches({"error": "not in index"}, rows[2], about="amici")


def _kit(root, kit="copasi/missing-columns", repo="copasi/basico", covers=None):
    d = root / "upstream" / kit
    d.mkdir(parents=True)
    (d / "ISSUE.md").write_text(
        "# run_time_course drops a fixed species: `I` has no column\n\n"
        "Two sentences.\n\n## Repro\n\n<!-- include repro.py -->\n\nDone.\n\n"
        "<!-- kit notes (not part of the issue)\nSearched for duplicates: none.\n-->\n")
    (d / "repro.py").write_text('print("basico 0.92")\nprint("REPRODUCED: no column I")\n')
    status = {"schema": 1, "kit": kit, "engine": kit.split("/")[0], "repo": repo,
              "triage": "bug", "rows": ["published:ode-net:a:auto:copasi:missing output"],
              "covers": covers or {"about": "copasi", "error": "not in index"},
              "verify": {"env": "bench", "run": ["python", "-I", "repro.py"]},
              "confirmed": [{"version": "basico 0.92", "reproduced": True}], "filed": None}
    (d / "status.json").write_text(json.dumps(status))
    return d


def test_the_body_pastes_the_repro_and_leaves_out_the_title_and_the_notes(tmp_path):
    _kit(tmp_path)
    title, body = uk.issue_parts("copasi/missing-columns", tmp_path)
    assert title == "run_time_course drops a fixed species: `I` has no column"
    assert body.startswith("Two sentences.\n")
    assert "<details><summary>repro.py</summary>\n\n```python\nprint(\"basico 0.92\")" in body
    assert "kit notes" not in body and "Searched for duplicates" not in body
    assert body.endswith("Done.\n")
    cmd = uk.file_command("copasi/missing-columns", tmp_path)
    assert cmd == ("python3 tools/upstream_kits.py body copasi/missing-columns | gh issue "
                   "create -R copasi/basico --title 'run_time_course drops a fixed species: "
                   "`I` has no column' --body-file -")
    assert uk.file_warnings("copasi/missing-columns", tmp_path) == []


def test_record_writes_the_registry_and_the_kit_and_refuses_twice(tmp_path):
    _kit(tmp_path)
    url = "https://github.com/copasi/basico/issues/95"
    e = uk.record("copasi/missing-columns", url, date="2026-12-05", root=tmp_path)
    assert e == {"url": url, "repo": "copasi/basico", "kind": "issue", "date": "2026-12-05",
                 "kit": "copasi/missing-columns",
                 "title": "run_time_course drops a fixed species: `I` has no column",
                 "about": "copasi", "covers": {"error": "not in index"},
                 "rows": ["published:ode-net:a:auto:copasi:missing output"]}
    text = (tmp_path / "upstream" / "filed.yaml").read_text()
    assert upstream.parse_text(text) == yaml.safe_load(text)
    assert upstream.load_filed(tmp_path) == [e]
    status = json.loads((tmp_path / "upstream/copasi/missing-columns/status.json").read_text())
    assert status["filed"] == {"url": url, "date": "2026-12-05", "kind": "issue"}
    assert uk.file_warnings("copasi/missing-columns", tmp_path) == [f"already filed: {url}"]
    with pytest.raises(SystemExit, match="already recorded"):
        uk.record("copasi/missing-columns", url, root=tmp_path)
    with pytest.raises(SystemExit, match="is for copasi/basico"):
        uk.record("copasi/missing-columns", "https://github.com/copasi/COPASI/issues/1",
                  root=tmp_path)
    # The ledger now links it.
    (tmp_path / "published").mkdir()
    notes = attribution.load(tmp_path / "published")
    assert [i.url for i in notes.issues] == [url]


def test_an_existing_upstream_issue_is_linked_instead_of_a_duplicate(tmp_path):
    _kit(tmp_path)
    url = "https://github.com/copasi/basico/issues/60#issuecomment-5"
    e = uk.record("copasi/missing-columns", url, existing=True, date="2026-12-05",
                  root=tmp_path)
    assert e["kind"] == "existing"
    (tmp_path / "published").mkdir()
    assert [i.url for i in attribution.load(tmp_path / "published").issues] == [
        "https://github.com/copasi/basico/issues/60"]
    groups = [{"id": "copasi/missing-columns", "title": "t", "repo": "copasi/basico",
               "triage": "bug"}]
    assert uk.group_status(groups[0], [], uk.filed_by_kit(tmp_path), tmp_path) == (
        f"already reported upstream: [copasi/basico#60 (comment)]({url}); "
        "[kit](copasi/missing-columns/), reproduced on basico 0.92 (None): to file")
    status = json.loads((tmp_path / "upstream/copasi/missing-columns/status.json").read_text())
    assert status["existing_issue"] == url and status["filed"] is None


def test_verify_reads_the_version_and_the_verdict_from_the_repro(tmp_path):
    _kit(tmp_path)
    e = uk.verify("copasi/missing-columns", local=True, root=tmp_path,
                  workdir=tmp_path / "work")
    assert (e["version"], e["reproduced"], e["summary"]) == (
        "basico 0.92", True, "REPRODUCED: no column I")
    assert uk.outcome("ct: slot\namici 1.2.0\nx\nNOT REPRODUCED: fine\n") == (
        "amici 1.2.0", False, "NOT REPRODUCED: fine")
    assert uk.outcome("amici 1.2.0\nTraceback\n")[1] is None


def test_the_tool_needs_nothing_but_the_standard_library():
    """`file` and `body` run as on a laptop: no site-packages, so no PyYAML."""
    kit = "bngsim/reserved-id-renamed"
    out = subprocess.run([sys.executable, "-S", str(REPO / "tools" / "upstream_kits.py"),
                          "file", kit], capture_output=True, text=True, cwd=REPO)
    assert out.returncode == 0, out.stderr
    assert out.stdout.startswith(f"python3 tools/upstream_kits.py body {kit} | gh issue create")
    assert "already filed" in out.stderr
    out = subprocess.run([sys.executable, "-S", "-c",
                          "import sys; sys.path.insert(0, 'src'); from bench import upstream; "
                          "print(len(upstream.load_filed('.')))"],
                         capture_output=True, text=True, cwd=REPO)
    assert out.returncode == 0 and int(out.stdout) > 0, out.stderr


def test_every_committed_kit_is_complete():
    for status_path in UPSTREAM.glob("*/*/status.json"):
        d = status_path.parent
        kit = d.relative_to(UPSTREAM).as_posix()
        status = json.loads(status_path.read_text(encoding="utf-8"))
        assert status["kit"] == kit
        assert status["triage"] in upstream.FILE_CLASSES, kit
        assert (d / "requirements.txt").is_file(), kit
        run = status["verify"]["run"]
        assert (d / run[-1]).is_file(), kit
        assert "import bench" not in (d / run[-1]).read_text(encoding="utf-8"), kit
        title, body = uk.issue_parts(kit)
        assert title and "attached" not in body, kit
        if status.get("filed"):
            assert status["filed"]["url"] in {e["url"] for e in upstream.load_filed(REPO)}


def test_the_plan_groups_every_ledger_row():
    if not (UPSTREAM / upstream.GROUPS).exists():
        pytest.skip("no groups yet")
    text, problems = uk.plan_text()
    assert problems == []
    assert text == (UPSTREAM / uk.PLAN).read_text(encoding="utf-8"), (
        "upstream/PLAN.md is stale: run `python3 tools/upstream_kits.py plan`")
    for g in uk.load_groups():
        if g["triage"] in upstream.FILE_CLASSES and g["id"] not in uk.filed_by_kit():
            assert (UPSTREAM / g["id"] / "status.json").exists(), g["id"]



def test_make_scaffolds_a_kit_and_plan_says_what_is_left(tmp_path):
    rows = [{k: v for k, v in r.items() if k not in ("section", "id", "text")}
            for r in _ledger_rows()]
    led = {"schema": 1, "published": [r for r in rows if r["problem"] != "c"],
           "screening": [r for r in rows if r["problem"] == "c"], "bngsim_own": []}
    (tmp_path / "published").mkdir()
    (tmp_path / "published" / "reference-failures.json").write_text(json.dumps(led))
    (tmp_path / "upstream").mkdir()
    groups = {"schema": 1, "groups": [
        {"id": "copasi/missing-columns", "title": "a fixed species has no column",
         "repo": "copasi/basico", "triage": "bug",
         "match": {"engine": "copasi", "kinds": ["missing output"]}},
        {"id": "copasi/sens-slow", "title": "slow", "repo": "copasi/COPASI",
         "triage": "expected-behavior", "reason": "documented",
         "match": {"engine": "copasi", "kinds": ["timeout"]}},
        {"id": "amici/x", "title": "x", "repo": "AMICI-dev/AMICI", "triage": "bug",
         "match": {"engine": "amici"}}]}
    (tmp_path / "upstream" / "groups.yaml").write_text(
        "\n".join(upstream.dump_value(groups)) + "\n")
    d = uk.make("copasi/missing-columns", tmp_path)
    assert sorted(p.name for p in d.iterdir()) == [
        "ISSUE.md", "repro.py", "requirements.txt", "status.json"]
    status = json.loads((d / "status.json").read_text())
    assert status["rows"] == ["published:ode-net:a:auto:copasi:missing output",
                              "published:ode-net:b:auto:copasi:missing output",
                              "screening:ode-net:c:auto:copasi:missing output"]
    assert status["covers"] == {"about": "copasi"}
    assert (d / "requirements.txt").read_text() == "copasi-basico==0.92\npython-copasi==4.48.311\n"
    assert "<!-- include repro.py -->" in (d / "ISSUE.md").read_text()
    assert any("placeholder" in w for w in uk.file_warnings("copasi/missing-columns", tmp_path))
    with pytest.raises(SystemExit, match="no issue, so no kit"):
        uk.make("copasi/sens-slow", tmp_path)
    text, problems = uk.plan_text(tmp_path)
    assert problems == []
    assert "| copasi/missing-columns: a fixed species has no column | copasi/basico | bug | 3 | " \
           "[kit](copasi/missing-columns/), not verified yet |" in text
    assert "| copasi/sens-slow: slow | copasi/COPASI | expected-behavior | 1 | no issue: " \
           "documented |" in text
    # amici/x's only row is linked to a filed issue already.
    assert "| amici/x: x | AMICI-dev/AMICI | bug | 1 | filed (linked in the ledger): " \
           "https://github.com/AMICI-dev/AMICI/issues/1 |" in text


def test_a_bug_for_a_tracker_that_is_not_github_is_filed_by_hand(tmp_path):
    _kit(tmp_path, kit="copasi/sens-ia", repo="tracker.copasi.org")
    text = uk.file_command("copasi/sens-ia", tmp_path)
    assert "https://tracker.copasi.org/enter_bug.cgi?product=COPASI" in text
    assert "gh issue create" not in text and "body --plain copasi/sens-ia" in text
    _, body = uk.issue_parts("copasi/sens-ia", tmp_path, plain=True)
    assert "----- repro.py -----\nprint(\"basico 0.92\")" in body and "<details>" not in body
    url = "https://tracker.copasi.org/show_bug.cgi?id=3201"
    e = uk.record("copasi/sens-ia", url, date="2026-12-05", root=tmp_path)
    assert e["repo"] == "tracker.copasi.org" and uk._short(url) == "tracker.copasi.org#3201"
    (tmp_path / "published").mkdir()
    assert [i.url for i in attribution.load(tmp_path / "published").issues] == [url]


def test_a_kit_can_be_a_comment_on_an_existing_issue(tmp_path):
    d = _kit(tmp_path, kit="amici/trigger-at-t0", repo="AMICI-dev/AMICI")
    status = json.loads((d / "status.json").read_text())
    status["post_as"] = {"comment_on": "https://github.com/AMICI-dev/AMICI/issues/3508"}
    (d / "status.json").write_text(json.dumps(status))
    assert uk.file_command("amici/trigger-at-t0", tmp_path) == (
        "python3 tools/upstream_kits.py body amici/trigger-at-t0 | gh issue comment 3508 "
        "-R AMICI-dev/AMICI --body-file -")
    url = "https://github.com/AMICI-dev/AMICI/issues/3508#issuecomment-1"
    assert uk.record("amici/trigger-at-t0", url, root=tmp_path)["kind"] == "comment"
