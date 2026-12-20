"""bench bundle: a portable, checksummed set of current results for one build."""

from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path

import numpy as np
import pytest
from conftest import BNGSIM

from bench import bundle, cli, jobs as jobs_mod, results, specs
from bench.jobs import CORRECTNESS, TIMING
from bench.results import freshness_key, key_parts, write_result, write_trajectories

NODE = "Some CPU @ 2.10GHz | x86_64 | Linux"
FPS = {CORRECTNESS: {"bngsim": BNGSIM.fingerprint},
       TIMING: {"bngsim": BNGSIM.fingerprint, "node_type": NODE}}
NOW = dt.datetime(2026, 12, 20, 12, 0, tzinfo=dt.UTC)


@pytest.fixture
def one_suite(spec_data, write_spec, tmp_path):
    """A complete ten-member ODE suite, its jobs, and a results directory."""
    for i in range(1, specs.SUITE_SIZE + 1):
        data = dict(spec_data, id=f"model_{i:02d}", layer="core",
                    verification={"kind": "equations", "evidence": "verify.ipynb"},
                    suites={"ode-net": i})
        data["source"] = dict(data["source"], path=f"models/m{i}/m{i}.bngl",
                              sha256=f"{i:064x}")
        write_spec(data)
    problems = specs.load_all(tmp_path / "problems")
    return problems, jobs_mod.jobs_for(problems), tmp_path / "results"


def _env(tmp_path: Path, host: str = "cn123", job: str = "4242") -> dict:
    return {
        "bngsim": BNGSIM.fingerprint,
        "bionetgen": {"version": "2.9.6",
                      "bngpath": str(tmp_path / ".cache/BioNetGen-2.9.6")},
        "roadrunner": {"version": "2.12.0"},
        "host": {"hostname": host, "slurm_job_id": job, "cpu_model": "Some CPU",
                 "machine": "x86_64", "system": "Linux"},
        "node_type": NODE,
    }


def _write(job, results_dir: Path, tmp_path: Path, *, trajectories: bool = False) -> None:
    fp = FPS[job.kind]
    rec = {"job_id": job.id, "kind": job.kind, "outcome": "PASS",
           "key": freshness_key(job, fp), "key_parts": key_parts(job, fp),
           "environment": _env(tmp_path)}
    if job.kind == TIMING:
        rec["measurements"] = {"times": {"bngsim": {"median_seconds": 0.5}}}
    if trajectories:
        rec["trajectories"] = write_trajectories(
            results_dir, job, {"values": np.array([1.0, 2.0])})
    write_result(results_dir, job, rec)


def _write_all(jobs, results_dir: Path, tmp_path: Path, *, skip=None,
               trajectories: bool = False) -> None:
    for job in jobs:
        if job.id != skip:
            _write(job, results_dir, tmp_path, trajectories=trajectories)


def test_a_bundle_is_scrubbed_checksummed_and_validates_without_the_results(
        one_suite, tmp_path):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path, trajectories=True)
    out = bundle.create(jobs, problems=problems, results_dir=results_dir,
                        out_dir=tmp_path / "bundle", root=tmp_path,
                        fingerprints=FPS, now=NOW)
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["schema"] == bundle.SCHEMA
    assert manifest["bngsim"] == {"version": BNGSIM.version,
                                  "build_commit": BNGSIM.build_commit}
    assert manifest["suites"] == {"ode-net": [j.id for j in jobs]}
    assert manifest["sweeps"] == {}
    assert manifest["created"] == "2026-12-20T12:00:00Z"
    assert (out / "summary.md").is_file()
    assert (out / "reports" / "summary.md").is_file()
    assert (out / "environment" / "lock.json").is_file()

    first = jobs[0]
    rec = json.loads((out / "results" / f"{first.id}.json").read_text())
    assert "hostname" not in rec["environment"]["host"]
    assert "slurm_job_id" not in rec["environment"]["host"]
    assert "bngpath" not in rec["environment"]["bionetgen"]
    assert (out / "results" / f"{first.id}.npz").is_file()
    hardware = json.loads((out / "hardware.json").read_text())
    assert hardware["node_types"] == [NODE]
    assert all("hostname" not in h and "slurm_job_id" not in h
               for h in hardware["hosts"])

    moved = tmp_path / "moved"
    shutil.copytree(out, moved)
    shutil.rmtree(results_dir)  # validation needs only the bundle
    assert bundle.validate(moved)["jobs"] == manifest["jobs"]


def test_missing_and_stale_results_are_refused(one_suite, tmp_path):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path, skip=jobs[0].id)
    with pytest.raises(bundle.BundleError, match="no result"):
        bundle.create(jobs, problems=problems, results_dir=results_dir,
                      out_dir=tmp_path / "missing", root=tmp_path, fingerprints=FPS)
    assert not (tmp_path / "missing").exists()

    _write_all(jobs, results_dir, tmp_path)
    victim = results_dir / f"{jobs[0].id}.json"
    rec = json.loads(victim.read_text())
    rec["key"] = "0" * 64
    victim.write_text(json.dumps(rec))
    with pytest.raises(bundle.BundleError, match="stale"):
        bundle.create(jobs, problems=problems, results_dir=results_dir,
                      out_dir=tmp_path / "stale", root=tmp_path, fingerprints=FPS)
    assert not (tmp_path / "stale").exists()


def test_validation_detects_a_changed_missing_or_extra_file(one_suite, tmp_path):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path)
    out = bundle.create(jobs, problems=problems, results_dir=results_dir,
                        out_dir=tmp_path / "bundle", root=tmp_path, fingerprints=FPS)

    changed = tmp_path / "changed"
    shutil.copytree(out, changed)
    victim = next((changed / "results").rglob("*.json"))
    victim.write_text(victim.read_text() + "\n")
    with pytest.raises(bundle.BundleError, match="sha256"):
        bundle.validate(changed)

    missing = tmp_path / "missing"
    shutil.copytree(out, missing)
    next((missing / "results").rglob("*.json")).unlink()
    with pytest.raises(bundle.BundleError, match="missing"):
        bundle.validate(missing)

    extra = tmp_path / "extra"
    shutil.copytree(out, extra)
    (extra / "notes.txt").write_text("not in the manifest\n")
    with pytest.raises(bundle.BundleError, match="extra"):
        bundle.validate(extra)


def test_local_host_names_and_home_paths_are_refused(one_suite, tmp_path):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path)
    job = jobs[0]
    path = results_dir / f"{job.id}.json"
    rec = json.loads(path.read_text())
    rec["error"] = "RuntimeError: license server unreachable from cn123"
    path.write_text(json.dumps(rec))
    with pytest.raises(bundle.BundleError, match="cn123"):
        bundle.create(jobs, problems=problems, results_dir=results_dir,
                      out_dir=tmp_path / "host", root=tmp_path, fingerprints=FPS)

    rec["error"] = ""
    rec["environment"]["nfsim"] = {"path": str(Path.home() / "secret/NFsim")}
    path.write_text(json.dumps(rec))
    with pytest.raises(bundle.BundleError, match="home-relative"):
        bundle.create(jobs, problems=problems, results_dir=results_dir,
                      out_dir=tmp_path / "home", root=tmp_path, fingerprints=FPS)


def test_validation_rejects_a_host_identifier_hidden_with_a_new_checksum(
        one_suite, tmp_path):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path)
    out = bundle.create(jobs, problems=problems, results_dir=results_dir,
                        out_dir=tmp_path / "bundle", root=tmp_path, fingerprints=FPS)
    manifest_path = out / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    rel = manifest["jobs"][0]["result"]
    path = out / rel
    rec = json.loads(path.read_text())
    rec["environment"]["host"]["hostname"] = "cn123"
    path.write_text(json.dumps(rec))
    manifest["files"][rel] = {"sha256": results._sha256(path),
                              "bytes": path.stat().st_size, "kind": "result"}
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(bundle.BundleError, match="host identifier"):
        bundle.validate(out)


def test_sweep_jobs_are_bundled_with_their_membership(one_suite, tmp_path):
    problems, _, results_dir = one_suite
    sweeps_results = results_dir / "sweeps"
    corr = jobs_mod.Job(capability="rr-sbml", problem="biomd0000000001",
                        engines="bngsim-vs-roadrunner", setting="auto", kind=CORRECTNESS,
                        definition={"model": "biomd0000000001"})
    timing = jobs_mod.Job(capability="rr-sbml", problem="biomd0000000001",
                          engines="bngsim-vs-roadrunner", setting="auto", kind=TIMING,
                          definition={"model": "biomd0000000001"}, requires=corr.id)
    for job in (corr, timing):
        _write(job, sweeps_results, tmp_path)
    out = bundle.create([], problems=problems, results_dir=results_dir,
                        out_dir=tmp_path / "bundle", root=tmp_path,
                        sweep_jobs=[corr, timing], sweeps_results=sweeps_results,
                        fingerprints=FPS, now=NOW)
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["suites"] == {}
    assert manifest["sweeps"] == {"rr-sbml": [corr.id, timing.id]}
    assert {j["sweep"] for j in manifest["jobs"]} == {"rr-sbml"}
    assert (out / "reports" / "sweeps" / "summary.md").is_file()
    assert bundle.validate(out)["sweeps"] == manifest["sweeps"]


def test_the_cli_creates_and_validates(one_suite, tmp_path, monkeypatch, capsys):
    problems, jobs, results_dir = one_suite
    _write_all(jobs, results_dir, tmp_path)
    monkeypatch.setattr(results, "fingerprints_now", lambda: FPS)
    out = tmp_path / "cli-bundle"
    assert cli.main(["bundle", "create", "--problems", str(tmp_path / "problems"),
                     "--results", str(results_dir), "--out", str(out)]) == 0
    assert "wrote" in capsys.readouterr().out
    assert cli.main(["bundle", "validate", str(out)]) == 0
    assert "valid bundle: 20 job results" in capsys.readouterr().out