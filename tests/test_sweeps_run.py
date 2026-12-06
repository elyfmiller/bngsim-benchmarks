"""tools/sweeps_run.py, the sweeps' run driver, with sbatch and bench faked: each test
answers the commands the driver runs instead of running them."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from conftest import REPO

_spec = importlib.util.spec_from_file_location("sweeps_run", REPO / "tools" / "sweeps_run.py")
sr = importlib.util.module_from_spec(_spec)
sys.modules["sweeps_run"] = sr
_spec.loader.exec_module(sr)
rr = sr.rr

CORR = {"time_limit": "10:00:00", "cpus_per_task": 36, "partition": "any-nodes", "qos": "normal",
        "setup": ["export PATH=$HOME/.pixi/bin:$PATH"]}
TIMING = {**CORR, "cpus_per_task": 24, "node_type": "CPU X | x86_64 | Linux"}
NAMES = ["rr-sbml", "structure-biomodels", "rm-nfsim"]


class Fake:
    """bench (``fakebench``) and sbatch: ``bench sweep submit`` packs ``tasks[kind]``
    and sets ``long[kind]`` aside for a config that is not long."""

    def __init__(self, monkeypatch, *, tasks, long=None):
        self.tasks, self.long = tasks, long or {}
        self.calls: list[list[str]] = []
        self.submits: list[dict] = []
        self.next_id = 7000
        self.answers: dict[str, str] = {}
        monkeypatch.setattr(rr, "SHELL", self)
        monkeypatch.delenv("SLURM_JOB_ID", raising=False)

    def run(self, argv, **kw):
        argv = [str(a) for a in argv]
        self.calls.append(argv)
        if argv[0] == "sbatch":
            if "--test-only" in argv:
                return rr.Done(0, "", "sbatch: Job 1 to start at 2026-12-06T01:00:00\n")
            self.next_id += 1
            return rr.Done(0, f"{self.next_id}\n")
        if argv[0] == "git":
            return rr.Shell().run(argv, **kw)
        if argv[0] in ("sacctmgr", "squeue", "sacct"):  # no limits, nothing else running
            key = "squeue -j" if argv[0] == "squeue" and "-j" in argv else argv[0]
            return rr.Done(0, self.answers.get(key, ""))
        assert argv[:2] == ["fakebench", "sweep"], argv
        sub = argv[2]
        if sub == "list":
            return rr.Done(0, "\n".join(NAMES) + "\n", "WARN something on stderr\n")
        if sub != "submit":
            return rr.Done(0, f"{sub} done\n")
        opts, names, i = {}, [], 3
        while i < len(argv):
            if argv[i] in ("--dry-run", "--skip-long", "--assume-pass"):
                opts[argv[i]] = True
                i += 1
            elif argv[i].startswith("--"):
                opts[argv[i]] = argv[i + 1]
                i += 2
            else:
                names.append(argv[i])
                i += 1
        kind, config = opts["--kind"], Path(opts["--config"]).name
        tasks, long_units = list(self.tasks.get(kind, [])), list(self.long.get(kind, []))
        if "long" in config:
            ids = Path(opts["--jobs-from"]).read_text().split()
            tasks, long_units = [ids], []
        self.submits.append({"kind": kind, "config": config, "names": names,
                             "dry": "--dry-run" in opts, "results": opts.get("--results"),
                             "sample": opts.get("--sample"),
                             "estimates": opts.get("--estimates")})
        if not tasks:
            return rr.Done(0, "nothing to run: every selected job has a current result\n")
        out = Path(opts["--out"]) / f"2026120{len(self.submits)}T000000Z"
        out.mkdir(parents=True)
        (out / "submit.sbatch").write_text("#!/bin/bash\n")
        (out / "plan.json").write_text(json.dumps({
            "config": TIMING if kind == "timing" else CORR,
            "tasks": [{"index": i, "est_seconds": 3600.0, "jobs": t} for i, t in enumerate(tasks)],
            "long": long_units}))
        text = f"{sum(map(len, tasks))} jobs in {len(tasks)} array tasks\nwrote {out}\n"
        if "--dry-run" not in opts:
            self.next_id += 1
            text += f"submitted Slurm job {self.next_id}; logs in {out / 'logs'}\n"
        return rr.Done(0, text)

    def called(self, prefix):
        return [c for c in self.calls if c[:len(prefix)] == prefix]


def release_worktree(tmp_path: Path, version="0.19.0") -> Path:
    run = tmp_path / "home" / f"run-bngsim-{version}"
    run.mkdir(parents=True)
    (run / rr.MANIFEST).write_text(json.dumps({"version": version, "commit": "c" * 40,
                                               "bench": "fakebench", "python": "fakepython"}))
    (run / rr.CORRECTNESS_CONFIG).write_text(yaml.safe_dump(CORR))
    (run / rr.CORRECTNESS_LONG_CONFIG).write_text(yaml.safe_dump({**CORR, "qos": "long"}))
    (run / rr.TIMING_CONFIG).write_text(yaml.safe_dump(TIMING))
    (run / "tools").mkdir()  # the run's own driver, which the sweeps' chain job runs
    (run / "tools" / "sweeps_run.py").write_text(f"NODE_PLAN = {sr.NODE_PLAN}\n")
    return run


def launch(tmp_path, *extra):
    return sr.main(["launch", "0.19.0", "--home", str(tmp_path / "home"), "--here",
                    "--no-mail", *extra])


def test_launch_joins_the_release_run_and_chains_timing_after_correctness(tmp_path,
                                                                          monkeypatch):
    run = release_worktree(tmp_path)
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c", "b/c"], ["c/c"]]},
                long={"correctness": [["z/c"]]})
    assert launch(tmp_path) == 0
    m = json.loads((run / sr.MANIFEST).read_text())
    assert m["joined_release_run"] and m["commit"] == "c" * 40 and m["bench"] == "fakebench"
    # Structure first, so every other sweep's rows find it; then the rest in order.
    assert m["sweeps"] == ["structure-biomodels", "rr-sbml", "rm-nfsim"]
    assert fake.called(["fakebench", "sweep", "fetch"])
    plan, normal, long = fake.submits
    assert plan["dry"] and not normal["dry"] and normal["kind"] == "correctness"
    assert normal["names"] == m["sweeps"] and normal["results"] == str(run / sr.RESULTS)
    assert long["config"] == rr.CORRECTNESS_LONG_CONFIG
    roles = [(s["role"], s["job_id"]) for s in m["submissions"]]
    assert roles == [("sweeps-correctness", "7001"), ("sweeps-correctness-long", "7002"),
                     ("chain", "7003")]
    chain = fake.called(["sbatch", "--parsable"])[-1]
    assert chain[2] == "--dependency=afterany:7001:7002"
    script = run / m["submissions"][-1]["script"]
    assert f"fakepython tools/sweeps_run.py chain --run {run}" in script.read_text()
    assert "# Written by tools/sweeps_run.py" in script.read_text()
    assert subprocess.run(["bash", "-n", str(script)]).returncode == 0
    # The release run's own manifest is the release driver's, untouched.
    assert json.loads((run / rr.MANIFEST).read_text())["bench"] == "fakebench"
    assert launch(tmp_path) == sr.ERROR  # a second launch refuses
    assert launch(tmp_path, "--resume") == 0
    assert json.loads((run / sr.MANIFEST).read_text())["round"] == 2


def test_chain_submits_timing_then_collect_and_collect_writes_the_report(tmp_path,
                                                                         monkeypatch):
    run = release_worktree(tmp_path)
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]], "timing": [["a/t"]]})
    assert launch(tmp_path, "--sweeps", "rr-sbml", "--sample", "5") == 0
    assert sr.main(["chain", "--run", str(run)]) == 0
    m = json.loads((run / sr.MANIFEST).read_text())
    assert [s["role"] for s in m["submissions"]] == ["sweeps-correctness", "chain",
                                                     "sweeps-timing", "collect"]
    timing = [s for s in fake.submits if s["kind"] == "timing" and not s["dry"]][0]
    assert timing["config"] == rr.TIMING_CONFIG and timing["sample"] == "5"
    assert fake.called(["sbatch", "--parsable"])[-1][2] == "--dependency=afterany:7003"
    (run / sr.REPORTS).mkdir(parents=True)
    (run / sr.REPORTS / "summary.md").write_text("## rr-sbml\n")
    assert sr.main(["collect", "--run", str(run)]) == 0
    report = (run / sr.STATE / "REPORT.md").read_text()
    assert "# Sweeps of bngsim 0.19.0" in report and "## rr-sbml" in report
    gather = fake.called(["fakebench", "sweep", "gather"])[-1]
    assert "--slurm-config" in gather and str(run / rr.TIMING_CONFIG) in gather


def test_a_dry_launch_submits_nothing(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    monkeypatch.setenv("SLURM_JOB_ID", "555")
    assert launch(tmp_path, "--dry-run", "--test-only") == 0
    assert fake.called(["sbatch", "--parsable"]) == []
    m = json.loads((run / sr.MANIFEST).read_text())
    assert m["dry_run"] and all(s["job_id"] is None for s in m["submissions"])
    assert fake.called(["sbatch", "--test-only"])[-1][2] == "--dependency=afterany:555"


def test_without_a_release_run_the_sweeps_get_a_worktree_of_their_own(tmp_path):
    args = type("A", (), {"run": None, "home": str(tmp_path / "home")})()
    assert sr.run_path(args, "0.19.0") == (tmp_path / "home" / "sweeps-bngsim-0.19.0").resolve()
    release_worktree(tmp_path)
    assert sr.run_path(args, "0.19.0").name == "run-bngsim-0.19.0"


def test_estimate_plans_correctness_and_timing_per_sweep(tmp_path, monkeypatch, capsys):
    cfgs = tmp_path / "cfg"
    cfgs.mkdir()
    (cfgs / rr.CORRECTNESS_CONFIG).write_text(yaml.safe_dump(CORR))
    (cfgs / rr.TIMING_CONFIG).write_text(yaml.safe_dump(TIMING))
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]], "timing": [["a/t"], ["b/t"]]})
    assert sr.main(["estimate", "--configs", str(cfgs), "--bench", "fakebench", "--sweeps",
                    "rr-sbml", "--out", str(tmp_path / "est")]) == 0
    out = capsys.readouterr().out
    assert "| rr-sbml | correctness | 1 | 1 | 1.0 |" in out
    assert "| rr-sbml | timing | 2 | 2 | 2.0 |" in out
    timing = [c for c in fake.called(["fakebench", "sweep", "submit"]) if "timing" in c][0]
    assert "--assume-pass" in timing and "--dry-run" in timing


@pytest.mark.parametrize("helper", ["Shell", "Done", "clean_env", "load_yaml", "git",
                                    "measured_seconds", "planning_estimates", "HISTORY_FACTOR",
                                    "git_show", "pinned_bngsim", "configs_in",
                                    "parse_submit", "summarize_plan", "test_only",
                                    "in_allocation", "on_node", "_version", "_slurm_states",
                                    "_array_size", "DEFAULT_BENCH", "DEFAULT_PYTHON",
                                    "MANIFEST", "TIMING_CONFIG", "TIMING_LONG_CONFIG",
                                    "CORRECTNESS_CONFIG", "CORRECTNESS_LONG_CONFIG"])
def test_the_release_drivers_helpers_it_reads_are_there(helper):
    assert hasattr(rr, helper), f"tools/release_run.py no longer has {helper}"


def test_the_report_lists_every_disagreement_no_check_or_review_explains(tmp_path):
    rows = [{"model": "a", "outcome": "DIFF", "attribution": "unattributed", "finding": "f",
             "worst": "w"},
            {"model": "b", "outcome": "DIFF", "attribution": "attributed"},
            {"model": "c", "outcome": "DIFF", "attribution": "unattributed",
             "reviewed_attribution": "reference"},
            {"model": "d", "outcome": "PASS"}]
    (tmp_path / "rr-sbml.json").write_text(json.dumps(rows))
    lines = sr.needs_a_person(tmp_path, ["rr-sbml", "rr-net"])
    assert lines[2:-1] == ["- rr-sbml a: f (w)"]


def test_launch_plans_from_earlier_sweeps_wall_times(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    old = tmp_path / "home" / "run-bngsim-0.18.0" / "results" / "sweeps" / "rr-sbml" / "m"
    old.mkdir(parents=True)
    (old / "correctness.json").write_text(json.dumps(
        {"job_id": "rr-sbml/m/bngsim-vs-roadrunner/auto/correctness", "wall_seconds": 100.0,
         "started": "2026-12-01T00:00:00Z"}))
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    assert launch(tmp_path, "--sweeps", "rr-sbml") == 0
    est = [s["estimates"] for s in fake.submits]
    assert est[0] and est[0] == est[1]
    data = json.loads(Path(est[0]).read_text())
    assert data["rr-sbml/m/bngsim-vs-roadrunner/auto/correctness"]["seconds"] == pytest.approx(
        rr.HISTORY_FACTOR * 100.0)


def test_launch_refuses_a_sweep_there_is_not(tmp_path, monkeypatch, capsys):
    run = release_worktree(tmp_path)
    Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    assert launch(tmp_path, "--sweeps", "rr-sbml,nosuch") == sr.ERROR
    assert "no sweep nosuch (the sweeps: structure-biomodels, rr-sbml, rm-nfsim)" in \
        capsys.readouterr().err
    assert not (run / sr.MANIFEST).exists()


def test_the_sweeps_take_what_the_release_run_leaves(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    m = json.loads((run / rr.MANIFEST).read_text())
    m.update(nodes={"normal": {"nodes": 10}}, submissions=[{"role": "timing", "job_id": "6000"}])
    (run / rr.MANIFEST).write_text(json.dumps(m))
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    fake.answers = {"sacctmgr": "normal|node=16|\nlong|node=8|\n",
                    "squeue": "6000_1|normal|1|RUNNING|None\n6000_2|normal|1|RUNNING|None\n"
                              "100|normal|1|RUNNING|None\n",
                    "sacct": "6000_1|bngsim-bench|RUNNING|0:0|01:00:00\n"}
    assert launch(tmp_path) == 0
    sw = json.loads((run / sr.MANIFEST).read_text())
    # The release run's two tasks are its share's, not other jobs: 16 - 1 - 1 kept free - 10.
    assert {q: e["nodes"] for q, e in sw["nodes"].items()} == {"normal": 4, "long": 7}
    cfg = yaml.safe_load((run / sr.STATE / rr.CORRECTNESS_CONFIG).read_text())
    assert cfg["max_concurrent"] == 4 and cfg["partition"] == "any-nodes"
    assert "max_concurrent" not in yaml.safe_load((run / rr.CORRECTNESS_CONFIG).read_text())
    used = [c[c.index("--config") + 1] for c in fake.called(["fakebench", "sweep", "submit"])]
    assert all(u.startswith(str(run / sr.STATE)) for u in used)
    chain = (run / sw["submissions"][-1]["script"]).read_text()
    assert "#SBATCH --qos=normal" in chain
    # Once the release run has ended, its share is not held back for it.
    fake.answers["sacct"] = "6000_1|bngsim-bench|COMPLETED|0:0|01:00:00\n"
    fake.answers["squeue"] = "100|normal|1|RUNNING|None\n"
    run2 = release_worktree(tmp_path, "0.20.0")
    m["version"] = "0.20.0"
    (run2 / rr.MANIFEST).write_text(json.dumps(m))
    assert sr.main(["launch", "0.20.0", "--home", str(tmp_path / "home"), "--here",
                    "--no-mail"]) == 0
    sw = json.loads((run2 / sr.MANIFEST).read_text())
    assert sw["nodes"]["normal"]["nodes"] == 14  # 16 - the other job - 1 kept free


def test_the_sweeps_chain_plans_their_timing_share_again(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    m = json.loads((run / rr.MANIFEST).read_text())
    m.update(nodes={"normal": {"nodes": 10}}, submissions=[{"role": "timing", "job_id": "6000"}])
    (run / rr.MANIFEST).write_text(json.dumps(m))
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]], "timing": [["a/t"]]})
    fake.answers = {"sacctmgr": "normal|node=16|\n", "squeue": "",
                    "sacct": "6000_1|bngsim-bench|RUNNING|0:0|01:00:00\n"}
    assert launch(tmp_path) == 0
    assert yaml.safe_load((run / sr.STATE / rr.CORRECTNESS_CONFIG).read_text())[
        "max_concurrent"] == 5  # 16 - 1 kept free - the release run's 10
    fake.answers["sacct"] = "6000_1|bngsim-bench|COMPLETED|0:0|01:00:00\n"
    assert sr.main(["chain", "--run", str(run)]) == 0
    timing = [c for c in fake.called(["fakebench", "sweep", "submit"]) if "timing" in c][-1]
    cfg = Path(timing[timing.index("--config") + 1])
    assert cfg == run / sr.STATE / rr.TIMING_CONFIG
    assert yaml.safe_load(cfg.read_text())["max_concurrent"] == 15  # the release run is done
    sw = json.loads((run / sr.MANIFEST).read_text())
    assert any("nodes at once for the sweeps' timing arrays: normal 15" in e["what"]
               for e in sw["events"])


def test_the_sweeps_read_the_runs_homes_their_launch_recorded(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    old = tmp_path / "old-home"
    (old / "run-bngsim-0.18.0" / "results" / "sweeps").mkdir(parents=True)
    monkeypatch.setattr(rr, "default_home", lambda: old)
    assert launch(tmp_path) == 0
    sw = json.loads((run / sr.MANIFEST).read_text())
    assert sw["homes"] == [str((tmp_path / "home").resolve()), str(old)]
    # The chain job's own copy cannot tell the default home; the manifest can.
    monkeypatch.setattr(rr, "default_home", lambda: tmp_path / "elsewhere")
    run_ = sr.SweepRun(run).load()
    assert (old / "run-bngsim-0.18.0" / "results" / "sweeps").resolve() in sr.history_dirs(run_)


def test_the_plan_is_read_per_sweep():
    text = ("fresh    rr-sbml/m1/bngsim-vs-roadrunner/auto/correctness  PASS\n"
            "blocked  rr-sbml/m1/bngsim-vs-roadrunner/auto/timing\n"
            "stale    rm-nfsim/m1/nf/auto/correctness  PASS\n"
            "WARN this is not a job line\n"
            "blocked 1, fresh 1, stale 1; to run: 1 jobs, roughly 0.1 h serially\n")
    got = sr.parse_plan(text)
    assert got["rr-sbml"] == {"jobs": 2, "states": {"fresh": 1, "blocked": 1}, "open": 0,
                              "complete": True}
    assert got["rm-nfsim"]["open"] == 1 and not got["rm-nfsim"]["complete"]
    assert sr.parse_plan("") == {}


def test_the_sweeps_are_not_launched_into_a_run_whose_driver_predates_their_plan(tmp_path,
                                                                                monkeypatch,
                                                                                capsys):
    run = release_worktree(tmp_path)
    (run / "tools" / "sweeps_run.py").write_text("# from before node shares\n")
    Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    assert launch(tmp_path) == sr.ERROR
    assert "predates their node plan" in capsys.readouterr().err
    assert not (run / sr.MANIFEST).exists()


def test_a_release_run_that_squeue_still_lists_is_not_counted_as_other_jobs(tmp_path,
                                                                            monkeypatch):
    run = release_worktree(tmp_path)
    m = json.loads((run / rr.MANIFEST).read_text())
    m.update(nodes={"normal": {"nodes": 6}}, submissions=[{"role": "correctness",
                                                           "job_id": "6000"}])
    (run / rr.MANIFEST).write_text(json.dumps(m))
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    # Just submitted: not in sacct's database yet, but squeue lists its pending tasks.
    fake.answers = {"sacctmgr": "normal|node=16|\n", "sacct": "",
                    "squeue": "6000_0|normal|1|PENDING|None\n6000_1|normal|1|PENDING|None\n",
                    "squeue -j": "6000_0\n6000_1\n"}
    assert launch(tmp_path) == 0
    sw = json.loads((run / sr.MANIFEST).read_text())
    assert sw["nodes"]["normal"]["nodes"] == 9  # 16 - 1 kept free - its 6; its tasks not others
    assert sw["nodes"]["normal"]["others"] == 0


def test_a_fixed_share_can_be_planned_again(tmp_path, monkeypatch):
    run = release_worktree(tmp_path)
    fake = Fake(monkeypatch, tasks={"correctness": [["a/c"]]})
    fake.answers = {"sacctmgr": "normal|node=16|\n"}
    assert launch(tmp_path, "--nodes", "normal=3") == 0
    assert json.loads((run / sr.MANIFEST).read_text())["nodes"]["normal"]["fixed"]
    assert launch(tmp_path, "--resume") == 0
    assert json.loads((run / sr.MANIFEST).read_text())["nodes"]["normal"]["nodes"] == 3
    assert launch(tmp_path, "--resume", "--nodes", "normal=auto") == 0
    e = json.loads((run / sr.MANIFEST).read_text())["nodes"]["normal"]
    assert e["nodes"] == 15 and not e.get("fixed")
    assert launch(tmp_path.parent / tmp_path.name, "--nodes", "normal=auto") == sr.ERROR
