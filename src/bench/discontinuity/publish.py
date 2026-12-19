"""Publish a complete discontinuity run as a standards snapshot.

``bench discontinuity publish`` reads the per-case job records (to know the run
is complete and current) and the per-point rows they wrote, refuses a partial or
stale run, and writes ``published/standards/discontinuity/bngsim-<version>-<build>/``:
``runs.csv`` (one row per run), ``record.json`` (from ``summarize``), AMICI's
coverage, a README with per-family/per-engine class tables, and a manifest.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

from . import CLASSES, ENGINES, NAME, TITLE, _record_from_rows, _read_rows_for, _write_json
from . import classify
from . import cases as suite_cases
from . import points as suite_points
from . import suite_record

#: Classes in which the engine did not do what the case requires. The other
#: three are a pass (``right``, ``refused_as_owed``) or a case AMICI cannot be
#: given (``cannot_express``).
BAD = frozenset(CLASSES) - {"right", "refused_as_owed", "cannot_express"}


def _current_jobs(problems_dir: Path, results_dir: Path):
    """Every case's current job record, or raise naming what is missing/stale.

    A case whose job ended EXCEPTION is not a publishable result either: its
    rows may be partial, and a build/harness failure is not a measurement.
    """
    from .. import env, specs
    from .. import jobs as jobs_mod
    from ..results import freshness_key, read_result

    problems = [p for p in specs.load_all(problems_dir) if NAME in p.capabilities]
    jobs = [j for j in jobs_mod.jobs_for(problems) if j.capability == NAME]
    if len(jobs) != 102:
        raise RuntimeError(f"expected 102 discontinuity jobs, found {len(jobs)}")
    fp = env.fingerprint(timing=False)
    current, bad = [], []
    for job in jobs:
        rec = read_result(results_dir, job)
        if rec is None:
            bad.append(f"{job.id} (missing)")
        elif rec.get("key") != freshness_key(job, fp):
            bad.append(f"{job.id} (stale)")
        elif rec.get("outcome") == "EXCEPTION":
            bad.append(f"{job.id} (EXCEPTION: {str(rec.get('error') or '')[:100]})")
        else:
            current.append((job, rec))
    if bad:
        raise RuntimeError(
            "discontinuity results are not complete and current: "
            + ", ".join(bad[:5]) + (" ..." if len(bad) > 5 else "")
        )
    return current


def _amici_coverage(cache: Path, names: set[str]) -> dict[str, Any]:
    root = Path(cache) / NAME / "coverage"
    cover = {}
    for path in sorted(root.glob("*.json")):
        try:
            cover[path.stem] = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
    missing = sorted(names - set(cover))
    if missing:
        raise RuntimeError(f"AMICI coverage is missing for {len(missing)} cases: {missing[:5]}")
    return {n: cover[n] for n in sorted(names)}


def _check_coverage(record: dict[str, Any], total_points: int,
                    cases_with_points: int) -> None:
    cov = record.get("coverage") or {}
    for engine in ENGINES:
        c = cov.get(engine)
        if (not c or c.get("cases") != cases_with_points or c.get("missing")
                or c.get("unknown")
                or record.get("points", {}).get(engine) != total_points):
            raise RuntimeError(
                f"the run is incomplete: {engine} coverage is {c}, "
                f"points {record.get('points', {}).get(engine)} of {total_points}"
            )


def _csv_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for r in rows:
        out.append({
            "case": r.get("case"),
            "family": r.get("family"),
            "point": r.get("key"),
            "engine": r.get("engine"),
            "class": r.get("class") or "",
            "outcome": r.get("outcome"),
            "subclass": r.get("subclass") or "",
            "note": r.get("note") or "",
            "state_ratio": r.get("state_ratio"),
            "sens_ratio": r.get("sens_ratio"),
            "k_state": r.get("k_state"),
            "k_sens": r.get("k_sens"),
            "warned_by": ";".join(r.get("warned_by") or []),
            "known": r.get("known") or "",
            "left_out_by_suite": r.get("left_out_by_suite") or "",
            "owes_refusal": bool(r.get("owes_refusal")),
            "rtol": r.get("rtol"),
            "grid": r.get("grid"),
            "sens": "+".join(r.get("sens") or []),
            "seconds": r.get("seconds"),
        })
    return out


def _write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    columns = ["case", "family", "point", "engine", "class", "outcome", "subclass",
               "note", "state_ratio", "sens_ratio", "k_state", "k_sens", "warned_by",
               "known", "left_out_by_suite", "owes_refusal", "rtol", "grid", "sens",
               "seconds"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def _counts_by_family(rows: list[dict[str, Any]]) -> dict[str, dict[str, Counter]]:
    out: dict[str, dict[str, Counter]] = {e: {} for e in ENGINES}
    for r in rows:
        by = out[r["engine"]].setdefault(r["family"], Counter())
        by[r.get("class") or ""] += 1
    return out


def _table(headers: list[str], rows: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(headers) + " |",
            "|" + "|".join(["---"] + ["---:"] * (len(headers) - 1)) + "|"] + [
        "| " + " | ".join(row) + " |" for row in rows
    ]


def _readme(manifest: dict[str, Any], rows: list[dict[str, Any]],
            cover: dict[str, Any]) -> str:
    bng = manifest.get("bngsim") or {}
    amici = manifest.get("amici") or {}
    standard = manifest.get("standard") or {}
    counts = manifest.get("counts") or {}
    by_family = _counts_by_family(rows)
    classes = [c for c in CLASSES if any((counts.get("classes", {}).get(e) or {}).get(c)
                                         for e in ENGINES)]
    lines = [
        f"# {NAME}",
        "",
        f"{TITLE}. BNGsim {bng.get('version')} ({bng.get('build_commit')}), "
        f"AMICI {amici.get('version')}, suite {standard.get('ref')} "
        f"(`{str(standard.get('commit'))[:12]}`).",
        "",
        "These cases were written to catch bngsim's failures during its integrator "
        "refactor (lanl/bngsim#1781), and bngsim's next integrator is being built "
        "against them. The set was not written neutrally.",
        "",
        f"The set is {counts.get('cases')} cases in 10 families, "
        f"{counts.get('points_per_engine')} points per engine, each judged against "
        f"its exact answer. {counts.get('cases_with_points')} cases have time-course "
        "points; the other nine are steady-state or diffrax-only cases and have no "
        "rows. `runs.csv` has one row per run; `record.json` is the summary; "
        "`amici_coverage.json` says which cases AMICI could be given.",
        "",
        "## Results by family",
        "",
    ]
    for engine in ENGINES:
        lines += [f"### {engine}", ""]
        fams = sorted(by_family[engine])
        table_rows = []
        for fam in fams:
            c = by_family[engine][fam]
            table_rows.append([fam, *[str(c.get(k, 0)) for k in classes],
                               str(sum(c.values()))])
        total = Counter()
        for fam in fams:
            total.update(by_family[engine][fam])
        table_rows.append(["**all**", *[f"**{total.get(k, 0)}**" for k in classes],
                           f"**{sum(total.values())}**"])
        lines += _table(["family", *classes, "runs"], table_rows)
        lines.append("")
    lines += ["## What the classes mean", ""]
    lines += _table(["class", "meaning"], [[c, CLASSES[c]] for c in CLASSES])
    known = counts.get("known", {})
    left = counts.get("left_out_by_suite", {})
    owes = counts.get("owes_refusal", {})
    lines += [
        "",
        "## Known failures, refused points, and points the nightly leaves out",
        "",
        f"bngsim's suite marks {known.get('marked', 0)} runs with a known bngsim issue. "
        f"Of bngsim's {known.get('wrong', 0)} runs in a failing class, "
        f"{known.get('wrong_marked', 0)} carry such a mark; the rest are new failures.",
        "",
        f"On {owes.get('points_per_engine', 0)} points per engine the case owes a refusal. "
        "AMICI has no way to refuse a run, so a result there is classed "
        "`answered_where_none_exists` and shown in its own column, not as "
        "`wrong_silent`. "
        + ", ".join(f"{e}: {n}" for e, n in (owes.get("answered_where_none_exists") or {}).items())
        + ".",
        "",
        f"The set includes {left.get('points_per_engine', 0)} points per engine that "
        "bngsim's own nightly leaves out because their outcome depends on the exact "
        "step sequence. Each row records the reason (`left_out_by_suite`). Their "
        "classes: "
        + ", ".join(f"{e}: {dict(sorted((left.get('classes') or {}).get(e, {}).items()))}"
                    for e in ENGINES)
        + ".",
        "",
        "## AMICI coverage",
        "",
    ]
    out_cases = [(n, e.get("why") or "") for n, e in sorted(cover.items()) if e.get("in") is False]
    not_built = [(n, e.get("why") or "") for n, e in sorted(cover.items()) if e.get("in") is None]
    lines.append(f"AMICI could be given {sum(1 for e in cover.values() if e.get('in') is True)} "
                 f"of {len(cover)} cases; {len(out_cases)} it cannot express; "
                 f"{len(not_built)} did not build.")
    if out_cases:
        lines += ["", "Cases AMICI cannot be given:", ""]
        lines += _table(["case", "why"], [[n, str(w)[:300]] for n, w in out_cases])
    if not_built:
        lines += ["", "Cases whose AMICI build did not finish:", ""]
        lines += _table(["case", "why"], [[n, str(w)[:300]] for n, w in not_built])
    lines += [
        "",
        "Files: `runs.csv` (one row per run), `record.json` (counts, coverage and "
        "provenance), `amici_coverage.json`, `manifest.json` (hashes).",
        "",
        "Re-run: `bench submit 'discontinuity/' && bench discontinuity publish`.",
        "",
    ]
    return "\n".join(lines)


def _sha(path: Path) -> str:
    import hashlib

    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def publish(args) -> Path:
    """Write a scrubbed snapshot under ``published/standards/discontinuity``."""
    from .. import env
    from ..publish import forbidden_tokens, home_paths, leaks, replace_older, scrub

    results = Path(args.results)
    jobs_results = Path(args.jobs_results)
    problems = Path(args.problems)
    cache = Path(args.cache)
    current = _current_jobs(problems, jobs_results)
    names = {job.definition["case"] for job, _ in current}
    if len(names) != 102:
        raise RuntimeError(f"the run names {len(names)} cases, not 102")
    rows, duplicates = _read_rows_for(results, names)
    if duplicates:
        raise RuntimeError(f"{duplicates} points are recorded twice; run the set again")
    # Class each row again by this harness's rules, as ``summarize`` does, so a
    # row written before a classification fix is judged by the current rules.
    for r in rows:
        r["class"] = classify(r)
    broken = [r for r in rows if r["class"] == "harness_error"]
    if broken:
        raise RuntimeError(
            f"{len(broken)} runs are harness errors (e.g. {broken[0]['case']}): "
            "the run is not publishable"
        )
    all_cases = suite_cases()
    total_points = sum(len(suite_points(c)) for c in all_cases)
    cases_with_points = sum(1 for c in all_cases if suite_points(c))
    record = _record_from_rows(rows, duplicates)
    _check_coverage(record, total_points, cases_with_points)
    cover = _amici_coverage(cache, names)
    _write_json(results / "record.json", record)
    _write_json(results / "amici_coverage.json", cover)

    repo_root = Path(__file__).resolve().parents[3]
    tokens = forbidden_tokens([rec for _, rec in current], None)

    def clean(obj, what):
        out = scrub(obj, Path(args.root), results.parent, repo_root)
        found = leaks(out, tokens) + home_paths(out)
        if found:
            raise RuntimeError(f"{what}: local information survived scrubbing: {found[:3]}")
        return out

    record = clean(record, "record.json")
    cover = clean(cover, "amici_coverage.json")
    csv_rows = clean(_csv_rows(rows), "runs.csv")

    bng = record.get("bngsim") or env.bngsim_identity()
    label = f"bngsim-{bng.get('version')}-{str(bng.get('build_commit'))[:12]}"
    dest = Path(args.out) / "standards" / NAME / label
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    _write_json(dest / "record.json", record)
    _write_json(dest / "amici_coverage.json", cover)
    _write_csv(dest / "runs.csv", csv_rows)

    known_marked = sum(1 for r in rows if r["engine"] == "bngsim" and r.get("known"))
    known_wrong = sum(1 for r in rows if r["engine"] == "bngsim" and r.get("known")
                      and (r.get("class") or "") in BAD)
    wrong = sum(1 for r in rows if r["engine"] == "bngsim" and (r.get("class") or "") in BAD)
    left_rows = [r for r in rows if r.get("left_out_by_suite")]
    left_per_engine = {e: sum(1 for r in left_rows if r["engine"] == e) for e in ENGINES}
    left_classes = {e: dict(Counter(r.get("class") or "" for r in left_rows if r["engine"] == e))
                    for e in ENGINES}
    owes_rows = [r for r in rows if r.get("owes_refusal")]
    owes_per_engine = {e: sum(1 for r in owes_rows if r["engine"] == e) for e in ENGINES}
    answered = {e: sum(1 for r in owes_rows if r["engine"] == e
                       and (r.get("class") or "") == "answered_where_none_exists")
                for e in ENGINES}
    states = Counter({True: "in", False: "out", None: "not_built"}[c.get("in")]
                     for c in cover.values())
    outcomes = Counter(rec.get("outcome") for _, rec in current)
    suite = suite_record()
    manifest = {
        "schema": 1,
        "kind": "standard",
        "name": NAME,
        "published": dt.datetime.now(dt.UTC).isoformat(),
        "bngsim": bng,
        "amici": record.get("amici") or env.amici_identity(),
        "standard": {
            "source": suite["upstream"],
            "path": suite["path"],
            "ref": suite["ref"],
            "commit": suite["commit"],
            "describe": f"{len(names)} cases, 10 families, {total_points} points per engine",
            "license": suite.get("license"),
        },
        "conventions": "bngsim",
        "selection": {"kind": "all", "case": ""},
        "counts": {
            "cases": len(names),
            "cases_with_points": cases_with_points,
            "points_per_engine": total_points,
            "runs": record.get("points"),
            "outcomes": dict(sorted(outcomes.items())),
            "classes": record.get("counts"),
            "known": {"marked": known_marked, "wrong": wrong, "wrong_marked": known_wrong},
            "left_out_by_suite": {"points_per_engine": left_per_engine.get("bngsim", 0),
                                  "runs": left_per_engine, "classes": left_classes},
            "owes_refusal": {"points_per_engine": owes_per_engine.get("bngsim", 0),
                             "answered_where_none_exists": answered},
            "amici_coverage": dict(states),
        },
    }
    (dest / "README.md").write_text(_readme(manifest, rows, cover), encoding="utf-8")
    manifest["files"] = {p.name: {"sha256": _sha(p)} for p in sorted(dest.iterdir())
                         if p.is_file()}
    _write_json(dest / "manifest.json", manifest)
    replace_older(dest)
    print(f"published {NAME} -> {dest}")
    return dest


def index(published: Path | str) -> list[dict[str, Any]]:
    """Every published discontinuity snapshot, for ``published/index.json``."""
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
                    "counts": man.get("counts") or {}, "published": man.get("published")})
    return out


__all__ = ["index", "publish"]