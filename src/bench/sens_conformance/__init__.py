"""AMICI sensitivity edge cases, as a standards-layer conformance set.

Thirteen cases, in two blocks:

- six **analytic oracles** -- hand-written ``.net`` files with a closed-form
  sensitivity (or a conservation-law invariant), scored against the truth;
- seven **AMICI fixtures** -- the models AMICI's own regression suite uses for
  discontinuities, event sensitivities, a spline and a stiff DAE, scored with
  the shared cross-engine metric and, where they disagree, arbitrated by central
  finite differences of each engine's own model.

This is not a core suite: the cases are conformance constructs, not published
models, and there are 13, not 10. It is a command (``bench sens-conformance``)
with its own results and published snapshots. The AMICI fixture SBML is
captured from the pinned AMICI's own importers and cached; nothing is
transcribed.
"""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
from typing import Any

import numpy as np

from .. import env
from ..capabilities import sens
from ..capabilities._common import run_isolated
from ..jobs import digest
from . import arbitration, fixtures, oracles, xval
from .engines import (amici_fixture, amici_oracle, bngsim_fixture, bngsim_oracle,
                      refused)

NAME = "sens-conformance"
TITLE = "AMICI sensitivity edge cases (analytic oracles + AMICI fixtures)"
HARNESS_VERSION = "1"
ORACLE_RTOL = oracles.RTOL
ORACLE_ATOL = oracles.ATOL
FIXTURE_RTOL = 1e-8
FIXTURE_ATOL = 1e-8
DEFAULT_BUDGET = 900.0


def cache_root(cache_dir: Path | str) -> Path:
    return Path(cache_dir) / NAME


def oracle_dir(cache_dir: Path | str) -> Path:
    return cache_root(cache_dir) / "oracles"


def fixture_dir(cache_dir: Path | str) -> Path:
    return cache_root(cache_dir) / "fixtures"


def manifest_path(cache_dir: Path | str) -> Path:
    return cache_root(cache_dir) / "manifest.json"


def _sha(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(args) -> dict[str, Any]:
    """Write the oracle nets/SBML and capture the AMICI fixture SBML."""
    cache = Path(args.cache)
    od, fd = oracle_dir(cache), fixture_dir(cache)
    od.mkdir(parents=True, exist_ok=True)
    fd.mkdir(parents=True, exist_ok=True)
    selected_oracles = [c for c in oracles.CASES
                        if not getattr(args, "case", "") or args.case in c.id]
    selected_fixtures = [f for f in fixtures.FIXTURES
                         if not getattr(args, "case", "") or args.case in f.id]
    kind = getattr(args, "kind", "all")
    if kind == "fixture":
        selected_oracles = []
    if kind == "oracle":
        selected_fixtures = []
    old = {}
    if manifest_path(cache).exists():
        try:
            old = json.loads(manifest_path(cache).read_text(encoding="utf-8"))
        except ValueError:
            old = {}
    # A filtered prepare updates its own block and keeps the other block (and
    # the cases its filter did not name), so preparing fixtures does not discard
    # the oracles, or one case the rest.
    om = dict(old.get("oracles") or {}) if kind in ("all", "fixture") else {}
    fm = dict(old.get("fixtures") or {}) if kind in ("all", "oracle") else {}
    if kind == "fixture":
        om = dict(old.get("oracles") or {})
    if kind == "oracle":
        fm = dict(old.get("fixtures") or {})
    for case in selected_oracles:
        net = od / f"{case.id}.net"
        net.write_text(case.net, encoding="utf-8")
        sbml = oracles.oracle_sbml(case, od)
        om[case.id] = {"net": {"path": net.name, "sha256": _sha(net)},
                       "sbml": {"path": sbml.name, "sha256": _sha(sbml)},
                       "params": case.params, "assigned": case.assigned,
                       "t_end": case.t_end, "n_points": case.n_points}
    if not getattr(args, "skip_fixtures", False):
        for fixture in selected_fixtures:
            sbml = fd / f"{fixture.id}.xml"
            sbml.write_text(fixtures.capture(fixture), encoding="utf-8")
            fm[fixture.id] = {"sbml": {"path": sbml.name, "sha256": _sha(sbml)},
                              "module": fixture.module, "importer": fixture.importer,
                              "free": fixture.free, "fixed": fixture.fixed,
                              "t_end": fixture.t_end, "n_points": fixture.n_points}
    manifest = {
        "schema": 1, "name": NAME, "harness": HARNESS_VERSION,
        "created": dt.datetime.now(dt.UTC).isoformat(),
        "bngsim": env.bngsim_identity(), "amici": env.amici_identity(),
        "fixture_source": fixtures.source_info(),
        "oracles": om, "fixtures": fm,
    }
    manifest_path(cache).parent.mkdir(parents=True, exist_ok=True)
    manifest_path(cache).write_text(json.dumps(manifest, indent=1, default=str) + "\n",
                                    encoding="utf-8")
    print(f"prepared {len(om)} oracle cases and {len(fm)} fixtures in {cache_root(cache)}")
    return manifest


def _ensure(args) -> dict[str, Any]:
    """The prepared manifest, preparing every case if any file is missing.

    A run of one kind still gets the whole set: switching from ``--kind oracle``
    to ``--kind fixture`` must not leave the fixtures unprepared.
    """
    import types

    path = manifest_path(args.cache)
    manifest = None
    if path.exists():
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            manifest = None
    missing = []
    for case in oracles.CASES:
        for suffix in (".net", ".xml"):
            if not (oracle_dir(args.cache) / f"{case.id}{suffix}").exists():
                missing.append(f"{case.id}{suffix}")
    for fixture in fixtures.FIXTURES:
        if not (fixture_dir(args.cache) / f"{fixture.id}.xml").exists():
            missing.append(f"{fixture.id}.xml")
    if manifest is None or missing:
        print(f"preparing the conformance set ({len(missing)} files missing)")
        return prepare(types.SimpleNamespace(
            cache=args.cache, kind="all", case="", skip_fixtures=False))
    return manifest


def _unpack(packed: np.ndarray, n_params: int, config: dict[str, Any]) -> dict[str, Any]:
    tensors, X = sens.unpack(packed, n_params)
    return {"sx": tensors[0], "x": X,
            "fd": tensors[1] if len(tensors) > 1 else None,
            "species": config.get("species") or config.get("state_ids") or [],
            "params": config.get("params") or config.get("param_ids") or [],
            "t": np.asarray(config.get("t") or []), "median_s": config.get("median_s"),
            "build": config.get("build")}


def _oracle_child(case, path: Path, engine: str, rtol: float, atol: float,
                  runs: int, warmup: int):
    def fn(stage):
        stage(f"{engine} oracle {case.id}")
        if engine == "bngsim":
            got = bngsim_oracle(case, path, rtol=rtol, atol=atol,
                                runs=runs, warmup=warmup)
        else:
            got = amici_oracle(case, path, rtol=rtol, atol=atol,
                               runs=runs, warmup=warmup)
        packed = sens.pack(got["sx"], got["x"])
        return packed, {"species": got["species"], "params": got["params"],
                        "t": got["t"].tolist(), "median_s": got["median_s"],
                        "build": got.get("build")}
    return fn


def _fixture_amici_child(fixture, sbml: Path, rtol: float, atol: float,
                         runs: int, warmup: int, method: str):
    def fn(stage):
        stage(f"AMICI fixture {fixture.id}")
        got = amici_fixture(fixture, sbml, rtol=rtol, atol=atol, runs=runs,
                            warmup=warmup, method=method)
        packed = sens.pack(got["sx"], got["x"], got["fd"])
        return packed, {"state_ids": got["state_ids"], "param_ids": got["param_ids"],
                        "median_s": got["median_s"], "build": got.get("build")}
    return fn


def _fixture_bngsim_child(fixture, sbml: Path, param_ids: list[str], rtol: float,
                          atol: float, runs: int, warmup: int, method: str):
    def fn(stage):
        stage(f"BNGsim fixture {fixture.id}")
        got = bngsim_fixture(fixture, sbml, param_ids, rtol=rtol, atol=atol,
                             runs=runs, warmup=warmup, method=method)
        packed = sens.pack(got["sx"], got["x"], got["fd"])
        return packed, {"state_ids": got["state_ids"], "param_ids": got["param_ids"],
                        "median_s": got["median_s"], "build_s": got["build_s"]}
    return fn


def _outcome_oracle(bngsim: dict[str, Any], amici: dict[str, Any]) -> str:
    if bngsim.get("kind") == "error":
        return "UNSUPPORTED" if refused(bngsim.get("error")) else "EXCEPTION"
    if amici.get("kind") == "error":
        return "REFERENCE_FAILED"
    if not bngsim.get("passes"):
        return "DIFF"
    if not amici.get("passes"):
        return "REFERENCE_FAILED"
    return "PASS"


def _outcome_fixture(rec: dict[str, Any]) -> str:
    status = rec.get("status")
    if status == "amici_failed":
        return "REFERENCE_FAILED"
    if status == "bngsim_unsupported":
        return "UNSUPPORTED"
    if status == "bngsim_error":
        return "EXCEPTION"
    if status != "ok":
        return "BAD_TEST"
    xv = rec.get("xval") or {}
    if not xv.get("ok", True):
        return "BAD_TEST"
    gap = xv.get("sens_max_relerr_signal")
    if gap is None or gap <= arbitration.GATE:
        return "PASS"
    arb = rec.get("arbitration") or {}
    verdicts = set(arb.get("verdicts") or [])
    if "bngsim" in verdicts or "bngsim" in set(arb.get("dependence_lost_by") or []):
        return "DIFF"
    if verdicts and verdicts <= {"amici", "dependence_lost"} and not (
            set(arb.get("dependence_lost_by") or []) - {"amici"}):
        return "REFERENCE_FAILED"
    return "DIFF"


def _per_param(b_sx: np.ndarray, a_sx: np.ndarray, param_ids: list[str],
               solver_atol: float) -> list[dict[str, Any]]:
    out = []
    for j, p in enumerate(param_ids):
        col_b, col_a = b_sx[:, :, j], a_sx[:, :, j]
        peak = float(np.max(np.abs(col_b)))
        gate = max(xval.SIGNAL_FRAC * peak, xval.SIGNAL_ATOL_MULT * solver_atol)
        mask = np.abs(col_b) >= gate
        rel = np.abs(col_a - col_b) / np.maximum(
            np.maximum(np.abs(col_a), np.abs(col_b)), np.finfo(float).tiny)
        out.append({"param": p, "bngsim_peak": peak,
                    "amici_peak": float(np.max(np.abs(col_a))),
                    "max_relerr_signal": float(np.max(rel[mask])) if mask.any() else None,
                    "n_signal_cells": int(mask.sum())})
    return out


def _key(*, bngsim: dict[str, Any], amici: dict[str, Any], fixture_source: Any,
         selection: dict[str, Any]) -> str:
    """The freshness key of a conformance record for this environment and selection."""
    return digest({"name": NAME, "harness": HARNESS_VERSION,
                   "bngsim": bngsim, "amici": amici,
                   "fixture_source": fixture_source,
                   "oracles": [(c.id, c.net, c.params, c.t_end, c.n_points)
                               for c in oracles.CASES],
                   "fixtures": [(f.id, f.importer, f.t_end, f.n_points)
                                for f in fixtures.FIXTURES],
                   "selection": selection})


def current(record: dict[str, Any]) -> bool:
    """Whether ``record`` is what this environment and the conformance definitions
    would produce now. A record made by another build, AMICI or selection is stale."""
    try:
        return record.get("key") == _key(
            bngsim=env.bngsim_identity(), amici=env.amici_identity(),
            fixture_source=fixtures.FIXTURE_SOURCE,
            selection=record.get("selection") or {})
    except Exception:  # noqa: BLE001 - an unreadable record is not current
        return False


def run(args) -> int:
    manifest = _ensure(args)
    cache = Path(args.cache)
    out = Path(args.results)
    out.mkdir(parents=True, exist_ok=True)
    budget = float(getattr(args, "budget", DEFAULT_BUDGET))
    kind = getattr(args, "kind", "all")
    only = getattr(args, "case", "") or ""
    oracle_records, fixture_records, arbitration_records = [], [], []
    arrays: dict[str, np.ndarray] = {}

    if kind in ("all", "oracle"):
        for case in oracles.CASES:
            if only and only not in case.id:
                continue
            rec: dict[str, Any] = {"id": case.id, "feature": case.feature,
                                   "notes": case.notes}
            got = {}
            for engine, path in (("bngsim", oracle_dir(cache) / f"{case.id}.net"),
                                 ("amici", oracle_dir(cache) / f"{case.id}.xml")):
                res = run_isolated(
                    _oracle_child(case, path, engine, ORACLE_RTOL, ORACLE_ATOL,
                                  args.runs, args.warmup),
                    budget, out / "work" / f"{case.id}-{engine}")
                if "error" in res:
                    got[engine] = {"kind": "error", "passes": False,
                                   "error": res["error"]}
                else:
                    got[engine] = oracles.score(
                        case, _unpack(res["trajectory"], len(case.params), res["config"]))
                    got[engine]["median_s"] = res["config"].get("median_s")
                    got[engine]["seconds"] = res["seconds"]
                    tensors, X = sens.unpack(res["trajectory"], len(case.params))
                    arrays[f"{case.id}_{engine}_sx"] = tensors[0]
                    arrays[f"{case.id}_{engine}_x"] = X
                    arrays[f"{case.id}_t"] = np.asarray(res["config"].get("t") or [])
                    arrays[f"{case.id}_species"] = np.asarray(
                        res["config"].get("species") or [], dtype=str)
                    arrays[f"{case.id}_params"] = np.asarray(case.params, dtype=str)
            rec.update(got)
            rec["outcome"] = _outcome_oracle(got["bngsim"], got["amici"])
            oracle_records.append(rec)
            print(f"{case.id:20} bngsim={_word(got['bngsim'])} "
                  f"amici={_word(got['amici'])} -> {rec['outcome']}")

    if kind in ("all", "fixture"):
        for fixture in fixtures.FIXTURES:
            if only and only not in fixture.id:
                continue
            rec: dict[str, Any] = {"id": fixture.id, "feature": fixture.feature,
                                   "t_end": fixture.t_end, "n_points": fixture.n_points,
                                   "rtol": FIXTURE_RTOL, "atol": FIXTURE_ATOL,
                                   "sensitivity_method": args.method}
            sbml = fixture_dir(cache) / f"{fixture.id}.xml"
            a = run_isolated(
                _fixture_amici_child(fixture, sbml, FIXTURE_RTOL, FIXTURE_ATOL,
                                     args.runs, args.warmup, args.method),
                budget, out / "work" / f"{fixture.id}-amici")
            if "error" in a:
                rec.update(status="amici_failed", error=a["error"])
                rec["outcome"] = "REFERENCE_FAILED"
                fixture_records.append(rec)
                print(f"{fixture.id:20} AMICI failed: {a['error'][:100]}")
                continue
            acfg = a["config"]
            at, aX = sens.unpack(a["trajectory"], len(acfg["param_ids"]))
            a_sx, a_fd = at[0], at[1]
            rec.update(N=len(acfg["state_ids"]), N_p=len(acfg["param_ids"]),
                       amici_median_s=acfg.get("median_s"), params=acfg["param_ids"])
            b = run_isolated(
                _fixture_bngsim_child(fixture, sbml, acfg["param_ids"],
                                      FIXTURE_RTOL, FIXTURE_ATOL,
                                      args.runs, args.warmup, args.method),
                budget, out / "work" / f"{fixture.id}-bngsim")
            if "error" in b:
                rec.update(status="bngsim_unsupported" if refused(b["error"])
                           else "bngsim_error", error=b["error"])
                rec["outcome"] = _outcome_fixture(rec)
                fixture_records.append(rec)
                print(f"{fixture.id:20} BNGsim failed: {b['error'][:100]}")
                continue
            bcfg = b["config"]
            bt, bX = sens.unpack(b["trajectory"], len(bcfg["param_ids"]))
            b_sx, b_fd = bt[0], bt[1]
            rec["bngsim_median_s"] = bcfg.get("median_s")
            rec["bngsim_build_s"] = bcfg.get("build_s")
            rec["bngsim_N"] = len(bcfg["state_ids"])
            states = xval.pick_labeling(bcfg["state_ids"], [acfg["state_ids"]])
            if states is None:
                rec.update(status="ok", xval={"ok": False, "reason": "name_alignment",
                                              "amici_states": acfg["state_ids"],
                                              "bngsim_states": bcfg["state_ids"]})
                rec["outcome"] = "BAD_TEST"
                fixture_records.append(rec)
                print(f"{fixture.id:20} state names do not align")
                continue
            sidx = [states.index(s) for s in bcfg["state_ids"]]
            pidx = [acfg["param_ids"].index(p) for p in bcfg["param_ids"]]
            a_sx = a_sx[:, sidx, :][:, :, pidx]
            a_fd = a_fd[:, sidx, :][:, :, pidx]
            rec["status"] = "ok"
            rec["xval"] = xval.compare(bX, b_sx, aX[:, sidx], a_sx,
                                       solver_atol=FIXTURE_ATOL)
            rec["per_param"] = _per_param(b_sx, a_sx, bcfg["param_ids"], FIXTURE_ATOL)
            arb = arbitration.arbitrate(
                fixture.id, b_sx, a_sx, b_fd, a_fd, bcfg["param_ids"],
                solver_atol=FIXTURE_ATOL,
                reported_gap=rec["xval"].get("sens_max_relerr_signal"))
            rec["arbitration"] = arb
            arbitration_records.append(arb)
            rec["outcome"] = _outcome_fixture(rec)
            fixture_records.append(rec)
            print(f"{fixture.id:20} {rec['outcome']:16} "
                  f"gap={rec['xval'].get('sens_max_relerr_signal')} "
                  f"verdicts={arb['verdicts']}")
            arrays[f"{fixture.id}_bngsim_sx"] = b_sx
            arrays[f"{fixture.id}_amici_sx"] = a_sx
            arrays[f"{fixture.id}_bngsim_x"] = bX
            arrays[f"{fixture.id}_amici_x"] = aX[:, sidx]
            arrays[f"{fixture.id}_bngsim_fd"] = b_fd
            arrays[f"{fixture.id}_amici_fd"] = a_fd
            arrays[f"{fixture.id}_state_ids"] = np.asarray(bcfg["state_ids"], dtype=str)
            arrays[f"{fixture.id}_param_ids"] = np.asarray(bcfg["param_ids"], dtype=str)

    (out / "oracle.json").write_text(json.dumps(oracle_records, indent=1, default=str) + "\n",
                                     encoding="utf-8")
    (out / "fixtures.json").write_text(json.dumps(fixture_records, indent=1, default=str) + "\n",
                                      encoding="utf-8")
    (out / "arbitration.json").write_text(
        json.dumps(arbitration_records, indent=1, default=str) + "\n", encoding="utf-8")
    if arrays:
        np.savez_compressed(out / "tensors.npz", **arrays)
    counts = {"oracle": len(oracle_records), "fixtures": len(fixture_records),
              "arbitrated": len(arbitration_records),
              "outcomes": {k: sum(1 for r in oracle_records + fixture_records
                                   if r.get("outcome") == k)
                           for k in sorted({r.get("outcome")
                                            for r in oracle_records + fixture_records})}}
    selection = {"kind": kind, "case": only}
    record = {
        "schema": 1, "kind": "standard", "name": NAME,
        "harness": {"version": HARNESS_VERSION, "bench": env.harness_identity().get("bench")},
        "bngsim": env.bngsim_identity(), "amici": env.amici_identity(),
        "fixture_source": fixtures.source_info(),
        "selection": selection,
        "counts": counts,
        "key": _key(bngsim=env.bngsim_identity(), amici=env.amici_identity(),
                     fixture_source=fixtures.FIXTURE_SOURCE,
                     selection=selection),
        "created": dt.datetime.now(dt.UTC).isoformat(),
    }
    (out / "record.json").write_text(json.dumps(record, indent=1, default=str) + "\n",
                                     encoding="utf-8")
    print(f"wrote {out}/oracle.json, fixtures.json, arbitration.json and record.json")
    return 0


def _word(rec: dict[str, Any]) -> str:
    if rec.get("kind") == "error":
        return "ERROR"
    return "PASS" if rec.get("passes") else "FAIL"


def index(published: Path | str) -> list[dict[str, Any]]:
    root = Path(published) / "standards" / NAME
    out = []
    if not root.is_dir():
        return out
    for path in sorted(root.iterdir()):
        try:
            man = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        out.append({"name": NAME, "snapshot": path.relative_to(published).as_posix(),
                    "bngsim": man.get("bngsim"), "standard": man.get("standard"),
                    "conventions": man.get("conventions"),
                    "counts": man.get("counts") or {},
                    "published": man.get("published")})
    return out


def publish(args) -> Path:
    """Scrubbed snapshot under ``published/standards/sens-conformance``."""
    from ..publish import forbidden_tokens, home_paths, leaks, scrub

    results = Path(args.results)
    record = json.loads((results / "record.json").read_text(encoding="utf-8"))
    for tool in ("bionetgen", "nfsim"):
        entry = (record.get("environment") or {}).get(tool)
        if isinstance(entry, dict) and entry.get("path"):
            entry["path"] = "$TOOL/" + Path(str(entry["path"])).name
    # The fixture source's installed path is local; its identity and hash are
    # the provenance a reader needs.
    if isinstance(record.get("fixture_source"), dict):
        record["fixture_source"]["installed_path"] = "$AMICI/testing/models.py"
    payloads = {name: json.loads((results / name).read_text(encoding="utf-8"))
                for name in ("oracle.json", "fixtures.json", "arbitration.json")}
    bng = record.get("bngsim") or {}
    label = f"bngsim-{bng.get('version')}-{str(bng.get('build_commit'))[:12]}"
    dest = Path(args.out) / "standards" / NAME / label
    dest.mkdir(parents=True, exist_ok=True)
    repo_root = Path(__file__).resolve().parents[3]
    tokens = forbidden_tokens([record], None)
    for name, obj in [("record.json", record), *payloads.items()]:
        clean = scrub(obj, Path(args.root), results.parent, repo_root)
        found = leaks(clean, tokens) + home_paths(clean)
        if found:
            raise RuntimeError(f"{name}: local information survived scrubbing: {found[:3]}")
        (dest / name).write_text(json.dumps(clean, indent=1, default=str) + "\n",
                                encoding="utf-8")
    rows = []
    for rec in payloads["oracle.json"]:
        rows.append({"kind": "oracle", "case": rec["id"], "outcome": rec.get("outcome"),
                     "bngsim": _word(rec.get("bngsim") or {}),
                     "amici": _word(rec.get("amici") or {}),
                     "detail": (rec.get("bngsim") or {}).get("max_rel_dev",
                                (rec.get("bngsim") or {}).get("residual"))})
    for rec in payloads["fixtures.json"]:
        rows.append({"kind": "fixture", "case": rec["id"],
                     "outcome": rec.get("outcome"), "status": rec.get("status"),
                     "gap": (rec.get("xval") or {}).get("sens_max_relerr_signal"),
                     "verdicts": " ".join((rec.get("arbitration") or {}).get("verdicts") or [])})
    manifest = {"schema": 1, "kind": "standard", "name": NAME,
                "published": dt.datetime.now(dt.UTC).isoformat(),
                "bngsim": bng, "amici": record.get("amici"),
                "standard": {"source": "AMICI sensitivity edge cases",
                             "commit": (record.get("fixture_source") or {}).get("commit"),
                             "describe": "6 analytic oracles + 7 AMICI fixtures"},
                "conventions": "bngsim", "counts": record.get("counts"),
                "selection": record.get("selection"),
                "files": {p.name: {"sha256": _sha(p)} for p in dest.iterdir()
                          if p.is_file()}}
    (dest / "manifest.json").write_text(json.dumps(manifest, indent=1, default=str) + "\n",
                                        encoding="utf-8")
    _write_csv(dest / "conformance.csv", rows)
    (dest / "README.md").write_text(_readme(manifest, rows), encoding="utf-8")
    from ..publish import replace_older

    replace_older(dest)
    print(f"published {NAME} -> {dest}")
    return dest


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    import csv

    columns = sorted({k for r in rows for k in r})
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def _readme(manifest: dict[str, Any], rows: list[dict[str, Any]]) -> str:
    bng = manifest.get("bngsim") or {}
    lines = [f"# {NAME}", "",
             f"{TITLE}. BNGsim {bng.get('version')} ({bng.get('build_commit')}).",
             "",
             "Six analytic oracles and seven AMICI fixtures, run as a standards "
             "conformance set, not a core suite. Per-case outcomes are in "
             "`conformance.csv`; the full records are `oracle.json`, "
             "`fixtures.json` and `arbitration.json`.", "",
             "| kind | case | outcome | detail |", "|---|---|---|---|"]
    for r in rows:
        detail = r.get("detail", r.get("gap", r.get("verdicts", "")))
        lines.append(f"| {r['kind']} | {r['case']} | {r.get('outcome')} | {detail} |")
    lines += ["", "Re-run: `bench sens-conformance prepare && bench sens-conformance run "
              "&& bench sens-conformance publish`.", ""]
    return "\n".join(lines)


def add_parser(sub) -> None:
    p = sub.add_parser("sens-conformance", help="AMICI sensitivity edge cases "
                       "(analytic oracles + AMICI fixtures)")
    ss = p.add_subparsers(dest="sens_conformance_cmd", required=True)
    q = ss.add_parser("list", help="the 13 cases")
    q.set_defaults(fn=lambda args: _list())
    for name in ("prepare", "run"):
        q = ss.add_parser(name, help=f"{name} the conformance set")
        q.add_argument("--cache", type=Path, default=Path(".cache"))
        q.add_argument("--kind", choices=("all", "oracle", "fixture"), default="all")
        q.add_argument("--case", default="", help="only ids containing this")
        if name == "prepare":
            q.add_argument("--skip-fixtures", action="store_true",
                           help="only the oracle nets/SBML")
        else:
            q.add_argument("--results", type=Path,
                           default=Path("results") / "standards" / NAME)
            q.add_argument("--budget", type=float, default=DEFAULT_BUDGET,
                           help="wall seconds per engine per case")
            q.add_argument("--runs", type=int, default=3)
            q.add_argument("--warmup", type=int, default=1)
            q.add_argument("--method", default="staggered",
                           choices=("staggered", "simultaneous"))
        q.set_defaults(fn=(lambda args: run(args)) if name == "run" else
                        (lambda args: (prepare(args), 0)[1]))
    q = ss.add_parser("publish", help="publish the conformance snapshot")
    q.add_argument("--results", type=Path, default=Path("results") / "standards" / NAME)
    q.add_argument("--out", type=Path, default=Path("published"))
    q.add_argument("--root", type=Path, default=Path.cwd(),
                   help="the checkout the results were made in (for scrubbing)")
    q.set_defaults(fn=lambda args: (publish(args), 0)[1])


def _list() -> int:
    for case in oracles.CASES:
        print(f"oracle  {case.id:20} {case.feature}")
    for fixture in fixtures.FIXTURES:
        print(f"fixture {fixture.id:20} {fixture.feature}")
    return 0


__all__ = ["NAME", "TITLE", "HARNESS_VERSION", "prepare", "run", "current", "publish",
           "index", "add_parser"]