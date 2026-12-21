"""Showcases (bench.showcase): the gradient-cost study of Froehlich_CellSystems2018 published
to showcases/ beside published/, from synthetic records whose numbers are worked by hand;
refusal of a study that is not complete and current; the generated files; and the results
page's pointer."""

from __future__ import annotations

import csv
import dataclasses
import datetime as dt
import json
from pathlib import Path

import pytest
from conftest import BNGSIM, REPO

from bench import cli, plots, showcase, showcase_gradient, specs, summary
from bench import jobs as jobs_mod
from bench.capabilities import sens_np, sens_np_shard
from bench.jobs import CORRECTNESS, TIMING, digest
from bench.publish import PublishError
from bench.results import _sha256, freshness_key, key_parts, write_result

PROBLEM = "pan_cancer_drug_response_froehlich2018"
NODE = "Some CPU @ 2.10GHz | x86_64 | Linux"
OTHER_NODE = "Other CPU @ 3.00GHz | x86_64 | Linux"
NOW = dt.datetime(2026, 12, 20, 12, 0, tzinfo=dt.UTC)
FPS = {CORRECTNESS: {"bngsim": BNGSIM.fingerprint},
       TIMING: {"bngsim": BNGSIM.fingerprint, "node_type": NODE}}
CONDITIONS = ["c1", "c2"]
OF_CONDITIONS = 9169
# Rounds a sharded group records: the first evaluation and the warm-up, then the
# measured rounds.
SKIPPED = 2
MEASURED = 3

def pages_text(idx, published=None) -> str:
    """Every generated Markdown page of an index as one text: the sections of the old
    results page are now spread over README.md, correctness.md, timing.md and
    status.md (``summary.pages``)."""
    return "\n".join(text for name, text in summary.pages(idx, published).items()
                     if name.endswith(".md"))



def _environment(host: str = "cn123", node: str = NODE, version: str | None = None) -> dict:
    bngsim = dict(BNGSIM.fingerprint)
    if version:
        bngsim["version"] = version
    return {
        "bngsim": bngsim,
        "bionetgen": {"version": "2.9.3",
                      "bngpath": str(Path.home() / "x/BioNetGen-2.9.3")},
        "roadrunner": {"version": "2.11.0"},
        "copasi": {"version": "4.48.311"},
        "amici": {"version": "1.3.0"},
        "harness": {"bench": "0.1.0"},
        "harness_source": {"commit": "c" * 40, "dirty": False},
        "host": {"hostname": host, "slurm_job_id": "4242", "cpu_model": "Some CPU",
                 "machine": "x86_64", "system": "Linux"},
        "node_type": node,
    }


# Each row's seconds over the conditions at a point: the forward rows grow with N_p, the
# adjoint does not. AMICI's adjoint (20 s) is cheaper than BNGsim's staggered row
# (0.5 N_p s) from N_p = 40 on and than AMICI's forward row (0.4 N_p s) from 50 on.
def _row_seconds(row: str, n_p: int) -> float:
    return {"bngsim_gradient": 0.5 * n_p, "bngsim_simultaneous_gradient": 0.6 * n_p,
            "amici_gradient": 0.4 * n_p, "amici_adjoint": 20.0}[row]


def _point(job) -> dict:
    n_p = sens_np.n_p_of(job.setting)
    once = sens_np.timed_once(n_p)
    rounds = 1 if once else 5
    summed = {row: {"seconds": _row_seconds(row, n_p), "rounds": rounds,
                    "ci_low": None if once else 0.9 * _row_seconds(row, n_p),
                    "ci_high": None if once else 1.1 * _row_seconds(row, n_p)}
              for row in sens_np.ROWS}
    return {"sweep": {
        "arm": sens_np.ARM, "n_p": n_p, "timing": "once" if once else "rounds",
        "conditions": CONDITIONS, "of_conditions": OF_CONDITIONS,
        "sum_of_condition_medians": summed,
        "whole_problem_seconds": {row: s["seconds"] * OF_CONDITIONS / len(CONDITIONS)
                                  for row, s in summed.items()},
        "agreement": {row: {"max_rel_difference": 1e-8 * (i + 1)}
                      for i, row in enumerate(sens_np.ROWS[1:])},
    }}


# A sharded group g of a core count C: each condition takes 100/C + 0.01 g seconds, so
# the last group is the slowest, and 50 core-seconds; AMICI's adjoint takes 10 + g
# seconds over the two conditions (half each), 10 core-seconds; the agreement is 1e-9 g.
def _wall(cores: int, group: int) -> float:
    return 100.0 / cores + 0.01 * group


def _group(job) -> dict:
    n_p, cores, group, groups = sens_np_shard.parse_setting(job.setting)
    w = _wall(cores, group)
    adj = 10.0 + group
    every = SKIPPED + MEASURED
    return {"sweep": {
        "arm": sens_np.ARM, "sharded": True, "n_p": n_p, "timing": "rounds",
        "conditions": CONDITIONS, "of_conditions": OF_CONDITIONS,
        "shards": {"cores": cores, "group": group, "groups": groups,
                   "all_sizes": sens_np_shard.layout(n_p, cores)},
        "rounds_skipped": SKIPPED,
        "per_condition_seconds": {
            sens_np_shard.ROW: [[w, w]] * every,
            sens_np_shard.ADJOINT: [[adj / 2, adj / 2]] * every},
        "per_condition_core_seconds": {
            sens_np_shard.ROW: [[50.0, 50.0]] * every,
            sens_np_shard.ADJOINT: [[5.0, 5.0]] * every},
        "sum_of_condition_medians": {
            sens_np_shard.ROW: {"seconds": 2 * w},
            sens_np_shard.ADJOINT: {"seconds": adj, "ci_low": adj - 1, "ci_high": adj + 1}},
        "core_seconds": {sens_np_shard.ADJOINT: {"seconds": 10.0}},
        "agreement": {sens_np_shard.ADJOINT: {"max_rel_difference": 1e-9 * group}},
    }}


def _record(job, *, host: str = "cn123", node: str = NODE, version: str | None = None,
            outcome: str = "PASS", amici: str | None = None) -> dict:
    """A record of ``job`` as a run would write it; ``version`` and ``amici`` run it
    with another BNGsim build and another AMICI than this checkout's."""
    fps = FPS if version is None else {
        k: {**v, "bngsim": {**BNGSIM.fingerprint, "version": version}}
        for k, v in FPS.items()}
    fp = fps[job.kind] if job.kind == CORRECTNESS else {**fps[TIMING], "node_type": node}
    ran = job
    if amici is not None:
        versions = {**job.definition[showcase.VERSIONS], "amici": amici}
        ran = dataclasses.replace(job, definition={**job.definition,
                                                   showcase.VERSIONS: versions})
    rec = {"job_id": job.id, "problem": job.problem, "kind": job.kind, "outcome": outcome,
           "key": freshness_key(ran, fp), "key_parts": key_parts(ran, fp),
           "environment": _environment(host, node, version)}
    if amici is not None:
        rec["environment"]["amici"] = {"version": amici}
    if job.kind == CORRECTNESS:
        rec["measurements"] = {"network": {"species": 1396}}
    elif sens_np_shard.is_shard_setting(job.setting):
        rec["measurements"] = _group(job)
    else:
        rec["measurements"] = _point(job)
    return rec


def _problems_and_jobs():
    problems = specs.load_all(REPO / "problems")
    return problems, jobs_mod.jobs_for(problems)


def _study(problems, jobs):
    problem = next(p for p in problems if p.id == PROBLEM)
    return showcase_gradient.study_jobs(problem, jobs)


def _write_all(mine, results: Path, **kw) -> None:
    for job in mine:
        write_result(results, job, _record(job, **kw))


def _publish(tmp_path: Path) -> tuple[list, Path]:
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    dest = showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                            tmp_path / "showcases", root=tmp_path, now=NOW)
    return mine, dest


def _csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def test_the_study_is_the_correctness_job_the_six_points_and_the_81_sharded_jobs():
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    assert len(mine) == 88
    assert mine[0].kind == CORRECTNESS and mine[0].setting == "auto"
    assert sum(sens_np.is_sweep_setting(j.setting) for j in mine) == 6
    assert sum(sens_np_shard.is_shard_setting(j.setting) for j in mine) == 81
    # The problem's own auto timing job (the steady state) is not part of the study.
    assert not any(j.kind == TIMING and j.setting == "auto" for j in mine)
    problem = next(p for p in problems if p.id == PROBLEM)
    assert [s.name for s in showcase.studies_for(problem)] == [showcase_gradient.NAME]


def test_publishes_the_study_beside_published(tmp_path):
    mine, dest = _publish(tmp_path)
    assert dest == (tmp_path / "showcases" / PROBLEM / showcase_gradient.NAME
                    / BNGSIM.snapshot)
    manifest = json.loads((dest / "manifest.json").read_text())
    assert manifest["kind"] == "showcase"
    assert manifest["problem"]["id"] == PROBLEM
    assert manifest["study"]["name"] == showcase_gradient.NAME
    assert manifest["published"] == "2026-12-20T12:00:00Z"
    assert manifest["bngsim"] == {"version": BNGSIM.version,
                                  "build_commit": BNGSIM.build_commit}
    assert manifest["engines"]["amici"] == ["1.3.0"]
    assert manifest["node_type"] == NODE
    assert manifest["host"] == {"cpu_model": "Some CPU", "machine": "x86_64",
                                "system": "Linux"}
    assert len(manifest["jobs"]) == 88
    assert manifest["jobs"][0]["kind"] == CORRECTNESS
    assert manifest["protocol"]["points"] == [10, 30, 100, 300, 1000, 4088]
    assert manifest["protocol"]["output_times"] == 21
    assert manifest["tables"] == ["cores.csv", "gradient_cost.csv"]
    assert set(manifest["records"]) == {f"jobs/{j.id}.json" for j in mine}
    for name, meta in manifest["records"].items():
        assert _sha256(dest / name) == meta["sha256"]
    # The records are scrubbed of where they ran.
    rec = json.loads((dest / f"jobs/{mine[5].id}.json").read_text())
    assert "hostname" not in rec["environment"]["host"]
    assert "bngpath" not in rec["environment"]["bionetgen"]
    for name in ("README.md", "gradient_cost.csv", "cores.csv", "gradient-cost.svg",
                 "cores.svg"):
        assert (dest / name).is_file(), name
    assert (dest / "cores.svg").read_text().startswith("<?xml")
    # Nothing lands in published/.
    assert not (tmp_path / "published").exists()


def test_the_cost_table_holds_each_row_of_each_point(tmp_path):
    _, dest = _publish(tmp_path)
    rows = _csv(dest / "gradient_cost.csv")
    assert len(rows) == 6 * 4
    assert [int(r["n_p"]) for r in rows[::4]] == [10, 30, 100, 300, 1000, 4088]
    by = {(int(r["n_p"]), r["row"]): r for r in rows}
    r = by[(100, "bngsim_gradient")]
    assert (float(r["seconds"]), float(r["ci_low_s"]), float(r["ci_high_s"])) == (
        pytest.approx(50.0), pytest.approx(45.0), pytest.approx(55.0))
    assert (r["timing"], r["rounds"], r["conditions"], r["of_conditions"]) == (
        "rounds", "5", "2", "9169")
    assert float(r["whole_problem_s"]) == pytest.approx(50.0 * 9169 / 2)
    assert r["agreement"] == ""  # the row the others are compared with
    assert float(by[(100, "amici_adjoint")]["agreement"]) == pytest.approx(3e-8)
    once = by[(4088, "amici_gradient")]
    assert (once["timing"], once["rounds"], once["ci_low_s"]) == ("once", "1", "")


def test_the_cores_table_combines_each_core_counts_groups(tmp_path):
    _, dest = _publish(tmp_path)
    rows = _csv(dest / "cores.csv")
    assert [int(r["cores"]) for r in rows] == [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    assert [int(r["groups"]) for r in rows] == [1, 1, 1, 1, 2, 3, 5, 10, 19, 38]
    r = next(r for r in rows if r["cores"] == "32")
    # Two groups: in each round and condition the slower, group 2 (3.145 s); summed
    # over the two conditions, 6.29 s. Core-seconds: 50 a condition a group, 200.
    assert float(r["sharded_s"]) == pytest.approx(2 * (100 / 32 + 0.02))
    assert float(r["sharded_core_s"]) == pytest.approx(200.0)
    assert (r["parameters_min"], r["parameters_max"], r["rounds"]) == ("127", "128", "3")
    # The point course-np=4088's staggered row is the 1-core time: 0.5 x 4088 s.
    assert float(r["one_core_s"]) == pytest.approx(2044.0)
    assert float(r["speedup_vs_one_core"]) == pytest.approx(2044.0 / 6.29)
    # The adjoint: the groups' 11 and 12 s, their median and range.
    assert (float(r["adjoint_s"]), float(r["adjoint_min_s"]), float(r["adjoint_max_s"])) \
        == (11.5, 11.0, 12.0)
    assert float(r["sharded_over_adjoint"]) == pytest.approx(6.29 / 11.5)
    assert float(r["agreement"]) == pytest.approx(2e-9)
    # With the conditions in parallel too: 64 cores, a round's time its slowest
    # condition's (3.145 s); the adjoint on 2 cores, the median of 5.5 and 6 s.
    assert (r["parallel_cores"], r["parallel_adjoint_cores"]) == ("64", "2")
    assert float(r["parallel_sharded_s"]) == pytest.approx(3.145)
    assert float(r["parallel_adjoint_s"]) == pytest.approx(5.75)
    assert r["not_combined"] == ""


def test_the_readme_reports_the_crossovers_and_both_tables(tmp_path):
    _, dest = _publish(tmp_path)
    text = (dest / "README.md").read_text()
    assert text.startswith(f"# {showcase_gradient.TITLE}\n")
    assert "Fröhlich et al. (2018)" in text
    assert "1,396 species and 2,686 reactions" in text
    assert "bngsim " + BNGSIM.version in text and "AMICI 1.3.0" in text
    assert "Some CPU @ 2.10GHz, x86_64, Linux" in text
    assert "had the outcome PASS" in text
    # 20 s against 0.5 N_p s crosses at N_p = 40, and against 0.4 N_p s at 50, both
    # between the measured points 30 and 100.
    assert ("AMICI's adjoint method was faster than BNGsim's forward method (staggered) "
            "from about N<sub>p</sub> = 40 on, and faster than AMICI's forward method from "
            "about N<sub>p</sub> = 50 on. We interpolated these values between the measured "
            "points 30 and 100 on logarithmic scales.") in text
    assert ("We compared each gradient with that of BNGsim's forward method (staggered). "
            "The largest difference") in text
    assert ("in Table 1. That time is from one run of each condition, while the times on "
            "more cores are medians of rounds, so the speedup over 1 core compares one run "
            "with medians.") in text
    assert "| 2 | 1 | 2,044 | 100.0 | 20.4× |" in text
    assert "[Fröhlich et al. (2018)](https://doi.org/10.1016/j.cels.2018.10.013)" in text
    assert "## Cost against the number of parameters" in text
    assert "## Splitting the parameters over many cores" in text
    assert "| 4,088 | 2,044 | 2,453 | 1,635 | 20.00 | 3.0e-08 | 1 |" in text
    # On 1,024 cores: 38 groups, each condition 100/1024 + 0.38 s.
    top = 2 * (100 / 1024 + 0.38)
    assert f"On 1,024 cores, BNGsim took {top:.4g} s" in text
    assert "![" in text and "(gradient-cost.svg)" in text and "(cores.svg)" in text
    assert "## Files" in text


def test_the_showcases_index_lists_the_study(tmp_path):
    _, dest = _publish(tmp_path)
    out = tmp_path / "showcases"
    idx = json.loads((out / "index.json").read_text())
    [entry] = idx["showcases"]
    assert entry["snapshot"] == f"{PROBLEM}/{showcase_gradient.NAME}/{BNGSIM.snapshot}"
    assert entry["model"] == "Fröhlich 2018"
    text = (out / "README.md").read_text()
    assert text.startswith("# Showcase demonstrations\n")
    assert f"[Fröhlich 2018]({entry['readme']})" in text
    assert "../published/README.md" in text


def test_the_generated_files_match_and_the_index_command_restores_them(tmp_path, capsys):
    _, dest = _publish(tmp_path)
    out = tmp_path / "showcases"
    assert showcase.differing(showcase.generated(out)) == []
    (dest / "README.md").write_text("edited by hand\n")
    (dest / "cores.csv").unlink()
    assert cli.main(["showcase", "index", "--out", str(out)]) == 0
    assert showcase.differing(showcase.generated(out)) == []
    assert "wrote" in capsys.readouterr().out


def test_a_new_build_replaces_the_old_snapshot(tmp_path):
    _, dest = _publish(tmp_path)
    old = dest.parent / "bngsim-0.0.1-000000000000"
    old.mkdir()
    (old / "manifest.json").write_text("{}")
    _publish(tmp_path)
    assert not old.exists()


def test_a_missing_result_is_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    (tmp_path / "results" / f"{mine[7].id}.json").unlink()
    with pytest.raises(PublishError, match="no result") as err:
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)
    assert mine[7].id in str(err.value)
    assert not (tmp_path / "showcases").exists()


def test_a_study_keeps_the_environment_it_was_run_in(tmp_path):
    # A demonstration is run once: another BNGsim build and another AMICI than this
    # checkout's publish, and the page names them.
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results", version="0.19.0", amici="1.2.0")
    dest = showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                            tmp_path / "showcases", root=tmp_path, now=NOW)
    assert dest.name.startswith("bngsim-0.19.0-")
    manifest = json.loads((dest / "manifest.json").read_text())
    assert manifest["bngsim"]["version"] == "0.19.0"
    assert "1.2.0" in json.dumps(manifest["engines"])
    assert "AMICI 1.2.0" in (dest / "README.md").read_text()


def test_a_record_of_another_definition_of_its_job_is_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    point = next(j for j in mine if j.setting.endswith("course-np=4088"))
    # Run with another output-time grid: its own key is consistent, but not the job's.
    rec = _record(point)
    rec["key_parts"]["job"]["definition"]["times"]["per_decade"] = 3
    rec["key"] = digest(rec["key_parts"])
    write_result(tmp_path / "results", point, rec)
    # A record whose key does not match how it says it was run.
    group = next(j for j in mine if j.setting.endswith("cores=64-group=2of3"))
    broken = _record(group)
    broken["key"] = "0" * 64
    write_result(tmp_path / "results", group, broken)
    with pytest.raises(PublishError, match="another definition of the job") as err:
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)
    assert point.id in str(err.value) and group.id in str(err.value)
    assert not (tmp_path / "showcases").exists()


def test_results_from_two_versions_of_amici_are_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results", amici="1.2.0")
    write_result(tmp_path / "results", mine[-1], _record(mine[-1], amici="1.3.0"))
    with pytest.raises(PublishError, match="more than one version of amici"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)


def test_timings_from_two_node_types_are_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    write_result(tmp_path / "results", mine[-1], _record(mine[-1], node=OTHER_NODE))
    with pytest.raises(PublishError, match="more than one node type"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)


def test_a_correctness_result_that_blocks_the_timings_is_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    write_result(tmp_path / "results", mine[0], _record(mine[0], outcome="DIFF"))
    with pytest.raises(PublishError, match="correctness DIFF"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)


def test_results_from_two_bngsim_builds_are_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    write_result(tmp_path / "results", mine[-1], _record(mine[-1], version="9.9.9"))
    with pytest.raises(PublishError, match="2 BNGsim builds"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)


def test_a_host_name_that_survives_the_scrub_refuses_publishing(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    rec = _record(mine[4])
    rec["bngsim_simultaneous_gradient_error"] = "worker on cn123 died"
    write_result(tmp_path / "results", mine[4], rec)
    with pytest.raises(PublishError, match="cn123"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)


def test_a_failed_timing_is_refused_and_writes_nothing(tmp_path):
    # A study is measured once: a failed group or point is run again, not published.
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    group = next(j for j in mine if j.setting.endswith("cores=64-group=2of3"))
    point = next(j for j in mine if j.setting.endswith("course-np=4088"))
    for job, outcome in ((group, "NOT_REPRODUCIBLE"), (point, "TIMEOUT")):
        write_result(tmp_path / "results", job, _record(job, outcome=outcome))
    with pytest.raises(PublishError, match="did not pass") as exc:
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)
    assert f"{group.id}: NOT_REPRODUCIBLE" in str(exc.value)
    assert f"{point.id}: TIMEOUT" in str(exc.value)
    assert not (tmp_path / "showcases").exists()


def test_an_error_while_making_the_page_leaves_no_partial_snapshot(tmp_path, monkeypatch):
    problems, jobs = _problems_and_jobs()
    _write_all(_study(problems, jobs), tmp_path / "results")
    dest = showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                            tmp_path / "showcases", root=tmp_path, now=NOW)
    before = {p: p.read_bytes() for p in sorted(dest.rglob("*")) if p.is_file()}

    def broken(*_args, **_kw):
        raise ValueError("no figure")

    monkeypatch.setattr(plots, "cores_figure", broken)
    with pytest.raises(ValueError, match="no figure"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)
    assert {p: p.read_bytes() for p in sorted(dest.rglob("*")) if p.is_file()} == before


def test_a_failed_group_leaves_its_core_count_uncombined(tmp_path):
    # Publishing refuses it, but the tables still say why a core count has no numbers.
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    group = next(j for j in mine if j.setting.endswith("cores=64-group=2of3"))
    records = {j.id: _record(j) for j in mine}
    records[group.id] = _record(group, outcome="NOT_REPRODUCIBLE")
    entries = showcase._job_entries(mine, records)
    cost = showcase_gradient.cost_rows(entries, records)
    rows = showcase_gradient.cores_rows(entries, records, cost)
    row = next(r for r in rows if r["cores"] == 64)
    assert row["not_combined"] == "group 2 of 3: NOT_REPRODUCIBLE"
    assert row.get("sharded_s") is None


def test_a_problem_without_a_study_is_refused():
    problems, jobs = _problems_and_jobs()
    with pytest.raises(PublishError, match="not a showcase"):
        showcase.choose(problems, "kinetic_proofreading_hlavacek2001")
    with pytest.raises(PublishError, match="no problem"):
        showcase.choose(problems, "no_such_problem")
    ksr1 = next(p for p in problems if p.showcase and p.id != PROBLEM)
    with pytest.raises(PublishError, match="defines no showcase study"):
        showcase.choose(problems, ksr1.id)
    with pytest.raises(PublishError, match="no showcase study is named"):
        showcase.choose(problems, PROBLEM, "fit")


def test_the_publish_command_reports_a_refusal(tmp_path, capsys):
    assert cli.main(["showcase", "publish", "no_such_problem",
                     "--results", str(tmp_path / "results"),
                     "--out", str(tmp_path / "showcases")]) == 1
    assert "no problem has the id" in capsys.readouterr().err


def test_the_results_page_points_to_the_showcases(tmp_path):
    _publish(tmp_path)
    entries = showcase.index(tmp_path / "showcases")
    idx = {"suites": [], "bngsim_release": {}, "showcases": entries}
    text = pages_text(idx)
    assert "## Showcases" in text
    assert (f"[Fröhlich 2018: {showcase_gradient.TITLE}](../showcases/{entries[0]['readme']})"
            in text)
    assert "## Showcases" not in pages_text({**idx, "showcases": []})


def test_the_results_page_index_lists_the_showcases_beside_published(tmp_path):
    _publish(tmp_path)
    problems, jobs = _problems_and_jobs()
    published = tmp_path / "published"
    published.mkdir()
    idx = summary.index(published, problems, jobs, release=None, root=REPO)
    assert [e["problem"] for e in idx["showcases"]] == [PROBLEM]


def test_every_committed_showcase_file_is_what_the_committed_records_generate():
    """The guard, as for published/: a change to the code or a snapshot that changes a
    generated showcase file fails here until `bench showcase index` is run."""
    stale = [str(p.relative_to(REPO))
             for p in showcase.differing(showcase.generated(REPO / showcase.DIR))]
    assert not stale, ("these generated files do not match the committed data; run "
                       "`pixi run bench showcase index` and commit them: " + ", ".join(stale))


def _cost(seconds: dict[str, list[float]], n_ps=(10, 100, 1000)) -> list[dict[str, str]]:
    return [{"n_p": str(n), "row": row, "outcome": "PASS", "seconds": str(values[i])}
            for i, n in enumerate(n_ps) for row, values in seconds.items()]


def test_the_crossover_sentences_say_when_there_is_none_in_range():
    always = _cost({"amici_adjoint": [1, 1, 1], "bngsim_gradient": [2, 20, 200],
                    "amici_gradient": [5, 50, 500]})
    assert showcase_gradient._crossover_sentences(always) == [
        "AMICI's adjoint method was faster than BNGsim's forward method (staggered) at "
        "every number of parameters we measured.",
        "AMICI's adjoint method was faster than AMICI's forward method at every number "
        "of parameters we measured."]
    never = _cost({"amici_adjoint": [900, 900, 900], "bngsim_gradient": [2, 20, 200],
                   "amici_gradient": [1, 10, 100]})
    assert showcase_gradient._crossover_sentences(never)[0] == (
        "AMICI's adjoint method was not faster than BNGsim's forward method (staggered) "
        "at any number of parameters we measured (up to 1,000).")
    # One crossing between 10 and 100, the other between 100 and 1,000.
    mixed = _cost({"amici_adjoint": [50, 50, 50], "bngsim_gradient": [10, 100, 1000],
                   "amici_gradient": [1, 10, 100]})
    assert showcase_gradient._crossover_sentences(mixed) == [
        "AMICI's adjoint method was faster than BNGsim's forward method (staggered) from "
        "about N<sub>p</sub> = 50 on, and faster than AMICI's forward method from about "
        "N<sub>p</sub> = 500 on. We interpolated these values on logarithmic scales, between "
        "the measured points 10 and 100 for the first and between 100 and 1,000 for the "
        "second."]


def test_a_row_a_point_dropped_keeps_its_error_and_no_numbers(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    point = next(j for j in mine if j.setting == "course-np=30")
    rec = _record(point)
    sweep = rec["measurements"]["sweep"]
    for key in ("sum_of_condition_medians", "whole_problem_seconds", "agreement"):
        sweep[key].pop("amici_adjoint")
    rec["amici_adjoint_error"] = "RuntimeError: AMICI_TOO_MUCH_WORK"
    write_result(tmp_path / "results", point, rec)
    dest = showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                            tmp_path / "showcases", root=tmp_path, now=NOW)
    by = {r["row"]: r for r in _csv(dest / "gradient_cost.csv") if r["n_p"] == "30"}
    assert by["amici_adjoint"]["error"] == "RuntimeError: AMICI_TOO_MUCH_WORK"
    assert by["amici_adjoint"]["seconds"] == ""
    assert by["bngsim_gradient"]["error"] == "" and by["bngsim_gradient"]["seconds"] == "15.0"
    text = (dest / "README.md").read_text()
    assert ("At N<sub>p</sub> = 30, AMICI's adjoint method did not run: "
            "`RuntimeError: AMICI_TOO_MUCH_WORK`.") in text
    assert "| 30 | 15.00 | 18.00 | 12.00 |  | 2.0e-08 | 5 |" in text


def test_the_crossover_sentences_claim_only_what_every_point_shows():
    # Faster at the first point only: not "at every number", and not "from ... on".
    first = _cost({"amici_adjoint": [1, 50, 5000], "bngsim_gradient": [2, 20, 200]})
    assert showcase_gradient._crossover_sentences(first) == [
        "AMICI's adjoint method was faster than BNGsim's forward method (staggered) at "
        "N<sub>p</sub> = 10, but not at the other numbers of parameters we measured."]
    # Faster at 10 and 1,000, slower at 100 between them.
    gap = _cost({"amici_adjoint": [1, 50, 50], "bngsim_gradient": [2, 20, 200]})
    assert showcase_gradient._crossover_sentences(gap) == [
        "AMICI's adjoint method was faster than BNGsim's forward method (staggered) at "
        "N<sub>p</sub> = 10 and 1,000, but not at the other numbers of parameters we "
        "measured."]
    # Faster at 100, slower again at 1,000: no crossover to interpolate.
    back = _cost({"amici_adjoint": [50, 5, 500], "bngsim_gradient": [10, 10, 10]})
    assert showcase_gradient._crossover_sentences(back) == [
        "AMICI's adjoint method was faster than BNGsim's forward method (staggered) at "
        "N<sub>p</sub> = 100, but not at the other numbers of parameters we measured."]


def _smaller_points(mine):
    return sorted((j for j in mine if sens_np.is_sweep_setting(j.setting)
                   and sens_np.n_p_of(j.setting) != 4088),
                  key=lambda j: sens_np.n_p_of(j.setting))


def test_the_smaller_points_are_optional(tmp_path, capsys):
    # The correctness job, the 4,088 point (the cores table's 1-core time) and the
    # sharded jobs are enough: the page is about the one point and the cores.
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    smaller = _smaller_points(mine)
    assert [sens_np.n_p_of(j.setting) for j in smaller] == [10, 30, 100, 300, 1000]
    for job in mine:
        if job not in smaller:
            write_result(tmp_path / "results", job, _record(job))
    assert cli.main(["showcase", "publish", PROBLEM, "--results", str(tmp_path / "results"),
                     "--out", str(tmp_path / "showcases"), "--root", str(tmp_path)]) == 0
    err = capsys.readouterr().err
    assert f"left out (optional): {smaller[0].id}: no result" in err
    dest = showcase.snapshots(tmp_path / "showcases")[0]
    manifest = json.loads((dest / "manifest.json").read_text())
    assert len(manifest["jobs"]) == len(mine) - 5 == 83
    assert sorted(e["job_id"] for e in manifest["left_out"]) == sorted(j.id for j in smaller)
    assert {e["reason"] for e in manifest["left_out"]} == {"no result"}
    assert not (dest / "gradient-cost.svg").exists() and (dest / "cores.svg").exists()
    text = (dest / "README.md").read_text()
    assert "## Cost of the gradient\n" in text and "gradient-cost.svg" not in text
    assert ("This snapshot leaves out the study's points at N<sub>p</sub> = 10, 30, 100, "
            "300 and 1,000 ([manifest.json](manifest.json) says why).") in text
    assert ("At N<sub>p</sub> = 4,088, AMICI's adjoint method was faster than BNGsim's "
            "forward method (staggered) and AMICI's forward method.") in text
    assert "We computed the gradient with respect to all 4,088 parameters" in text
    assert "| 1 | 1 | 4,088 | 2,044 |" in text
    assert [int(r["n_p"]) for r in _csv(dest / "gradient_cost.csv")] == [4088] * 4
    assert showcase.differing(showcase.generated(tmp_path / "showcases")) == []


def test_an_optional_point_of_another_run_is_left_out(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    _write_all(mine, tmp_path / "results")
    p10, p30, p100, p300, p1000 = _smaller_points(mine)
    for job, rec in ((p10, _record(p10, node=OTHER_NODE)),
                     (p30, _record(p30, version="0.19.0")),
                     (p100, _record(p100, amici="1.2.0")),
                     (p300, _record(p300, outcome="TIMEOUT"))):
        write_result(tmp_path / "results", job, rec)
    dest = showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                            tmp_path / "showcases", root=tmp_path, now=NOW)
    manifest = json.loads((dest / "manifest.json").read_text())
    assert {e["job_id"]: e["reason"] for e in manifest["left_out"]} == {
        p10.id: "another node type", p30.id: "another BNGsim build (0.19.0)",
        p100.id: "another version of amici", p300.id: "TIMEOUT"}
    kept = {e["job_id"] for e in manifest["jobs"]}
    assert p1000.id in kept and not kept & {p10.id, p30.id, p100.id, p300.id}
    assert not any(p.id in f for f in manifest["records"] for p in (p10, p30, p100, p300))
    # Two points left: the cost against N_p, with its figure.
    text = (dest / "README.md").read_text()
    assert "## Cost against the number of parameters" in text
    assert (dest / "gradient-cost.svg").exists()
    assert "leaves out the study's points at N<sub>p</sub> = 10, 30, 100 and 300" in text


def test_a_job_the_study_needs_is_not_optional(tmp_path):
    problems, jobs = _problems_and_jobs()
    mine = _study(problems, jobs)
    problem = next(p for p in problems if p.id == PROBLEM)
    needed = [j for j in mine if not showcase_gradient.optional(problem, j)]
    assert len(needed) == 83
    for job in mine:
        if job.id != needed[-1].id:
            write_result(tmp_path / "results", job, _record(job))
    with pytest.raises(PublishError, match="not complete"):
        showcase.publish(problems, jobs, PROBLEM, tmp_path / "results",
                         tmp_path / "showcases", root=tmp_path, now=NOW)
