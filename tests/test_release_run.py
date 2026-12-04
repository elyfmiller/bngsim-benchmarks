"""tools/release_run.py, the release re-run driver, with sbatch, squeue, sacct and bench
faked: each test answers the commands the driver runs instead of running them (git runs
for real, on a scratch repository)."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml
from conftest import REPO

from bench import attribution, jobs, results, slurm, specs, staleness

_spec = importlib.util.spec_from_file_location("release_run", REPO / "tools" / "release_run.py")
rr = importlib.util.module_from_spec(_spec)
sys.modules["release_run"] = rr  # dataclasses look their module up while it loads
_spec.loader.exec_module(rr)


class FakeShell(rr.Shell):
    """Answers the driver's commands: ``handlers`` are (match, answer) pairs, tried in
    order; git runs for real; anything else fails the test."""

    def __init__(self):
        self.calls: list[list[str]] = []
        self.handlers: list = []
        self.real = rr.Shell()

    def on(self, match, answer):
        self.handlers.append((match, answer))
        return self

    def run(self, argv, **kw):
        argv = [str(a) for a in argv]
        self.calls.append(argv)
        for match, answer in self.handlers:
            if match(argv):
                done = answer(argv, kw)
                if kw.get("check", True) and done.returncode != 0:
                    raise rr.DriverError(f"{argv[0]} failed: {done.err}")
                return done
        if argv[0] == "git":
            return self.real.run(argv, **kw)
        raise AssertionError(f"unexpected command: {argv}")

    def called(self, prefix: list[str]) -> list[list[str]]:
        return [c for c in self.calls if c[:len(prefix)] == prefix]



@pytest.fixture(autouse=True)
def _git_identity(monkeypatch):
    """The driver commits with the user's own git identity; a CI runner has none,
    so every test here gets one through git's environment variables."""
    for var, value in (("GIT_AUTHOR_NAME", "t"), ("GIT_AUTHOR_EMAIL", "t@x"),
                       ("GIT_COMMITTER_NAME", "t"), ("GIT_COMMITTER_EMAIL", "t@x")):
        monkeypatch.setenv(var, value)


@pytest.fixture
def shell(monkeypatch):
    fake = FakeShell()
    monkeypatch.setattr(rr, "SHELL", fake)
    monkeypatch.delenv("SLURM_JOB_ID", raising=False)
    return fake


# --- what the repository says ----------------------------------------------------


def test_suite_names_are_the_harness_suites():
    assert rr.suite_names(REPO) == list(specs.SUITES)


def test_releases_are_read_as_the_harness_reads_them():
    data = {"releases": {"0.9.0": [{"yanked": False}], "0.18.0": [{"yanked": False}],
                         "0.18.10": [{}], "0.19.0rc1": [{}], "0.17.10": [{"yanked": True}],
                         "0.17.0": []}}
    assert rr.final_releases(data) == staleness.final_releases(data) == ["0.9.0", "0.18.0",
                                                                         "0.18.10"]
    for v in ("0.19.0", "0.19.0rc1", "1", None, "v0.19.0"):
        assert rr.release_key(v) == staleness.release_key(v)


def test_set_pin_changes_the_bngsim_line_only():
    text = (REPO / "pixi.toml").read_text(encoding="utf-8")
    pin = rr.pinned_bngsim(text)
    assert pin == staleness.pins(REPO)["bngsim"]
    new = rr.set_pin(text, "9.9.9")
    assert rr.pinned_bngsim(new) == "9.9.9"
    changed = [(a, b) for a, b in zip(text.splitlines(), new.splitlines()) if a != b]
    assert changed == [(f'bngsim = "=={pin}"', 'bngsim = "==9.9.9"')]
    with pytest.raises(rr.DriverError, match="found 0"):
        rr.set_pin("[pypi-dependencies]\namici = \"==1.1.0\"\n", "9.9.9")
    with pytest.raises(rr.DriverError, match="found 2"):
        rr.set_pin('bngsim = "==1"\nbngsim = "==2"\n', "3")


def test_published_versions_reads_each_suites_latest_snapshot():
    index = json.dumps({"suites": [{"suite": "ode-net", "snapshot": "ode-net/bngsim-0.18.0-abc"},
                                   {"suite": "ss-net", "snapshot": None}]})
    assert rr.published_versions(index) == {"ode-net": "0.18.0", "ss-net": None}


def test_the_committed_correctness_template_is_a_valid_submit_config():
    data = yaml.safe_load((REPO / "slurm.correctness.example.yaml").read_text())
    cfg = slurm.validate_config(data)
    assert cfg.node_type is None and cfg.constraint is None


def test_lock_changes_name_the_package_files():
    perl = "    - conda: https://c/perl-5.32.tar.bz2\n"
    old = "    - pypi: https://x/bngsim-0.18.0-cp312.whl\n" + perl
    new = "    - pypi: https://x/bngsim-0.19.0-cp312.whl\n" + perl
    assert rr.lock_changes(old, new) == ["- bngsim-0.18.0-cp312.whl", "+ bngsim-0.19.0-cp312.whl"]


def test_clean_env_drops_another_environment_and_the_allocation(monkeypatch):
    monkeypatch.setenv("PATH", "/home/u/.pixi/bin:/r/.pixi/envs/default/bin:/usr/bin")
    for k in ("PIXI_PROJECT_ROOT", "CONDA_PREFIX", "SLURM_JOB_ID", "BNGPATH", "CC"):
        monkeypatch.setenv(k, "x")
    monkeypatch.setenv("PIXI_HOME", "/home/u/.pixi")
    env = rr.clean_env({"EXTRA": "1"})
    assert env["PATH"] == "/home/u/.pixi/bin:/usr/bin"
    assert not {"PIXI_PROJECT_ROOT", "CONDA_PREFIX", "SLURM_JOB_ID", "BNGPATH", "CC"} & set(env)
    assert env["PIXI_HOME"] == "/home/u/.pixi" and env["EXTRA"] == "1"
    assert env["PYTHONNOUSERSITE"] == "1"


def test_array_sizes_from_sacct_ids():
    assert [rr._array_size(i) for i in ("123", "123_4", "123_[0-4]", "123_[1,3,5-7%2]")] == [
        1, 1, 5, 5]


def test_parse_submit_reads_what_bench_submit_prints():
    text = ("not submitted: 3 timing jobs whose correctness result is missing or not current "
            "(`bench plan` lists them as waiting)\n"
            "12 jobs in 2 array tasks of 44 CPUs; longest estimate 8.10 h of a 10.00 h time limit\n"
            "wrote /r/slurm/timing/20261205T000000Z\n"
            "submitted Slurm job 4242; logs in /r/slurm/timing/20261205T000000Z/logs\n")
    assert rr.parse_submit(text) == {"directory": "/r/slurm/timing/20261205T000000Z",
                                     "job_id": "4242", "waiting": 3}
    assert rr.parse_submit("nothing to run: every selected job has a current result\n") == {
        "directory": None, "job_id": None, "waiting": 0}


# --- check -------------------------------------------------------------------------

PIXI = """[workspace]
name = "x"

[pypi-dependencies]
bngsim = "==0.18.0"
amici = "==1.1.0"
"""
SPECS = 'SUITES = {\n    "ode-net": ("ode", ("bngl",)),\n    "ssa-net": ("ssa", ("bngl",)),\n}\n'


def make_repo(root: Path, *, pin: str = "0.18.0", index: dict | None = None,
              skipped: dict | None = None) -> Path:
    """A scratch repository shaped like this one where the driver reads it."""
    repo = root / "repo"
    (repo / "src" / "bench").mkdir(parents=True)
    (repo / "src" / "bench" / "specs.py").write_text(SPECS)
    (repo / "pixi.toml").write_text(PIXI.replace("0.18.0", pin))
    (repo / "pixi.lock").write_text(f"    - pypi: https://x/bngsim-{pin}-cp312.whl\n")
    (repo / "published").mkdir()
    (repo / "published" / "skipped-releases.json").write_text(json.dumps(skipped or {}))
    (repo / "published" / "index.json").write_text(json.dumps(index or {"suites": []}))
    (repo / ".gitignore").write_text(".cache\nslurm.yaml\nslurm.*.yaml\nslurm/\n/RUN.json\n"
                                     "/release-run/\nresults/\n")
    (repo / ".cache").mkdir()
    for argv in (["init", "-q", "-b", "main"], ["add", "-A"],
                 ["-c", "user.name=t", "-c", "user.email=t@x", "commit", "-q", "-m", "init"]):
        subprocess.run(["git", "-C", str(repo), *argv], check=True)
    return repo


def check(repo: Path, releases, *extra) -> int:
    args = argparse.Namespace(
        repo=str(repo), remote="origin", branch="main", no_fetch=True, quiet="--quiet" in extra)
    return rr.cmd_check(args, releases=releases)


@pytest.fixture
def local_main(monkeypatch):
    """`origin/main` read as the scratch repository's own main (no remote)."""
    real = rr.git_show
    monkeypatch.setattr(rr, "git_show", lambda repo, ref, path: real(
        repo, ref.replace("origin/main", "main"), path))


def test_check_says_when_a_release_waits(tmp_path, shell, local_main, capsys):
    repo = make_repo(tmp_path, index={"suites": [
        {"suite": "ode-net", "snapshot": "ode-net/bngsim-0.18.0-abc"}]})
    assert check(repo, ["0.17.2", "0.18.0"]) == rr.NOTHING_TO_DO
    assert "nothing to do: main pins bngsim 0.18.0, the newest" in capsys.readouterr().out
    assert check(repo, ["0.18.0"], "--quiet") == rr.NOTHING_TO_DO
    assert capsys.readouterr().out == ""
    assert check(repo, ["0.18.0", "0.18.1", "0.19.0"]) == rr.RELEASE_WAITING
    assert "bngsim 0.19.0 is on PyPI; main pins 0.18.0" in capsys.readouterr().out
    assert check(repo, []) == rr.ERROR


def test_check_honours_releases_skipped_on_purpose(tmp_path, shell, local_main, capsys):
    repo = make_repo(tmp_path, skipped={"0.19.0": "skipped by decision"},
                     index={"suites": [{"suite": "ode-net",
                                        "snapshot": "ode-net/bngsim-0.18.0-abc"}]})
    assert check(repo, ["0.18.0", "0.19.0"]) == rr.NOTHING_TO_DO
    assert "bngsim 0.19.0 is skipped on purpose: skipped by decision" in capsys.readouterr().out


def test_check_says_when_the_pin_was_never_measured(tmp_path, shell, local_main, capsys):
    repo = make_repo(tmp_path, pin="0.19.0", index={"suites": [
        {"suite": "ode-net", "snapshot": "ode-net/bngsim-0.18.0-abc"}]})
    assert check(repo, ["0.18.0", "0.19.0"]) == rr.RUN_WAITING
    assert "launch 0.19.0" in capsys.readouterr().out


# --- launch, chain, collect --------------------------------------------------------

TIMING_CFG = {"time_limit": "10:00:00", "cpus_per_task": 44, "partition": "timing-nodes",
              "account": "acct", "qos": "normal", "constraint": "cpu_model:X",
              "node_type": "X | x86_64 | Linux", "setup": ["export TMPDIR=/tmp/u"]}
CORR_CFG = {"time_limit": "10:00:00", "cpus_per_task": 36, "partition": "any-nodes",
            "account": "acct", "qos": "normal", "setup": ["export PATH=$HOME/.pixi/bin:$PATH"]}


def make_configs(root: Path, *, long: bool = True) -> Path:
    d = root / "configs"
    d.mkdir()
    (d / rr.TIMING_CONFIG).write_text(yaml.safe_dump(TIMING_CFG))
    (d / rr.CORRECTNESS_CONFIG).write_text(yaml.safe_dump(CORR_CFG))
    if long:
        (d / rr.CORRECTNESS_LONG_CONFIG).write_text(
            yaml.safe_dump({**CORR_CFG, "qos": "long", "time_limit": "2-00:00:00"}))
        (d / rr.TIMING_LONG_CONFIG).write_text(
            yaml.safe_dump({**TIMING_CFG, "qos": "long", "time_limit": "2-00:00:00"}))
    return d


class FakeBench:
    """``bench submit`` and friends: a submission packs ``tasks[kind]`` (job ids per
    task) less any job not selected, and sets ``long[kind]`` aside for a config that is
    not long, as bench submit --skip-long does."""

    def __init__(self, shell: FakeShell, *, tasks: dict, long: dict | None = None):
        self.tasks, self.long = tasks, long or {}
        self.next_id = 7000
        self.submits: list[dict] = []
        shell.on(lambda a: a[0] == "fakebench", self)
        shell.on(lambda a: a[0] == "sbatch", self.sbatch)

    def __call__(self, argv, kw):
        cmd = argv[1]
        if cmd == "doctor":
            return rr.Done(0, "{}\nOK   bngsim\nREADY\n")
        if cmd != "submit":
            return rr.Done(0, f"{cmd} done\n")
        opts, pats, i = {}, [], 2
        flags = {"--dry-run", "--skip-long"}
        while i < len(argv):
            if argv[i] in flags:
                opts[argv[i]] = True
                i += 1
            elif argv[i].startswith("--"):
                opts[argv[i]] = argv[i + 1]
                i += 2
            else:
                pats.append(argv[i])
                i += 1
        kind, config = opts["--kind"], Path(opts["--config"]).name
        is_long = "long" in config
        chosen = lambda t: any(p in t.split("#")[0] or p in ("ode-net", "ssa-net")  # noqa: E731
                               for p in pats)
        long_units = [[t for t in u if chosen(t)] for u in self.long.get(kind, [])]
        long_units = [u for u in long_units if u]
        tasks = [[t for t in task if chosen(t)] for task in self.tasks.get(kind, [])]
        if is_long:
            tasks, long_units = [[t for u in long_units for t in u]] if long_units else [], []
        tasks = [t for t in tasks if t]
        self.submits.append({"kind": kind, "config": config, "patterns": pats,
                             "dry": "--dry-run" in opts, "tasks": tasks, "long": long_units})
        if not tasks:
            return rr.Done(0, "nothing to run: every selected job has a current result\n")
        out = Path(opts["--out"]) / f"2026120{len(self.submits)}T000000Z"
        out.mkdir(parents=True)
        (out / "submit.sbatch").write_text("#!/bin/bash\n")
        cfg = yaml.safe_load((Path(kw["cwd"]) / config).read_text())
        (out / "plan.json").write_text(json.dumps({
            "config": cfg, "tasks": [{"index": i, "est_seconds": 3600.0 * (i + 1), "jobs": t}
                                     for i, t in enumerate(tasks)],
            "long": long_units, "kind": kind, "waiting": [], "slurm_job_id": None}))
        text = f"{sum(map(len, tasks))} jobs in {len(tasks)} array tasks\nwrote {out}\n"
        if "--dry-run" not in opts:
            self.next_id += 1
            text += f"submitted Slurm job {self.next_id}; logs in {out / 'logs'}\n"
        return rr.Done(0, text)

    def sbatch(self, argv, kw):
        if "--test-only" in argv:
            return rr.Done(0, "", "sbatch: Job 1 to start at 2026-12-05T01:00:00 using 4 "
                                  "processors on nodes cn1 in partition any-nodes\n")
        self.next_id += 1
        return rr.Done(0, f"{self.next_id}\n")


C = "ode/m{}/bngsim-vs-run_network/auto/correctness"
T = "ode/m{}/bngsim-vs-run_network/auto/timing"


def launch_args(repo: Path, configs: Path, home: Path, *extra: str):
    argv = ["launch", "0.19.0", "--repo", str(repo), "--configs", str(configs), "--home",
            str(home), "--no-fetch", "--commit", "main", "--no-install", "--bench", "fakebench",
            "--python", "fakepython", "--no-mail", "--here", *extra]
    return argv


def test_launch_freezes_the_code_and_submits_correctness_then_the_chain(tmp_path, shell):
    repo = make_repo(tmp_path, pin="0.19.0")
    configs = make_configs(tmp_path)
    bench = FakeBench(shell, tasks={"correctness": [[C.format(1), C.format(2)], [C.format(3)]]},
                      long={"correctness": [[C.format(9) + "#bngsim"]]})
    assert rr.main(launch_args(repo, configs, tmp_path / "home")) == 0
    run = tmp_path / "home" / "run-bngsim-0.19.0"
    head = subprocess.run(["git", "-C", str(repo), "rev-parse", "main"], capture_output=True,
                          text=True, check=True).stdout.strip()
    m = json.loads((run / "RUN.json").read_text())
    assert m["commit"] == head and m["version"] == "0.19.0" and m["suites"] == ["ode-net",
                                                                               "ssa-net"]
    assert (run / ".cache").resolve() == (repo / ".cache").resolve()
    assert sorted(m["configs"]) == sorted(rr.CONFIGS)
    assert (run / rr.TIMING_CONFIG).read_text() == (configs / rr.TIMING_CONFIG).read_text()
    # Correctness only, never timing; the job whose part is too long goes to the long
    # array whole and is left out of the first.
    assert {s["kind"] for s in bench.submits} == {"correctness"}
    plan, normal, long = bench.submits
    assert plan["dry"] and plan["patterns"] == ["ode-net", "ssa-net"]
    assert not normal["dry"] and normal["config"] == rr.CORRECTNESS_CONFIG
    assert normal["patterns"] == [C.format(i) for i in (1, 2, 3)]
    assert long["config"] == rr.CORRECTNESS_LONG_CONFIG and long["patterns"] == [C.format(9)]
    roles = [(s["role"], s["job_id"]) for s in m["submissions"]]
    assert roles == [("correctness", "7001"), ("correctness-long", "7002"), ("chain", "7003")]
    chain_call = shell.called(["sbatch", "--parsable"])[-1]
    assert chain_call[2] == "--dependency=afterany:7001:7002"
    script = (run / m["submissions"][-1]["script"]).read_text()
    assert "#SBATCH --partition=any-nodes" in script and "#SBATCH --qos=normal" in script
    assert f"fakepython tools/release_run.py chain --run {run}" in script
    assert "--mail-type" not in script  # --no-mail
    assert "export PATH=$HOME/.pixi/bin:$PATH" in script
    assert subprocess.run(["bash", "-n", str(run / m["submissions"][-1]["script"])]).returncode == 0
    assert m["submissions"][0]["est_node_hours"] == 3.0  # 1 h + 2 h tasks
    assert m["cannot_fit"] == []
    # A second launch refuses; --resume submits what is left, as round 2.
    assert rr.main(launch_args(repo, configs, tmp_path / "home")) == rr.ERROR
    assert rr.main(launch_args(repo, configs, tmp_path / "home", "--resume")) == 0
    m = json.loads((run / "RUN.json").read_text())
    assert m["round"] == 2 and m["submissions"][-1]["role"] == "chain"
    assert m["submissions"][-1]["round"] == 2


def test_launch_refuses_a_commit_that_does_not_pin_the_release(tmp_path, shell, capsys):
    repo = make_repo(tmp_path, pin="0.18.0")
    FakeBench(shell, tasks={})
    assert rr.main(launch_args(repo, make_configs(tmp_path), tmp_path / "home")) == rr.ERROR
    assert "pins bngsim 0.18.0, not 0.19.0: merge the bump first" in capsys.readouterr().err
    assert not (tmp_path / "home" / "run-bngsim-0.19.0").exists()


def test_launch_without_a_long_config_records_what_cannot_fit(tmp_path, shell):
    repo = make_repo(tmp_path, pin="0.19.0")
    FakeBench(shell, tasks={"correctness": [[C.format(1)]]},
              long={"correctness": [[C.format(9)]]})
    assert rr.main(launch_args(repo, make_configs(tmp_path, long=False), tmp_path / "home")) == 0
    m = json.loads((tmp_path / "home" / "run-bngsim-0.19.0" / "RUN.json").read_text())
    assert [s["role"] for s in m["submissions"]] == ["correctness", "chain"]
    assert m["cannot_fit"][0]["units"] == [[C.format(9)]]


def test_dry_launch_submits_nothing_and_asks_sbatch_about_every_script(tmp_path, shell,
                                                                        monkeypatch):
    repo = make_repo(tmp_path, pin="0.19.0")
    bench = FakeBench(shell, tasks={"correctness": [[C.format(1)]]})
    monkeypatch.setenv("SLURM_JOB_ID", "555")  # the allocation the dry run runs in
    assert rr.main(launch_args(repo, make_configs(tmp_path), tmp_path / "home",
                               "--dry-run", "--test-only")) == 0
    assert all(s["dry"] for s in bench.submits)
    assert shell.called(["sbatch", "--parsable"]) == []
    tests = shell.called(["sbatch", "--test-only"])
    assert len(tests) == 2 and tests[1][2] == "--dependency=afterany:555"
    m = json.loads((tmp_path / "home" / "run-bngsim-0.19.0" / "RUN.json").read_text())
    assert m["dry_run"] and all(s["job_id"] is None for s in m["submissions"])
    assert all(s["test_only"].startswith("accepted: ") for s in m["submissions"])


def test_chain_submits_timing_then_collect_after_it(tmp_path, shell):
    repo = make_repo(tmp_path, pin="0.19.0")
    configs = make_configs(tmp_path)
    bench = FakeBench(shell, tasks={"correctness": [[C.format(1)]],
                                    "timing": [[T.format(1), T.format(2)]]},
                      long={"timing": [[T.format(8)]]})
    assert rr.main(launch_args(repo, configs, tmp_path / "home")) == 0
    run = tmp_path / "home" / "run-bngsim-0.19.0"
    assert rr.main(["chain", "--run", str(run)]) == 0
    m = json.loads((run / "RUN.json").read_text())
    timing = [s for s in bench.submits if s["kind"] == "timing"]
    assert [s["config"] for s in timing] == [rr.TIMING_CONFIG, rr.TIMING_CONFIG,
                                             rr.TIMING_LONG_CONFIG]
    assert shell.called(["fakebench", "rescore"])
    roles = [(s["role"], s["job_id"]) for s in m["submissions"]]
    assert roles[-3:] == [("timing", "7003"), ("timing-long", "7004"), ("collect", "7005")]
    assert shell.called(["sbatch", "--parsable"])[-1][2] == "--dependency=afterany:7003:7004"
    script = (run / m["submissions"][-1]["script"]).read_text()
    assert f"fakepython tools/release_run.py collect --run {run}" in script


def test_a_failed_timing_submission_still_ends_in_a_report(tmp_path, shell):
    repo = make_repo(tmp_path, pin="0.19.0")
    FakeBench(shell, tasks={"correctness": [[C.format(1)]]})
    assert rr.main(launch_args(repo, make_configs(tmp_path), tmp_path / "home")) == 0
    run = tmp_path / "home" / "run-bngsim-0.19.0"
    shell.handlers.insert(0, (lambda a: a[:2] == ["fakebench", "submit"],
                              lambda a, kw: rr.Done(2, "", "bench submit: sbatch failed")))
    assert rr.main(["chain", "--run", str(run)]) == 1
    m = json.loads((run / "RUN.json").read_text())
    assert m["submissions"][-1]["role"] == "collect" and m["submissions"][-1]["dependency"] is None
    assert any("chain: DriverError" in e["what"] for e in m["events"])


def test_status_tabulates_the_runs_jobs(tmp_path, shell, capsys):
    repo = make_repo(tmp_path, pin="0.19.0")
    FakeBench(shell, tasks={"correctness": [[C.format(1)], [C.format(2)]]})
    assert rr.main(launch_args(repo, make_configs(tmp_path), tmp_path / "home")) == 0
    shell.on(lambda a: a[0] == "sacct", lambda a, kw: rr.Done(0, (
        "7001_0|bngsim-corr|COMPLETED|0:0|01:00:00\n7001_1|bngsim-corr|TIMEOUT|0:0|10:00:00\n"
        "7002|bngsim-0.19.0-chain|PENDING|0:0|00:00:00\n")))
    shell.on(lambda a: a[0] == "squeue", lambda a, kw: rr.Done(0, "7002|PENDING|Dependency\n"))
    assert rr.main(["status", "0.19.0", "--home", str(tmp_path / "home"), "--plan", "none"]) == 0
    out = capsys.readouterr().out
    assert re.search(r"correctness\s+7001\s+2\s+3\.0\s+COMPLETED 1, TIMEOUT 1", out)
    assert re.search(r"chain\s+7002 .*PENDING 1 \(Dependency\)", out)


# --- the report, with the real harness on the real suites ---------------------------

FPS = {jobs.CORRECTNESS: {"bngsim": {"version": "0.19.0", "build_commit": "abc"}},
       jobs.TIMING: {"bngsim": {"version": "0.19.0", "build_commit": "abc"},
                     "node_type": TIMING_CFG["node_type"]}}


@pytest.fixture
def report_run(tmp_path, monkeypatch, shell):
    """A run of the real problems and published/ against a scratch results directory."""
    run = tmp_path / "run"
    run.mkdir()
    for name in ("problems", "published", "src"):
        (run / name).symlink_to(REPO / name)
    (run / rr.TIMING_CONFIG).write_text(yaml.safe_dump(TIMING_CFG))
    (run / "RUN.json").write_text(json.dumps({"version": "0.19.0", "commit": "f" * 40,
                                              "suites": ["ode-net"], "submissions": []}))
    monkeypatch.setattr(results, "fingerprints_now", lambda: FPS)
    shell.on(lambda a: a[0] == "sacct", lambda a, kw: rr.Done(0, ""))
    members = specs.suite_members(specs.load_all(REPO / "problems"))["ode-net"]
    ode = [j for j in jobs.jobs_for(members) if j.capability == "ode"]
    return rr.Run(run, results=tmp_path / "results").load(), ode


def put(res: Path, job, rec: dict) -> None:
    fp = FPS[job.kind]
    results.write_result(res, job, {"outcome": "PASS", **rec,
                                    "key": results.freshness_key(job, fp),
                                    "key_parts": results.key_parts(job, fp)})


def test_an_empty_run_is_incomplete_everywhere(report_run):
    run, ode = report_run
    states = rr.suite_states(run)["ode-net"]
    assert not states["complete"] and states["jobs"] == len(ode)
    assert states["states"] == {"missing": sum(j.kind == jobs.CORRECTNESS for j in ode),
                                "waiting": sum(j.kind == jobs.TIMING for j in ode)}


def test_the_report_tallies_bngsim_and_lists_what_needs_a_human(report_run):
    run, ode = report_run
    res = run.results
    corr = [j for j in ode if j.kind == jobs.CORRECTNESS]
    # A member no reviewed attribution covers, and a COPASI crash the ledger does not list.
    attributed = {d.problem for d in attribution.load(REPO / "published").diffs}
    known = rr._known_failures(REPO / "published")
    diff = next(j for j in corr if j.problem not in attributed)
    crash = next(j for j in corr if j is not diff
                 and ("ode-net", j.problem, "copasi", "crash") not in known)
    rest = [j for j in corr if j not in (diff, crash)]
    put(res, diff, {"outcome": "DIFF", "verdicts": {
        "roadrunner": {"passed": False, "max_err_over_peak": 0.25},
        "run_network": {"passed": True}}})
    put(res, crash, {"outcome": "REFERENCE_FAILED", "verdicts": {"run_network": {"passed": True}},
                     "copasi_error": "RuntimeError: a reference crash nobody has seen"})
    for j in rest:
        put(res, j, {"verdicts": {"run_network": {"passed": True}}})
    for j in ode:
        if j.kind == jobs.TIMING and j.requires != diff.id:
            put(res, j, {})
    rep = rr.build_report(run)
    s = rep["suites"]["ode-net"]
    assert s["complete"], s["open"]  # the DIFF's timing is blocked, not missing
    assert s["bngsim"] == {"jobs": len(corr), "correct": len(corr) - 1, "wrong": 1,
                           "declines": 0, "not_judged": 0, "no_result": 0}
    assert [x["job"] for x in rep["needs_human"]] == [diff.id]
    assert "roadrunner (max error / peak 0.25" in rep["needs_human"][0]["diffs"][0]
    assert [(x["engine"], x["kind"]) for x in rep["new_reference_failures"]] == [
        ("copasi", "crash")]
    md = rr.report_markdown(rep)
    assert "## Disagreements that stand: a human needs to look (1)" in md
    assert "| ode-net | " in md and "release_run.py publish 0.19.0" in md


def test_estimate_and_the_assumed_pass_records_the_chain_dry_run_reads(tmp_path, monkeypatch,
                                                                       capsys):
    monkeypatch.setattr(results, "fingerprints_now", lambda: FPS)
    configs = make_configs(tmp_path)
    dest = tmp_path / "assumed"
    assert rr.main(["estimate", "--root", str(REPO), "--configs", str(configs),
                    "--assume-pass", str(dest)]) == 0
    out = capsys.readouterr().out
    assert re.search(r"^correctness\s+any-nodes\s+normal\s+10:00:00\s+\d+", out, re.M)
    assert re.search(r"^timing\s+timing-nodes\s+normal\s+10:00:00\s+\d+", out, re.M)
    assert "longest unit: " in out
    # With every correctness job recorded as passed, a timing-only submission packs every
    # suite's timing jobs and no correctness job.
    problems = specs.load_all(REPO / "problems")
    all_jobs = jobs.jobs_for(problems)
    members = specs.suite_members(problems)
    chosen = [j for s, ms in members.items() for j in all_jobs
              if j.problem in {p.id for p in ms} and j.capability == specs.SUITES[s][0]]
    recs = [json.loads(p.read_text()) for p in dest.rglob("*.json")]
    assert recs and all(r["outcome"] == "PASS" and r["synthetic"] for r in recs)
    todo = slurm.to_run(chosen, dest, FPS, kind=jobs.TIMING)
    assert {j.id for j in todo} == {j.id for j in chosen if j.kind == jobs.TIMING}


# --- bump --------------------------------------------------------------------------


def fake_bump_node(shell: FakeShell, *, ready: bool = True, tests_rc: int = 0) -> None:
    """The bump's compute-node steps: pixi lock moves bngsim in pixi.lock, doctor and the
    tests write their outputs, and publish --index records the release in the index."""
    def node(argv, kw):
        cwd = Path(argv[argv.index("_") + 1])
        cmd = argv[argv.index("_") + 2:]
        state = cwd / rr.STATE
        if cmd[0] == "bash":  # bump-node.sh on a correctness node
            pin = rr.pinned_bngsim((cwd / "pixi.toml").read_text())
            (cwd / "pixi.lock").write_text(f"    - pypi: https://x/bngsim-{pin}-cp312.whl\n")
            (state / "pixi-version.txt").write_text("pixi 0.84.2")
            (state / f"doctor-{CORR_CFG['partition']}.txt").write_text(
                "READY\n" if ready else "NOT READY\n")
            (state / "tests.txt").write_text("10 passed in 1.0s\n")
            (state / "tests.rc").write_text(f"{tests_rc}\n")
            (cwd / "published" / "index.json").write_text(json.dumps(
                {"suites": [], "bngsim_release": {"version": pin}}))
            return rr.Done(0, "")
        assert cmd[-1] == "doctor", cmd  # doctor on a timing node
        return rr.Done(0, "READY\n")
    shell.on(lambda a: a[0] == "srun", node)


def bump(repo: Path, tmp_path: Path, releases=("0.18.0", "0.19.0")) -> int:
    args = argparse.Namespace(version="0.19.0", repo=str(repo), configs=str(
        make_configs(tmp_path)), no_fetch=True, remote="origin", base="main",
        home=str(tmp_path / "home"), no_vendor=True, no_timing_doctor=False)
    return rr.cmd_bump(args, releases=list(releases))


def test_bump_pins_locks_doctors_and_commits_on_a_new_branch(tmp_path, shell, capsys):
    repo = make_repo(tmp_path)
    fake_bump_node(shell)
    assert bump(repo, tmp_path) == 0
    wt = tmp_path / "home" / "bump-bngsim-0.19.0"
    log = subprocess.run(["git", "-C", str(wt), "log", "--format=%s", "main..HEAD"],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    assert log == ["Record bngsim 0.19.0 as the newest release in the published index",
                   "Move to bngsim 0.19.0"]
    branch = subprocess.run(["git", "-C", str(wt), "branch", "--show-current"],
                            capture_output=True, text=True, check=True).stdout.strip()
    assert branch == "bump-bngsim-0.19.0"
    toml = (wt / "pixi.toml").read_text()
    assert 'bngsim = "==0.19.0"' in toml and 'amici = "==1.1.0"' in toml
    body = subprocess.run(["git", "-C", str(wt), "log", "-1", "--format=%b", "HEAD~1"],
                          capture_output=True, text=True, check=True).stdout
    assert "from 0.18.0 to 0.19.0" in body and "Only bngsim's entries change." in body
    assert f"READY on a {CORR_CFG['partition']} node, READY on a " \
           f"{TIMING_CFG['partition']} node" in body
    assert "Unit tests: 10 passed in 1.0s (exit 0)" in body
    assert subprocess.run(["git", "-C", str(wt), "status", "--porcelain"], capture_output=True,
                          text=True, check=True).stdout == ""  # logs are git-ignored
    out = capsys.readouterr().out
    assert f"git -C {wt} push -u origin bump-bngsim-0.19.0" in out
    assert "gh pr create --repo lanl/bngsim-benchmarks --base main --head bump-bngsim-0.19.0" in out
    nodes = [c for c in shell.calls if c[0] == "srun"]
    assert any(f"--partition={CORR_CFG['partition']}" in c for c in nodes)
    assert any(f"--constraint={TIMING_CFG['constraint']}" in c for c in nodes)


def test_bump_says_when_the_environment_is_not_ready(tmp_path, shell, capsys):
    repo = make_repo(tmp_path)
    fake_bump_node(shell, ready=False, tests_rc=1)
    assert bump(repo, tmp_path) == 1
    assert "WARNING: not clean" in capsys.readouterr().out


@pytest.mark.parametrize("releases, message", [
    (("0.18.0",), "not a final release on PyPI yet"),
])
def test_bump_refuses_a_release_pypi_does_not_have(tmp_path, shell, releases, message):
    repo = make_repo(tmp_path)
    with pytest.raises(rr.DriverError, match=message):
        bump(repo, tmp_path, releases)
    assert not (tmp_path / "home").exists()


def test_bump_refuses_a_skipped_or_older_release(tmp_path, shell):
    repo = make_repo(tmp_path, skipped={"0.19.0": "broken wheel"})
    with pytest.raises(rr.DriverError, match="skipped on purpose: broken wheel"):
        bump(repo, tmp_path)
    repo2 = make_repo(tmp_path / "b", pin="0.20.0")
    with pytest.raises(rr.DriverError, match="not newer than the pin"):
        bump(repo2, tmp_path / "b")


# --- publish ------------------------------------------------------------------------


def test_publish_commits_the_complete_suites_and_lists_the_rest(tmp_path, shell, capsys):
    repo = make_repo(tmp_path, pin="0.19.0")
    FakeBench(shell, tasks={"correctness": [[C.format(1)]]})
    assert rr.main(launch_args(repo, make_configs(tmp_path), tmp_path / "home")) == 0

    def publish(argv, kw):
        out = Path(argv[argv.index("--out") + 1])
        suite = argv[2]
        if suite == "--index":
            (out / "README.md").write_text("index\n")
            return rr.Done(0, "wrote README.md\n")
        if suite == "ssa-net":
            return rr.Done(1, "", "suite 'ssa-net' is not complete and current:\n  x: no result")
        snap = out / suite / "bngsim-0.19.0-abc"
        snap.mkdir(parents=True)
        (snap / "manifest.json").write_text("{}\n")
        return rr.Done(0, f"published {suite} -> {snap}\n")
    shell.handlers.insert(0, (lambda a: a[:2] == ["fakebench", "publish"], publish))
    assert rr.main(["publish", "0.19.0", "--home", str(tmp_path / "home"), "--here"]) == 0
    pub = tmp_path / "home" / "publish-bngsim-0.19.0"
    show = subprocess.run(["git", "-C", str(pub), "show", "--stat", "--format=%s%n%b", "HEAD"],
                          capture_output=True, text=True, check=True).stdout
    assert show.startswith("Publish the bngsim 0.19.0 results of 1 suite\n")
    assert "- ode-net" in show and "- ssa-net: suite 'ssa-net' is not complete" in show
    assert "published/ode-net/bngsim-0.19.0-abc/manifest.json" in show
    assert "ssa-net/" not in show.split("Not published")[0]
    publishes = shell.called(["fakebench", "publish"])
    assert [c[2] for c in publishes] == ["ode-net", "ssa-net", "--index"]
    out = capsys.readouterr().out
    assert f"git -C {pub} push -u origin publish-bngsim-0.19.0" in out


def test_mail_goes_where_launch_says(tmp_path, shell):
    repo = make_repo(tmp_path, pin="0.19.0")
    FakeBench(shell, tasks={"correctness": [[C.format(1)]]})
    argv = [a for a in launch_args(repo, make_configs(tmp_path), tmp_path / "home")
            if a != "--no-mail"]
    assert rr.main([*argv, "--mail-user", "someone@example.org"]) == 0
    run = tmp_path / "home" / "run-bngsim-0.19.0"
    script = (run / rr.STATE / "chain-r1.sbatch").read_text().splitlines()
    assert "#SBATCH --mail-type=FAIL" in script
    assert "#SBATCH --mail-user=someone@example.org" in script
