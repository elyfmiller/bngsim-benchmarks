"""The PyBNF child for the fit-net fixed-point jobs.

Runs in the separate PyBNF interpreter (``PYBNF_PYTHON``), never in the bench
worker: importing this module is safe without PyBNF, and all PyBNF imports are
inside ``main``. The parent (``bench.capabilities.fit``) starts it with two
inherited pipes, sends JSON-lines requests, and reads JSON-lines replies:

    {"cmd": "eval", "points": [{"id": "published", "values": [...]}, ...]}
    {"cmd": "quit"}

The child loads the job's configuration once, replaces PyBNF's initial BNGL
models with the backend models ``Algorithm._initialize_models`` builds (the
step that actually selects ``BngsimModel`` vs ``NetModel``), and evaluates each
point through the same ``core.Job`` / ``evaluate_multiple`` path a fit uses.
The model stays loaded across points, so a timing measures objective
evaluations, not process start-up.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import time
from pathlib import Path


def _evaluate(models, config, pset, tag: str) -> float:
    from pybnf.algorithms import core

    with tempfile.TemporaryDirectory(prefix="bench-fit-eval-") as sim_dir:
        job = core.Job(
            models, pset, tag, sim_dir,
            config.config.get("wall_time_sim", 3600), None,
            config.config["normalization"], config.postprocessing, True,
            stochastic_seed_policy=config.config["stochastic_seed"],
        )
        result = core.run_job(job, debug=True)
    if getattr(result, "failed", False) or getattr(result, "simdata", None) is None:
        kinds = {0: "exceeded wall_time_sim", 1: "the simulator crashed",
                 2: "unknown error"}
        kind = kinds.get(getattr(result, "fail_type", None), "no simulation data returned")
        detail = (getattr(result, "traceback", "") or "").strip().splitlines()
        suffix = f" -- {detail[-1]}" if detail else ""
        raise RuntimeError(f"the point failed to simulate: {kind}{suffix}")
    result.normalize(config.config["normalization"])
    result.postprocess_data(config.postprocessing)
    value = config.obj.evaluate_multiple(result.simdata, config.exp_data, pset,
                                         config.constraints)
    if value is None:
        raise RuntimeError("the objective did not evaluate at this point")
    return float(value)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="bench.fitting_driver")
    ap.add_argument("--config", required=True, help="the job's .conf, in its directory")
    ap.add_argument("--request-fd", type=int, required=True)
    ap.add_argument("--response-fd", type=int, required=True)
    args = ap.parse_args(argv)

    from pybnf.algorithms.base import Algorithm
    from pybnf.parse import load_config
    from pybnf.pset import PSet

    conf = Path(args.config)
    os.chdir(conf.parent)
    t0 = time.perf_counter()
    config = load_config(conf.name)
    Path(config.config["output_dir"]).mkdir(parents=True, exist_ok=True)
    load_seconds = time.perf_counter() - t0
    t1 = time.perf_counter()
    dummy = type("BenchInit", (), {})()
    dummy.config = config
    dummy.variables = config.variables
    models = Algorithm._initialize_models(dummy)
    initialize_seconds = time.perf_counter() - t1
    names = [v.name for v in config.variables]

    req = os.fdopen(args.request_fd, "r", encoding="utf-8")
    resp = os.fdopen(args.response_fd, "w", encoding="utf-8", buffering=1)

    def send(obj) -> None:
        resp.write(json.dumps(obj, default=str) + "\n")
        resp.flush()

    send({"ready": True, "variables": names,
          "models": [type(m).__name__ for m in models],
          "load_seconds": load_seconds, "initialize_seconds": initialize_seconds,
          "backend": config.config.get("bngl_backend")})
    for line in req:
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        cmd = msg.get("cmd")
        if cmd == "quit":
            break
        if cmd != "eval":
            send({"error": f"unknown command {cmd!r}"})
            continue
        results = []
        for point in msg.get("points") or []:
            values = point.get("values") or []
            if len(values) != len(names):
                results.append({"id": point.get("id"),
                                "error": f"{len(values)} values for {len(names)} parameters"})
                continue
            pset = PSet([v.set_value(float(x)) for v, x in zip(config.variables, values)])
            t0 = time.perf_counter()
            try:
                value = _evaluate(models, config, pset, str(point.get("id") or "point"))
                results.append({"id": point.get("id"), "objective": value,
                                "seconds": time.perf_counter() - t0})
            except Exception as exc:  # noqa: BLE001 - a point's failure is its result
                results.append({"id": point.get("id"),
                                "error": f"{type(exc).__name__}: {exc}",
                                "seconds": time.perf_counter() - t0})
        send({"results": results})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())