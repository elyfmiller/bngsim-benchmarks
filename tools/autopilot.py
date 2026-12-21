"""The release autopilot: one action at a time, from bump to merged results.

``tools/release_run.py next VERSION`` says what a release needs now, in one line:

    RUN: <command>        an automatic step is ready (tick takes it)
    WAIT: <why>           jobs are running, or CI is; nothing to do yet
    PERSON: <what>        a decision only a person can make; the line says where to look
    DONE: <what>          the results are merged

and exits 0, 10, 20 or 30 to match. ``tools/release_run.py tick VERSION`` takes the RUN
step itself, mails once for a new PERSON line, and writes every decision to the
autopilot's log. ``tools/release_run.py autopilot VERSION`` submits a small Slurm job
that ticks and queues the next tick; so a release runs to its merged results with no
one watching its jobs, and survives the session that started it.

Every decision is made again from evidence each time, the same evidence the driver's
own steps use: origin/main's pin, the pull requests on GitHub, RUN.json and SWEEPS.json
in the run worktree, Slurm's accounting, and the run's report (release-run/report.json).
The autopilot keeps no state of its own but its log and which PERSON lines it has
mailed (``<home>/autopilot-bngsim-VERSION/``).

Where it stops for a person, by design: a bump that is not clean, CI that fails, a
disagreement that stands in a core suite (the report's ``needs_human``), BNGsim wrong
in a core suite otherwise (``bngsim_wrong``), units that fit no allocation, and jobs
still without a result after ``MAX_ROUNDS`` rounds. A sweep's findings do not stop it:
they are published with the sweep (its page says how many models were left out, and
why) and listed in the mail that says the release is done. New reference failures do
not stop it either: they are recorded results (published/reference-failures.md).
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import release_run as rr

RUN, WAIT, PERSON, DONE = "RUN", "WAIT", "PERSON", "DONE"
EXIT = {RUN: 0, WAIT: 10, PERSON: 20, DONE: 30}
# Rounds of a run (its first and each resume) before jobs still without a result are a
# person's to look at: a unit that fails the same way every round is not a scheduling
# problem.
MAX_ROUNDS = 4
# A tick checks a pull request's CI for at most this long (two looks a minute apart,
# rr.wait_for_checks), so a tick never blocks for long on CI.
CI_LOOK_SECONDS, CI_LOOK_POLL = 180.0, 60.0
# Suite job states that another round can give a result (the others are final, or wait
# for a person: blocked and withheld timings wait for an attribution).
RESUMABLE_STATES = ("missing", "stale", "failed", "waiting", "never_run", "no_result")
FINAL_STATES = ("fresh", "blocked", "withheld")
TICK_MINUTES, PERSON_TICK_MINUTES = 30, 120
TICK_TIME = "10:00:00"


@dataclass
class Action:
    kind: str
    text: str
    steps: list[list[str]] = field(default_factory=list)  # the commands of a RUN

    def line(self) -> str:
        return f"{self.kind}: {self.text}"


@dataclass
class Evidence:
    """What a release looks like now, from the driver's own sources."""
    version: str
    pinned: bool = False                       # origin/main pins this bngsim
    bump_pr: dict[str, Any] | None = None      # the bump's pull request
    launched: bool = False                     # RUN.json with a submitted job
    run_round: int = 0
    suites_active: bool = False                # a suites' job has not ended
    report: dict[str, Any] | None = None       # release-run/report.json
    report_current: bool = False               # written after the newest submission
    sweeps_launched: bool = False
    sweeps_round: int = 0
    sweeps_active: bool = False
    sweeps_collected: bool = False             # collected after the newest submission
    sweeps_open: dict[str, int] = field(default_factory=dict)  # sweep -> jobs left
    publish_branch: bool = False               # publish-bngsim-V committed, not pushed
    publish_pr: dict[str, Any] | None = None
    publish_ci: str | None = None              # pass / fail / skipped / timeout
    publish_head: str | None = None


# --------------------------------------------------------------------------- #
# The decision: a pure function of the evidence
# --------------------------------------------------------------------------- #
def resumable(report: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """The suites' jobs without a current result that another round may give one."""
    return [(name, o) for name, s in (report.get("suites") or {}).items()
            for o in s.get("open") or [] if o.get("state") not in FINAL_STATES]


def findings(report: dict[str, Any]) -> list[str]:
    """What in the core suites a person must decide before the results are published."""
    out = []
    for x in report.get("needs_human") or []:
        out.append(f"disagreement that stands: {x['where']}")
    for x in report.get("bngsim_wrong") or []:
        out.append(f"BNGsim wrong: {x['where']} ({x.get('outcome')})")
    for c in report.get("cannot_fit") or []:
        out.append(f"units that fit no allocation ({c.get('role')}): {c.get('why')}")
    return out


def decide(e: Evidence, *, report_md: Path, sweeps_report: Path | None,
           cmds: dict[str, list[str]]) -> Action:
    """The one thing the release needs now. ``cmds``: the driver's commands by name
    (``commands``)."""
    v = e.version
    # The results.
    if e.publish_pr is not None:
        state = e.publish_pr.get("state")
        url = e.publish_pr.get("url")
        if state == "MERGED":
            return Action(DONE, f"bngsim {v}'s results are merged ({url})")
        if state == "CLOSED":
            return Action(PERSON, f"the results pull request {url} was closed without being "
                                  "merged: reopen it, or remove the publish worktree and branch "
                                  "to publish again")
        if e.publish_ci == "pass":
            return Action(RUN, f"merge {url} (CI passed at {str(e.publish_head)[:12]})",
                          [["gh", "pr", "merge", str(e.publish_pr["number"]), "--repo",
                            rr.PR_REPO, "--merge", "--match-head-commit",
                            str(e.publish_head)]])
        if e.publish_ci in ("fail", "skipped"):
            return Action(PERSON, f"CI of the results pull request {url}: {e.publish_ci}")
        return Action(WAIT, f"CI of the results pull request {url}")
    if e.publish_branch:
        return Action(RUN, f"push publish-bngsim-{v} and open its pull request",
                      [["push-publish", v]])
    # The bump, up to a submitted run: go does each of these steps, once.
    if not e.launched:
        if e.bump_pr is not None and e.bump_pr.get("state") == "CLOSED" and not e.pinned:
            return Action(PERSON, f"the bump pull request {e.bump_pr.get('url')} was closed "
                                  "without being merged")
        what = ("launch the run and the sweeps" if e.pinned else
                "bump, open the pull request, merge it when CI passes, launch")
        return Action(RUN, f"go {v} ({what})", [cmds["go"]])
    # A launched run.
    if e.suites_active or e.sweeps_active:
        which = " and ".join(w for w, on in (("the suites", e.suites_active),
                                             ("the sweeps", e.sweeps_active)) if on)
        return Action(WAIT, f"{which}' Slurm jobs of bngsim {v} are running or queued "
                            f"(round {e.run_round})")
    if not e.sweeps_launched:
        return Action(RUN, f"go {v} (launch the sweeps)", [cmds["go-sweeps"]])
    if not e.report_current:
        return Action(RUN, f"collect the suites of round {e.run_round} (no report after "
                           "their jobs ended)", [cmds["collect"]])
    if not e.sweeps_collected:
        return Action(RUN, f"collect the sweeps of round {e.sweeps_round}",
                      [cmds["sweeps-collect"]])
    found = findings(e.report or {})
    if found:
        return Action(PERSON, f"{len(found)} finding(s) in the core suites need a person "
                              f"before publishing: {'; '.join(found[:3])}"
                              + (" ..." if len(found) > 3 else "") + f" (see {report_md}). "
                              f"When they are settled, `release_run.py launch {v} --resume` "
                              "if timings wait on them; the autopilot goes on by itself")
    steps, why = [], []
    left = resumable(e.report or {})
    if left:
        if e.run_round >= MAX_ROUNDS:
            return Action(PERSON, f"{len(left)} suite job(s) still without a result after "
                                  f"{e.run_round} rounds (see {report_md})")
        steps.append(cmds["resume"])
        why.append(f"{len(left)} suite job(s)")
    open_sweeps = {k: n for k, n in e.sweeps_open.items() if n}
    if open_sweeps and e.sweeps_round < MAX_ROUNDS:
        steps.append(cmds["sweeps-resume"])
        why.append(f"{sum(open_sweeps.values())} sweep job(s)")
    if steps:
        return Action(RUN, f"resume: {', '.join(why)} without a current result", steps)
    return Action(RUN, f"publish bngsim {v}" + (
        f" (sweeps still open after {MAX_ROUNDS} rounds are left out: "
        f"{', '.join(sorted(open_sweeps))}; see {sweeps_report})" if open_sweeps else ""),
                  [cmds["publish"]])


# --------------------------------------------------------------------------- #
# The evidence
# --------------------------------------------------------------------------- #
def _newest_submission(manifest: dict[str, Any]) -> str:
    return max((str(e.get("submitted") or "") for e in manifest.get("submissions") or []
                if e.get("job_id")), default="")


def _active(manifest: dict[str, Any]) -> bool:
    ids = rr.manifest_ids(manifest)
    try:
        return bool(rr.active_ids(manifest)) or rr.squeue_lists(ids)
    except rr.DriverError:
        return True  # sacct not read: wait, and look again next tick


def _sweeps_open(spath: Path) -> dict[str, int]:
    """Each launched sweep's jobs that may still get a result (``bench sweep plan``)."""
    sr = rr._sweeps_run()
    run = sr.SweepRun(spath).load()
    done = rr.SHELL.run(sr.plan_argv(run), cwd=run.path, env=rr.clean_env(), check=False)
    if done.returncode != 0:
        raise rr.DriverError(f"bench sweep plan failed ({done.returncode}): "
                             f"{(done.err or done.out).strip()[-300:]}")
    return {name: s["open"] for name, s in sr.parse_plan(done.out).items()}


def observe(args: argparse.Namespace, version: str) -> Evidence:
    repo = Path(args.repo).resolve()
    home = rr.runs_home(args)
    e = Evidence(version)
    rr.git(repo, "fetch", "--quiet", args.remote)
    e.pinned = rr.pinned_bngsim(rr.git_show(repo, f"{args.remote}/main", "pixi.toml") or "") \
        == version
    run_dir = rr.run_path(args, version)
    m = rr.read_json(run_dir / rr.MANIFEST)
    if m and not m.get("dry_run") and any(x.get("job_id") for x in m.get("submissions") or []):
        e.launched = True
        e.run_round = int(m.get("round") or 1)
        e.suites_active = _active(m)
        rep = rr.read_json(run_dir / rr.STATE / "report.json")
        e.report = rep
        e.report_current = bool(rep) and str(rep.get("generated") or "") >= \
            _newest_submission(m)
    if not e.launched:
        e.bump_pr = rr.find_pr(f"bump-bngsim-{version}")
    spath = rr.sweeps_path(args, version)
    if spath is not None:
        sm = rr.read_json(spath / rr.SWEEPS_MANIFEST) or {}
        if any(x.get("job_id") for x in sm.get("submissions") or []):
            e.sweeps_launched = True
            e.sweeps_round = int(sm.get("round") or 1)
            e.sweeps_active = _active(sm)
            e.sweeps_collected = str(sm.get("collected") or "") >= _newest_submission(sm)
            if e.launched and not e.suites_active and not e.sweeps_active \
                    and e.sweeps_collected:
                e.sweeps_open = _sweeps_open(spath)
    pub = home / f"publish-bngsim-{version}"
    e.publish_pr = rr.find_pr(f"publish-bngsim-{version}")
    if e.publish_pr is None and pub.exists():
        ahead = rr.git(pub, "rev-list", "--count", f"{args.remote}/main..HEAD", check=False)
        e.publish_branch = ahead not in ("", "0")
    if e.publish_pr is not None and e.publish_pr.get("state") == "OPEN":
        e.publish_ci, _, e.publish_head = rr.wait_for_checks(
            e.publish_pr["number"], timeout=CI_LOOK_SECONDS, poll=CI_LOOK_POLL)
    return e


# --------------------------------------------------------------------------- #
# Doing it
# --------------------------------------------------------------------------- #
def state_dir(args: argparse.Namespace, version: str) -> Path:
    d = rr.runs_home(args) / f"autopilot-bngsim-{version}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def log(args: argparse.Namespace, version: str, **entry: Any) -> None:
    entry = {"at": rr.now(), **entry}
    with open(state_dir(args, version) / "log.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def mail(args: argparse.Namespace, version: str, subject: str, body: str) -> None:
    user = getattr(args, "mail_user", None) or rr.git(Path(args.repo), "config", "user.email",
                                                      check=False)
    if not user or getattr(args, "no_mail", False) or not shutil.which("mail"):
        return
    subprocess.run(["mail", "-s", f"bngsim {version} release: {subject}", user],
                   input=body, text=True, check=False)


def commands(args: argparse.Namespace, version: str) -> dict[str, list[str]]:
    """The driver's own commands, as a person would run them, with this tick's checkout,
    configs and runs home."""
    py = sys.executable
    tools = Path(rr.__file__).resolve().parent
    rel, sw = [py, str(tools / "release_run.py")], [py, str(tools / "sweeps_run.py")]
    where = ["--repo", str(Path(args.repo).resolve()), "--home", str(rr.runs_home(args))]
    cfg = ["--configs", args.configs] if getattr(args, "configs", None) else []
    run = str(rr.run_path(args, version))
    at = ["--run", run] if getattr(args, "run", None) else []
    return {
        "go": [*rel, "go", version, "--merge-on-green", *where, *cfg],
        "go-sweeps": [*rel, "go", version, *where, *cfg],
        "collect": [*rel, "collect", "--run", run],
        "sweeps-collect": [*sw, "collect", "--run", run],
        "resume": [*rel, "launch", version, "--resume", *where, *at, *cfg],
        "sweeps-resume": [*sw, "launch", version, "--resume", *where, "--run", run, *cfg],
        "publish": [*rel, "publish", version, *where, *at],
    }


def push_publish(args: argparse.Namespace, version: str) -> int:
    """Push the publish branch and open its pull request, with the body publish wrote."""
    home = rr.runs_home(args)
    wt, branch = home / f"publish-bngsim-{version}", f"publish-bngsim-{version}"
    rr.git(wt, "push", "--quiet", "-u", args.remote, f"HEAD:refs/heads/{branch}")
    body = wt / rr.STATE / "PUBLISH-PR.md"
    rr.SHELL.run(["gh", "pr", "create", "--repo", rr.PR_REPO, "--base", "main", "--head",
                  branch, "--title", f"Publish bngsim {version} results", "--body-file",
                  str(body)], env=rr.clean_env())
    return 0


def next_action(args: argparse.Namespace, version: str) -> tuple[Action, Evidence]:
    e = observe(args, version)
    run_dir = rr.run_path(args, version)
    spath = rr.sweeps_path(args, version)
    return decide(e, report_md=run_dir / rr.STATE / "REPORT.md",
                  sweeps_report=(spath / "sweeps-run" / "REPORT.md") if spath else None,
                  cmds=commands(args, version)), e


def cmd_next(args: argparse.Namespace) -> int:
    version = rr._version(args.version)
    action, _ = next_action(args, version)
    rr.say(action.line())
    return EXIT[action.kind]


def cmd_tick(args: argparse.Namespace) -> int:
    """Take the next step if it is automatic; mail once for each new PERSON line."""
    version = rr._version(args.version)
    action, e = next_action(args, version)
    rr.say(action.line())
    log(args, version, kind=action.kind, text=action.text)
    sd = state_dir(args, version)
    if action.kind == PERSON:
        seen = sd / "mailed.json"
        mailed = rr.read_json(seen) or {}
        if action.text not in mailed:
            mail(args, version, "a person is needed", action.text + "\n")
            mailed[action.text] = rr.now()
            seen.write_text(json.dumps(mailed, indent=1) + "\n", encoding="utf-8")
        return EXIT[PERSON]
    if action.kind == DONE:
        if not (sd / "DONE").exists():
            sweeps = [p for p in (rr.sweeps_path(args, version),) if p]
            extra = ""
            for p in sweeps:
                rep = p / "sweeps-run" / "REPORT.md"
                if rep.is_file():
                    extra = "\n\nThe sweeps' report (what a person may want to look at):\n\n" \
                        + rep.read_text(encoding="utf-8")[:20000]
            mail(args, version, "done", action.text + extra)
            (sd / "DONE").write_text(rr.now() + "\n", encoding="utf-8")
        return EXIT[DONE]
    if action.kind == WAIT:
        return EXIT[WAIT]
    for step in action.steps:
        if step[0] == "push-publish":
            rc = push_publish(args, version)
            log(args, version, step="push-publish", rc=rc)
            continue
        argv = step
        rr.say(f"$ {shlex.join(argv)}")
        p = subprocess.run(argv, text=True, capture_output=True, check=False)
        out = (p.stdout + p.stderr)
        (sd / "steps").mkdir(exist_ok=True)
        name = f"{Path(argv[1]).stem}-{argv[2]}" if len(argv) > 2 else argv[0]
        (sd / "steps" / f"{rr.now().replace(':', '')}-{name}.txt").write_text(f"$ {shlex.join(argv)}\n{out}", encoding="utf-8")
        log(args, version, step=shlex.join(argv), rc=p.returncode, tail=out[-2000:])
        rr.say(out[-4000:])
        if p.returncode != 0:
            # go's CI that has not finished is a wait, not a failure; anything else
            # is a person's to look at, once.
            if "go" in argv[2:3] and "Run go again to keep waiting" in out:
                return EXIT[WAIT]
            what = f"`{shlex.join(step)}` exited {p.returncode}: " + \
                " ".join(out.strip().splitlines()[-3:])[:600]
            mailed = rr.read_json(sd / "mailed.json") or {}
            if what not in mailed:
                mail(args, version, "a step failed", what + f"\n\nFull output: {sd / 'steps'}\n")
                mailed[what] = rr.now()
                (sd / "mailed.json").write_text(json.dumps(mailed, indent=1) + "\n",
                                                encoding="utf-8")
            return EXIT[PERSON]
    return EXIT[RUN]


# --------------------------------------------------------------------------- #
# The tick job: a Slurm job that ticks and queues the next tick
# --------------------------------------------------------------------------- #
def job_name(version: str) -> str:
    return f"autopilot-bngsim-{version}"


def tick_script(args: argparse.Namespace, version: str, cfg: dict[str, Any]) -> str:
    """The tick job. It queues its successor first (to start after it ends, whatever
    becomes of it), so a tick killed by its time limit or a node failure does not end
    the chain; then it ticks; on DONE, or with a STOP file, it cancels the successor."""
    sd = state_dir(args, version)
    py = sys.executable
    me = Path(__file__).resolve().parent / "release_run.py"
    sb = ["#!/bin/bash", f"#SBATCH --job-name={job_name(version)}",
          f"#SBATCH --output={sd}/tick-%j.log", f"#SBATCH --time={TICK_TIME}",
          "#SBATCH --nodes=1", "#SBATCH --ntasks=1"]
    for key, flag in (("account", "account"), ("partition", "partition"), ("qos", "qos"),
                      ("cpus_per_task", "cpus-per-task")):
        if cfg.get(key):
            sb.append(f"#SBATCH --{flag}={cfg[key]}")
    # A tick that bumps or launches installs an environment and runs the unit tests, as
    # the correctness config's jobs do: on a node like theirs.
    if cfg.get("exclusive"):
        sb.append("#SBATCH --exclusive")
    setup = [str(s) for s in cfg.get("setup") or []]
    argv = [py, str(me), "tick", version, "--repo", str(Path(args.repo).resolve()),
            "--home", str(rr.runs_home(args)), *(["--configs", args.configs]
                                                  if getattr(args, "configs", None) else []),
            *(["--mail-user", args.mail_user] if getattr(args, "mail_user", None) else []),
            *(["--no-mail"] if getattr(args, "no_mail", False) else [])]
    return "\n".join([
        *sb, "set -u", *setup,
        f'cd {shlex.quote(str(Path(args.repo).resolve()))}',
        f'[ -e {shlex.quote(str(sd / "STOP"))} ] && exit 0',
        "next=$(sbatch --parsable --dependency=afterany:$SLURM_JOB_ID "
        f"--begin=now+{TICK_MINUTES}minutes {shlex.quote(str(sd / 'tick.sbatch'))})",
        f"{shlex.join(argv)}",
        "rc=$?",
        # A PERSON tick looks again less often; DONE or STOP ends the chain.
        f'if [ $rc -eq {EXIT[DONE]} ] || [ -e {shlex.quote(str(sd / "STOP"))} ]; then '
        'scancel "$next"; ',
        f'elif [ $rc -eq {EXIT[PERSON]} ]; then scontrol update JobId="$next" '
        f'StartTime=now+{PERSON_TICK_MINUTES}minutes; fi',
        "exit 0", ""])


def queued_ticks(version: str) -> list[str]:
    done = rr.SHELL.run(["squeue", "-h", "-u", os.environ.get("USER", ""), "-n",
                         job_name(version), "-o", "%i"], env=rr.clean_env(), check=False)
    return done.out.split() if done.returncode == 0 else []


def cmd_autopilot(args: argparse.Namespace) -> int:
    """Start (or stop, with --stop) the tick jobs of a release."""
    version = rr._version(args.version)
    sd = state_dir(args, version)
    queued = queued_ticks(version)
    if args.stop:
        (sd / "STOP").write_text(rr.now() + "\n", encoding="utf-8")
        for j in queued:
            rr.SHELL.run(["scancel", j], env=rr.clean_env(), check=False)
        rr.say(f"autopilot of bngsim {version} stopped ({len(queued)} tick job(s) cancelled); "
               f"remove {sd / 'STOP'} and run autopilot again to start it")
        return 0
    if queued:
        rr.say(f"autopilot of bngsim {version} is already running: tick job(s) "
               f"{', '.join(queued)}; log {sd / 'log.jsonl'}")
        return 0
    (sd / "STOP").unlink(missing_ok=True)
    cfg = rr.load_yaml(rr.configs_in(Path(args.configs or args.repo).resolve())[
        rr.CORRECTNESS_CONFIG])
    script = sd / "tick.sbatch"
    script.write_text(tick_script(args, version, cfg), encoding="utf-8")
    script.chmod(0o755)
    done = rr.SHELL.run(["sbatch", "--parsable", str(script)], env=rr.clean_env(slurm=True))
    rr.say(f"autopilot of bngsim {version}: tick job {done.out.strip()} submitted; it ticks "
           f"every {TICK_MINUTES} min (every {PERSON_TICK_MINUTES} min while a person is "
           f"needed) until the results are merged. Log: {sd / 'log.jsonl'}; what it would do "
           f"now: `tools/release_run.py next {version}`; stop: `tools/release_run.py "
           f"autopilot {version} --stop`")
    return 0


def add_parsers(sub, common) -> None:
    """``next``, ``tick`` and ``autopilot``, for release_run.py's command line."""
    for name, fn, helptext in (
            ("next", cmd_next, "say the one thing the release needs now (exit 0 RUN, 10 "
                               "WAIT, 20 PERSON, 30 DONE)"),
            ("tick", cmd_tick, "take the next step if it is automatic (the autopilot's job)"),
            ("autopilot", cmd_autopilot, "tick in Slurm jobs until the results are merged")):
        p = sub.add_parser(name, help=helptext)
        common(p, configs=True)
        p.add_argument("version")
        p.add_argument("--run", help="the run worktree (default: <home>/run-bngsim-VERSION)")
        if name != "next":
            p.add_argument("--mail-user", help="who is mailed (default: git config user.email)")
            p.add_argument("--no-mail", action="store_true")
        if name == "autopilot":
            p.add_argument("--stop", action="store_true",
                           help="cancel the queued tick jobs and stop ticking")
        p.set_defaults(fn=fn)

