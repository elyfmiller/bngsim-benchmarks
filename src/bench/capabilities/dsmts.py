"""DSMTS conformance: BNGsim's exact SSA against the suite's published moments.

One job per DSMTS-proper case (``opt_in="dsmts"``, so an ordinary ``bench run``
leaves the 39 cases out). The case's SBML and its published mean/sd CSVs come
from the pinned corpus (``bench.dsmts``), and BNGsim draws ``replicates`` exact
SSA trajectories from the case's seed. The verdict is the suite's own:

```
Z_t = sqrt(N) * (observed_mean - expected_mean) / expected_sd
Y_t = sqrt(N/2) * (observed_var / expected_var - 1)
```

per variable and time point, with ``mean_range``/``sd_range`` from the case's
settings. A case passes when no variable has more than one Z exceedance and one
Y exceedance; ``strict_pass`` requires none. Cells whose published SD is zero
are skipped, as the suite's runner does. Two bngsim-documented annotations are
carried in the specs: ``y_test_noise_dominates`` (case 00003, a heavy-tailed
extinction regime) and ``z_test_oracle_offset`` (case 00033, an O(1/N) offset in
the published mean). They are recorded, and their failures are reported, but do
not count against the case, exactly as in bngsim's own DSMTS harness.

Outcomes use the standard vocabulary: PASS/DIFF for a case that ran, UNSUPPORTED
for a model BNGsim refuses, BAD_TEST for a malformed/missing corpus input, and
EXCEPTION for a simulator/harness failure. No timing job: this is a correctness
conformance set.
"""

from __future__ import annotations

import csv
import time
from pathlib import Path
from typing import Any

import numpy as np

from .. import dsmts as corpus
from ..jobs import CORRECTNESS, Job
from ..specs import Problem

CAPABILITY = "dsmts"
HARNESS_VERSION = corpus.HARNESS_VERSION
ENGINES = "bngsim"
SETTING = "dsmts"
DEFAULT_REPLICATES = corpus.DEFAULT_REPLICATES
DEFAULT_SEED = corpus.DEFAULT_SEED


def protocol(problem: Problem) -> dict[str, Any]:
    p = dict(problem.protocol_for(CAPABILITY))
    p.setdefault("replicates", DEFAULT_REPLICATES)
    p.setdefault("seed", DEFAULT_SEED)
    return p


def jobs(problem: Problem) -> list[Job]:
    if problem.source.get("format") != "sbml":
        return []
    proto = protocol(problem)
    definition = {
        "harness": f"{CAPABILITY}/{HARNESS_VERSION}",
        "source_sha256": problem.source["sha256"],
        "protocol": proto,
        "corpus": {
            "source": corpus.SOURCE,
            "commit": corpus.SUITE_COMMIT,
            "describe": corpus.SUITE_DESCRIBE,
        },
    }
    return [
        Job(
            CAPABILITY,
            problem.id,
            ENGINES,
            SETTING,
            CORRECTNESS,
            definition=definition,
            est_seconds=120.0,
            timeout_seconds=3600.0,
            opt_in=CAPABILITY,
        )
    ]


def _read_dsmts_csv(path: Path) -> tuple[list[str], np.ndarray]:
    with path.open(encoding="utf-8") as fh:
        rows = [r for r in csv.reader(fh) if r]
    header = [c.strip().strip('"') for c in rows[0]]
    data = np.array([[float(c) for c in r] for r in rows[1:]], dtype=float)
    return header, data


def _variable_sources(model, result, variables: list[str]) -> list[tuple[str, int]]:
    """Each DSMTS variable's source: a species column (amount-scaled) or an
    observable column. A species the loader holds fixed is read through its
    same-named observable, which carries the assignment-rule value."""
    species_names = list(result.species_names)
    observable_names = list(result.observable_names)
    sp_data = model._core.codegen_data()["species"]
    fixed = [bool(s.get("fixed", False)) for s in sp_data]
    out: list[tuple[str, int]] = []
    for var in variables:
        sp_col = species_names.index(var) if var in species_names else -1
        if sp_col >= 0 and not fixed[sp_col]:
            out.append(("species", sp_col))
        elif var in observable_names:
            out.append(("obs", observable_names.index(var)))
        elif sp_col >= 0:
            out.append(("species", sp_col))
        else:
            raise RuntimeError(
                f"variable {var!r} not in species {species_names} or observables {observable_names}"
            )
    return out


def _columns(result, sources: list[tuple[str, int]], scales: np.ndarray) -> np.ndarray:
    """The selected variables as ``(replicates, time, variables)`` in amount units.

    A single ``Result`` is 2-D ``(time, columns)``; ``run_replicates`` is 3-D.
    """
    species = np.asarray(result.species, dtype=float)
    observables = np.asarray(result.observables, dtype=float)
    if species.ndim == 2:
        species = species[None]
        observables = observables[None]
    cols = np.empty((species.shape[0], species.shape[1], len(sources)), dtype=float)
    for j, (kind, col) in enumerate(sources):
        if kind == "species":
            cols[:, :, j] = species[:, :, col] * scales[col]
        else:
            cols[:, :, j] = observables[:, :, col]
    return cols


def _z_y(
    observed: np.ndarray,
    expected_mean: np.ndarray,
    expected_sd: np.ndarray,
    mean_range: list[float],
    sd_range: list[float],
    times: np.ndarray | None = None,
) -> dict[str, Any]:
    """One variable's DSMTS Z/Y statistics from an ensemble ``(replicates, time)``."""
    n = observed.shape[0]
    return _z_y_moments(
        n,
        observed.mean(axis=0),
        observed.var(axis=0, ddof=1),
        expected_mean,
        expected_sd,
        mean_range,
        sd_range,
        times,
    )


def _z_y_moments(
    n: int,
    mean: np.ndarray,
    var: np.ndarray,
    expected_mean: np.ndarray,
    expected_sd: np.ndarray,
    mean_range: list[float],
    sd_range: list[float],
    times: np.ndarray | None = None,
) -> dict[str, Any]:
    """One variable's DSMTS Z/Y statistics from its sample moments.

    The expected arrays are ``(time,)``. A zero expected SD makes the statistic
    undefined and the point is skipped, as the suite's runner does.
    """
    n_time = mean.shape[0]
    t_values = np.arange(n_time) if times is None else np.asarray(times)
    var = np.maximum(var, 0.0)
    mask = expected_sd > 0
    z = np.full(n_time, np.nan)
    y = np.full(n_time, np.nan)
    z[mask] = np.sqrt(n) * (mean[mask] - expected_mean[mask]) / expected_sd[mask]
    expected_var = expected_sd * expected_sd
    y[mask] = np.sqrt(n / 2.0) * (var[mask] / expected_var[mask] - 1.0)
    z_failures, y_failures = [], []
    for i in range(n_time):
        if mask[i] and not (mean_range[0] <= z[i] <= mean_range[1]):
            z_failures.append(
                {
                    "t_idx": i,
                    "t": float(t_values[i]),
                    "z": float(z[i]),
                    "obs_mean": float(mean[i]),
                    "exp_mean": float(expected_mean[i]),
                    "exp_sd": float(expected_sd[i]),
                }
            )
        if mask[i] and not (sd_range[0] <= y[i] <= sd_range[1]):
            y_failures.append(
                {
                    "t_idx": i,
                    "t": float(t_values[i]),
                    "y": float(y[i]),
                    "obs_var": float(var[i]),
                    "exp_var": float(expected_var[i]),
                }
            )
    return {
        "z_min": float(np.nanmin(z)) if mask.any() else None,
        "z_max": float(np.nanmax(z)) if mask.any() else None,
        "y_min": float(np.nanmin(y)) if mask.any() else None,
        "y_max": float(np.nanmax(y)) if mask.any() else None,
        "n_z_skipped_sigma0": int(np.sum(~mask)),
        "n_y_skipped_sigma0": int(np.sum(~mask)),
        "n_z_failures": len(z_failures),
        "n_y_failures": len(y_failures),
        "z_failures": z_failures,
        "y_failures": y_failures,
    }


def _classify(exc: Exception) -> str:
    text = str(exc)
    low = text.lower()
    if "unsupported" in low or "no dde/dae" in low:
        return "UNSUPPORTED"
    if (
        isinstance(exc, FileNotFoundError)
        or "sha256" in low
        or "time grid mismatch" in low
        or "missing from dsmts" in low
        or "not in species" in low
    ):
        return "BAD_TEST"
    return "EXCEPTION"


def run_case(
    problem: Problem, proto: dict[str, Any], sbml: Path, mean_csv: Path, sd_csv: Path
) -> dict[str, Any]:
    """Run one DSMTS case and return the job body (outcome + measurements)."""
    import bngsim

    started = time.perf_counter()
    settings = {
        "start": float(proto.get("t_start", 0.0)),
        "duration": float(proto["t_end"]),
        "steps": int(proto["n_steps"]),
        "variables": list(proto["variables"]),
        "mean_range": list(proto["mean_range"]),
        "sd_range": list(proto["sd_range"]),
    }
    n = int(proto["replicates"])
    seed = int(proto["seed"])
    mean_hdr, mean_data = _read_dsmts_csv(mean_csv)
    sd_hdr, sd_data = _read_dsmts_csv(sd_csv)
    n_time = settings["steps"] + 1
    t_obs = np.linspace(settings["start"], settings["duration"], n_time)
    if mean_data.shape[0] != n_time or not np.allclose(mean_data[:, 0], t_obs, rtol=0, atol=1e-6):
        raise RuntimeError(f"time grid mismatch: expected {mean_data.shape[0]} points vs {n_time}")
    if sd_data.shape[0] != n_time or not np.allclose(sd_data[:, 0], t_obs, rtol=0, atol=1e-6):
        raise RuntimeError(
            f"time grid mismatch in sd: expected {sd_data.shape[0]} points vs {n_time}"
        )

    model = bngsim.Model.from_sbml(str(sbml))
    span = {"t_span": (settings["start"], settings["duration"]), "n_points": settings["steps"] + 1}
    # The suite's seed schedule is seed_base + replicate index (bngsim's DSMTS
    # harness), not a generator's derived stream: each replicate is its own run.
    first_model = model.clone()
    first_model.reset()
    first = bngsim.Simulator(first_model, method="ssa").run(seed=seed, **span)
    sources = _variable_sources(first_model, first, settings["variables"])
    sp_data = first_model._core.codegen_data()["species"]
    scales = np.array([s.get("volume_factor", 1.0) for s in sp_data], dtype=float)
    sum_x = np.zeros((n_time, len(sources)), dtype=float)
    sum_x2 = np.zeros((n_time, len(sources)), dtype=float)
    for rep in range(n):
        if rep == 0:
            result = first
        else:
            m = model.clone()
            m.reset()
            result = bngsim.Simulator(m, method="ssa").run(seed=seed + rep, **span)
        cols = _columns(result, sources, scales)[0]
        sum_x += cols
        sum_x2 += cols * cols
    mean = sum_x / n
    variance = (sum_x2 - n * mean * mean) / max(n - 1, 1)

    y_noise = bool(proto.get("y_test_noise_dominates"))
    z_offset = bool(proto.get("z_test_oracle_offset"))
    per_variable: dict[str, Any] = {}
    passed = True
    strict = True
    for j, var in enumerate(settings["variables"]):
        if var not in mean_hdr or var not in sd_hdr:
            raise RuntimeError(
                f"variable {var!r} missing from DSMTS CSV headers (mean={mean_hdr}, sd={sd_hdr})"
            )
        stats = _z_y_moments(
            n,
            mean[:, j],
            variance[:, j],
            mean_data[:, mean_hdr.index(var)],
            sd_data[:, sd_hdr.index(var)],
            settings["mean_range"],
            settings["sd_range"],
            times=t_obs,
        )
        per_variable[var] = stats
        effective_z = [] if z_offset else stats["z_failures"]
        effective_y = [] if y_noise else stats["y_failures"]
        if len(effective_z) > 1 or len(effective_y) > 1:
            passed = False
        if effective_z or effective_y:
            strict = False

    z_max = max((v["z_max"] for v in per_variable.values() if v["z_max"] is not None), default=None)
    y_max = max((v["y_max"] for v in per_variable.values() if v["y_max"] is not None), default=None)
    n_z = sum(v["n_z_failures"] for v in per_variable.values())
    n_y = sum(v["n_y_failures"] for v in per_variable.values())
    annotations = {
        "y_test_noise_dominates": y_noise,
        "z_test_oracle_offset": z_offset,
    }
    measurements = {
        "case": problem.id.removeprefix(f"{CAPABILITY}_"),
        "synopsis": problem.title.split(":", 1)[-1].strip(),
        "settings": settings,
        "replicates": n,
        "seed": seed,
        "variables": settings["variables"],
        "per_variable": per_variable,
        "n_z_failures": n_z,
        "n_y_failures": n_y,
        "z_max": z_max,
        "y_max": y_max,
        "strict_pass": strict,
        "annotations": annotations,
        "elapsed_sec": round(time.perf_counter() - started, 3),
    }
    return {
        "outcome": "PASS" if passed else "DIFF",
        "measurements": measurements,
        "verdicts": {
            "dsmts": {
                "passed": passed,
                "strict_pass": strict,
                "n_z_failures": n_z,
                "n_y_failures": n_y,
                "z_max": z_max,
                "y_max": y_max,
            }
        },
    }


def run(job: Job, problem: Problem, ctx: dict[str, Any]) -> dict[str, Any]:
    if job.kind != CORRECTNESS:
        raise ValueError(f"DSMTS has no {job.kind} job")
    proto = protocol(problem)
    try:
        root = corpus.corpus_dir(ctx["cache_dir"])
        sbml = corpus.case_file(root, problem.source)
        mean = corpus.case_file(root, proto["moments"]["mean"])
        sd = corpus.case_file(root, proto["moments"]["sd"])
        return run_case(problem, proto, sbml, mean, sd)
    except Exception as exc:  # noqa: BLE001 - every failure becomes an outcome
        return {
            "outcome": _classify(exc),
            "error": f"{type(exc).__name__}: {exc}"[:1000],
            "measurements": {
                "case": problem.id.removeprefix(f"{CAPABILITY}_"),
                "replicates": int(proto.get("replicates", DEFAULT_REPLICATES)),
                "seed": int(proto.get("seed", DEFAULT_SEED)),
            },
        }
