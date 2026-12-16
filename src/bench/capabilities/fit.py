"""Parameter fitting with PyBioNetFit (PyBNF), on curated BNGL-Models jobs
(docs/DESIGN.md §3.5).

Each member is a published fitting job: its model, configuration and data are
pinned file by file, and its published parameter point is the first of a fixed
set of objective evaluations. Three results per job:

1. **fixed-point correctness** -- evaluate PyBNF's objective with the bngsim
   backend and the legacy BioNetGen backend at the same points (the published
   point plus a seeded sample). Deterministic, so optimizer randomness does not
   enter. The two backends must agree within ``VERDICT``.
2. **paired cost per objective evaluation** -- the same points, in one
   interleaved timing, one pass over the points per repetition, reported per
   evaluation. The model is loaded once per backend, so this is the cost of an
   objective evaluation inside a fit, not process start-up.
3. **end-to-end fits** -- the job's committed configuration at its fixed
   iteration budget, one run per backend, each its own job on the same node
   type. Seeds, worker count and ``stop_tolerance = 0`` are fixed and recorded,
   so the two fits are comparable and repeatable.

PyBNF is not in the pixi environment; it runs in ``PYBNF_PYTHON``
(``tools/provision_pybnf.py``), with its bngsim build checked against the
suite's. The fixed-point driver (``bench.fitting_driver``) loads the job once
per backend and evaluates points through PyBNF's own ``core.Job`` and
``evaluate_multiple`` path; it is not a reimplementation of the objective.
"""

from __future__ import annotations

import json
import os
import re
import select
import shutil
import signal
import subprocess
import time
from pathlib import Path
from typing import Any

import numpy as np

from .. import env, fetch
from ..jobs import CORRECTNESS, TIMING, Job
from ..specs import Problem
from ..timing import absolute_time_stats, round_robin_interleaved
from ._common import outcome

CAPABILITY = "fit"
HARNESS_VERSION = "1"
ENGINES = "bngsim-vs-bionetgen"
FIXED_SETTING = "fixed-points"
END_SETTING = "end-to-end"
BACKENDS = ("bngsim", "bionetgen")
TIMING_PROTOCOL = {"warmup_rounds": 1, "min_rounds": 5, "max_rounds": 20,
                   "budget_seconds": 120.0}
REPRO_CHECK_VERSION = 1
VERDICT = {"rtol": 1e-5, "atol": 1e-8,
           "agreement": "|a-b| <= atol + rtol*max(|a|,|b|) per fixed point"}
TIMED_AFTER = ("PASS",)


def _fit(problem: Problem) -> dict[str, Any]:
    return problem.protocol_for(CAPABILITY)


def jobs(problem: Problem) -> list[Job]:
    if problem.source.get("format") != "bngl" or "fit" not in problem.capabilities:
        return []
    proto = _fit(problem)
    base = {
        "harness": f"{CAPABILITY}/{HARNESS_VERSION}",
        "source_sha256": problem.source["sha256"],
        "job": {k: proto[k] for k in ("job", "conf", "model", "files")},
        "points": proto["points"],
        "optimizer": proto["optimizer"],
        "budget": proto["budget"],
        "parallel_count": int(proto["parallel_count"]),
        "seed": int(proto.get("seed", 1)),
        "fixed_iterations": bool(proto.get("fixed_iterations", True)),
        "pybnf": env.pybnf_fingerprint(),
    }
    est = proto.get("planning") or {}
    fixed_c = float(est.get("fixed_correctness", 600.0))
    fixed_t = float(est.get("fixed_timing", 900.0))
    fit_est = float(est.get("end_to_end", 3600.0))
    correctness = Job(
        CAPABILITY, problem.id, ENGINES, FIXED_SETTING, CORRECTNESS,
        definition={**base, "verdict": VERDICT},
        est_seconds=fixed_c, timeout_seconds=max(1800.0, 4.0 * fixed_c),
    )
    timing = Job(
        CAPABILITY, problem.id, ENGINES, FIXED_SETTING, TIMING,
        definition={**base, "timing": TIMING_PROTOCOL,
                    "timing_check": REPRO_CHECK_VERSION},
        est_seconds=fixed_t, timeout_seconds=max(1800.0, 4.0 * fixed_t),
        requires=correctness.id, requires_outcomes=TIMED_AFTER,
    )
    out = [correctness, timing]
    for backend in BACKENDS:
        out.append(Job(
            CAPABILITY, problem.id, backend, END_SETTING, TIMING,
            definition={**base, "backend": backend},
            est_seconds=fit_est, timeout_seconds=max(3600.0, 4.0 * fit_est),
            requires=correctness.id, requires_outcomes=TIMED_AFTER,
            # A fit uses its recorded parallel_count; pinning it to one CPU would
            # measure time-sliced workers, and another job beside it would too.
            whole_node=True,
        ))
    return out


# --------------------------------------------------------------------------- #
# Staging the pinned job
# --------------------------------------------------------------------------- #
def _stage_job(problem: Problem, ctx: dict[str, Any], dest: Path) -> Path:
    """Copy exactly the files the spec pins into ``dest``."""
    proto = _fit(problem)
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name, sha in (proto["files"] or {}).items():
        source = {**problem.source, "path": f"{proto['job']}/{name}", "sha256": sha}
        cached = fetch.model_file(source, ctx["cache_dir"])
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(cached, target)
    return dest


def _set_conf(text: str, key: str, value: Any) -> str:
    pattern = rf"(?m)^{re.escape(key)}\s*=.*$"
    line = f"{key} = {value}"
    if re.search(pattern, text):
        return re.sub(pattern, line, text)
    return text.rstrip("\n") + f"\n{line}\n"


def _write_conf(problem: Problem, dest: Path, backend: str) -> Path:
    """The job's conf, with only the backend, output, worker count, seed and
    stopping rule changed. The committed budget and refine settings stay."""
    proto = _fit(problem)
    conf = dest / proto["conf"]
    text = conf.read_text(encoding="utf-8")
    text = _set_conf(text, "bngl_backend", backend)
    text = _set_conf(text, "output_dir", dest / "output")
    text = _set_conf(text, "parallel_count", int(proto["parallel_count"]))
    text = _set_conf(text, "random_seed", int(proto.get("seed", 1)))
    text = _set_conf(text, "verbosity", 0)
    if proto.get("fixed_iterations", True):
        text = _set_conf(text, "stop_tolerance", 0)
    conf.write_text(text, encoding="utf-8")
    return conf


def _points_path(problem: Problem) -> Path:
    rel = Path(_fit(problem)["points"]["path"])
    here = Path(problem.path).resolve().parent
    for candidate in (here / rel, here.parent / rel, Path.cwd() / "problems" / rel):
        if candidate.exists():
            return candidate
    raise FileNotFoundError(f"fixed-point table {rel} for {problem.id}")


def _points(problem: Problem) -> tuple[list[str], list[dict[str, Any]]]:
    import hashlib

    proto = _fit(problem)
    path = _points_path(problem)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != proto["points"]["sha256"]:
        raise ValueError(f"{path}: sha256 {digest} does not match the spec's "
                         f"{proto['points']['sha256']}")
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data["parameters"]), list(data["points"])


# --------------------------------------------------------------------------- #
# The persistent PyBNF child
# --------------------------------------------------------------------------- #
class PyBNFSession:
    """One loaded PyBNF job in the separate interpreter, driven over pipes."""

    def __init__(self, conf: Path, *, workdir: Path, backend: str,
                 startup_timeout: float = 1800.0):
        self.conf, self.workdir, self.backend = conf, Path(workdir), backend
        req_r, req_w = os.pipe()
        resp_r, resp_w = os.pipe()
        child_env = dict(os.environ)
        src = Path(__file__).resolve().parents[2]
        child_env["PYTHONPATH"] = str(src) + (
            os.pathsep + child_env["PYTHONPATH"] if child_env.get("PYTHONPATH") else "")
        if child_env.get("BNGPATH"):
            child_env["BNGPATH"] = str(env.bng_launch_tree(Path(workdir) / "bng"))
        child_env["PYTHONUNBUFFERED"] = "1"
        log = (Path(workdir) / "pybnf-driver.log").open("ab")
        self._log = log
        cmd = [str(env.pybnf_python()), "-m", "bench.fitting_driver",
               "--config", conf.name, "--request-fd", str(req_r),
               "--response-fd", str(resp_w)]
        self.proc = subprocess.Popen(
            cmd, cwd=conf.parent, env=child_env, pass_fds=(req_r, resp_w),
            stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        os.close(req_r)
        os.close(resp_w)
        self._req = os.fdopen(req_w, "w", encoding="utf-8", buffering=1)
        self._resp_fd = resp_r
        self._buf = b""
        try:
            ready = self._read(startup_timeout)
            if not ready.get("ready"):
                raise RuntimeError(f"PyBNF driver did not start: {ready}")
        except Exception:
            # The child may have failed before it could answer (a bad import, a
            # model that will not load): do not leave it running or its pipes open.
            self.close()
            raise
        self.info = ready

    def _read(self, timeout: float) -> dict[str, Any]:
        end = time.monotonic() + timeout
        while b"\n" not in self._buf:
            left = end - time.monotonic()
            if left <= 0:
                raise TimeoutError(f"PyBNF driver timed out after {timeout:g} s "
                                   f"({self._tail()})")
            ready, _, _ = select.select([self._resp_fd], [], [], left)
            if not ready:
                continue
            chunk = os.read(self._resp_fd, 65536)
            if not chunk:
                raise RuntimeError(f"PyBNF driver closed its pipe ({self._tail()})")
            self._buf += chunk
        line, self._buf = self._buf.split(b"\n", 1)
        return json.loads(line.decode("utf-8"))

    def _tail(self) -> str:
        try:
            return self._log.name and Path(self._log.name).read_text(
                encoding="utf-8", errors="replace")[-500:]
        except OSError:
            return "no log"

    def evaluate(self, points: list[dict[str, Any]], *, timeout: float = 1800.0
                 ) -> list[dict[str, Any]]:
        self._req.write(json.dumps({"cmd": "eval", "points": points}) + "\n")
        self._req.flush()
        reply = self._read(timeout)
        if "error" in reply:
            raise RuntimeError(reply["error"])
        return reply["results"]

    def close(self) -> None:
        try:
            if self.proc.poll() is None:
                self._req.write(json.dumps({"cmd": "quit"}) + "\n")
                self._req.flush()
        except (BrokenPipeError, OSError, ValueError):
            pass
        try:
            self._req.close()
        except OSError:
            pass
        try:
            self.proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(os.getpgid(self.proc.pid), signal.SIGKILL)
            except OSError:
                self.proc.kill()
            self.proc.wait()
        try:
            os.close(self._resp_fd)
        except OSError:
            pass
        self._log.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


def _start_session(problem: Problem, ctx: dict[str, Any], backend: str,
                   name: str) -> PyBNFSession:
    dest = Path(ctx["workdir"]) / name
    _stage_job(problem, ctx, dest)
    conf = _write_conf(problem, dest, backend)
    return PyBNFSession(conf, workdir=dest, backend=backend)


def _evaluate(session: PyBNFSession, parameters: list[str],
              points: list[dict[str, Any]]) -> tuple[list[str], np.ndarray]:
    if list(session.info.get("variables") or []) != list(parameters):
        raise RuntimeError(
            f"the job's variables {session.info.get('variables')} are not the "
            f"points' parameters {parameters}")
    results = session.evaluate(points)
    if len(results) != len(points):
        raise RuntimeError(f"the driver returned {len(results)} results for "
                           f"{len(points)} points")
    ids, values = [], []
    for point, result in zip(points, results):
        if result.get("error"):
            raise RuntimeError(f"point {point['id']}: {result['error']}")
        ids.append(str(point["id"]))
        values.append(float(result["objective"]))
    return ids, np.asarray(values, dtype=float)


def _agreement(a: np.ndarray, b: np.ndarray) -> dict[str, Any]:
    a, b = np.asarray(a, float), np.asarray(b, float)
    finite = np.isfinite(a) & np.isfinite(b)
    diff = np.abs(a - b)
    tol = VERDICT["atol"] + VERDICT["rtol"] * np.maximum(np.abs(a), np.abs(b))
    passed = bool(a.shape == b.shape and a.size and np.all(finite) and np.all(diff <= tol))
    peak = float(np.max(np.abs(b))) if b.size else 0.0
    return {"passed": passed, "n_cells": int(a.size),
            "n_failed": int(np.sum(~finite | (diff > tol))),
            "max_abs_diff": float(np.max(diff)) if diff.size else None,
            "max_err_over_peak": float(np.max(diff) / peak) if peak else None,
            "max_rel": float(np.max(diff[finite] / np.maximum(np.abs(b[finite]), 1e-300)))
            if np.any(finite) else None}


# --------------------------------------------------------------------------- #
# Fixed points: correctness and paired per-evaluation timing
# --------------------------------------------------------------------------- #
def run_correctness(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    try:
        parameters, points = _points(problem)
    except Exception as exc:  # noqa: BLE001 - bad test input
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"}
    sessions: dict[str, PyBNFSession] = {}
    errors: dict[str, str] = {}
    values: dict[str, np.ndarray] = {}
    ids: list[str] = []
    for backend in BACKENDS:
        try:
            sessions[backend] = _start_session(problem, ctx, backend, f"fixed-{backend}")
        except Exception as exc:  # noqa: BLE001
            errors[backend] = f"{type(exc).__name__}: {exc}"
    try:
        for backend, session in sessions.items():
            try:
                ids, values[backend] = _evaluate(session, parameters, points)
            except Exception as exc:  # noqa: BLE001
                errors[backend] = f"{type(exc).__name__}: {exc}"
    finally:
        for session in sessions.values():
            session.close()
    verdicts: dict[str, Any] = {}
    passed = None
    if "bngsim" in values and "bionetgen" in values:
        verdicts["bionetgen"] = _agreement(values["bngsim"], values["bionetgen"])
        passed = verdicts["bionetgen"]["passed"]
    bn_error = errors.get("bngsim")
    ref_errors = {k: v for k, v in errors.items() if k != "bngsim"}
    result = outcome(bn_error, ref_errors, 1, passed)
    rec: dict[str, Any] = {
        "outcome": result,
        "measurements": {
            "points": ids or [p["id"] for p in points],
            "parameters": {"names": parameters, "n": len(parameters)},
            "objective": "PyBioNetFit reduced objective (evaluate_multiple)",
            "sessions": {k: v.info for k, v in sessions.items()},
        },
    }
    if verdicts:
        rec["verdicts"] = verdicts
    for name, err in errors.items():
        rec[f"{name}_error"] = err
    if "bngsim" in values and "bionetgen" in values:
        rec["_trajectories"] = {"point_ids": np.asarray(ids, dtype=str),
                                "bngsim": values["bngsim"],
                                "bionetgen": values["bionetgen"]}
    return rec


def run_timing(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    try:
        parameters, points = _points(problem)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"}
    sessions: dict[str, PyBNFSession] = {}
    errors: dict[str, str] = {}
    for backend in BACKENDS:
        try:
            sessions[backend] = _start_session(problem, ctx, backend,
                                               f"timing-{backend}")
        except Exception as exc:  # noqa: BLE001
            errors[backend] = f"{type(exc).__name__}: {exc}"
    if errors:
        for session in sessions.values():
            session.close()
        result = outcome(errors.get("bngsim"),
                         {k: v for k, v in errors.items() if k != "bngsim"}, 1, None)
        return {"outcome": result, **{f"{k}_error": v for k, v in errors.items()}}
    try:
        anchors: dict[str, np.ndarray] = {}
        first: dict[str, float] = {}
        n = len(points)
        for backend, session in sessions.items():
            t0 = time.perf_counter()
            _, anchors[backend] = _evaluate(session, parameters, points)
            first[backend] = (time.perf_counter() - t0) / n
        runs = {backend: (lambda session=session: session.evaluate(points))
                for backend, session in sessions.items()}

        def capture(result):
            return np.asarray([float(r["objective"]) for r in result], dtype=float)

        reps = round_robin_interleaved(
            runs, captures={name: capture for name in runs},
            **job.definition["timing"])
        per_eval = {name: np.asarray(reps["engines"][name]["seconds"], dtype=float) / n
                    for name in runs}
        times = absolute_time_stats(per_eval)
        repro = {}
        for name in runs:
            checks = []
            for got in reps["engines"][name].get("outputs", []):
                checks.append(_agreement(anchors[name], got))
            repro[name] = {"passed": bool(checks) and all(c["passed"] for c in checks),
                           "checks": checks}
        reproducible = all(r["passed"] for r in repro.values())
        return {
            "outcome": "PASS" if reproducible else "NOT_REPRODUCIBLE",
            "measurements": {
                "points": [p["id"] for p in points],
                "parameters": {"names": parameters, "n": len(parameters)},
                "objective": "PyBioNetFit reduced objective (evaluate_multiple)",
                "sessions": {k: v.info for k, v in sessions.items()},
                "engine_roles": {
                    "bngsim": "warm, in-process (PyBNF BngsimModel)",
                    "bionetgen": "warm, in-process (PyBioNetFit NetModel; BNG2.pl per evaluation)"},
                "times": times,
                "per_evaluation": times,
                "first_solve": {k: {"seconds": v, "from": "PyBioNetFit session"}
                                for k, v in first.items()},
                "presim": {k: {"load_seconds": v.info.get("load_seconds"),
                                "codegen_seconds": v.info.get("initialize_seconds"),
                                "role": "warm, in-process (PyBioNetFit session)"}
                           for k, v in sessions.items()},
                "reproducibility": repro,
                "repetitions": {"rounds": reps["rounds"],
                                "warmup_rounds": reps["warmup_rounds"],
                                "pass_seconds": {k: reps["engines"][k]["seconds"]
                                                 for k in runs},
                                "per_evaluation_seconds": per_eval},
            },
        }
    finally:
        for session in sessions.values():
            session.close()


# --------------------------------------------------------------------------- #
# End-to-end fits
# --------------------------------------------------------------------------- #
def _run_process(cmd: list[str], *, cwd: Path, env_: dict[str, str], log: Path,
                 timeout: float) -> tuple[int | None, bool, float]:
    with log.open("ab") as out:
        t0 = time.perf_counter()
        proc = subprocess.Popen(cmd, cwd=cwd, env=env_, stdout=out,
                                stderr=subprocess.STDOUT, start_new_session=True)
        try:
            proc.wait(timeout=timeout)
            return proc.returncode, False, time.perf_counter() - t0
        except subprocess.TimeoutExpired:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except OSError:
                proc.kill()
            proc.wait()
            return None, True, time.perf_counter() - t0


def parse_sorted_params(path: Path) -> dict[str, Any]:
    """The first (best) row of PyBNF's ``sorted_params_final.txt``."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    header = None
    for line in lines:
        cells = line.lstrip("#").strip().split("\t")
        if "Obj" in cells:
            header = cells
            continue
        if header is None or not line.strip() or line.startswith("#"):
            continue
        cells = line.strip().split("\t")
        if len(cells) < len(header):
            cells = line.split()
        row = dict(zip(header, cells))
        try:
            objective = float(row["Obj"])
        except (KeyError, ValueError):
            continue
        params = {}
        for key, value in row.items():
            if key in ("Obj", "Simulation", "#", ""):
                continue
            try:
                params[key] = float(value)
            except ValueError:
                pass
        return {"objective": objective, "parameters": params,
                "simulation": row.get("Simulation")}
    raise ValueError(f"{path}: no sorted parameter row with an Obj column")


def parse_information_criteria(path: Path) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line or line.startswith("#"):
            continue
        cells = line.split("\t")
        if len(cells) != 2:
            continue
        key, value = cells
        try:
            out[key] = float(value)
        except ValueError:
            out[key] = value
    return out


def _fit_output_dir(problem: Problem, dest: Path) -> Path:
    return dest / "output"


def run_end_to_end(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    backend = (job.definition or {}).get("backend")
    if backend not in BACKENDS:
        return {"outcome": "BAD_TEST", "error": f"unknown backend {backend!r}"}
    try:
        dest = Path(ctx["workdir"]) / f"end-{backend}"
        _stage_job(problem, ctx, dest)
        conf = _write_conf(problem, dest, backend)
    except Exception as exc:  # noqa: BLE001
        return {"outcome": "BAD_TEST", "error": f"{type(exc).__name__}: {exc}"}
    child_env = dict(os.environ)
    src = Path(__file__).resolve().parents[2]
    child_env["PYTHONPATH"] = str(src) + (
        os.pathsep + child_env["PYTHONPATH"] if child_env.get("PYTHONPATH") else "")
    if child_env.get("BNGPATH"):
        child_env["BNGPATH"] = str(env.bng_launch_tree(dest / "bng"))
    child_env["PYTHONUNBUFFERED"] = "1"
    log = Path(ctx["workdir"]) / f"end-{backend}.log"
    cmd = [str(env.pybnf_python()), "-m", "pybnf", "-c", conf.name]
    rc, timed_out, seconds = _run_process(
        cmd, cwd=dest, env_=child_env, log=log, timeout=float(job.timeout_seconds))
    tail = log.read_text(encoding="utf-8", errors="replace")[-1000:] if log.exists() else ""
    if timed_out:
        return {"outcome": "TIMEOUT", "error": f"stopped after {job.timeout_seconds:g} s",
                "measurements": {"backend": backend, "wall_seconds": seconds,
                                 "log_tail": tail}}
    if rc != 0:
        result = "EXCEPTION" if backend == "bngsim" else "REFERENCE_FAILED"
        return {"outcome": result, "error": f"pybnf exited {rc}",
                "measurements": {"backend": backend, "wall_seconds": seconds,
                                 "returncode": rc, "log_tail": tail}}
    out = _fit_output_dir(problem, dest)
    try:
        best = parse_sorted_params(out / "Results" / "sorted_params_final.txt")
    except Exception as exc:  # noqa: BLE001 - a fit with no readable result is a failure
        return {"outcome": "EXCEPTION" if backend == "bngsim" else "REFERENCE_FAILED",
                "error": f"{type(exc).__name__}: {exc}",
                "measurements": {"backend": backend, "wall_seconds": seconds,
                                 "returncode": rc, "log_tail": tail}}
    info = {}
    ic = out / "Results" / "information_criteria.txt"
    if ic.exists():
        try:
            info = parse_information_criteria(ic)
        except OSError:
            info = {}
    proto = _fit(problem)
    return {
        "outcome": "PASS",
        "measurements": {
            "backend": backend,
            # One fit is one timed unit; the generic timing table reads `times`.
            "times": {backend: {"median_seconds": seconds, "ci_low": seconds,
                                "ci_high": seconds, "confidence": 0.95,
                                "rounds": 1}},
            "repetitions": {"rounds": 1, "warmup_rounds": 0},
            "reproducibility": {backend: {"passed": True}},
            "engine_roles": {backend: "fresh subprocess (PyBNF)"},
            "first_solve": {},
            "final_objective": best["objective"],
            "best_parameters": best["parameters"],
            "simulation": best.get("simulation"),
            "log_likelihood": info.get("log_likelihood"),
            "information_criteria": info,
            "budget": proto["budget"],
            "parallel_count": int(proto["parallel_count"]),
            "random_seed": int(proto.get("seed", 1)),
            "fixed_iterations": bool(proto.get("fixed_iterations", True)),
            "wall_seconds": seconds,
            "returncode": rc,
            "log_tail": tail,
        },
    }


def run(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    if job.setting == FIXED_SETTING:
        if job.kind == CORRECTNESS:
            return run_correctness(job, problem, ctx)
        if job.kind == TIMING:
            return run_timing(job, problem, ctx)
    if job.setting == END_SETTING and job.kind == TIMING:
        return run_end_to_end(job, problem, ctx)
    return {"outcome": "BAD_TEST", "error": f"unknown fit job {job.setting}/{job.kind}"}


def rescore(job: Job, record: dict[str, Any], arrays: dict[str, np.ndarray]
            ) -> dict[str, Any]:
    """Recompute the fixed-point verdict from stored objective vectors."""
    a, b = arrays["bngsim"], arrays["bionetgen"]
    verdict = _agreement(a, b)
    return {"verdicts": {"bionetgen": verdict},
            "outcome": "PASS" if verdict["passed"] else "DIFF"}


def report_fields(kind: str, m: dict[str, Any]) -> dict[str, Any]:
    if kind == CORRECTNESS:
        return {"fixed_points": len(m.get("points") or []),
                "parameters": m.get("parameters")}
    if m.get("backend"):
        return {k: m.get(k) for k in ("backend", "final_objective", "log_likelihood",
                                      "best_parameters", "budget", "parallel_count",
                                      "random_seed", "wall_seconds")}
    return {"points": len(m.get("points") or []),
            "per_evaluation": m.get("per_evaluation")}


__all__ = ["CAPABILITY", "HARNESS_VERSION", "ENGINES", "FIXED_SETTING",
           "END_SETTING", "BACKENDS", "VERDICT", "TIMING_PROTOCOL", "jobs", "run",
           "run_correctness", "run_timing", "run_end_to_end", "rescore",
           "report_fields", "parse_sorted_params", "parse_information_criteria",
           "PyBNFSession"]