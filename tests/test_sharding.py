"""The parameter-sharding snapshot: all 16 jobs, scrubbing, refusal, and the
separate ``published/sharding`` track in the index and landing page."""

from __future__ import annotations

import csv
import datetime as dt
import json
from pathlib import Path

import pytest
from conftest import BNGSIM, REPO

from bench import cli, sharding, specs, summary
from bench import jobs as jobs_mod
from bench.capabilities import sens_shard
from bench.jobs import CORRECTNESS, TIMING
from bench.publish import PublishError
from bench.results import _sha256, freshness_key, key_parts, write_result

NODE = "Some CPU @ 2.10GHz | x86_64 | Linux"
NOW = dt.datetime(2026, 12, 13, 12, 0, tzinfo=dt.UTC)
FPS = {CORRECTNESS: {"bngsim": BNGSIM.fingerprint},
       TIMING: {"bngsim": BNGSIM.fingerprint, "node_type": NODE}}

def pages_text(idx, published=None) -> str:
    """Every generated Markdown page of an index as one text: the sections of the old
    results page are now spread over README.md, correctness.md, timing.md and
    status.md (``summary.pages``)."""
    return "\n".join(text for name, text in summary.pages(idx, published).items()
                     if name.endswith(".md"))



def _environment(host: str = "cn123", job: str = "4242") -> dict:
    return {
        "bngsim": BNGSIM.fingerprint,
        "bionetgen": {"version": "2.9.3",
                      "bngpath": str(Path.home() / "x/BioNetGen-2.9.3")},
        "roadrunner": {"version": "2.11.0"},
        "copasi": {"version": "4.48.311"},
        "amici": {"version": "1.1.0"},
        "harness": {"bench": "0.1.0"},
        "harness_source": {"commit": "c" * 40, "dirty": False},
        "host": {"hostname": host, "slurm_job_id": job, "cpu_model": "Some CPU",
                 "machine": "x86_64", "system": "Linux"},
        "node_type": NODE,
    }


def _problems_and_jobs():
    problems = specs.load_all(REPO / "problems")
    jobs = [j for j in jobs_mod.jobs_for(problems)
            if j.capability == sens_shard.CAPABILITY]
    return problems, jobs


def _parameter_count(job) -> int:
    """A synthetic N_p per setting (the real one comes from the generated .net)."""
    return 12 if job.setting == "auto" else 7


def _points(job) -> list[dict]:
    return sens_shard.shard_plan(_parameter_count(job))


def _record(job, *, host: str = "cn123") -> dict:
    points = _points(job)
    n = _parameter_count(job)
    rec = {
        "job_id": job.id, "problem": job.problem, "kind": job.kind,
        "outcome": "PASS", "key": freshness_key(job, FPS[job.kind]),
        "key_parts": key_parts(job, FPS[job.kind]),
        "environment": _environment(host),
    }
    if job.kind == CORRECTNESS:
        verdicts = {f"shard_{p['n_chunks']}": {
            "passed": True, "max_error": 1e-9, "shard": p} for p in points}
        rec["verdicts"] = verdicts
        rec["measurements"] = {
            "network": {"species": 9, "reactions": 14},
            "parameters": {"n": n, "names": [f"k{i}" for i in range(n)]},
            "shard_plan": points,
            "shard_verdicts": verdicts,
        }
    else:
        measured = [{**p, "wall_s": 10.0 / p["n_chunks"] ** 0.8,
                     "cpu_s": 9.0 / p["n_chunks"] ** 0.7,
                     "wall_ci_low": 0.9, "wall_ci_high": 1.1,
                     "cpu_ci_low": 0.8, "cpu_ci_high": 1.2} for p in points]
        best = min(measured, key=lambda r: r["wall_s"])
        rec["measurements"] = {
            "network": {"species": 9, "reactions": 14},
            "parameters": {"n": n, "names": [f"k{i}" for i in range(n)]},
            "serial_coupled_s": 10.0, "base_solve_s": 1.0, "band_s": 9.0,
            "shard_plan": points, "shard_points": measured, "best": best,
            "speedup_vs_serial": 10.0 / best["wall_s"],
            "one_shard_wall_s": measured[0]["wall_s"],
            "times": {f"shard_{p['n_chunks']}": {
                "median_seconds": p["wall_s"], "ci_low": 0.9, "ci_high": 1.1}
                for p in measured},
            "cpu_times": {f"shard_{p['n_chunks']}": {
                "median_seconds": p["cpu_s"], "ci_low": 0.8, "ci_high": 1.2}
                for p in measured},
            "reproducibility": {f"shard_{p['n_chunks']}": {"passed": True}
                                for p in measured},
            "repetitions": {"rounds": 5, "warmup_rounds": 1},
        }
    return rec


def _write_all(jobs, results: Path, *, host: str = "cn123") -> None:
    for job in jobs:
        write_result(results, job, _record(job, host=host))


def _publish(tmp_path: Path, *, host: str = "cn123") -> tuple[list, list, Path]:
    problems, jobs = _problems_and_jobs()
    assert len(jobs) == 16
    results = tmp_path / "results"
    _write_all(jobs, results, host=host)
    dest = sharding.publish(problems, jobs, results, tmp_path / "published", FPS,
                            root=tmp_path, now=NOW)
    return problems, jobs, dest


def test_publishes_every_sharding_job_with_manifest_csv_readme_and_records(tmp_path):
    _problems, jobs, dest = _publish(tmp_path)
    assert dest == tmp_path / "published" / "sharding" / BNGSIM.snapshot
    manifest = json.loads((dest / "manifest.json").read_text())
    assert manifest["kind"] == "sharding"
    assert manifest["bngsim"] == {"version": BNGSIM.version,
                                  "build_commit": BNGSIM.build_commit}
    assert manifest["node_type"] == NODE
    assert manifest["published"] == "2026-12-13T12:00:00Z"
    assert len(manifest["jobs"]) == 16
    assert len(manifest["members"]) == 6
    assert {m["problem"] for m in manifest["members"]} == {
        j.problem for j in jobs}
    assert manifest["protocol"]["max_shards"] == 6
    assert manifest["protocol"]["requested_workers"] == [1, 2, 3, 4, 5, 6]
    assert manifest["protocol"]["chunk_rule"] == "ceil(N_p/requested)"
    assert set(manifest["files"]) == {
        "sharding.csv", "README.md",
        *(f"jobs/{j.id}.json" for j in jobs),
    }
    assert all(len(v["sha256"]) == 64 for v in manifest["files"].values())
    for name, meta in manifest["files"].items():
        assert _sha256(dest / name) == meta["sha256"]
        assert (dest / name).stat().st_size == meta["bytes"]
    # Host/node provenance, without the host name or scheduler id.
    assert manifest["host"] == {"cpu_model": "Some CPU", "machine": "x86_64",
                                "system": "Linux"}
    assert "hostname" not in manifest["host"]

    with (dest / "sharding.csv").open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    expected = sum(len(_points(j)) for j in jobs if j.kind == TIMING)
    assert len(rows) == expected
    assert {(r["problem"], r["setting"]) for r in rows} == {
        (j.problem, j.setting) for j in jobs}
    first = rows[0]
    assert first["correctness_job_id"].endswith("/correctness")
    assert first["timing_job_id"].endswith("/timing")
    assert first["requested_workers"] == "1"
    assert (first["chunk_size"], first["n_chunks"], first["n_workers"]) == ("12", "1", "1")
    assert (first["serial_s"], first["base_s"], first["band_s"]) == ("10.0", "1.0", "9.0")
    assert float(first["wall_s"]) == pytest.approx(10.0)
    assert float(first["cpu_s"]) == pytest.approx(9.0)
    assert float(first["speedup_vs_serial"]) == pytest.approx(1.0)
    assert first["correctness_outcome"] == "PASS"
    assert first["timing_outcome"] == "PASS"
    assert first["correctness_passed"] == "True"
    # Requested 4 and 5 both map to chunk size 3 / 4 chunks: one measured row,
    # both requested counts kept as aliases.
    alias = next(r for r in rows if r["problem"] == first["problem"]
                 and r["setting"] == first["setting"] and r["n_chunks"] == "4")
    assert alias["requested_workers"] == "4 5"
    assert (alias["chunk_size"], alias["n_workers"]) == ("3", "4")
    # The fastest configuration of each member/setting is marked, and no other.
    for key in {(r["problem"], r["setting"]) for r in rows}:
        group = [r for r in rows if (r["problem"], r["setting"]) == key]
        best = [r for r in group if r["best_wall"] == "True"]
        assert len(best) == 1
        assert float(best[0]["wall_s"]) == min(float(r["wall_s"]) for r in group)
        assert best[0]["n_chunks"] == max(r["n_chunks"] for r in group)

    readme = (dest / "README.md").read_text()
    assert readme.startswith("# Parameter sharding: bngsim ")
    assert "## Best wall configuration per member" in readme
    assert "## Every shard configuration" in readme
    for problem in {j.problem for j in jobs}:
        assert problem in readme
    assert "speedup" in readme

    # Full records are there, minus where they ran.
    job = next(j for j in jobs if j.kind == TIMING)
    rec = json.loads((dest / "jobs" / f"{job.id}.json").read_text())
    host = rec["environment"]["host"]
    assert "hostname" not in host and "slurm_job_id" not in host
    assert "bngpath" not in rec["environment"]["bionetgen"]


def test_a_missing_job_is_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    results = tmp_path / "results"
    _write_all(jobs, results)
    (results / f"{jobs[3].id}.json").unlink()
    with pytest.raises(PublishError, match="no result") as err:
        sharding.publish(problems, jobs, results, tmp_path / "published", FPS,
                         root=tmp_path, now=NOW)
    assert jobs[3].id in str(err.value)
    assert not (tmp_path / "published").exists()


def test_a_stale_job_is_refused(tmp_path):
    problems, jobs = _problems_and_jobs()
    results = tmp_path / "results"
    _write_all(jobs, results)
    newer = {kind: {**fp, "bngsim": {"version": BNGSIM.version,
                                     "build_commit": "f" * 12}}
             for kind, fp in FPS.items()}
    with pytest.raises(PublishError, match="stale"):
        sharding.publish(problems, jobs, results, tmp_path / "published", newer,
                         root=tmp_path, now=NOW)
    assert not (tmp_path / "published").exists()


def test_a_host_name_that_survives_the_scrub_refuses_publishing(tmp_path):
    problems, jobs = _problems_and_jobs()
    results = tmp_path / "results"
    _write_all(jobs, results)
    job = next(j for j in jobs if j.kind == CORRECTNESS)
    path = results / f"{job.id}.json"
    rec = json.loads(path.read_text())
    rec["error"] = "RuntimeError: license server unreachable from cn123"
    path.write_text(json.dumps(rec))
    with pytest.raises(PublishError, match="cn123"):
        sharding.publish(problems, jobs, results, tmp_path / "published", FPS,
                         root=tmp_path, now=NOW)


def test_a_local_path_is_rewritten_in_the_job_records(tmp_path):
    problems, jobs = _problems_and_jobs()
    results = tmp_path / "results"
    _write_all(jobs, results)
    job = next(j for j in jobs if j.kind == TIMING)
    path = results / f"{job.id}.json"
    rec = json.loads(path.read_text())
    rec["measurements"]["references"] = {
        "roadrunner": {"command": f"{tmp_path}/scratch/model.net"}}
    path.write_text(json.dumps(rec))
    dest = sharding.publish(problems, jobs, results, tmp_path / "published", FPS,
                            root=tmp_path, now=NOW)
    published = json.loads((dest / "jobs" / f"{job.id}.json").read_text())
    assert published["measurements"]["references"]["roadrunner"]["command"] == \
        "./scratch/model.net"


def test_the_index_and_landing_page_have_a_separate_sharding_track(tmp_path):
    problems, _jobs, _dest = _publish(tmp_path)
    out = tmp_path / "published"
    all_jobs = jobs_mod.jobs_for(problems)
    idx = summary.index(out, problems, all_jobs, release=None, root=REPO)
    assert [e["snapshot"] for e in idx["sharding"]] == [
        f"sharding/{BNGSIM.snapshot}"]
    entry = idx["sharding"][0]
    assert entry["jobs"] == 16 and entry["problems"] == 6
    assert entry["settings"] == ["auto", "fitted"]
    assert entry["correctness"] == {"PASS": 8}
    assert entry["timing"] == {"PASS": 8}
    assert entry["configurations"] > 0
    assert entry["best"] and all(b["speedup_vs_serial"] > 1 for b in entry["best"])
    assert entry["best_speedup"] == max(b["speedup_vs_serial"] for b in entry["best"])
    # A sharding manifest is not a core-suite snapshot.
    assert summary.snapshots(out) == {}

    # With no suite published, the page shows the sharding snapshot's release.
    text = pages_text(idx, out)
    assert "## Parameter sharding" in text
    assert f"Results for **bngsim {BNGSIM.version}**" in text
    assert f"[full results](sharding/{BNGSIM.snapshot}/README.md)" in text
    assert f"[sharding.csv](sharding/{BNGSIM.snapshot}/sharding.csv)" in text
    # Another release's sharding is named as not yet run, not shown.
    other = dict(idx, shown_release={"version": "9.9.9"},
                 suites=[dict(e, shown=False) for e in idx["suites"]])
    other_text = pages_text(other, out)
    assert "## Parameter sharding" not in other_text
    assert ("We have not yet run the parameter-sharding study with bngsim 9.9.9, so its "
            "results are not shown.") in other_text
    # With no snapshot, there is no entry and no section.
    assert sharding.index(tmp_path / "empty") == []


def test_the_landing_page_embeds_the_sharding_figure(tmp_path):
    from bench import plots

    problems, _jobs, _dest = _publish(tmp_path)
    out = tmp_path / "published"
    idx = summary.index(out, problems, jobs_mod.jobs_for(problems), release=None, root=REPO)
    text = pages_text(idx, out)
    # The members sharding helps first, then every member.
    assert text.index("](sharding/figures/benefit.svg)") \
        < text.index("](sharding/figures/speedup.svg)")
    figures = plots.sharding_generated(out, idx["sharding"])
    assert set(figures) == {out / "sharding" / "figures" / "speedup.svg",
                            out / "sharding" / "figures" / "benefit.svg"}
    svg = figures[out / "sharding" / "figures" / "speedup.svg"]
    assert "Wall-clock speedup" in svg and "Parallel efficiency" in svg
    benefit = figures[out / "sharding" / "figures" / "benefit.svg"]
    assert "<svg" in benefit and "</svg>" in benefit
    # A panel's title puts the model on a line of its own, so a long model id does not
    # run into the next panel's title.
    assert "<!-- (a) " in benefit and ": " not in benefit.split("<!-- (a) ")[1].split("-->")[0]
    assert " parameters, best " in benefit
    # One series per member and setting, from the snapshot's own rows.
    rows = list(csv.DictReader((out / idx["sharding"][0]["csv"]).open()))
    series = plots._sharding_series(rows)
    assert {(s["problem"], s["setting"]) for s in series} == {
        (r["problem"], r["setting"]) for r in rows if r["timing_outcome"] == "PASS"}
    for s in series:
        one = s["one_chunk"]
        assert one == s["speedup"][s["workers"].index(1)]
        assert s["efficiency"] == [v / (w * one) for v, w in zip(s["speedup"], s["workers"])]
        assert s["efficiency"][0] == 1.0
    assert plots.sharding_generated(out, []) == {}


def test_efficiency_is_against_one_chunk_and_names_a_one_chunk_gap(tmp_path):
    """A one-chunk run faster than the serial solve is a code-path difference, not
    parallel work: efficiency is measured against it, and the landing page names it."""
    from bench import plots

    def row(problem, workers, speedup):
        return {"problem": problem, "setting": "auto", "parameters": "6",
                "timing_outcome": "PASS", "n_workers": str(workers),
                "speedup_vs_serial": str(speedup), "wall_s": "1", "cpu_s": "1",
                "serial_s": "1"}

    rows = [row("fast_path", 1, 1.5), row("fast_path", 2, 2.4),
            row("even", 1, 1.0), row("even", 2, 1.6)]
    series = {s["problem"]: s for s in plots._sharding_series(rows)}
    assert series["fast_path"]["efficiency"] == [1.0, 2.4 / (2 * 1.5)]
    assert series["even"]["efficiency"] == [1.0, 0.8]
    assert [g["problem"] for g in plots.one_chunk_gaps(rows)] == ["fast_path"]
    snap = tmp_path / "sharding" / "snap"
    snap.mkdir(parents=True)
    with (snap / "sharding.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    entry = {"snapshot": "sharding/snap", "csv": "sharding/snap/sharding.csv",
             "correctness": {"PASS": 2}}
    text = "\n".join(summary._sharding_section(entry, tmp_path))
    assert "fast_path (auto, 6 parameters), one group on one worker" in text
    assert "1.50 times as fast" in text and "even (auto" not in text
    assert "one group on one worker" not in "\n".join(summary._sharding_section(entry))


def test_publish_index_command_writes_the_sharding_section(tmp_path):
    _publish(tmp_path)
    out = tmp_path / "published"
    assert cli.main(["publish", "--index", "--offline",
                     "--problems", str(REPO / "problems"),
                     "--out", str(out)]) == 0
    idx = json.loads((out / "index.json").read_text())
    assert [e["snapshot"] for e in idx["sharding"]] == [
        f"sharding/{BNGSIM.snapshot}"]
    assert "## Parameter sharding" in (out / "timing.md").read_text()
    assert (out / "sharding" / "figures" / "speedup.svg").is_file()
    assert (out / "sharding" / "figures" / "benefit.svg").is_file()


def test_sharding_publish_command(tmp_path, monkeypatch):
    _problems, jobs = _problems_and_jobs()
    results = tmp_path / "results"
    _write_all(jobs, results)
    monkeypatch.setattr("bench.results.fingerprints_now", lambda: FPS)
    assert cli.main(["sharding", "publish",
                     "--problems", str(REPO / "problems"),
                     "--results", str(results),
                     "--out", str(tmp_path / "published"),
                     "--root", str(tmp_path)]) == 0
    assert (tmp_path / "published" / "sharding" / BNGSIM.snapshot
            / "manifest.json").is_file()


def test_no_sharding_results_leave_the_index_without_a_section(tmp_path):
    problems = specs.load_all(REPO / "problems")
    jobs = jobs_mod.jobs_for(problems)
    idx = summary.index(tmp_path, problems, jobs, release=None, root=REPO)
    assert idx["sharding"] == []
    assert "## Parameter sharding" not in pages_text(idx, tmp_path)