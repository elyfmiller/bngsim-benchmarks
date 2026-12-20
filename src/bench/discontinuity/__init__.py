"""bngsim's discontinuity suite as a standards set: bngsim and AMICI scored
against exact answers.

The cases are models whose rate laws switch on time or on the state, with
events, pulses, clocks and slides. bngsim built them for its integrator
refactor (lanl/bngsim#1781), each with a reference written by hand that does
not use bngsim: a closed form for most, a steady state, or an integration
branch by branch. The suite is copied verbatim into ``bench/_vendor/discontinuity``
by ``tools/vendor_discontinuity.py``, and its own code runs each point and
judges it, so a point means here what it means in bngsim.

**The points** (``points``) are every time course of each case on bngsim's
default ODE engine: each parameter row, tolerance, output grid and set of
sensitivity columns. They include the points bngsim's own nightly leaves out
because their outcome changes with the step sequence (the case's ``exclude``).
Against an exact answer those are fair tests, and each row keeps the reason.
Steady states, bngsim's diffrax engine and the suite's compiled and interpreted
twins are left out: the first two are not time courses AMICI runs, and the
twins test bngsim against itself.

**The engines.** bngsim runs as a user runs it, with its own defaults
(``_bngsim_defaults``). AMICI runs through the suite's AMICI arm
(``_amici.py``), which writes each case as SBML, builds it once and caches the
build under ``<cache>/discontinuity/amici``.

**A run's outcome** is the suite's (``_sweep.run_point``). ``classify`` sorts
it into the classes a reader needs (``CLASSES``): right, refused where the case
owes a refusal, wrong with a warning, wrong with no warning, and so on. Whether
a wrong run warned (``warned_by``) goes by everything the engine said while it
ran: its Python warnings, the lines it logged, and bngsim's notices
(``_Listener``). Each point runs on a model loaded afresh, so what bngsim says
while it builds a model's code is said to every point (lanl/bngsim#2410).

**Running.** Each case runs on each engine in a forked child, which writes one
JSON line per point as it finishes (``rows/<engine>/<case>.jsonl``). A
watchdog kills the child when one point runs past the point budget; that point
is recorded as a time-out, and a new child goes on from the next point. AMICI
builds a case in a stage of its own, under the build budget; a build past it is
charged once to each of the case's points. A run resumes: points already
recorded are not run again (``--fresh`` starts over). ``--shard i/n`` takes
every n-th case, so shards can run side by side, and ``summarize`` counts
whatever the shards wrote, and says how much of the set that is.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import fnmatch
import json
import logging
import os
import re
import sys
import time
from collections import Counter
from collections.abc import Callable
from pathlib import Path
from typing import Any

NAME = "discontinuity"
TITLE = "bngsim's discontinuity suite: switches and events against exact answers"
HARNESS_VERSION = "1"
SUITE = Path(__file__).resolve().parents[1] / "_vendor" / "discontinuity"
VENDOR_JSON = SUITE / "VENDOR.json"
ENGINES = ("bngsim", "amici")
#: Wall seconds one point may take before the watchdog kills its child. A run's
#: own limit is the case's ``timeout`` (60 s in every case today); this one also
#: covers loading the model and judging the run.
DEFAULT_POINT_BUDGET = 600.0
#: Wall seconds AMICI's build of one case may take. Its own stage, so a build
#: that runs long is charged once to the case, not as a time-out of each point.
#: ``many_switches_300`` took 8.5 minutes on a busy laptop.
DEFAULT_BUILD_BUDGET = 3600.0
#: Distinct lines kept from one run's log. AMICI can log the same three lines
#: a million times in a run that fails; each distinct line is kept once with a
#: count, and lines past this many are counted under their logger.
MAX_LINES = 20

#: How each run is classed, in the order a summary lists them.
CLASSES: dict[str, str] = {
    "right": "matched the exact answer within the case's allowance",
    "refused_as_owed": "refused where no answer exists, as the case requires",
    "refused": "refused by name where an answer exists",
    "answered_where_none_exists": "returned a result where no answer exists",
    "wrong_warned": "returned a wrong result and raised a warning",
    "wrong_silent": "returned a wrong result and raised no warning",
    "solver_failure": "stopped with a solver error",
    "crashed": "the engine's process died",
    "timeout": "ran past its time limit",
    "cannot_express": "the engine cannot be given the case",
    "reference_failed": "the exact answer could not be computed",
    "harness_error": "the harness failed; says nothing about the engine",
}

#: Warnings that say nothing about a run's result: a run that raises only
#: these and is wrong is wrong with no warning.
IGNORED_WARNINGS = frozenset({"DeprecationWarning", "PendingDeprecationWarning",
                              "FutureWarning", "ImportWarning", "ResourceWarning"})

#: bngsim's notice codes whose advice (``bngsim._notices.ACTIONS`` in 0.20.0)
#: is that the numbers stand: a fallback that costs speed, or a setting it
#: could not read. A wrong run that gave only these said nothing of its error.
#: ``sens.rhs_difference_quotient`` is not one, though its advice says the
#: sensitivities stand: bngsim gives the same code for a decline whose message
#: says every sensitivity column is wrong after a crossing.
NUMBERS_STAND = frozenset({
    "codegen.cache_key_unavailable", "codegen.failed", "codegen.skipped",
    "codegen.ssa_propensities_interpreted", "codegen.toolchain", "config.ignored_setting",
    "jacobian.difference_quotient", "jacobian.difference_quotient_kept",
    "jacobian.difference_quotient_retry", "jax.zero_gradients",
    "linear_solver.dense_without_klu", "rerun.different_backend", "rerun.different_build",
    "sens.chunk_split",
})


# ── The vendored suite ──────────────────────────────────────────────────────


def suite_record() -> dict[str, Any]:
    return json.loads(VENDOR_JSON.read_text(encoding="utf-8"))


def suite_identity() -> dict[str, Any]:
    rec = suite_record()
    return {"upstream": rec["upstream"], "path": rec["path"], "ref": rec["ref"],
            "commit": rec["commit"]}


def _on_path() -> None:
    """The suite's modules import one another by bare name (``import _judge``),
    as they do in bngsim, so its directory goes on ``sys.path``."""
    path = str(SUITE)
    if path not in sys.path:
        sys.path.insert(0, path)


def cases() -> tuple:
    """Every case of the suite, in the suite's order. Importing them needs no
    bngsim: the references never import it."""
    _on_path()
    import _cases

    return tuple(_cases.CASES)


def by_name() -> dict[str, Any]:
    return {c.name: c for c in cases()}


def points(case) -> list:
    """The set's points of one case: every time course on bngsim's ``ode``
    engine, the ones the suite's nightly leaves out included (``_product`` is
    the sweep before ``exclude``)."""
    _on_path()
    from _case import SteadyState

    return [p for p in case._product()
            if p.engine == "ode" and not isinstance(p.grid, SteadyState)]


def slice_points(case) -> list:
    """The case's own PR slice, kept to the set's points."""
    keep = {case.key(p) for p in points(case)}
    return [p for p in case.slice if case.key(p) in keep]


def owes_refusal(case, p) -> bool:
    owed = getattr(case.reference, "owed", None)
    if owed is None:
        return False
    try:
        return owed(case.values(p.row), p.sens) is not None
    except Exception:  # noqa: BLE001 - the run itself reports a reference that fails
        return False


def select(names: str = "", family: str = "", shard: str = "") -> list:
    """The cases a command takes: those named in ``names`` (comma-separated
    names, or shell patterns such as ``slide_*``), of ``family``, and in shard
    ``i/n`` (every n-th by name). A name that matches no case is an error."""
    out = list(cases())
    if names:
        pats = [s.strip() for s in names.split(",") if s.strip()]
        lost = [s for s in pats if not any(fnmatch.fnmatchcase(c.name, s) for c in out)]
        if lost:
            raise ValueError(f"--case: no case is named {', '.join(lost)}")
        out = [c for c in out if any(fnmatch.fnmatchcase(c.name, s) for s in pats)]
    if family:
        out = [c for c in out if c.family == family]
    if shard:
        i, n = (int(x) for x in shard.split("/"))
        if not 1 <= i <= n:
            raise ValueError(f"--shard {shard}: want i/n with 1 <= i <= n")
        out = [c for k, c in enumerate(sorted(out, key=lambda c: c.name)) if k % n == i - 1]
    return out


# ── One run's record ────────────────────────────────────────────────────────


def _bngsim_logger(name: str) -> bool:
    return name == "bngsim" or name.startswith("bngsim.")


def _columns_wrong(rec: dict[str, Any]) -> bool:
    """Whether the judge found the run's sensitivity columns past the case's
    allowance."""
    ratio, k = rec.get("sens_ratio"), rec.get("k_sens")
    if ratio is None or k is None:
        return False
    try:
        return not float(ratio) <= float(k)  # a NaN ratio is past it
    except (TypeError, ValueError):
        return False


#: ``_sweep._set`` puts a point's known issue before its note.
_KNOWN = re.compile(r"^known #\d+: ")


def warned_by(rec: dict[str, Any]) -> list[str]:
    """What a run said that warns of its result, each as ``channel:name``.

    An engine warns in three ways, and the record keeps each: a Python
    warning (``warnings``, the class names), a line logged at WARNING or above
    (``logged``), and, for bngsim, a notice on its Result (``notices``).
    bngsim records every warning and logged line of a run as a notice, with a
    code, so its notices decide: each counts but those whose code says the
    numbers stand (``NUMBERS_STAND``), and those about sensitivities (``sens.``)
    where the run's columns were right, since they do not speak to its species.
    A warning or line a notice does not account for (one numpy raised, say)
    counts as given. AMICI's arm keeps AMICI's Python warnings from the run, so
    AMICI warns by its log."""
    notices = rec.get("notices") or []
    cols = _columns_wrong(rec)
    out = [f"notice:{n['code']}" for n in notices
           if n.get("code") not in NUMBERS_STAND
           and (cols or not str(n.get("code", "")).startswith("sens."))]
    told = {n.get("category") for n in notices}
    out += [f"warning:{w}" for w in rec.get("warnings") or []
            if w not in IGNORED_WARNINGS and w not in told]
    out += [f"log:{line['logger']}" for line in rec.get("logged") or []
            if not (notices and _bngsim_logger(line.get("logger", "")))]
    return sorted(set(out))


def classify(rec: dict[str, Any]) -> str:
    """The class (``CLASSES``) of one run's record."""
    out = rec.get("outcome")
    note = _KNOWN.sub("", rec.get("note") or "")
    sub = rec.get("subclass") or ""
    if out == "PASS":
        if note.startswith("refused as owed"):
            return "refused_as_owed"
        if note.startswith("refused as permitted"):
            return "refused"
        return "right"
    if out == "DIFF":
        if rec.get("owes_refusal"):
            return "answered_where_none_exists"
        return "wrong_warned" if warned_by(rec) else "wrong_silent"
    if out == "UNSUPPORTED":
        return "cannot_express" if sub == "amici:cannot_express" else "refused"
    if out == "TIMEOUT":
        return "timeout"
    if out == "REFERENCE_FAILED":
        return "reference_failed"
    if out == "EXCEPTION":
        if sub == "crashed":
            return "crashed"
        if sub.startswith("reference:"):  # the suite's reference broke
            return "reference_failed"
        # The machine's C compiler did not work: that is the harness's failure,
        # not bngsim's solver's (lanl/bngsim-benchmarks#219).
        if sub == "CodegenToolchainError" or any(
                x.get("code") == "codegen.toolchain" for x in rec.get("notices") or []):
            return "harness_error"
        return "harness_error" if sub.startswith("harness:") else "solver_failure"
    return "harness_error"


def record(case, p, engine: str, outcome: str, *, note: str = "",
           subclass: str | None = None, seconds: float | None = None,
           extra: dict[str, Any] | None = None) -> dict[str, Any]:
    """One run, as a line of ``rows/<engine>/<case>.jsonl``."""
    key = case.key(p)
    extra = extra or {}
    known = case.known.get(key)
    rec = {
        "case": case.name, "family": case.family, "key": key, "engine": engine,
        "row": {k: v for k, v in p.row}, "rtol": p.rtol, "grid": p.grid.label,
        "sens": list(p.sens), "reference": case.reference.kind,
        "outcome": outcome, "subclass": subclass, "note": note, "seconds": seconds,
        "warnings": list(extra.get("warnings") or []),
        "logged": list(extra.get("logged") or []),
        "notices": list(extra.get("notices") or []),
        "state_ratio": extra.get("state_ratio"), "sens_ratio": extra.get("sens_ratio"),
        "k_state": case.judge.k_state, "k_sens": case.judge.k_sens,
        "owes_refusal": owes_refusal(case, p),
        "known": None if known is None else known.issue,
        "left_out_by_suite": case.exclude.get(key),
    }
    rec["warned_by"] = warned_by(rec)
    rec["class"] = classify(rec)
    return rec


# ── The engines ─────────────────────────────────────────────────────────────


def _bngsim_defaults(S) -> None:
    """Run bngsim with its own choice of compiled code (``codegen=None``).

    The suite's ``ode`` engine takes the interpreter for plain runs below 256
    species (``_sweep.codegen_of``), where bngsim's default put them when the
    suite was built. Since bngsim 0.20.0 its default compiles every model, so
    that rule keeps the suite's history, not bngsim's default; here it is
    lifted. ``ode``'s ``CODEGEN`` is None, which leaves the choice to bngsim.
    """
    S.codegen_of = lambda engine, model, sens: S.CODEGEN[engine]


def _child_env() -> None:
    from .. import env

    os.environ.update(env.SINGLE_THREAD_ENV)
    os.environ.update(env.HARNESS_ENV)


def _first_line(text: str, limit: int = 300) -> str:
    lines = [ln.strip() for ln in str(text).splitlines() if ln.strip()]
    return lines[0][:limit] if lines else ""


class _Listener(logging.Handler):
    """What one run says besides the Python warnings the suite collects: the
    lines any logger gives at WARNING or above, and bngsim's notices.

    It listens only while the engine runs (the suite's ``execute``), not while
    the case's model loads or AMICI builds it, so the first point of a case
    hears no more than the others. AMICI's arm hands AMICI's logger a handler
    of its own while it runs (``bngsim._check_amici._amici_log_to``), so the
    listener joins it there. bngsim gives each notice through
    ``bngsim._notices.note`` (or ``add``), where the listener hears it even
    when the site warns only once a process and notes it after."""

    def __init__(self) -> None:
        super().__init__(logging.WARNING)
        self.on = False
        self.logged: dict[tuple, dict[str, Any]] = {}
        self.notices: dict[tuple, dict[str, Any]] = {}

    @staticmethod
    def _keep(into: dict[tuple, dict[str, Any]], entry: dict[str, Any], over: tuple) -> None:
        """Count ``entry`` once per distinct line; past ``MAX_LINES`` lines,
        count it under ``over``, which keeps the logger or code it came from."""
        key = tuple(entry.values())
        if key not in into and len(into) >= MAX_LINES:
            key = over
            entry = {**entry, "message": "(further lines, not kept)"}
        into.setdefault(key, {**entry, "count": 0})["count"] += 1

    def emit(self, record: logging.LogRecord) -> None:
        if self.on:
            entry = {"logger": record.name, "level": record.levelname,
                     "message": _first_line(record.getMessage())}
            self._keep(self.logged, entry, ("over", record.name, record.levelname))

    def notice(self, category: str, code: str, message: str) -> None:
        if self.on:
            entry = {"code": code, "category": category, "message": _first_line(message)}
            self._keep(self.notices, entry, ("over", code, category))

    def install(self, S) -> None:
        logging.getLogger().addHandler(self)
        try:
            from bngsim import _notices as N
        except ImportError:  # a bngsim before notices (#1703): its log is heard
            N = None
        if N is not None:
            note, add = N.note, N.add

            def heard_note(category, code, message):
                note(category, code, message)
                self.notice(category, code, message)

            def heard_add(result, notice):
                add(result, notice)
                self.notice(notice.category, notice.code, notice.message)

            N.note, N.add = heard_note, heard_add
        from bngsim import _check_amici as CA

        log_to = CA._amici_log_to

        @contextlib.contextmanager
        def heard_log_to(errors):
            with log_to(errors):
                logging.getLogger("amici").addHandler(self)
                yield

        CA._amici_log_to = heard_log_to
        execute = S.execute

        def heard_execute(*args, **kwargs):
            self.on = True
            try:
                return execute(*args, **kwargs)
            finally:
                self.on = False

        S.execute = heard_execute

    def take(self) -> dict[str, list]:
        out = {"logged": list(self.logged.values()), "notices": list(self.notices.values())}
        self.logged, self.notices = {}, {}
        return out


def build_stage(case_name: str) -> str:
    """The stage that builds a case for AMICI, as the watchdog sees it."""
    return f"build {case_name}"


def _case_job(case_name: str, engine: str, rows: Path, amici_cache: Path,
              keys: list[str]) -> Callable:
    """What a child runs: the points ``keys`` of one case on one engine."""

    def fn(stage: Callable[[str], None]) -> None:
        _child_env()
        _on_path()
        import _sweep as S

        case = by_name()[case_name]
        build = None
        if engine == "amici":
            import _amici

            _amici.CACHE = amici_cache
            options = S.Options(engine="amici")
            build = _amici.engine
        else:
            _bngsim_defaults(S)
            options = None
        listener = _Listener()
        listener.install(S)
        todo = set(keys)
        if build is not None:
            # AMICI's build, in a stage of its own (``build_stage``) and before
            # any point listens; a case AMICI cannot be given fails again, at
            # once, in each of its runs.
            stage(build_stage(case_name))
            with contextlib.suppress(Exception):
                build(case)
        with rows.open("a", encoding="utf-8") as fh:
            for p in points(case):
                key = case.key(p)
                if key not in todo:
                    continue
                stage(key)
                # Each point on a model loaded afresh, as a user's one run is:
                # what bngsim says while it builds the model's code (that its
                # columns are wrong, say) is then said to every point, not only
                # to the first one of a process (lanl/bngsim#2410).
                S._MODELS.clear()
                try:
                    row = S.run_point(case, p, options=options)
                except Exception as exc:  # noqa: BLE001 - the suite's own fault, this point's
                    listener.take()
                    rec = record(case, p, engine, "EXCEPTION",
                                 subclass=f"harness:{type(exc).__name__}",
                                 note=f"the suite raised outside the run: {_first_line(exc)}")
                else:
                    extra = {**row.extra, **listener.take()}
                    rec = record(case, p, engine, row.outcome, note=row.note,
                                 subclass=row.subclass, seconds=row.seconds, extra=extra)
                fh.write(json.dumps(rec, default=str) + "\n")
                fh.flush()

    return fn


def _watch(fn: Callable, workdir: Path, point_budget: float, poll: float = 0.2,
           build_budget: float | None = None) -> dict[str, Any]:
    """Run ``fn(stage)`` in a forked child, killing it (and every process under
    it) when one stage runs past its budget: ``build_budget`` for a stage that
    builds a case (``build_stage``), ``point_budget`` for any other. The child
    names each stage as it starts it, and writes its console output to
    ``child.log``. ``capabilities._common.run_isolated`` gives one budget to a
    whole job; here the budget is each stage's, so a case of many points runs
    in one child. Returns ``{"ok": True}``, ``{"timeout": stage}``,
    ``{"crashed": text, "stage": stage}`` or ``{"error": text, "stage": stage}``."""
    from ..capabilities._common import _kill_tree

    workdir.mkdir(parents=True, exist_ok=True)
    stage_file, err_file = workdir / "stage", workdir / "error"
    for f in (stage_file, err_file):
        f.unlink(missing_ok=True)
    sys.stdout.flush()
    sys.stderr.flush()
    pid = os.fork()
    if pid == 0:  # the child: never return into the caller's stack
        code = 0
        try:
            # What the engines print goes to the case's log, not the console.
            out = os.open(workdir / "child.log", os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
            os.dup2(out, 1)
            os.dup2(out, 2)
            os.close(out)
            sys.stdout = open(1, "w", buffering=1, encoding="utf-8", errors="replace",  # noqa: SIM115
                              closefd=False)
            sys.stderr = open(2, "w", buffering=1, encoding="utf-8", errors="replace",  # noqa: SIM115
                              closefd=False)

            def stage(text: str) -> None:
                tmp = stage_file.with_suffix(".tmp")
                tmp.write_text(text, encoding="utf-8")
                os.replace(tmp, stage_file)

            fn(stage)
        except BaseException as exc:  # noqa: BLE001 - every failure is reported
            try:
                err_file.write_text(f"{type(exc).__name__}: {exc}"[:2000], encoding="utf-8")
            except BaseException:  # noqa: BLE001
                code = 1
        finally:
            for stream in (sys.stdout, sys.stderr):
                with contextlib.suppress(BaseException):
                    stream.flush()
            os._exit(code)

    def now() -> str | None:
        try:
            return stage_file.read_text(encoding="utf-8")
        except OSError:
            return None

    def budget(text: str | None) -> float:
        if build_budget is not None and text and text.startswith(build_stage("")):
            return build_budget
        return point_budget

    last = now()
    deadline = time.monotonic() + budget(last)
    while True:
        done, status = os.waitpid(pid, os.WNOHANG)
        if done:
            break
        seen = now()
        if seen != last:
            last, deadline = seen, time.monotonic() + budget(seen)
        elif time.monotonic() >= deadline:
            _kill_tree(pid)
            os.waitpid(pid, 0)
            return {"timeout": last}
        time.sleep(poll)
    if os.WIFSIGNALED(status):
        return {"crashed": f"killed by signal {os.WTERMSIG(status)}", "stage": now()}
    if err_file.exists():
        return {"error": err_file.read_text(encoding="utf-8"), "stage": now()}
    if os.WEXITSTATUS(status) != 0:
        return {"error": f"exited with status {os.WEXITSTATUS(status)}", "stage": now()}
    return {"ok": True}


def rows_path(results: Path, engine: str, case_name: str) -> Path:
    return Path(results) / "rows" / engine / f"{case_name}.jsonl"


def read_rows(path: Path) -> list[dict[str, Any]]:
    """The records in one rows file. A line a killed child left half written is
    skipped (``_trim`` drops it before anything is appended): its point has no
    record, so a resumed run runs it again."""
    out = []
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def _trim(path: Path) -> None:
    """Drop a last line a killed child left without its newline, so the next
    record appended starts a line of its own rather than joining that one."""
    if not path.exists():
        return
    with path.open("rb+") as fh:
        size = fh.seek(0, os.SEEK_END)
        if size == 0:
            return
        fh.seek(size - 1)
        if fh.read(1) == b"\n":
            return
        # Back to the end of the last whole line, a block at a time.
        end = size
        while end > 0:
            start = max(0, end - 65536)
            fh.seek(start)
            at = fh.read(end - start).rfind(b"\n")
            if at >= 0:
                fh.truncate(start + at + 1)
                return
            end = start
        fh.truncate(0)


def _append(path: Path, rec: dict[str, Any]) -> None:
    _trim(path)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, default=str) + "\n")


def run_case(case, engine: str, keys: list[str], results: Path, cache: Path,
             point_budget: float = DEFAULT_POINT_BUDGET,
             log: Callable[[str], None] = print,
             build_budget: float = DEFAULT_BUILD_BUDGET) -> list[dict[str, Any]]:
    """Run the points ``keys`` of ``case`` on ``engine`` that its rows file does
    not hold yet, in forked children, and return every record the file holds
    for them. A point the watchdog kills, or whose child dies, is recorded as
    such, and a new child goes on from the next point. An AMICI build the
    watchdog kills, or that dies, is charged to every point left, once. A child
    that fails outside a point (the harness's own fault) ends the case: its
    remaining points are recorded as harness errors, so the loop cannot spin."""
    path = rows_path(results, engine, case.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    by_key = {case.key(p): p for p in points(case)}
    want = [k for k in keys if k in by_key]
    amici_cache = Path(cache) / NAME / "amici"
    work = Path(results) / "work" / engine / case.name
    while True:
        _trim(path)
        have = {r["key"] for r in read_rows(path)}
        todo = [k for k in want if k not in have]
        if not todo:
            break
        res = _watch(_case_job(case.name, engine, path, amici_cache, todo), work, point_budget,
                     build_budget=build_budget)
        _trim(path)
        have = {r["key"] for r in read_rows(path)}
        if res.get("ok"):
            left = [k for k in todo if k not in {r["key"] for r in read_rows(path)}]
            if left:  # a child that ends cleanly has run every point it was given
                for k in left:
                    _append(path, record(case, by_key[k], engine, "EXCEPTION",
                                         subclass="harness:no_record",
                                         note="the child ended without recording this point"))
            break
        stage = res.get("timeout") if "timeout" in res else res.get("stage")
        if stage == build_stage(case.name) and ("timeout" in res or "crashed" in res):
            if "timeout" in res:
                kw = {"outcome": "TIMEOUT", "subclass": "amici:build",
                      "note": f"AMICI's build of the case took more than {build_budget:g} s"}
            else:
                kw = {"outcome": "EXCEPTION", "subclass": "crashed",
                      "note": f"AMICI's build of the case died: {res['crashed']}"}
            for k in todo:
                if k not in have:
                    _append(path, record(case, by_key[k], engine, **kw))
            log(f"  {engine} {case.name}: {kw['note']}")
            break
        if "timeout" in res and stage in by_key:
            if stage not in have:  # killed between its record and the next stage
                _append(path, record(case, by_key[stage], engine, "TIMEOUT",
                                     note=f"no result within the {point_budget:g} s point budget"))
            log(f"  {engine} {stage}: past the point budget; going on")
            continue
        if "crashed" in res and stage in by_key:
            if stage not in have:
                _append(path, record(case, by_key[stage], engine, "EXCEPTION",
                                     subclass="crashed",
                                     note=f"the run's process died: {res['crashed']}"))
            log(f"  {engine} {stage}: crashed ({res['crashed']}); going on")
            continue
        why = res.get("error") or res.get("crashed") or f"stopped before a point ({res})"
        for k in want:
            if k not in have:
                _append(path, record(case, by_key[k], engine, "EXCEPTION",
                                     subclass="harness:child", note=why[:400]))
        log(f"  {engine} {case.name}: the harness failed: {why[:200]}")
        break
    wanted = set(want)
    return [r for r in read_rows(path) if r["key"] in wanted]


# ── Commands ────────────────────────────────────────────────────────────────


def _list(args) -> int:
    chosen = select(args.case, args.family, "")
    total = 0
    for c in chosen:
        n = len(points(c))
        total += n
        print(f"{c.family:11} {c.name:34} {c.reference.kind:11} {n:5} points")
    print(f"{len(chosen)} cases, {total} points per engine")
    return 0


def _write_json(path: Path, data: Any) -> None:
    """Write ``path`` whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True, default=str) + "\n",
                   encoding="utf-8")
    os.replace(tmp, path)


def prepare(args, *, aggregate: bool = True) -> dict[str, Any]:
    """Build each selected case in AMICI (or find its build in the cache), and
    record which cases AMICI can be given and why not. Each case builds in a
    child under the build budget and writes its own entry
    (``<cache>/discontinuity/coverage/<case>.json``), so shards can run side by
    side. With ``aggregate`` (the command's default), ``amici_coverage.json``
    is then made from every entry there is; a job passes False, since the
    per-case entries are the authority and a concurrent aggregate would race
    the other jobs'."""
    chosen = select(args.case, args.family, args.shard)
    root = Path(args.cache) / NAME
    amici_cache = root / "amici"
    entries = root / "coverage"
    for case in chosen:
        out = root / "work" / "prepare" / f"{case.name}.json"

        def fn(stage, case=case, out=out):
            _child_env()
            _on_path()
            import _amici

            _amici.CACHE = amici_cache
            stage(build_stage(case.name))
            got = _amici.coverage([case], log=lambda s: None)
            out.write_text(json.dumps(got[case.name], default=str), encoding="utf-8")

        out.parent.mkdir(parents=True, exist_ok=True)
        out.unlink(missing_ok=True)
        res = _watch(fn, root / "work" / "prepare" / case.name, args.point_budget,
                     build_budget=args.build_budget)
        if res.get("ok") and out.exists():
            entry = json.loads(out.read_text(encoding="utf-8"))
        else:
            entry = {"in": None, "why": f"the build did not finish: {res}"}
        _write_json(entries / f"{case.name}.json", entry)
        state = {True: "in", False: "out", None: "not built"}[entry.get("in")]
        print(f"{case.name:34} {state}" + (f": {entry.get('why')}" if entry.get("why") else ""))
    cover = {f.stem: json.loads(f.read_text(encoding="utf-8"))
             for f in sorted(entries.glob("*.json"))}
    if aggregate:
        _write_json(root / "amici_coverage.json", cover)
    return cover


def run(args) -> int:
    results = Path(args.results)
    chosen = select(args.case, args.family, args.shard)
    engines = ENGINES if args.engine == "both" else (args.engine,)
    if args.fresh:
        for engine in engines:
            for case in chosen:
                rows_path(results, engine, case.name).unlink(missing_ok=True)
    t0 = time.perf_counter()
    for case in chosen:
        pts = slice_points(case) if args.slice else points(case)
        keys = [case.key(p) for p in pts]
        if not keys:
            continue
        for engine in engines:
            got = run_case(case, engine, keys, results, Path(args.cache), args.point_budget,
                           build_budget=args.build_budget)
            counts = Counter(classify(r) for r in got)
            print(f"{engine:6} {case.name:34} {len(got):5} points  "
                  + " ".join(f"{k}={counts[k]}" for k in CLASSES if counts[k]))
    print(f"ran {len(chosen)} cases in {time.perf_counter() - t0:.0f} s")
    if not args.shard:
        summarize(args)
    return 0


def _coverage(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """What the rows hold against the set: per engine, the points recorded,
    the set's points of the cases they come from, and how many of those (all
    of them, or a case's PR slice) are missing. A summary of a slice or of
    some shards says so here, whatever command made it."""
    known = by_name()
    out: dict[str, Any] = {}
    for engine in ENGINES:
        mine = [r for r in rows if r["engine"] == engine]
        if not mine:
            continue
        names = sorted({r["case"] for r in mine})
        held = {(r["case"], r["key"]) for r in mine}
        full = {(n, known[n].key(p)) for n in names if n in known for p in points(known[n])}
        sliced = {(n, known[n].key(p)) for n in names if n in known
                  for p in slice_points(known[n])}
        out[engine] = {
            "cases": len(names), "of_cases": len(known), "points": len(held),
            "set_points_of_these_cases": len(full),
            "missing": len(full - held), "missing_from_slice": len(sliced - held),
            "unknown": len(held - full),
        }
    return out


def _read_rows_for(results: Path, names: set[str] | None = None,
                   engines: tuple[str, ...] = ENGINES) -> tuple[list[dict[str, Any]], int]:
    """Every recorded run of ``names`` (all cases when None) on ``engines``, each
    point once.

    Returns the rows and how many duplicates were dropped. A case's rows are
    the files ``run`` writes; a caller that has checked the jobs' freshness
    passes their case names, so a stale case's old rows cannot enter a record.
    """
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    duplicates = 0
    for engine in engines:
        for path in sorted((results / "rows" / engine).glob("*.jsonl")):
            for r in read_rows(path):
                if names is not None and r.get("case") not in names:
                    continue
                ident = (r["engine"], r["case"], r["key"])
                if ident in seen:  # a point recorded twice counts once
                    duplicates += 1
                    continue
                seen.add(ident)
                rows.append(r)
    return rows, duplicates


def _record_from_rows(rows: list[dict[str, Any]], duplicates: int) -> dict[str, Any]:
    """The set's record from ``rows``: counts by engine and class and family,
    coverage against the set, and the pinned identities."""
    from .. import env

    counts: dict[str, dict[str, int]] = {}
    by_family: dict[str, dict[str, dict[str, int]]] = {}
    for r in rows:
        e, c, f = r["engine"], classify(r), r["family"]
        counts.setdefault(e, {}).setdefault(c, 0)
        counts[e][c] += 1
        by_family.setdefault(e, {}).setdefault(f, {}).setdefault(c, 0)
        by_family[e][f][c] += 1
    return {
        "schema": 1, "kind": "standard", "name": NAME, "title": TITLE,
        "harness": {"version": HARNESS_VERSION, "bench": env.harness_identity().get("bench"),
                    "forced_env": env.HARNESS_ENV},
        "suite": suite_identity(),
        "bngsim": env.bngsim_identity(), "amici": env.amici_identity(),
        "coverage": _coverage(rows), "duplicates": duplicates,
        "points": {e: sum(v.values()) for e, v in counts.items()},
        "cases": {e: len({r["case"] for r in rows if r["engine"] == e}) for e in counts},
        "counts": counts, "by_family": by_family,
        "created": dt.datetime.now(dt.UTC).isoformat(),
    }


def summarize(args) -> dict[str, Any]:
    """Count every run the results hold, by engine and class and by family, and
    write ``record.json``. Each run is classed again from what its row holds,
    so a summary counts by this harness's rules whenever its rows were run."""
    results = Path(args.results)
    rows, duplicates = _read_rows_for(results)
    record_ = _record_from_rows(rows, duplicates)
    _write_json(results / "record.json", record_)
    for e in ENGINES:
        if e in record_["counts"]:
            cov = record_["coverage"][e]
            print(f"{e:6} {record_['points'][e]:6} runs  "
                  + " ".join(f"{k}={record_['counts'][e][k]}" for k in CLASSES
                             if record_["counts"][e].get(k))
                  + (f"  ({cov['missing']} of these cases' points not run)"
                     if cov["missing"] else ""))
    if duplicates:
        print(f"{duplicates} points were recorded twice; each is counted once")
    print(f"wrote {results / 'record.json'}")
    return record_


def _publish(args) -> Path:
    from .publish import publish

    return publish(args)


def add_parser(sub) -> None:
    p = sub.add_parser("discontinuity", help="bngsim's discontinuity suite: bngsim and "
                       "AMICI against exact answers")
    ss = p.add_subparsers(dest="discontinuity_cmd", required=True)

    def selection(q, shard: bool = True) -> None:
        q.add_argument("--case", default="", help="comma-separated case names, or shell "
                       "patterns such as 'slide_*'")
        q.add_argument("--family", default="", help="only this family")
        if shard:
            q.add_argument("--shard", default="", help="i/n: every n-th case by name")

    q = ss.add_parser("list", help="the cases and their point counts")
    selection(q, shard=False)
    q.set_defaults(fn=_list)

    q = ss.add_parser("prepare", help="build the cases in AMICI and record which it can take")
    selection(q)
    q.add_argument("--cache", type=Path, default=Path(".cache"))
    q.add_argument("--point-budget", type=float, default=DEFAULT_POINT_BUDGET,
                   help="wall seconds the child may take outside the build")
    q.add_argument("--build-budget", type=float, default=DEFAULT_BUILD_BUDGET,
                   help="wall seconds one case's AMICI build may take")
    q.set_defaults(fn=lambda args: (prepare(args), 0)[1])

    q = ss.add_parser("run", help="run the points on bngsim and AMICI and judge them")
    selection(q)
    q.add_argument("--engine", choices=("both", *ENGINES), default="both")
    q.add_argument("--slice", action="store_true",
                   help="only each case's own PR slice (a few points per case)")
    q.add_argument("--cache", type=Path, default=Path(".cache"))
    q.add_argument("--results", type=Path, default=Path("results") / "standards" / NAME)
    q.add_argument("--point-budget", type=float, default=DEFAULT_POINT_BUDGET,
                   help="wall seconds one point may take before its child is killed")
    q.add_argument("--build-budget", type=float, default=DEFAULT_BUILD_BUDGET,
                   help="wall seconds one case's AMICI build may take")
    q.add_argument("--fresh", action="store_true",
                   help="forget the selected cases' recorded runs and run them again")
    q.set_defaults(fn=run)

    q = ss.add_parser("summarize", help="count the recorded runs and write record.json")
    q.add_argument("--results", type=Path, default=Path("results") / "standards" / NAME)
    q.set_defaults(fn=lambda args: (summarize(args), 0)[1])

    q = ss.add_parser("publish", help="publish a complete run as a standards snapshot")
    q.add_argument("--results", type=Path, default=Path("results") / "standards" / NAME,
                   help="the rows and record.json (default: results/standards/discontinuity)")
    q.add_argument("--jobs-results", type=Path, default=Path("results"),
                   help="the per-case job records (default: results)")
    q.add_argument("--problems", type=Path, default=Path("problems"))
    q.add_argument("--cache", type=Path, default=Path(".cache"))
    q.add_argument("--out", type=Path, default=Path("published"))
    q.add_argument("--exclude-case", default="",
                   help="comma-separated cases to leave out on both engines, named on "
                        "the page (a selection)")
    q.add_argument("--skip", default="",
                   help="comma-separated case:engine pairs to leave out on one engine, "
                        "e.g. many_switches_3000:amici (named on the page)")
    q.add_argument("--exclude-reason", default="",
                   help="why the named cases are left out (shown on the page)")
    q.add_argument("--root", type=Path, default=Path.cwd(),
                   help="the checkout the results were made in (for scrubbing)")
    q.set_defaults(fn=lambda args: (_publish(args), 0)[1])


__all__ = ["NAME", "TITLE", "HARNESS_VERSION", "CLASSES", "cases", "points", "classify",
           "record", "run_case", "prepare", "run", "summarize", "add_parser"]
