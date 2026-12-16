"""SBML processing success across the simulators that read it.

The question is not "which simulator is right" but two separate ones:

1. **Conversion.** Can BNGsim's ``sbml_to_bngl`` + BNG2.pl and BNG3's
   ``from_sbml`` + ``write_net`` each turn the SBML into a ``.net``? This is
   attempted for every model of the corpus, including one with no state species.
2. **Simulation.** Can each simulator read the original SBML and complete the
   model's protocol through its own SBML path? BNGsim uses ``Model.from_sbml``,
   BNG3 ``from_sbml`` and its native backend, and libRoadRunner, AMICI and COPASI
   their SBML readers. Every engine is attempted independently on every model,
   so a COPASI or AMICI failure is that engine's failure and never invalidates
   another's result. A model with no state species has nothing to compare and
   is not applicable, rather than a failure for every engine.

Agreement is reported per pair over the models where **both** engines succeeded,
so an engine that cannot cope with an SBML file does not change the agreement
denominator. The all-five subset is reported separately. A pairwise disagreement
is a disagreement, not a conversion failure.

``sbml_success_rates`` in ``tests/test_sbml_success.py`` runs the study over
the sweep corpus and records each model's outcome. The accounting is separate
from the sweeps: a simulator that cannot read a model is a failure for that
simulator alone, and never changes another simulator's denominator.
"""

from __future__ import annotations

import concurrent.futures
import multiprocessing
import os
import shutil
import tempfile
from pathlib import Path
from typing import Any

import numpy as np

from bench import sweeps
from bench.capabilities import ode
from bench.capabilities._common import generate_network, run_isolated

ENGINES = ("bngsim", "bng3", "roadrunner", "amici", "copasi")
CONVERTERS = ("bngsim", "bng3")
PAIRS = tuple((a, b) for i, a in enumerate(ENGINES) for b in ENGINES[i + 1:])


def _protocol(entry: dict[str, Any]) -> dict[str, Any]:
    """The corpus entry's ODE protocol, with the sweep's tolerances."""
    problem = sweeps.problem(sweeps.SWEEPS["rr-sbml"], entry)
    return dict(problem.protocol[problem.capabilities[0]])


def _common_protocol(proto: dict[str, Any], census: dict[str, Any]) -> tuple[bool, str]:
    """Whether every engine can be given this protocol through the harness's
    ``.net`` and SBML drivers, and why not when it cannot."""
    if not census.get("compared_species"):
        return False, "no state species to compare"
    if census.get("events"):
        return False, "SBML events (the .net drivers have no event protocol)"
    t0 = float(proto["t_start"])
    if abs(float(proto.get("output_start", t0)) - t0) > 1e-9 * max(1.0, abs(t0)):
        return False, "output starts after the integration start"
    if proto.get("max_step") is not None:
        return False, "the protocol caps the step (not every engine can apply it)"
    if proto.get("reduced_model"):
        return False, "the protocol asks for the conservation-law-reduced model"
    return True, ""


def _bngsim_convert(sbml: Path, species_ids: list[str], proto: dict[str, Any],
                    workdir: Path, timeout: float) -> dict[str, Any]:
    from bngsim.convert import sbml_to_bngl

    workdir.mkdir(parents=True, exist_ok=True)
    report = sbml_to_bngl(
        sbml, workdir / "bngsim.bngl", strict=True,
        t_span=(float(proto["t_start"]), float(proto["t_end"])),
        n_points=int(proto["n_steps"]) + 1)
    net, netgen_seconds = generate_network(
        report.output_text, "generate_network({overwrite=>1})",
        workdir / "bngsim-net", timeout=timeout)
    columns, missing = ode.align_derived(
        species_ids, net.read_text(encoding="utf-8").splitlines(keepends=True))
    return {"net": str(net), "columns": columns, "missing": missing,
            "netgen_seconds": netgen_seconds}


def _bng3_convert(sbml: Path, species_ids: list[str], proto: dict[str, Any],
                  workdir: Path, timeout: float) -> dict[str, Any]:
    from bench import env

    bionetgen = env.import_bng3()
    workdir.mkdir(parents=True, exist_ok=True)
    model = bionetgen.from_sbml(str(sbml))
    model.generate_network()
    net = workdir / "bng3.net"
    model.write_net(str(net))
    columns, missing = ode.align_derived(
        species_ids, net.read_text(encoding="utf-8").splitlines(keepends=True))
    return {"net": str(net), "columns": columns, "missing": missing}


def _bngsim_sbml_trajectory(sbml: Path, species_ids: list[str],
                            proto: dict[str, Any]) -> np.ndarray:
    """BNGsim's own SBML reader and simulator, not its SBML-to-.net converter."""
    eng = ode.BngsimSBML(sbml, species_ids, proto)
    prep = {"format": "sbml", "sbml": sbml, "species_ids": species_ids,
            "proto": proto, "info": {}}
    return ode._checked_trajectory(eng, eng.run(), prep)


def _bng3_sbml_trajectory(sbml: Path, species_ids: list[str],
                          proto: dict[str, Any]) -> np.ndarray:
    """BNG3's own SBML reader and native simulator (``from_sbml``), not the
    network BNG2 derives and not BNG3's optional BNGsim backend."""
    from bench import env

    bionetgen = env.import_bng3()
    model = bionetgen.from_sbml(str(sbml))
    grid = ode.output_times(proto)
    t0 = float(proto["t_start"])
    lead = 0 if np.allclose(grid[0], t0, rtol=0, atol=1e-9 * ode._time_scale(proto)) else 1
    kwargs: dict[str, Any] = {
        "method": "ode", "backend": "native", "t_start": t0,
        "t_end": float(proto["t_end"]),
        "rtol": float(proto["rtol"]), "atol": float(proto["atol"]),
    }
    if lead:
        kwargs["sample_times"] = [t0, *(float(t) for t in grid)]
    else:
        kwargs["n_steps"] = int(proto["n_steps"])
    if proto.get("max_step") is not None:
        kwargs["max_step"] = float(proto["max_step"])
    result = model.simulate(**kwargs)
    missing = [sid for sid in species_ids if sid not in result.observables]
    if missing:
        raise RuntimeError(
            f"BNG3 reports no observable for {len(missing)} compared SBML species "
            f"(e.g. {missing[:3]})")
    traj = np.column_stack([np.asarray(result.observables[sid], dtype=float)
                            for sid in species_ids])
    times = np.asarray(result.time, dtype=float)
    if lead:
        times, traj = times[1:], traj[1:]
    ode.check_times(times, proto)
    return traj


def _reference_trajectory(engine: str, sbml: Path, species_ids: list[str],
                          proto: dict[str, Any], workdir: Path,
                          timeout: float) -> np.ndarray:
    prep = {"format": "sbml", "sbml": sbml, "species_ids": species_ids,
            "proto": proto, "info": {}}
    eng = ode._build_reference(engine, prep, sparse=False,
                               out_prefix=workdir / engine, timeout=timeout)
    return ode._checked_trajectory(eng, eng.run(), prep)


def _isolated_call(fn, budget: float, workdir: Path) -> dict[str, Any]:
    return run_isolated(fn, budget, workdir)


def run_model(task: dict[str, Any]) -> dict[str, Any]:
    """One corpus model: conversion attempts, simulation attempts and the
    pairwise agreements among the engines that succeeded."""
    entry = task["entry"]
    cache = Path(task["cache"])
    workroot = Path(task["work"])
    budget = float(task["engine_budget"])
    conversion_only = bool(task["conversion_only"])
    from bench import amici_cache, fetch

    # The worker normally does this for a job; the study runs outside a worker,
    # so configure the same compiled-AMICI store here. A repeated study (or a
    # later job) with the same cache imports the builds instead of recompiling.
    amici_cache.configure(cache)
    rec: dict[str, Any] = {"id": entry["id"], "model": entry.get("model"),
                           "conversion": {}, "simulation": {}, "agreement": {}}
    workdir = workroot / str(task["index"])
    workdir.mkdir(parents=True, exist_ok=True)
    try:
        sbml = fetch.model_file(entry["source"], cache)
        proto = _protocol(entry)
        try:
            species_ids, census = ode.sbml_species(sbml)
            state_error = None
            no_state = False
        except Exception as exc:  # noqa: BLE001 - recorded, conversion still attempted
            species_ids, census = [], {"compared_species": 0, "events": 0}
            state_error = f"{type(exc).__name__}: {exc}"[:400]
            # No state species is not an engine failure: there is no trajectory
            # to compare. Any other read error is a failure for every engine.
            no_state = "has no state species to compare" in str(exc)
        simple, why = _common_protocol(proto, census)
        rec.update({"state_species": census.get("compared_species", 0),
                    "simple_protocol": simple, "protocol_exclusion": why,
                    "state_error": state_error, "no_state_species": no_state})

        trajectories: dict[str, np.ndarray] = {}
        for engine in CONVERTERS:
            def fn(stage, engine=engine):
                stage("SBML to .net")
                convert = _bngsim_convert if engine == "bngsim" else _bng3_convert
                converted = convert(sbml, species_ids, proto, workdir / engine, budget)
                conv = {"success": True,
                        **{k: v for k, v in converted.items()
                           if k not in ("net", "columns", "missing")}}
                return np.zeros(0), {"conversion": conv}

            out = _isolated_call(fn, budget, workdir / "isolated" / engine)
            if "error" in out:
                rec["conversion"][engine] = {"success": False, "error": out["error"]}
            else:
                rec["conversion"][engine] = out["config"]["conversion"]

        if not conversion_only:
            for engine in ENGINES:
                if no_state:
                    rec["simulation"][engine] = {
                        "success": None, "not_applicable": True,
                        "error": "no state species to compare"}
                    continue
                if state_error is not None:
                    rec["simulation"][engine] = {"success": False,
                                                 "error": state_error}
                    continue

                def fn(stage, engine=engine):
                    stage(f"{engine}: native SBML simulation")
                    if engine == "bngsim":
                        traj = _bngsim_sbml_trajectory(sbml, species_ids, proto)
                    elif engine == "bng3":
                        traj = _bng3_sbml_trajectory(sbml, species_ids, proto)
                    else:
                        traj = _reference_trajectory(
                            engine, sbml, species_ids, proto, workdir / engine, budget)
                    return traj, {"success": True}

                out = _isolated_call(fn, budget, workdir / "isolated" / engine)
                if "error" in out:
                    rec["simulation"][engine] = {"success": False,
                                                 "error": out["error"]}
                else:
                    rec["simulation"][engine] = {"success": True}
                    trajectories[engine] = out["trajectory"]

            atol = float(proto["atol"])
            times = ode.output_times(proto)
            for a, b in PAIRS:
                if a not in trajectories or b not in trajectories:
                    rec["agreement"][f"{a}-{b}"] = None
                    continue
                verdict = ode._verdict(trajectories[a], trajectories[b], atol,
                                       species=species_ids, times=times)
                rec["agreement"][f"{a}-{b}"] = bool(verdict.get("passed"))
    except Exception as exc:  # noqa: BLE001 - one model's failure is a record, not a crash
        rec["error"] = f"{type(exc).__name__}: {exc}"[:500]
    return rec


def _even_sample(entries: list[dict[str, Any]], n: int) -> list[dict[str, Any]]:
    """``n`` entries spread evenly over size, like ``sweeps.sample``."""
    if n <= 0 or n >= len(entries):
        return list(entries)
    ranked = sorted(entries, key=lambda e: (e.get("size", {}).get("species", 0),
                                            e.get("size", {}).get("reactions", 0),
                                            e["id"]))
    if n == 1:
        return [ranked[0]]
    picks = sorted({round(i * (len(ranked) - 1) / (n - 1)) for i in range(n)})
    return [ranked[i] for i in picks]


def summarize(records: list[dict[str, Any]], *, conversion_only: bool = False) -> dict[str, Any]:
    """Per-engine conversion and simulation success rates, and pairwise agreement
    over the models where both engines succeeded."""
    out: dict[str, Any] = {"models": len(records),
                           "conversion": {}, "simulation": {}, "agreement": {}}
    out["conversion_only"] = conversion_only
    out["simple_protocols"] = sum(1 for r in records if r.get("simple_protocol"))
    for engine in CONVERTERS:
        # Every corpus model is an attempt, including one whose record is missing
        # or whose conversion failed; a converter's rate is over the whole corpus.
        ok = [r for r in records
              if r.get("conversion", {}).get(engine, {}).get("success") is True]
        out["conversion"][engine] = {
            "success": len(ok), "attempted": len(records),
            "rate": len(ok) / len(records) if records else None}
    if conversion_only:
        return out
    # Native SBML simulation is attempted for every model with a state species
    # by every engine. A model with no state species has nothing to compare and
    # is reported apart, not as an engine failure. An engine that could not run
    # a model is a failure for that engine; no denominator shrinks.
    simulatable = [r for r in records if not r.get("no_state_species")]
    out["no_state_species"] = len(records) - len(simulatable)
    for engine in ENGINES:
        ok = [r for r in simulatable
              if r.get("simulation", {}).get(engine, {}).get("success") is True]
        out["simulation"][engine] = {
            "success": len(ok), "attempted": len(simulatable),
            "rate": len(ok) / len(simulatable) if simulatable else None}
    for a, b in PAIRS:
        key = f"{a}-{b}"
        both = [r for r in records if r.get("agreement", {}).get(key) is not None]
        agree = [r for r in both if r["agreement"][key]]
        out["agreement"][key] = {
            "agree": len(agree), "compared": len(both),
            "disagree": len(both) - len(agree),
            "rate": len(agree) / len(both) if both else None}
    all_five = [r for r in simulatable if all(
        r.get("simulation", {}).get(e, {}).get("success") is True for e in ENGINES)]
    agree = [r for r in all_five if all(
        r.get("agreement", {}).get(f"{a}-{b}") for a, b in PAIRS)]
    out["all_five"] = {"success": len(all_five), "agree": len(agree),
                       "rate": len(agree) / len(all_five) if all_five else None}
    return out


def _pct(rate: float | None) -> str:
    return "–" if rate is None else f"{100 * rate:.1f}%"


def render(summary: dict[str, Any]) -> str:
    lines = [
        "# SBML conversion and simulation success",
        "",
        f"{summary['models']} corpus models. Conversion to `.net` is attempted for "
        "every model. Native SBML simulation is attempted for every model with a "
        "state species, by each simulator's own SBML path; "
        f"{summary.get('no_state_species', 0)} models have no state species and are "
        "not applicable to a trajectory comparison. Each engine has its own "
        "denominator: a failure of one is not a failure of another.",
        "",
        "## Conversion to `.net` (not a simulation result)",
        "",
        "| converter | succeeded | attempted | success rate |",
        "|---|---:|---:|---:|",
    ]
    for engine in CONVERTERS:
        s = summary["conversion"][engine]
        lines.append(f"| {engine} | {s['success']} | {s['attempted']} | {_pct(s['rate'])} |")
    if not summary.get("conversion_only"):
        lines += ["", "## Native SBML simulation success (models with a state species)",
                  "",
                  "| simulator | succeeded | attempted | success rate |",
                  "|---|---:|---:|---:|"]
        for engine in ENGINES:
            s = summary["simulation"][engine]
            lines.append(f"| {engine} | {s['success']} | {s['attempted']} | "
                         f"{_pct(s['rate'])} |")
        lines += ["", "## Pairwise agreement (both simulators succeeded)",
                  "",
                  "| pair | agree | disagree | compared | agreement rate |",
                  "|---|---:|---:|---:|---:|"]
        for a, b in PAIRS:
            s = summary["agreement"][f"{a}-{b}"]
            lines.append(f"| {a} vs {b} | {s['agree']} | {s['disagree']} | "
                         f"{s['compared']} | {_pct(s['rate'])} |")
        a5 = summary["all_five"]
        lines += ["", f"All five simulators succeeded on {a5['success']} models; "
                  f"all pairwise comparisons agreed on {a5['agree']} "
                  f"({_pct(a5['rate'])} of the all-five subset)."]
    return "\n".join(lines) + "\n"


def corpus_entries(root: str | Path, corpus: str = "biomodels",
                   sample: int | None = None,
                   match: tuple[str, ...] = ()) -> list[dict[str, Any]]:
    """The corpus's entries, optionally filtered and spread evenly over size."""
    doc = sweeps.load_corpus(Path(root) / "sweeps", corpus)
    entries = list(doc["models"])
    if match:
        entries = [e for e in entries if any(m in e["id"] for m in match)]
    if sample:
        entries = _even_sample(entries, sample)
    return entries


def run_study(entries: list[dict[str, Any]], *, cache: str | Path,
              work: str | Path | None = None, engine_budget: float = 300.0,
              conversion_only: bool = False, workers: int = 1,
              progress=None) -> list[dict[str, Any]]:
    """Run the study over ``entries`` and return one record per model.

    ``work`` keeps the per-model work directories; by default a temporary
    directory is removed afterwards. ``progress(done, total)`` is called as
    models finish. With ``workers`` > 1, models run in separate processes, each
    isolating its engine calls.
    """
    keep = work is not None
    workroot = Path(work) if keep else Path(
        tempfile.mkdtemp(prefix="sbml-success-", dir=os.environ.get("TMPDIR")))
    workroot.mkdir(parents=True, exist_ok=True)
    tasks = [{"index": i, "entry": e, "cache": str(cache), "work": str(workroot),
              "engine_budget": engine_budget, "conversion_only": conversion_only}
             for i, e in enumerate(entries)]
    records: list[dict[str, Any]] = []
    try:
        if workers > 1:
            ctx = multiprocessing.get_context("spawn")
            with concurrent.futures.ProcessPoolExecutor(
                    max_workers=workers, mp_context=ctx) as pool:
                futures = {pool.submit(run_model, t): t["entry"]["id"] for t in tasks}
                for i, fut in enumerate(concurrent.futures.as_completed(futures), 1):
                    try:
                        records.append(fut.result())
                    except Exception as exc:  # noqa: BLE001 - a worker-level failure
                        records.append({"id": futures[fut],
                                        "error": f"{type(exc).__name__}: {exc}"[:500],
                                        "conversion": {}, "simulation": {},
                                        "agreement": {}})
                    if progress:
                        progress(i, len(tasks))
        else:
            for i, t in enumerate(tasks, 1):
                records.append(run_model(t))
                if progress:
                    progress(i, len(tasks))
    finally:
        if not keep:
            shutil.rmtree(workroot, ignore_errors=True)
    records.sort(key=lambda r: r["id"])
    return records
