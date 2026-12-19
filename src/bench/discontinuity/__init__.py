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
is recorded as a time-out, and a new child goes on from the next point. A run
resumes: points already recorded are not run again (``--fresh`` starts over).
``--shard i/n`` takes every n-th case, so shards can run side by side, and
``summarize`` counts whatever the shards wrote.
"""

from __future__ import annotations

import contextlib
import datetime as dt
import json
import logging
import os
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
#: covers loading the model and AMICI's build of it, which the first point pays.
DEFAULT_POINT_BUDGET = 600.0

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
    """The cases a command takes: names containing ``names`` (comma-separated
    substrings), of ``family``, and in shard ``i/n`` (every n-th by name)."""
    out = list(cases())
    if names:
        subs = [s for s in names.split(",") if s]
        out = [c for c in out if any(s in c.name for s in subs)]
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


def warned_by(rec: dict[str, Any]) -> list[str]:
    """What a run said that warns of its result, each as ``channel:name``.

    An engine warns in three ways, and the record keeps each: a Python
    warning (``warnings``, the class names), a line logged at WARNING or above
    (``logged``), and, for bngsim, a notice on its Result (``notices``).
    bngsim records every warning and logged line of a run as a notice, with a
    code, so its notices decide: each counts but those whose code says the
    numbers stand (``NUMBERS_STAND``). A warning or line a notice does not
    account for (one numpy raised, say) counts as given. AMICI's arm keeps
    AMICI's Python warnings from the run, so AMICI warns by its log."""
    notices = rec.get("notices") or []
    out = [f"notice:{n['code']}" for n in notices if n.get("code") not in NUMBERS_STAND]
    told = {n.get("category") for n in notices}
    out += [f"warning:{w}" for w in rec.get("warnings") or []
            if w not in IGNORED_WARNINGS and w not in told]
    out += [f"log:{line['logger']}" for line in rec.get("logged") or []
            if not (notices and _bngsim_logger(line.get("logger", "")))]
    return sorted(set(out))


def classify(rec: dict[str, Any]) -> str:
    """The class (``CLASSES``) of one run's record."""
    out = rec.get("outcome")
    note = rec.get("note") or ""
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
        self.logged: list[dict[str, str]] = []
        self.notices: list[dict[str, str]] = []

    def emit(self, record: logging.LogRecord) -> None:
        if self.on:
            self.logged.append({"logger": record.name, "level": record.levelname,
                                "message": _first_line(record.getMessage())})

    def notice(self, category: str, code: str, message: str) -> None:
        if self.on:
            self.notices.append({"code": code, "category": category,
                                 "message": _first_line(message)})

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
        out = {"logged": self.logged, "notices": self.notices}
        self.logged, self.notices = [], []
        return out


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
        with rows.open("a", encoding="utf-8") as fh:
            for p in points(case):
                key = case.key(p)
                if key not in todo:
                    continue
                stage(key)
                if build is not None:
                    # AMICI's build, before the first point listens; a case
                    # AMICI cannot be given fails again, at once, in each run.
                    with contextlib.suppress(Exception):
                        build(case)
                    build = None
                # Each point on a model loaded afresh, as a user's one run is:
                # what bngsim says while it builds the model's code (that its
                # columns are wrong, say) is then said to every point, not only
                # to the first one of a process (lanl/bngsim#2410).
                S._MODELS.clear()
                row = S.run_point(case, p, options=options)
                extra = {**row.extra, **listener.take()}
                rec = record(case, p, engine, row.outcome, note=row.note,
                             subclass=row.subclass, seconds=row.seconds, extra=extra)
                fh.write(json.dumps(rec, default=str) + "\n")
                fh.flush()

    return fn


def _watch(fn: Callable, workdir: Path, point_budget: float,
           poll: float = 0.2) -> dict[str, Any]:
    """Run ``fn(stage)`` in a forked child, killing it (and every process under
    it) when one stage runs past ``point_budget`` seconds. The child names each
    stage as it starts it, and writes its console output to ``child.log``.
    ``capabilities._common.run_isolated`` gives one budget to a whole job; here
    the budget is each stage's, so a case of many points runs in one child. Returns ``{"ok": True}``, ``{"timeout": stage}``,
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

    last, deadline = now(), time.monotonic() + point_budget
    while True:
        done, status = os.waitpid(pid, os.WNOHANG)
        if done:
            break
        seen = now()
        if seen != last:
            last, deadline = seen, time.monotonic() + point_budget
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
    skipped: its point has no record, so a resumed run runs it again."""
    out = []
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def _append(path: Path, rec: dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, default=str) + "\n")


def run_case(case, engine: str, keys: list[str], results: Path, cache: Path,
             point_budget: float = DEFAULT_POINT_BUDGET,
             log: Callable[[str], None] = print) -> list[dict[str, Any]]:
    """Run the points ``keys`` of ``case`` on ``engine`` that its rows file does
    not hold yet, in forked children, and return every record the file holds
    for them. A point the watchdog kills, or whose child dies, is recorded as
    such, and a new child goes on from the next point. A child that fails
    outside a run (the harness's own fault) ends the case: its remaining
    points are recorded as harness errors, so the loop cannot spin."""
    path = rows_path(results, engine, case.name)
    path.parent.mkdir(parents=True, exist_ok=True)
    by_key = {case.key(p): p for p in points(case)}
    want = [k for k in keys if k in by_key]
    amici_cache = Path(cache) / NAME / "amici"
    work = Path(results) / "work" / engine / case.name
    while True:
        have = {r["key"] for r in read_rows(path)}
        todo = [k for k in want if k not in have]
        if not todo:
            break
        res = _watch(_case_job(case.name, engine, path, amici_cache, todo), work, point_budget)
        if res.get("ok"):
            left = [k for k in todo if k not in {r["key"] for r in read_rows(path)}]
            if left:  # a child that ends cleanly has run every point it was given
                for k in left:
                    _append(path, record(case, by_key[k], engine, "EXCEPTION",
                                         subclass="harness:no_record",
                                         note="the child ended without recording this point"))
            break
        stage = res.get("timeout") if "timeout" in res else res.get("stage")
        if "timeout" in res and stage in by_key:
            _append(path, record(case, by_key[stage], engine, "TIMEOUT",
                                 note=f"no result within the {point_budget:g} s point budget"))
            log(f"  {engine} {stage}: past the point budget; going on")
            continue
        if "crashed" in res and stage in by_key:
            _append(path, record(case, by_key[stage], engine, "EXCEPTION", subclass="crashed",
                                 note=f"the run's process died: {res['crashed']}"))
            log(f"  {engine} {stage}: crashed ({res['crashed']}); going on")
            continue
        why = res.get("error") or res.get("crashed") or f"stopped before a point ({res})"
        have = {r["key"] for r in read_rows(path)}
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


def prepare(args) -> dict[str, Any]:
    """Build each selected case in AMICI (or find its build in the cache), and
    record which cases AMICI can be given and why not. Each case builds in a
    child under the point budget."""
    chosen = select(args.case, args.family, args.shard)
    root = Path(args.cache) / NAME
    amici_cache = root / "amici"
    cover_path = root / "amici_coverage.json"
    cover = json.loads(cover_path.read_text(encoding="utf-8")) if cover_path.exists() else {}
    for case in chosen:
        out = root / "work" / "prepare" / f"{case.name}.json"

        def fn(stage, case=case, out=out):
            _child_env()
            _on_path()
            import _amici

            _amici.CACHE = amici_cache
            stage(f"build {case.name}")
            got = _amici.coverage([case], log=lambda s: None)
            out.write_text(json.dumps(got[case.name], default=str), encoding="utf-8")

        out.parent.mkdir(parents=True, exist_ok=True)
        out.unlink(missing_ok=True)
        res = _watch(fn, root / "work" / "prepare" / case.name, args.point_budget)
        if res.get("ok") and out.exists():
            cover[case.name] = json.loads(out.read_text(encoding="utf-8"))
        else:
            cover[case.name] = {"in": None, "why": f"the build did not finish: {res}"}
        entry = cover[case.name]
        state = {True: "in", False: "out", None: "not built"}[entry.get("in")]
        print(f"{case.name:34} {state}" + (f": {entry.get('why')}" if entry.get("why") else ""))
    cover_path.parent.mkdir(parents=True, exist_ok=True)
    cover_path.write_text(json.dumps(cover, indent=1, sort_keys=True) + "\n", encoding="utf-8")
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
            got = run_case(case, engine, keys, results, Path(args.cache), args.point_budget)
            counts = Counter(classify(r) for r in got)
            print(f"{engine:6} {case.name:34} {len(got):5} points  "
                  + " ".join(f"{k}={counts[k]}" for k in CLASSES if counts[k]))
    print(f"ran {len(chosen)} cases in {time.perf_counter() - t0:.0f} s")
    if not args.shard:
        summarize(args)
    return 0


def _selection(args) -> dict[str, Any]:
    return {"case": getattr(args, "case", ""), "family": getattr(args, "family", ""),
            "slice": bool(getattr(args, "slice", False))}


def summarize(args) -> dict[str, Any]:
    """Count every run the results hold, by engine and class and by family, and
    write ``record.json``. Each run is classed again from what its row holds,
    so a summary counts by this harness's rules whenever its rows were run."""
    from .. import env

    results = Path(args.results)
    rows: list[dict[str, Any]] = []
    for engine in ENGINES:
        for path in sorted((results / "rows" / engine).glob("*.jsonl")):
            rows.extend(read_rows(path))
    counts: dict[str, dict[str, int]] = {}
    by_family: dict[str, dict[str, dict[str, int]]] = {}
    for r in rows:
        e, c, f = r["engine"], classify(r), r["family"]
        counts.setdefault(e, {}).setdefault(c, 0)
        counts[e][c] += 1
        by_family.setdefault(e, {}).setdefault(f, {}).setdefault(c, 0)
        by_family[e][f][c] += 1
    record_ = {
        "schema": 1, "kind": "standard", "name": NAME, "title": TITLE,
        "harness": {"version": HARNESS_VERSION, "bench": env.harness_identity().get("bench"),
                    "forced_env": env.HARNESS_ENV},
        "suite": suite_identity(),
        "bngsim": env.bngsim_identity(), "amici": env.amici_identity(),
        "selection": _selection(args),
        "points": {e: sum(v.values()) for e, v in counts.items()},
        "cases": {e: len({r["case"] for r in rows if r["engine"] == e}) for e in counts},
        "counts": counts, "by_family": by_family,
        "created": dt.datetime.now(dt.UTC).isoformat(),
    }
    results.mkdir(parents=True, exist_ok=True)
    (results / "record.json").write_text(json.dumps(record_, indent=1, default=str) + "\n",
                                         encoding="utf-8")
    for e in ENGINES:
        if e in counts:
            print(f"{e:6} {record_['points'][e]:6} runs  "
                  + " ".join(f"{k}={counts[e][k]}" for k in CLASSES if counts[e].get(k)))
    print(f"wrote {results / 'record.json'}")
    return record_


def add_parser(sub) -> None:
    p = sub.add_parser("discontinuity", help="bngsim's discontinuity suite: bngsim and "
                       "AMICI against exact answers")
    ss = p.add_subparsers(dest="discontinuity_cmd", required=True)

    def selection(q, shard: bool = True) -> None:
        q.add_argument("--case", default="", help="cases whose name contains one of these "
                       "comma-separated strings")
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
                   help="wall seconds one build may take")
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
    q.add_argument("--fresh", action="store_true",
                   help="forget the selected cases' recorded runs and run them again")
    q.set_defaults(fn=run)

    q = ss.add_parser("summarize", help="count the recorded runs and write record.json")
    q.add_argument("--results", type=Path, default=Path("results") / "standards" / NAME)
    q.set_defaults(fn=lambda args: (summarize(args), 0)[1])


__all__ = ["NAME", "TITLE", "HARNESS_VERSION", "CLASSES", "cases", "points", "classify",
           "record", "run_case", "prepare", "run", "summarize", "add_parser"]
