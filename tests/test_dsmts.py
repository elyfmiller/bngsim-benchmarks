"""DSMTS conformance: the pinned corpus, generated specs, the Z/Y verdict,
opt-in jobs, gather and publishing."""

from __future__ import annotations

import json
import types
from pathlib import Path

import numpy as np

from bench import dsmts, specs
from bench import jobs as jobs_mod
from bench.capabilities.dsmts import _z_y

REPO = Path(__file__).resolve().parents[1]
PROBLEMS = REPO / "problems"


def test_the_vendored_corpus_is_complete_and_matches_its_manifest():
    info = dsmts.verify_corpus(dsmts.CASES)
    assert info["ok"], info
    assert info["files"] == dsmts.N_FILES == 156
    assert len(dsmts.proper_cases()) == dsmts.N_CASES == 39
    assert len(dsmts.load_manifest()["records"]) == 156


def test_generated_specs_are_the_committed_ones(tmp_path):
    paths = dsmts.generate_specs(tmp_path)
    assert len(paths) == 39
    for path in paths:
        committed = PROBLEMS / "standards" / path.name
        assert committed.read_text(encoding="utf-8") == path.read_text(encoding="utf-8")


def test_specs_cover_every_case_and_carry_its_moments():
    problems = [p for p in specs.load_all(PROBLEMS) if "dsmts" in p.capabilities]
    assert [p.id for p in problems] == [f"dsmts_{i:05d}" for i in range(1, 40)]
    assert all(p.layer == "standards" for p in problems)
    for p in problems:
        proto = p.protocol["dsmts"]
        assert proto["replicates"] == 10_000
        assert proto["moments"]["kind"] == "table"
        assert len(proto["moments"]["mean"]["sha256"]) == 64
        assert len(proto["moments"]["sd"]["sha256"]) == 64
        assert p.source["path"].startswith("cases/stochastic/")
    # The two documented bngsim annotations, and only those.
    annotated = {
        p.id: p.protocol["dsmts"]
        for p in problems
        if p.protocol["dsmts"].get("y_test_noise_dominates")
        or p.protocol["dsmts"].get("z_test_oracle_offset")
    }
    assert set(annotated) == {"dsmts_00003", "dsmts_00033"}
    assert annotated["dsmts_00003"].get("y_test_noise_dominates") is True
    assert annotated["dsmts_00033"].get("z_test_oracle_offset") is True


def test_dsmts_jobs_are_opt_in():
    problems = specs.load_all(PROBLEMS)
    jobs = [j for j in jobs_mod.jobs_for(problems) if j.capability == "dsmts"]
    assert len(jobs) == 39
    assert all(j.opt_in == "dsmts" for j in jobs)
    assert jobs_mod.select(jobs, []) == []
    assert len(jobs_mod.select(jobs, ["dsmts"])) == 39
    # The trailing slash is the documented selection: plain "dsmts" also
    # matches ssa/dimerisation_dsmts_003_06.
    all_jobs = jobs_mod.jobs_for(problems)
    assert len(jobs_mod.select(all_jobs, ["dsmts/"])) == 39
    assert len(jobs_mod.select(all_jobs, ["dsmts"])) > 39


def test_z_y_matches_the_suites_criteria():
    rng = np.random.default_rng(12345)
    expected_mean = np.full(5, 5.0)
    expected_sd = np.full(5, 2.0)
    good = _z_y(
        rng.normal(5.0, 2.0, size=(10_000, 5)), expected_mean, expected_sd, [-3, 3], [-5, 5]
    )
    assert good["n_z_failures"] == 0
    assert good["n_y_failures"] == 0
    bad = _z_y(rng.normal(9.0, 2.0, size=(10_000, 5)), expected_mean, expected_sd, [-3, 3], [-5, 5])
    assert bad["n_z_failures"] > 1
    # A zero published SD makes the statistic undefined: the point is skipped.
    zero = _z_y(
        rng.normal(5.0, 2.0, size=(1000, 5)),
        expected_mean,
        np.array([0.0, 2.0, 2.0, 2.0, 2.0]),
        [-3, 3],
        [-5, 5],
    )
    assert zero["n_z_skipped_sigma0"] == 1
    assert zero["n_y_skipped_sigma0"] == 1


def _synthetic_records(tmp_path):
    from bench import env
    from bench.results import freshness_key, write_result

    problems = specs.load_all(PROBLEMS)
    jobs = [j for j in jobs_mod.jobs_for(problems) if j.capability == "dsmts"]
    fp = env.fingerprint(timing=False)
    for i, job in enumerate(jobs, 1):
        cid = job.problem.removeprefix("dsmts_")
        outcome = "PASS" if i % 10 else "DIFF"
        rec = {
            "outcome": outcome,
            "measurements": {
                "case": cid,
                "synopsis": f"case {cid}",
                "strict_pass": outcome == "PASS",
                "replicates": 10_000,
                "seed": 1000,
                "n_z_failures": 0,
                "n_y_failures": 0 if outcome == "PASS" else 2,
                "z_max": 1.0,
                "y_max": 1.0,
                "elapsed_sec": 1.0,
                "annotations": {},
                "per_variable": {},
            },
            "verdicts": {"dsmts": {"passed": outcome == "PASS"}},
        }
        rec["key"] = freshness_key(job, fp)
        write_result(tmp_path, job, rec)
    return jobs, fp


def test_publish_writes_a_scrubbed_snapshot_and_index(tmp_path):
    _jobs, _ = _synthetic_records(tmp_path / "results")
    args = types.SimpleNamespace(
        problems=PROBLEMS, results=tmp_path / "results", out=tmp_path / "published", root=REPO
    )
    dest = dsmts.publish(args)
    assert (dest / "conformance.csv").read_text().splitlines()[0].startswith("case,problem,")
    manifest = json.loads((dest / "manifest.json").read_text())
    assert manifest["counts"]["cases"] == 39
    assert manifest["counts"]["outcomes"] == {"DIFF": 3, "PASS": 36}
    assert manifest["standard"]["commit"] == dsmts.SUITE_COMMIT
    assert "conformance.csv" in manifest["files"]
    assert "manifest.json" not in manifest["files"]
    [entry] = dsmts.index(tmp_path / "published")
    assert entry["name"] == "dsmts"
    assert entry["counts"]["outcomes"]["PASS"] == 36
    from bench import standards

    assert any(e["name"] == "dsmts" for e in standards.index(tmp_path / "published"))


def test_gather_reports_dsmts_cases(tmp_path):
    from bench import gather

    jobs, fp = _synthetic_records(tmp_path / "results")
    reports = gather.gather(
        jobs, tmp_path / "results", tmp_path / "reports", {"correctness": fp, "timing": fp}
    )
    rows = reports["dsmts-correctness"]
    assert len(rows) == 39
    assert rows[0]["dsmts"]["replicates"] == 10_000
    text = (tmp_path / "reports" / "summary.md").read_text()
    assert "## dsmts-correctness" in text
    assert "Z failures" in text
