#!/usr/bin/env python3
"""Count the curated BioModels that use a construct BNGsim leaves out on purpose.

    python tools/biomodels_census.py --cache DIR [--out census/biomodels] [--max-id N]
                                     [--workers N]

BNGsim refuses an SBML model with a ``delay()`` term (a delay-differential equation),
an algebraic rule (a differential-algebraic equation), a reaction marked fast (an
equilibrium constraint, which is algebraic as well) or a required package that
changes the model's meaning, such as ``qual`` (a logical model with no rates). This
tool measures how many curated models that affects, from BioModels' own files:

1. It asks BioModels how many models are manually curated (the ``Manually curated``
   value of its search facet), and lists every ``BIOMD`` id from 1 up until it has
   found that many, or ``--max-id``. BioModels takes 10 s or more to answer each
   lookup, so ``--workers`` of them (default 8) run at once, and an id it did not
   answer for is asked again at the end. The answers are kept in ``--cache`` for
   the day, so a second run on the same day lists from there. Every ``BIOMD`` id is a curated model; an id
   with no entry (HTTP 404) is skipped, and one BioModels does not answer for is
   recorded as unreachable.
2. It downloads each model's main files that can hold SBML (``.xml``, ``.sbml`` and
   ``.omex``) into ``--cache``, checks each against the sha256 BioModels lists, and
   reuses a cached file that still matches.
3. It reads every SBML document it finds (an ``.omex`` is opened and each SBML file
   in it read) with libSBML, and records per model: ``delay`` (a ``delay(x, d)`` with
   ``d`` not the number 0 in any rate law, rule, initial assignment, function
   definition or event), ``algebraic`` (a non-empty algebraic rule), ``fast`` (a
   reaction with ``fast="true"``), ``required_packages`` (packages declared
   ``required="true"``, ``comp`` left out because BNGsim flattens it), and, for
   context, ``events`` and ``event_delay`` (events with a delay, which BNGsim
   supports).

It writes ``<out>/<date>/models.csv`` (one row per curated id), ``summary.json``
(the counts, the ids behind each and what could not be read) and ``README.md``.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

API = "https://www.biomodels.org"
SBML_SUFFIXES = (".xml", ".sbml", ".omex")
# How far into a file to look for the <sbml> element: past the XML declaration,
# comments and any long preamble.
SNIFF_CHARS = 50_000
LEFT_OUT = ("delay", "algebraic", "fast", "required_packages")


# -- reading SBML -------------------------------------------------------------------


def sbml_documents(name: str, data: bytes) -> list[str]:
    """The SBML texts in one downloaded file: the file itself, or each SBML file in
    an ``.omex`` archive. A file that is not SBML gives none."""
    if name.lower().endswith(".omex"):
        try:
            archive = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile:
            return []
        texts = []
        for member in archive.namelist():
            if member.lower().endswith((".xml", ".sbml")):
                text = archive.read(member).decode("utf-8", "replace")
                if "<sbml" in text[:SNIFF_CHARS]:
                    texts.append(text)
        return texts
    text = data.decode("utf-8", "replace")
    return [text] if "<sbml" in text[:SNIFF_CHARS] else []


def _has_delay(ast) -> bool:
    import libsbml

    if ast is None:
        return False
    if ast.getType() == libsbml.AST_FUNCTION_DELAY:
        lag = ast.getChild(1)
        # delay(x, 0) is x itself, which BNGsim reads.
        if not (lag is not None and lag.isNumber() and lag.getValue() == 0):
            return True
    return any(_has_delay(ast.getChild(i)) for i in range(ast.getNumChildren()))


def scan(text: str) -> dict | None:
    """What one SBML document uses, or None if libSBML finds no model in it."""
    import libsbml

    doc = libsbml.readSBMLFromString(text)
    model = doc.getModel()
    if model is None:
        return None
    head = text[:SNIFF_CHARS]
    required = sorted(set(re.findall(r'(\w+):required="true"', head)) - {"comp"})
    maths = [r.getKineticLaw().getMath() for r in model.getListOfReactions()
             if r.getKineticLaw() is not None]
    maths += [r.getMath() for r in model.getListOfRules()]
    maths += [a.getMath() for a in model.getListOfInitialAssignments()]
    maths += [f.getMath() for f in model.getListOfFunctionDefinitions()]
    for event in model.getListOfEvents():
        if event.getTrigger() is not None:
            maths.append(event.getTrigger().getMath())
        maths += [a.getMath() for a in event.getListOfEventAssignments()]
    return {
        "delay": any(_has_delay(m) for m in maths),
        "algebraic": any(r.isAlgebraic() and r.getMath() is not None
                         for r in model.getListOfRules()),
        "fast": any(r.isSetFast() and r.getFast() for r in model.getListOfReactions()),
        "required_packages": required,
        "events": model.getNumEvents() > 0,
        "event_delay": any(e.isSetDelay() for e in model.getListOfEvents()),
    }


def combine(scans: list[dict]) -> dict:
    """One model's record from the scans of its SBML documents: a construct counts if
    any document uses it."""
    out = {k: any(s[k] for s in scans) for k in ("delay", "algebraic", "fast",
                                                   "events", "event_delay")}
    out["required_packages"] = sorted({p for s in scans for p in s["required_packages"]})
    return out


def uses_left_out(record: dict) -> bool:
    return any(record[k] for k in LEFT_OUT)


# -- BioModels ----------------------------------------------------------------------


def _get(url: str, tries: int = 4, timeout: float = 60) -> tuple[int | None, bytes]:
    """(HTTP status, body); status 404 for no entry, None when BioModels never answered."""
    request = urllib.request.Request(url, headers={"User-Agent": "bngsim-benchmarks census"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return 404, b""
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(2 * (attempt + 1))
    return None, b""


def curated_count(get=_get) -> int:
    """The number of manually curated models, from BioModels' search facet."""
    status, body = get(f"{API}/search?query=*%3A*&numResults=1&format=json")
    if status != 200:
        raise RuntimeError(f"BioModels search did not answer (status {status})")
    for facet in json.loads(body).get("facets", []):
        for value in facet.get("facetValues", []):
            if value.get("value") == "Manually curated":
                return int(value["count"])
    raise RuntimeError("BioModels search gave no 'Manually curated' count")


def list_curated(expected: int, max_id: int,
                 lookup: Callable[[str], tuple[int | None, dict | None]],
                 workers: int = 1,
                 progress: Callable[[int, int], None] | None = None,
                 retries: int = 2) -> dict[str, dict]:
    """``{id: {"status": ..., "main": [...]}}`` for BIOMD ids from 1, until ``expected``
    entries (found or unreachable) are listed or ``max_id`` is passed. ``lookup(id)``
    gives the status and the files listing. ``workers`` lookups run at once, in
    blocks taken in id order, so the result is the same for any ``workers``.
    ``progress(last_id, entries)`` is called after each block. An id BioModels did
    not answer for is asked again, up to ``retries`` more times, at the end."""
    listed: dict[str, dict] = {}

    def record(mid: str, status: int | None, files: dict | None) -> None:
        listed[mid] = {"status": status, "main": (files or {}).get("main", [])}

    block = max(1, workers) * 4
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for first in range(1, max_id + 1, block):
            ids = [f"BIOMD{n:010d}" for n in range(first, min(first + block, max_id + 1))]
            done = False
            for mid, (status, files) in zip(ids, pool.map(lookup, ids)):
                if status == 404:
                    continue
                record(mid, status, files)
                if len(listed) >= expected:
                    done = True
                    break
            if progress is not None and not done:
                progress(first + len(ids) - 1, len(listed))
            if done:
                break
    for _ in range(retries):
        for mid in [m for m, entry in listed.items() if entry["status"] is None]:
            status, files = lookup(mid)
            if status != 404:
                record(mid, status, files)
    return listed


def _lookup(mid: str) -> tuple[int | None, dict | None]:
    status, body = _get(f"{API}/model/files/{mid}?format=json")
    return status, (json.loads(body) if status == 200 else None)


def fetch(mid: str, main: list[dict], cache: Path, get=_get) -> tuple[list[tuple[str, bytes]], list[str]]:
    """The model's main files that can hold SBML, as ``(name, bytes)``, from the cache
    where a cached file's sha256 still matches, and the names that failed."""
    got, failed = [], []
    for entry in main:
        name = entry["name"]
        if not name.lower().endswith(SBML_SUFFIXES):
            continue
        path = cache / mid / Path(name).name
        want = entry.get("sha256sum")
        if path.exists() and (not want or hashlib.sha256(path.read_bytes()).hexdigest() == want):
            got.append((name, path.read_bytes()))
            continue
        quoted = urllib.parse.quote(name)
        status, data = get(f"{API}/model/download/{mid}?filename={quoted}")
        if status != 200 or (want and hashlib.sha256(data).hexdigest() != want):
            failed.append(name)
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        got.append((name, data))
    return got, failed


# -- the census ---------------------------------------------------------------------


def census(listed: dict[str, dict], files_of: Callable[[str, list[dict]], tuple]) -> tuple[list[dict], dict]:
    """Rows (one per listed id) and the summary's counts."""
    rows = []
    for mid, entry in sorted(listed.items()):
        row = {"id": mid, "main_files": " ".join(m["name"] for m in entry["main"])}
        if entry["status"] != 200:
            rows.append({**row, "outcome": "unreachable"})
            continue
        got, failed = files_of(mid, entry["main"])
        scans = [s for name, data in got for s in map(scan, sbml_documents(name, data)) if s]
        if not scans:
            rows.append({**row, "outcome": "download_failed" if failed else "no_sbml"})
            continue
        record = combine(scans)
        rows.append({**row, "outcome": "sbml", **record,
                     "required_packages": " ".join(record["required_packages"])})
    sbml = [r for r in rows if r["outcome"] == "sbml"]

    def ids(test):
        return [r["id"] for r in sbml if test(r)]

    counts = {
        "listed": len(rows),
        "sbml": len(sbml),
        "no_sbml": [r["id"] for r in rows if r["outcome"] == "no_sbml"],
        "download_failed": [r["id"] for r in rows if r["outcome"] == "download_failed"],
        "unreachable": [r["id"] for r in rows if r["outcome"] == "unreachable"],
        "delay": ids(lambda r: r["delay"]),
        "algebraic": ids(lambda r: r["algebraic"]),
        "fast": ids(lambda r: r["fast"]),
        "required_packages": {
            pkg: ids(lambda r, p=pkg: p in r["required_packages"].split())
            for pkg in sorted({p for r in sbml for p in r["required_packages"].split()})
        },
        "left_out": ids(lambda r: r["delay"] or r["algebraic"] or r["fast"]
                        or r["required_packages"]),
        "event_delay": len(ids(lambda r: r["event_delay"])),
        "events": len(ids(lambda r: r["events"])),
    }
    return rows, counts


COLUMNS = ("id", "outcome", "delay", "algebraic", "fast", "required_packages", "events",
           "event_delay", "main_files")


def write(out: Path, date: str, curated: int, rows: list[dict], counts: dict) -> Path:
    folder = out / date
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "models.csv", "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in COLUMNS})
    summary = {"date": date, "source": API, "curated_reported_by_biomodels": curated,
               **counts}
    (folder / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    (folder / "README.md").write_text(readme(summary), encoding="utf-8")
    return folder


def readme(s: dict) -> str:
    n = s["sbml"]

    def line(label, ids):
        listed = ", ".join(ids) if ids else "none"
        return f"| {label} | {len(ids)} | {100 * len(ids) / n:.1f}% | {listed} |"

    pkgs = [line(f"requires the `{p}` package", ids) for p, ids in s["required_packages"].items()]
    unread = len(s["no_sbml"]) + len(s["download_failed"]) + len(s["unreachable"])
    return "\n".join([
        f"# Curated BioModels that use what BNGsim leaves out ({s['date']})",
        "",
        "Generated by `tools/biomodels_census.py`; do not edit by hand.",
        "",
        (f"BioModels listed {s['curated_reported_by_biomodels']:,} manually curated models "
         f"on {s['date']}. The census read the SBML of {n:,} of them; "
         f"{unread} could not be read ({len(s['no_sbml'])} have no SBML file, "
         f"{len(s['download_failed'])} did not download and {len(s['unreachable'])} "
         "BioModels did not answer for)."),
        "",
        "| construct | models | of those with SBML | ids |",
        "|---|--:|--:|---|",
        line("`delay()` (a delay-differential equation)", s["delay"]),
        line("algebraic rule (a differential-algebraic equation)", s["algebraic"]),
        line("fast reaction (an equilibrium constraint)", s["fast"]),
        *pkgs,
        line("**any of these**", s["left_out"]),
        "",
        (f"For context, {s['events']} models have events, and {s['event_delay']} have an "
         "event with a delay, which BNGsim supports."),
        "",
        (f"Without SBML: {', '.join(s['no_sbml']) or 'none'}. "
         f"Did not download: {', '.join(s['download_failed']) or 'none'}. "
         f"Unreachable: {', '.join(s['unreachable']) or 'none'}."),
        "",
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--cache", type=Path, required=True,
                        help="where downloaded model files are kept and reused")
    parser.add_argument("--out", type=Path, default=Path("census/biomodels"))
    parser.add_argument("--max-id", type=int, default=3000,
                        help="the highest BIOMD number to try (default 3000)")
    parser.add_argument("--workers", type=int, default=8,
                        help="BioModels lookups to run at once (default 8)")
    args = parser.parse_args(argv)
    date = dt.datetime.now().astimezone().date().isoformat()  # the local date
    curated = curated_count()
    print(f"BioModels lists {curated} manually curated models", file=sys.stderr)
    saved = args.cache / f"listing-{date}.json"
    answers = json.loads(saved.read_text()) if saved.exists() else {}

    def lookup(mid: str) -> tuple[int | None, dict | None]:
        if mid in answers:  # an answer from earlier today
            return answers[mid]["status"], answers[mid]["files"]
        status, files = _lookup(mid)
        if status is not None:
            answers[mid] = {"status": status, "files": files}
        return status, files

    listed = list_curated(
        curated, args.max_id, lookup, workers=args.workers,
        progress=lambda last, n: print(f"  up to BIOMD{last:010d}: {n} listed",
                                       file=sys.stderr, flush=True))
    if len(listed) < curated:
        print(f"found only {len(listed)} curated ids up to BIOMD{args.max_id:010d}",
              file=sys.stderr)
    args.cache.mkdir(parents=True, exist_ok=True)
    saved.write_text(json.dumps(answers, sort_keys=True))
    print(f"reading {len(listed)} models", file=sys.stderr, flush=True)
    rows, counts = census(listed, lambda mid, main: fetch(mid, main, args.cache))
    folder = write(args.out, date, curated, rows, counts)
    print(f"{len(counts['left_out'])} of {counts['sbml']} models with SBML use a "
          f"construct BNGsim leaves out; wrote {folder}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
