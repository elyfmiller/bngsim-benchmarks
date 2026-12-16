"""Readable summaries of the published results, generated from the published data.

    published/<suite>/<label>/README.md   one snapshot: what it measured on what, every
                                          member's correctness, the timings
    published/README.md                   every suite: only its latest snapshot, its tally;
                                          the standards and sweeps sections
    published/archive/README.md           every superseded snapshot, at its original path
                                          and whether it is CURRENT or OUT OF DATE
    published/index.json                  the same index, machine-readable
    published/reference-failures.md       every reference-engine failure, by engine,
                                          each with its upstream issue (bench.ledger)

A snapshot's README is a function of that snapshot's manifest.json, correctness.csv
and timing.csv alone, and its CSVs of its manifest and job records
(``publish.snapshot_tables``). The index is a function of the snapshots, problems/ and the
code (``bench.staleness``), and of the newest bngsim release seen on PyPI, which
index.json records with the day it was looked up. So every one of these files can be
regenerated from what is committed: tests/test_summary.py does so and fails on any
difference, and ``bench publish --index`` rewrites them, the CSVs included.
"""

from __future__ import annotations

import csv
import io
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from . import attribution, specs, staleness

INDEX_SCHEMA = 1
README = "README.md"
INDEX_JSON = "index.json"
ARCHIVE_DIR = "archive"
ARCHIVE_README = f"{ARCHIVE_DIR}/{README}"

# One line per suite, for people (the suites themselves are specs.SUITES).
DESCRIPTIONS = {
    "fit-net": "PyBioNetFit (PyBNF) parameter fitting on curated BNGL-Models jobs: "
               "fixed-point objective agreement, paired cost per objective evaluation, "
               "and end-to-end fits on the bngsim and legacy BioNetGen backends",
    "ode-net": "ODE on the `.net` generated from published BNGL",
    "ode-sbml": "ODE on published SBML, read as it is",
    "ssa-sbml": "exact SSA on published SBML, amounts as molecule counts",
    "ss-net": "steady state on the `.net` generated from published BNGL",
    "ss-sbml": "steady state on published SBML, read as it is",
    "ssa-net": "exact SSA on the `.net` generated from published BNGL",
    "psa-net": "partial scaling (PSA) on the `.net` generated from published BNGL",
    "sens-net": "forward sensitivities on the `.net` generated from published BNGL",
    "ode-antimony": "ODE on Antimony converted from ode-net and ode-sbml members",
    "sens-sbml": "forward sensitivities on SBML, from PEtab benchmark problems",
    "nf-xml-aggregation": "network-free on BNG-XML from published BNGL: multivalent aggregation",
    "nf-xml-signaling": "network-free on BNG-XML from published BNGL: signaling and gene circuits",
}

# Job outcomes in the order a tally lists them; any other comes after, by name.
OUTCOMES = ("PASS", "REFERENCE_FAILED", "DIFF", "UNSUPPORTED", "EXCEPTION", "TIMEOUT",
            "BAD_TEST", "NOT_APPLICABLE", "PENDING")
OUTCOME_MEANINGS = {
    "PASS": "BNGsim agrees with every reference (counted BNGsim correct)",
    "REFERENCE_FAILED": "BNGsim ran and agrees with every reference that ran; another "
                        "reference failed on its own, or disagreed and two others refute it "
                        "(counted BNGsim correct; the failure is the reference's)",
    "DIFF": "BNGsim disagrees with a reference that ran and is not refuted, whatever else "
            "failed (counted BNGsim wrong, unless every such disagreement is attributed to "
            "the reference by published/attributions.yaml, then BNGsim correct)",
    "UNSUPPORTED": "BNGsim declines the model or protocol as unsupported, saying why "
                   "(counted BNGsim declines)",
    "EXCEPTION": "BNGsim failed on a model a reference ran (counted BNGsim wrong)",
    "TIMEOUT": "BNGsim ran out of time (counted BNGsim wrong)",
    "BAD_TEST": "the model could not be prepared, or every engine failed (not judged)",
    "NOT_APPLICABLE": "no reference applies to the model (a derived-network reader such "
                      "as BNG3 on SBML with no faithful BNGL form): nothing to compare "
                      "(not judged)",
    "PENDING": "the job had no result yet when its snapshot was published, which is "
               "marked partial (counted pending, in no other count)",
}
# What BNGsim's result on a job is, for people, from the job's correctness.csv rows
# (``bngsim_result``). The outcome codes stay in the CSVs; the tables say these.
CORRECT, WRONG, DECLINES, NOT_JUDGED = "correct", "wrong", "declines", "not judged"
PENDING = "pending"
RESULT_WORDS = {
    "PASS": "correct", "REFERENCE_FAILED": "correct", "attributed": "correct (attributed)",
    "DIFF": "wrong (DIFF)", "EXCEPTION": "wrong (error)", "TIMEOUT": "wrong (timeout)",
    "UNSUPPORTED": "declines", "BAD_TEST": "not judged",
    "NOT_APPLICABLE": "not judged (no applicable reference)",
    "harness": "not judged (our harness)",
    "harness_agreed": "correct (the DIFF is our harness's)", "PENDING": "pending",
}
# A capability whose DIFF can come from something no reference row shows (sens: BNGsim's
# own configurations, its observables, its likelihood and gradient checks): an
# attribution of its rows never makes the job correct.
ROWLESS_DIFF = frozenset({"sens"})
REFERENCE_FAILURES = "reference-failures.md"
# Environment versions, not engine labels: ``bionetgen`` is BioNetGen 2's
# distribution (run_network, NFsim), while BNG3 is the separate 3.x package that
# happens to share the PyPI/import name. The fitting application is PyBioNetFit
# (PyBNF), not PyBioNetGen; its ``bionetgen`` backend is labelled separately in the
# fit tables (``_fit_engine_label``).
ENGINE_NAMES = {"bionetgen": "BioNetGen 2 distribution", "roadrunner": "libRoadRunner",
                "copasi": "COPASI", "amici": "AMICI",
                "bng3": "BioNetGen 3 (BNG3)", "nfsim": "NFsim",
                "rulemonkey": "RuleMonkey", "antimony": "Antimony", "petab": "PEtab"}


def _fit_engine_label(engine: str, capability: str = "") -> str:
    """The human name of a fit-table engine. The job/CSV id ``bionetgen`` is
    PyBioNetFit's legacy-backend setting, not the PyBioNetGen library's name."""
    return "PyBioNetFit" if capability == "fit" and engine == "bionetgen" else engine
# A per-reference status as a table cell (correctness.csv's ``status``).
STATUS_CELLS = {"ok": "ok", "crash": "crash", "timeout": "timeout", "n/a": "unsupported",
                "not_applicable": "–"}
# Which half of the ODE gate a DIFF failed (correctness.csv's ``failed_check``).
FAILED_CHECKS = {"vendored": "failed bngsim's vendored verdict",
                 "species": "failed the per-species check",
                 "both": "failed both the vendored verdict and the per-species check"}
NOT_TIMED = {"crash": "crash", "timeout": "timeout", "n/a": "unsupported",
             "not_applicable": "not applicable"}
FORMAT_DOC = "docs/published_format.md"


# --------------------------------------------------------------------------- #
# Reading a snapshot
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Snapshot:
    path: Path
    manifest: dict[str, Any]
    correctness: list[dict[str, str]]
    timing: list[dict[str, str]]

    @property
    def suite(self) -> str:
        return self.manifest["suite"]

    @property
    def label(self) -> str:
        return self.path.name


def _read_csv(path: Path) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def read_snapshot(path: Path) -> Snapshot:
    path = Path(path)
    return Snapshot(path, json.loads((path / "manifest.json").read_text(encoding="utf-8")),
                    _read_csv(path / "correctness.csv"), _read_csv(path / "timing.csv"))


def snapshots(published: Path) -> dict[str, list[Path]]:
    """Every core-suite snapshot directory under ``published``, by suite, oldest
    first (by the manifest's ``published`` time, then the label).

    A sharding snapshot (``published/sharding/<label>/``) is two levels down as
    well, but it is a separate track, indexed by ``bench.sharding.index``: it is
    not a suite snapshot and is left out here.
    """
    out: dict[str, list[tuple[str, str, Path]]] = {}
    for man in sorted(Path(published).glob("*/*/manifest.json")):
        m = json.loads(man.read_text(encoding="utf-8"))
        suite = m.get("suite") or man.parent.parent.name
        if suite == "sharding" or m.get("kind") == "sharding":
            continue
        out.setdefault(suite, []).append(
            (m.get("published") or "", man.parent.name, man.parent))
    return {s: [p for _, _, p in sorted(v)] for s, v in sorted(out.items())}


# --------------------------------------------------------------------------- #
# Formatting
# --------------------------------------------------------------------------- #
def _natural(name: str) -> list[Any]:
    """Sort key putting ``nc=30`` before ``nc=100``."""
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", name)]


def _sig(x: float, digits: int) -> str:
    if x >= 10 ** digits:
        return f"{x:.0f}"
    if x >= 1e-4:
        return f"{x:#.{digits}g}".rstrip(".")
    return f"{x:.{digits - 1}e}"


def seconds(text: str | None, digits: int = 3) -> str:
    """A time in seconds as people read it: three significant figures (no exponent
    from 0.0001 s up)."""
    return "" if text in (None, "") else _sig(float(text), digits)


def solve_cells(median: str | None, low: str | None, high: str | None) -> tuple[str, str]:
    """A median and its confidence interval, to as many significant figures (3 to 6)
    as it takes for the interval's ends to differ."""
    if median in (None, ""):
        return "", ""
    if low in (None, "") or high in (None, ""):
        return seconds(median), ""
    for digits in range(3, 7):
        lo, hi = seconds(low, digits), seconds(high, digits)
        if lo != hi:
            break
    return seconds(median, digits), f"{lo}–{hi}"


def _ratio(x: float) -> str:
    return f"{x:.0f}" if x >= 10 else f"{x:#.2g}".rstrip(".")


def _cell(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def one_line(text: str | None, limit: int = 200) -> str:
    """The first line of an error, cut at ``limit`` characters, as a code span."""
    first = (text or "").strip().splitlines()[0].strip() if (text or "").strip() else ""
    if len(first) > limit:
        first = first[: limit - 1].rstrip() + "…"
    tick = "``" if "`" in first else "`"
    pad = " " if tick == "``" else ""
    return f"{tick}{pad}{first}{pad}{tick}" if first else ""


def _table(header: list[str], align: str, rows: list[list[str]]) -> list[str]:
    seps = {"l": "---", "r": "--:"}
    return (["| " + " | ".join(header) + " |",
             "|" + "|".join(seps[a] for a in align) + "|"]
            + ["| " + " | ".join(_cell(c) for c in r) + " |" for r in rows])


def tally(outcomes: list[str]) -> str:
    """``4 PASS, 6 REFERENCE_FAILED``, in the order of OUTCOMES."""
    counts = Counter(outcomes)
    order = [o for o in OUTCOMES if o in counts] + sorted(set(counts) - set(OUTCOMES))
    return ", ".join(f"{counts[o]} {o}" for o in order)


def _positions(ps: list[int]) -> str:
    """``1-4, 7``."""
    ps = sorted(set(ps))
    runs: list[list[int]] = []
    for p in ps:
        if runs and p == runs[-1][-1] + 1:
            runs[-1].append(p)
        else:
            runs.append([p])
    return ", ".join(f"#{r[0]}" if len(r) == 1 else f"#{r[0]}-{r[-1]}" for r in runs)


def _when(stamp: str | None) -> str:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})", stamp or "")
    return f"{m.group(1)} {m.group(2)} UTC" if m else (stamp or "")


# --------------------------------------------------------------------------- #
# One snapshot's README
# --------------------------------------------------------------------------- #
def _groups(rows: list[dict[str, str]]) -> list[tuple[tuple[int, str], list[dict[str, str]]]]:
    """Rows grouped by job, each keyed by its (position, setting), in the order the CSV
    lists them. A member may have more than one correctness job in a setting (ode-antimony:
    the check of the conversion and the reference engines); a correctness row names its
    job (``job_id``), so each is its own group, under the same key. A row with no job
    (timing.csv) is grouped by (position, setting) alone."""
    out: dict[tuple[int, str, str], list[dict[str, str]]] = {}
    for r in rows:
        out.setdefault((int(r["position"]), r.get("setting") or "", r.get("job_id") or ""),
                       []).append(r)
    return [((pos, setting), g) for (pos, setting, _), g in out.items()]


def _job_label(rows: list[dict[str, str]]) -> str:
    """A job's engines, from its id (``bngsim-vs-bngsim_net``), to tell apart two jobs
    of one member in one setting."""
    parts = (rows[0].get("job_id") or "").split("/")
    return parts[2] if len(parts) > 2 else ""


def _engine_order(names: set[str], manifest: dict[str, Any]) -> list[str]:
    """BNGsim's own engines first, then the references in the order the job ids name
    them (``bngsim-vs-run_network-roadrunner-copasi-amici``), then the rest."""
    named: list[str] = []
    for job in manifest.get("jobs") or []:
        parts = job["job_id"].split("/")
        if len(parts) > 2:
            for n in parts[2].split("-"):
                if n not in named:
                    named.append(n)
    own = sorted((n for n in names if n.startswith("bngsim")), key=_natural)
    refs = [n for n in named if n in names and n not in own]
    rest = sorted(names - set(own) - set(refs), key=_natural)
    return own + refs + rest


def _member_cell(snap: Snapshot, problem: str) -> str:
    for m in snap.manifest.get("members") or []:
        src = m.get("source") or {}
        if m.get("problem") == problem and src.get("repo") and src.get("commit") \
                and src.get("path"):
            return (f"[{problem}](https://github.com/{src['repo']}/blob/{src['commit']}/"
                    f"{src['path']})")
    return problem


def _size(row: dict[str, str]) -> str:
    sp, rx = row.get("species") or "", row.get("reactions") or ""
    return f"{sp} / {rx}" if sp or rx else ""


def _verdict(row: dict[str, str]) -> str:
    """A reference's cell: ``ok``; a disagreement (``DIFF (species)``, ``refuted``,
    ``DIFF, attributed`` to the reference or ``DIFF, convention``); what it got wrong
    otherwise (``crash``, ``timeout``, ``missing output``, ``wrong answer``,
    ``unsupported``), with ``(our harness)`` where our harness caused it; ``–`` where
    the comparison does not apply."""
    status = row.get("status") or ""
    if status == "DIFF":
        if row.get("refuted_by") or f"{row.get('engine')}: refuted" in (row.get("agreement")
                                                                         or ""):
            return "refuted"
        if row.get("attributed_to") == "reference":
            return "DIFF, attributed"
        if row.get("attributed_to") == "convention":
            return "DIFF, convention"
        if row.get("attributed_to") == "harness":
            return "DIFF (our harness)"
        fc = row.get("failed_check")
        return f"DIFF ({fc})" if fc else "DIFF"
    word = attribution.kind(row) if attribution.is_reference(row.get("engine")) else None
    word = word or STATUS_CELLS.get(status, status)
    return f"{word} (our harness)" if row.get("attributed_to") == "harness" else word


def _diff_detail(row: dict[str, str]) -> str:
    """A disagreement with one reference, in a few words: ``amici (max error / peak
    5.2e+219; failed the per-species check)``."""
    bits = []
    if row.get("max_err_over_peak"):
        bits.append(f"max error / peak {float(row['max_err_over_peak']):.2g}")
    if row.get("failed_check") in FAILED_CHECKS:
        bits.append(FAILED_CHECKS[row["failed_check"]])
    return f"{row.get('engine')}" + (f" ({'; '.join(bits)})" if bits else "")


def _standing(row: dict[str, str]) -> bool:
    """A disagreement that stands against BNGsim: not refuted, not attributed (to the
    reference, a convention, or our own harness)."""
    return (row.get("status") == "DIFF" and not row.get("refuted_by")
            and row.get("attributed_to") not in ("reference", "convention", "harness"))


def bngsim_result(rows: list[dict[str, str]], capabilities=()) -> tuple[str, str]:
    """BNGsim's result on one job, from the job's correctness.csv rows: (``correct``,
    ``wrong``, ``declines`` or ``not judged``; how, a key of RESULT_WORDS).

    Correct: it agrees with every reference that ran (PASS, REFERENCE_FAILED, which
    includes a refuted reference), or every disagreement left is attributed to the
    reference or to a convention (published/attributions.yaml). Wrong: a disagreement
    that stands, an error, or running out of time. Declines: it refused the model or
    protocol in its own words (UNSUPPORTED). Not judged (``harness``): every
    disagreement is attributed, one of them to our own harness (it ran the reference
    wrongly, or its own check of BNGsim scored the DIFF wrongly), and no reference
    agreed with BNGsim (another tool: ``attribution.is_external``; then it is correct,
    ``harness_agreed``). Pending: a partial snapshot's job
    with no result yet (PENDING), in no other count."""
    outcome = (rows[0].get("outcome") if rows else "") or ""
    if outcome == "PENDING":
        return PENDING, outcome
    if outcome in ("PASS", "REFERENCE_FAILED"):
        return CORRECT, outcome
    if outcome == "DIFF":
        diffs = [r for r in rows if r.get("status") == "DIFF" and not r.get("refuted_by")]
        if diffs and not any(_standing(r) for r in diffs) \
                and not set(capabilities) & ROWLESS_DIFF:
            # A disagreement our harness caused (it ran the reference wrongly, or its
            # own check scored it wrongly) is neither BNGsim's nor the reference's:
            # unless another reference, another tool, agreed with BNGsim (not BNGsim's
            # own checks, as in attribution.sole_evidence), the job does not judge it.
            if any(r.get("attributed_to") == "harness" for r in diffs):
                if any(r.get("status") == "ok" and attribution.is_external(r.get("engine"))
                       for r in rows):
                    return CORRECT, "harness_agreed"
                return NOT_JUDGED, "harness"
            return CORRECT, "attributed"
        return WRONG, "DIFF"
    if outcome == "UNSUPPORTED":
        return DECLINES, outcome
    if outcome in ("EXCEPTION", "TIMEOUT"):
        return WRONG, outcome
    return NOT_JUDGED, outcome


def bngsim_tally(groups, capabilities=()) -> dict[str, int]:
    """How many jobs BNGsim got right, wrong, declined, and could not be judged on, and
    of the right ones how many with every reference agreeing (``pass``), with a
    reference that failed or was refuted (``reference_failed``), with every
    disagreement attributed (``attributed``), and with a disagreement our harness caused
    and another reference agreeing (``harness_agreed``). ``pending``: the jobs of a partial
    snapshot with no result yet, which are not among the ``jobs`` counted."""
    out = {"jobs": 0, CORRECT: 0, "pass": 0, "reference_failed": 0, "attributed": 0,
           "harness_agreed": 0, WRONG: 0, DECLINES: 0, "not_judged": 0, "harness": 0, PENDING: 0}
    for _, g in groups:
        word, how = bngsim_result(g, capabilities)
        if word == PENDING:
            out[PENDING] += 1
            continue
        out["jobs"] += 1
        out[word if word != NOT_JUDGED else "not_judged"] += 1
        if how == "harness":
            out["harness"] += 1
        if word == CORRECT:
            out[{"PASS": "pass", "REFERENCE_FAILED": "reference_failed"}.get(how, how)] += 1
    return out


def reference_failures(rows: list[dict[str, str]], *, own: bool = False
                       ) -> list[dict[str, str]]:
    """The rows where a reference engine, another tool, got something wrong
    (``attribution.kind``), each with its ``kind`` and ``symptom``; not the ones our
    harness caused, nor BNGsim's own engines and checks. ``own``: instead, the rows of
    a reference of BNGsim's own code lineage (rm_driver, RuleMonkey's driver)."""
    out = []
    for r in rows:
        if not attribution.is_reference(r.get("engine")) or r.get("attributed_to") == "harness":
            continue
        if attribution.is_external(r.get("engine")) == own:
            continue
        k = attribution.kind(r)
        if k:
            out.append({**r, "kind": k, "symptom": attribution.symptom(r)})
    return out


def collapse(fails: list[dict[str, str]]) -> list[dict[str, str]]:
    """One entry per engine, job and kind of failure: a reference run in several
    variants of one job (run_network at each N_c) that fails each the same way is one
    thing to report, with its variants named (``variants``)."""
    out: dict[tuple, dict[str, Any]] = {}
    for r in fails:
        key = (attribution.family(r.get("engine")), r.get("engine_version"), r.get("suite"),
               r.get("position"), r.get("problem"), r["kind"], r.get("issue") or "")
        entry = out.setdefault(key, {**r, "variants": [], "settings": [], "job_ids": []})
        for k, v in (("variants", r.get("engine") or ""), ("settings", r.get("setting") or "")):
            if v not in entry[k]:
                entry[k].append(v)
        if r.get("job_id") and r["job_id"] not in entry["job_ids"]:
            entry["job_ids"].append(r["job_id"])
    for r in out.values():
        r["variants"].sort(key=_natural)
        r["setting"] = ", ".join(r["settings"])
        # A variant that is a mode of a family engine (AMICI's direct Newton) must
        # be named even when it is the only one that failed: the family label alone
        # would hide which configuration got it wrong.
        if len(r["variants"]) > 1 or any(
                attribution.family(v) != v for v in r["variants"]):
            r["symptom"] = f"in {', '.join(r['variants'])}: {r['symptom']}"
    return list(out.values())


def harness_failures(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """The rows of a reference our harness ran wrongly (not those of its own checks of
    BNGsim, which the headline names)."""
    return [r for r in rows if r.get("attributed_to") == "harness"
            and attribution.is_reference(r.get("engine"))]


def issue_link(url: str) -> str:
    """``[AMICI-dev/AMICI#3620](url)`` for a GitHub issue, else the URL as a link."""
    m = re.match(r"https://github\.com/([^/]+/[^/]+)/issues/(\d+)", url or "")
    return f"[{m.group(1)}#{m.group(2)}]({url})" if m else f"<{url}>"


def issues_cell(text: str | None) -> str:
    """Every issue a row names, linked; what to check before one is filed (``check:
    ...``); or ``not filed yet``."""
    if (text or "").startswith(attribution.CHECK):
        return text or ""
    urls = (text or "").split()
    return ", ".join(issue_link(u) for u in urls) if urls else attribution.NOT_FILED


def _engine_label(row: dict[str, str]) -> str:
    if (row.get("engine") or "").split("@", 1)[0] in attribution.HARNESS_CHECKS:
        # The harness's own check of BNGsim's answer, which BNGsim's label would hide.
        return f"our harness's engine-free checks of BNGsim {row.get('engine_version') or ''}".rstrip()
    if row.get("suite") == "fit-net" and (row.get("engine") or "").split("@", 1)[0] \
            == "bionetgen":
        version = row.get("engine_version")
        return f"PyBioNetFit (BioNetGen {version} backend)" if version \
            else "PyBioNetFit (legacy BioNetGen backend)"
    return attribution.label(row.get("engine") or "", row.get("engine_version") or None)


def _build_text(b: dict[str, Any]) -> str:
    """What the manifest says the bngsim wheel was built with, for the BNGsim line:
    ``; built with klu (without lapack_dense, mir); code generation: <compiler
    --version>``. Empty where the manifest records neither (a snapshot from before
    they were recorded)."""
    out = ""
    f = b.get("features")
    if isinstance(f, dict) and f:
        on = [k for k, v in f.items() if v]
        off = [k for k, v in f.items() if not v]
        out += f"; built with {', '.join(on) or 'no optional features'}"
        if off:
            out += f" (without {', '.join(off)})"
    c = b.get("codegen_compiler")
    if isinstance(c, dict) and (c.get("version") or c.get("command")):
        out += f"; code generation: {c.get('version') or c.get('command')}"
    return out


def _header(snap: Snapshot, provisional: str | None = None) -> list[str]:
    m = snap.manifest
    b = m.get("bngsim") or {}
    engines = ", ".join(f"{ENGINE_NAMES.get(k, k)} {', '.join(map(str, v))}"
                        for k, v in (m.get("engines") or {}).items() if v)
    h = m.get("harness") or {}
    cores = "; ".join(f"{c.get('upstream')} {c.get('ref')} ({str(c.get('commit'))[:12]})"
                      for c in h.get("parity_core") or [])
    harness = f"bench {', '.join(h.get('bench') or ['?'])}"
    commits = ", ".join(str(c)[:12] for c in h.get("source_commits") or [])
    if commits:
        harness += f" at commit{'s' if len(h['source_commits']) > 1 else ''} {commits}"
    if cores:
        harness += f"; verdict code {cores}"
    node = (m.get("node_type") or "none (no timing)").replace(" | ", ", ")
    n = len(m.get("members") or [])
    what = DESCRIPTIONS.get(snap.suite, snap.suite)
    lines = [
        f"# {snap.suite}: bngsim {b.get('version')} ({b.get('build_commit')})",
        "",
        f"{what[:1].upper()}{what[1:]}. {n} models, each run by BNGsim and by reference "
        "engines that check it.",
        "Generated by `bench publish` from this directory's `manifest.json`, "
        "`correctness.csv` and `timing.csv`; do not edit. Column meanings: "
        f"[{FORMAT_DOC}](../../../{FORMAT_DOC}).",
        "",
        f"- BNGsim: {b.get('version')}, build {b.get('build_commit')}{_build_text(b)}",
        f"- Environment: {engines}" if engines else "- Environment: (not recorded)",
        f"- Harness: {harness}",
        f"- Timing node: {node}",
        f"- Published: {_when(m.get('published'))}",
    ]
    if provisional:
        lines.append(f"- **Provisional**: {provisional}")
    if m.get("partial"):
        p = pending_jobs(m)
        n = p["correctness"] + p["timing"]
        lines.append(f"- **Partial**: published before every job had a result; {n} "
                     f"job{'s are' if n != 1 else ' is'} pending ({p['correctness']} "
                     f"correctness, {p['timing']} timing): no result, no numbers, in no "
                     "total, and marked pending in the tables below")
    return lines


def pending_jobs(manifest: dict[str, Any]) -> dict[str, int]:
    """How many of a snapshot's correctness and timing jobs are pending (PENDING: a
    partial snapshot's jobs with no result)."""
    out = {"correctness": 0, "timing": 0}
    for j in manifest.get("jobs") or []:
        if j.get("outcome") == "PENDING" and j.get("kind") in out:
            out[j["kind"]] += 1
    return out


def _job_file(snap: Snapshot, problem: str, setting: str,
              job_id: str | None = None) -> str | None:
    """The record of a member's correctness job in this snapshot: the job ``job_id``
    where given, else the member's first in its setting."""
    for j in snap.manifest.get("jobs") or []:
        parts = j.get("job_id", "").split("/")
        if j.get("kind") == "correctness" and j.get("problem") == problem \
                and len(parts) > 3 and parts[3] == setting and j.get("file") \
                and (not job_id or j["job_id"] == job_id):
            return j["file"]
    return None


def _where(pos: int, problem: str, setting: str, multi: bool) -> str:
    return f"#{pos} {problem}" + (f" [{setting}]" if multi else "")


def _bngsim_error(rows: list[dict[str, str]]) -> str:
    """BNGsim's own error on a job: its row's (``bngsim``), or the job's."""
    for r in rows:
        if r.get("engine") in (None, "", "bngsim") and r.get("error"):
            return one_line(r["error"])
    return ""


def _record_link(snap: Snapshot, problem: str, setting: str, job_id: str | None = None) -> str:
    f = _job_file(snap, problem, setting, job_id)
    return f"[record]({f})" if f else ""


def _bngsim_issues(rows: list[dict[str, str]]) -> list[str]:
    urls: list[str] = []
    for r in rows:
        for u in (r.get("bngsim_issue") or "").split():
            if u not in urls:
                urls.append(u)
    return urls


def _headline(snap: Snapshot) -> list[str]:
    """BNGsim's own result first: how many jobs it got right, wrong and declined, each
    one it got wrong or declined named and linked, then the count of what the reference
    engines got wrong, which is theirs, not BNGsim's."""
    groups = _groups(snap.correctness)
    caps = snap.manifest.get("capabilities") or []
    multi = len({st for (_, st), _ in groups}) > 1
    t = bngsim_tally(groups, caps)
    parts = []
    if t["pass"]:
        parts.append(f"{t['pass']} with every reference agreeing")
    if t["reference_failed"]:
        parts.append(f"{t['reference_failed']} where a reference failed or was refuted and "
                     "every other one agrees")
    if t["attributed"]:
        parts.append(f"{t['attributed']} where every disagreement is the reference's, or a "
                     "convention's, by a reviewed attribution (below)")
    if t["harness_agreed"]:
        parts.append(f"{t['harness_agreed']} where another reference agrees and a "
                     "disagreement is our harness's, by a reviewed attribution (below)")
    lines = ["", "## BNGsim's result", "",
             f"- **BNGsim correct: {t[CORRECT]} of {t['jobs']}**"
             + (f" ({'; '.join(parts)})" if parts else "")]
    wrong, declined, attributed, ours, pending = [], [], [], [], []
    ours_agreed: list[str] = []  # jobs correct where a disagreement was our harness's
    ours_checks = 0  # of the jobs not judged for our harness, those its own check misjudged
    jobs_of = Counter(key for key, _ in groups)
    for (pos, setting), g in groups:
        word, how = bngsim_result(g, caps)
        where = _where(pos, g[0]["problem"], setting, multi)
        if jobs_of[(pos, setting)] > 1 and _job_label(g):
            where += f" ({_job_label(g)})"
        if word == PENDING:
            pending.append(f"  - {where}: {one_line(g[0].get('error')) or 'no result yet'}")
            continue
        links = [x for x in [_record_link(snap, g[0]["problem"], setting, g[0].get("job_id")),
                             *map(issue_link, _bngsim_issues(g))] if x]
        tail = f" ({', '.join(links)})" if links else ""
        if word == WRONG and how == "DIFF":
            standing = [_diff_detail(r) for r in g if _standing(r)]
            what = ("disagrees with " + ", ".join(standing)) if standing else \
                "disagrees with a check no reference row shows (see the record)"
            wrong.append(f"  - {where}: {what}{tail}")
        elif word == WRONG:
            err = _bngsim_error(g)
            wrong.append(f"  - {where}: {RESULT_WORDS[how]}" + (f", {err}" if err else "")
                         + tail)
        elif word == DECLINES:
            err = _bngsim_error(g)
            declined.append(f"  - {where}: " + (err or "unsupported") + tail)
        elif how == "harness":
            ours_checks += any(r.get("status") == "DIFF" and r.get("attributed_to") == "harness"
                               and not attribution.is_reference(r.get("engine")) for r in g)
            for r in g:
                if r.get("status") == "DIFF" and r.get("attributed_to") == "harness":
                    ev = f" ([evidence]({r['evidence']}))" if r.get("evidence") else ""
                    ours.append(f"  - {where}, {_engine_label(r)}: "
                                f"{r.get('attribution') or ''}{ev}")
        elif how == "harness_agreed":
            for r in g:
                if r.get("status") == "DIFF" and r.get("attributed_to"):
                    ev = f" ([evidence]({r['evidence']}))" if r.get("evidence") else ""
                    ours_agreed.append(f"  - {where}, {_engine_label(r)}"
                                       + (" (our harness)" if r["attributed_to"] == "harness"
                                          else "") + f": {r.get('attribution') or ''}{ev}")
        elif how == "attributed":
            for r in g:
                if r.get("status") == "DIFF" and r.get("attributed_to"):
                    ev = f" ([evidence]({r['evidence']}))" if r.get("evidence") else ""
                    attributed.append(f"  - {where}, {_engine_label(r)}: "
                                      f"{r.get('attribution') or ''}{ev}")
    lines.append(f"- **BNGsim wrong: {t[WRONG]}**" + (":" if wrong else ""))
    lines += wrong
    lines.append(f"- **BNGsim declines: {t[DECLINES]}**" + (" (it refuses the model or "
                 "protocol, saying why):" if declined else ""))
    lines += declined
    if t["not_judged"]:
        others, ours_n = t["not_judged"] - t.get("harness", 0), t.get("harness", 0)
        why = []
        if others:
            why.append(("" if not ours_n else f"{others} where ")
                       + "the model could not be prepared, or every engine failed")
        if ours_n - ours_checks:
            why.append(f"{ours_n - ours_checks} where our harness ran a reference wrongly, "
                       "so its disagreement is neither BNGsim's nor the reference's")
        if ours_checks:
            why.append(f"{ours_checks} where our harness's own check of BNGsim's answer "
                       "scored a DIFF wrongly, so the DIFF is not BNGsim's")
        lines.append(f"- Not judged: {t['not_judged']} ({'; '.join(why)})"
                     + (":" if ours else ""))
        lines += ours
    if pending:
        lines.append(f"- Pending: {len(pending)} (a partial snapshot: no result yet, "
                     "counted in no total above):")
        lines += pending
    fails = collapse(reference_failures(snap.correctness))
    lines.append(f"- Reference engines: {len(fails)} failure{'s' if len(fails) != 1 else ''} "
                 "of a reference engine on its own, listed under "
                 "[What the reference engines got wrong](#what-the-reference-engines-got-wrong)"
                 f"; every suite's: [{REFERENCE_FAILURES}](../../{REFERENCE_FAILURES}).")
    if attributed:
        lines += ["", "Disagreements attributed to the reference, or to a convention the engines "
                  "differ in (published/attributions.yaml; "
                  "the DIFF stays in correctness.csv):", "", *[x[2:] for x in attributed]]
    if ours_agreed:
        lines += ["", "Disagreements where another reference agrees with BNGsim and one was our "
                  "harness's: it ran a reference wrongly, or its own check scored BNGsim's answer "
                  "wrongly (published/attributions.yaml; the DIFF stays in correctness.csv):", "",
                  *[x[2:] for x in ours_agreed]]
    return lines


def _correctness(snap: Snapshot) -> list[str]:
    groups = _groups(snap.correctness)
    caps = snap.manifest.get("capabilities") or []
    multi = len({s for (_, s), _ in groups}) > 1
    engines = _engine_order({r["engine"] for r in snap.correctness if r.get("engine")},
                            snap.manifest)
    jobs = [j for j in snap.manifest.get("jobs") or [] if j.get("kind") == "correctness"]
    n_members = len(snap.manifest.get("members") or [])
    count = f" ({len(jobs)} correctness jobs)" if len(jobs) != n_members else ""
    lines = ["", "## Correctness", "",
             f"BNGsim's result on each job{count}, then each reference's check of BNGsim: ok; "
             "DIFF (it disagrees; for an ODE, which half of the gate failed); refuted (it "
             "disagrees, and other references agree with BNGsim and disagree with it); DIFF, "
             "attributed (the disagreement is the reference's, by a reviewed attribution); "
             "crash, timeout, missing output (it returned no value for a compared species or "
             "time), wrong answer (what it returned fails an engine-free check), unsupported "
             "(it cannot run the model faithfully), each the reference's own failure; – (the "
             "comparison does not apply). The outcome codes are in correctness.csv: "
             f"{tally([g[0]['outcome'] for _, g in groups])}.", ""]
    header = ["#", "model", *(["setting"] if multi else []), "species / reactions",
              "BNGsim", *(_fit_engine_label(e, caps[0] if caps else "")
                          for e in engines)]
    align = "rl" + ("l" if multi else "") + "rl" + "l" * len(engines)
    rows, na = [], {}
    last = None
    for (pos, setting), g in groups:
        by = {r.get("engine") or "": r for r in g}
        problem = g[0]["problem"]
        again, last = pos == last, pos
        _, how = bngsim_result(g, caps)
        rows.append(["" if again else str(pos), "" if again else _member_cell(snap, problem),
                     *([setting] if multi else []), "" if again else _size(g[0]),
                     RESULT_WORDS.get(how, how),
                     *(_verdict(by[e]) if e in by else "" for e in engines)])
        for r in g:
            if r.get("status") == "not_applicable":
                na.setdefault((r["engine"], r.get("error") or ""), []).append(pos)
    lines += _table(header, align, rows)
    lines += _reference_section(snap, multi)
    ours = harness_failures(snap.correctness)
    if ours:
        lines += ["", "Not the engines' failures but our harness's own: it ran the engine "
                  "wrongly, or not the way the engine can run the protocol.", ""]
        seen: dict[tuple[str, str], list[str]] = {}
        for r in ours:
            seen.setdefault((r["engine"].split("@", 1)[0], r.get("attribution") or ""),
                            []).append(_where(int(r["position"]), r["problem"],
                                              r.get("setting") or "", multi))
        lines += [f"- {engine}, {', '.join(dict.fromkeys(ws))}: {why}"
                  for (engine, why), ws in seen.items()]
    if na:
        lines += ["", "Not applicable by design:", ""]
        lines += [f"- {engine}, {_positions(ps)}: {one_line(reason)}"
                  for (engine, reason), ps in na.items()]
    return lines


def _reference_section(snap: Snapshot, multi: bool) -> list[str]:
    """What each reference engine got wrong on its own, by engine, as a list to file
    upstream issues from: engine and version, model, what, one-line symptom, issue."""
    fails = collapse(reference_failures(snap.correctness))
    lines = ["", "## What the reference engines got wrong", ""]
    if not fails and not reference_failures(snap.correctness, own=True):
        return lines + ["Nothing: every reference that applies ran and agreed with BNGsim, "
                        "or disagreed with it where BNGsim is counted wrong above."]
    by_engine: dict[str, list[dict[str, str]]] = {}
    for r in fails:
        by_engine.setdefault(_engine_label(r), []).append(r)
    counts = "; ".join(f"{e} {len(rs)}" + (f" ({sum(1 for r in rs if not r.get('issue'))} "
                                            f"{attribution.NOT_FILED})"
                                            if any(not r.get("issue") for r in rs) else "")
                       for e, rs in by_engine.items())
    own = collapse(reference_failures(snap.correctness, own=True))
    lines += [f"{len(fails)} failure{'s' if len(fails) != 1 else ''}, each the reference's "
              f"own, not BNGsim's: {counts}. "
              f"Every suite's: [{REFERENCE_FAILURES}](../../{REFERENCE_FAILURES}).", ""]
    rows = []
    for e, rs in by_engine.items():
        for r in rs:
            rows.append([e, r["position"], r["problem"], *([r.get("setting") or ""]
                                                         if multi else []),
                         r["kind"], r["symptom"], issues_cell(r.get("issue"))])
    lines += _table(["engine", "#", "model", *(["setting"] if multi else []), "what",
                     "symptom", "upstream issue"], "lrl" + ("l" if multi else "") + "lll", rows)
    if own:
        lines += ["", "BNGsim's own code, run through rm_driver (RuleMonkey's own driver; "
                  "RuleMonkey is BNGsim's nf_exact engine), not another tool's:", ""]
        lines += [f"- #{r['position']} {r['problem']}"
                  + (f" [{r['setting']}]" if multi else "") + f", {_engine_label(r)}: "
                  f"{r['kind']}, {r['symptom']}" for r in own]
    return lines


# What a timing row computed (timing.csv's ``quantity``), as a heading and what it
# means, for a snapshot that timed more than one thing. A quantity not listed is
# headed by its name.
QUANTITIES = {
    "fit": ("objective evaluation / fit",
            "a PyBNF objective evaluation at a fixed parameter point, or one "
            "end-to-end fit at a fixed iteration budget"),
    "sens_shard": ("parameter-sharded forward sensitivities",
                   "the stitched sensitivity tensor from parameter-sharded CVODES jobs"),
    "sensitivities": ("Forward sensitivities",
                      "Every engine here computes the sensitivities BNGsim does: each "
                      "output's derivative with respect to each parameter. A "
                      "`*_central_fd` row is computed, not measured: central differences, "
                      "2N of the plain solves below by the engine it names, N the "
                      "parameters (given beside it), at the protocol's tolerances; its "
                      "interval is the plain solve's, scaled by 2N. It is not the cost of "
                      "the correctness references `fd_roadrunner` and `run_network_fd`, "
                      "which take two steps (4N solves) at tighter tolerances."),
    "llh_gradient": ("Gradient of a log-likelihood",
                     "One derivative per parameter of one number, not the sensitivity "
                     "matrix above, so not comparable with it. `amici_adjoint` is AMICI's "
                     "adjoint; `bngsim_gradient`, where the suite times one, is BNGsim's, "
                     "from its forward sensitivities (BNGsim has no adjoint). A member "
                     "with no row here timed no gradient; why, if a reason was recorded, "
                     "is in the first table."),
    "plain_solve": ("One plain solve",
                    "No derivatives: the unit a finite-difference gradient repeats, timed "
                    "beside the sensitivities so that cost can be derived. Not comparable "
                    "with the derivatives above."),
}


def _quantity(row: dict[str, str]) -> str:
    return row.get("quantity") or ""


def _quantity_order(rows: list[dict[str, str]]) -> list[str]:
    """The quantities a snapshot timed: BNGsim's own first, then QUANTITIES' order,
    then the rest by name. A row with no engine (a withheld or failed timing) has none."""
    seen = {_quantity(r) for r in rows if r.get("engine")}
    own = next((_quantity(r) for r in rows if r.get("engine") == "bngsim"), None)
    rest = [*(q for q in QUANTITIES if q in seen), *sorted(seen - set(QUANTITIES))]
    if own is None:  # no bngsim row: the first quantity seen leads
        return rest or [""]
    return [own, *(q for q in rest if q != own)]


def _timing(snap: Snapshot) -> list[str]:
    groups = _groups(snap.timing)
    if not groups:
        return ["", "## Timing", "", "No timing in this snapshot."]
    engines = _engine_order({r["engine"] for r in snap.timing if r.get("engine")},
                            snap.manifest)
    rank = {e: i for i, e in enumerate(engines)}
    lines = ["", "## Timing", "",
             "Absolute seconds on the timing node. *pre-sim*: the one-time cost before the "
             "timed solves, measured cold: each engine's own code generation and load, "
             "BNGsim's as a reference's; blank for an engine started fresh for every "
             "solve, whose load is inside every solve. *shared input*: BNG2.pl generating "
             "the network every engine reads (the `.net`, or the SBML exported from it) or, "
             "network-free, writing the BNG-XML (standalone NFsim's BNG2.pl writes it inside "
             "every trajectory); it is timed once beside BNGsim and is in no engine's "
             "pre-sim. *solve*: "
             "the median warm solve over the timed rounds, with its bootstrap 95% "
             "confidence interval. An engine that did not run in the correctness job is "
             "not timed (its reason is under Correctness); a timing whose correctness "
             "outcome does not let it run is withheld, except beside a DIFF attributed to "
             "the reference, where BNGsim is counted correct and its timing is shown "
             "where one was run.", ""]
    capability = next(iter(snap.manifest.get("capabilities") or []), "")
    roles: dict[str, list[str]] = {}
    for r in sorted(snap.timing, key=lambda r: rank.get(r.get("engine") or "", len(rank))):
        if r.get("status") == "timed" and r.get("role") \
                and r["role"] not in roles.setdefault(r["engine"], []):
            roles[r["engine"]].append(r["role"])
    by_role: dict[str, list[str]] = {}
    for e, rs in roles.items():
        for role in rs:
            by_role.setdefault(role, []).append(e)
    if by_role:
        lines += ["How each engine is timed:", "",
                  *(f"- {', '.join(_fit_engine_label(e, capability) for e in es)}: {role}"
                    for role, es in by_role.items()), ""]
    quantities = _quantity_order(snap.timing)
    for i, q in enumerate(quantities):
        rows = [r for r in snap.timing
                if _quantity(r) == q or (i == 0 and not r.get("engine"))]
        if len(quantities) > 1:
            title, meaning = QUANTITIES.get(q, (q, ""))
            lines += ["", f"### {title}", "", *([meaning, ""] if meaning else [])]
        lines += _timing_table(snap, _groups(rows), engines, rank,
                               "####" if len(quantities) > 1 else "###")
    return lines


def _attributed(snap: Snapshot) -> set[tuple[int, str]]:
    """The jobs where BNGsim is counted correct by an attribution of every disagreement."""
    caps = snap.manifest.get("capabilities") or []
    return {key for key, g in _groups(snap.correctness)
            if bngsim_result(g, caps) == (CORRECT, "attributed")}


def _ours(snap: Snapshot) -> set[tuple[int, str]]:
    """The jobs where a disagreement was our harness's: not judged, or correct where
    another reference agrees (either way a timing behind it stays withheld)."""
    caps = snap.manifest.get("capabilities") or []
    return {key for key, g in _groups(snap.correctness)
            if bngsim_result(g, caps)[1] in ("harness", "harness_agreed")}


def _timing_table(snap: Snapshot, groups: list, engines: list[str],
                  rank: dict[str, int], level: str = "###") -> list[str]:
    """One table of timings that computed the same thing, and its speedups."""
    capability = next(iter(snap.manifest.get("capabilities") or []), "")
    multi = len({s for (_, s), _ in _groups(snap.timing)}) > 1
    attributed = _attributed(snap)
    ours = _ours(snap)
    shared = any(_shared_input(r) for _, g in groups for r in g)
    header = ["#", "model", *(["setting"] if multi else []), "rounds",
              *(["shared input"] if shared else []), "engine", "pre-sim", "solve", "95% CI"]
    align = "rl" + ("l" if multi else "") + "r" + ("r" if shared else "") + "lrrl"
    rows, failed = [], []
    solve: dict[tuple[int, str], dict[str, float]] = {}
    last = None
    for (pos, setting), g in groups:
        g = sorted(g, key=lambda r: rank.get(r.get("engine") or "", len(rank)))
        problem = g[0]["problem"]
        rounds = next((r.get("rounds") for r in g if r.get("rounds")), "") or ""
        step = next((x for x in map(_shared_input, g) if x), "")
        again, last = pos == last, pos
        for i, r in enumerate(g):
            first = i == 0
            lead = [str(pos) if first and not again else "",
                    problem if first and not again else "",
                    *([setting if first else ""] if multi else []), rounds if first else "",
                    *([step if first else ""] if shared else [])]
            status = r.get("status") or ""
            engine = _fit_engine_label(r.get("engine") or "", capability)
            if engine == "rulemonkey":
                from .gather import RM_DRIVER

                engine = RM_DRIVER
            if r.get("derived_from") and r.get("parameters"):
                engine += f" (2 × {r['parameters']} {r['derived_from']} solves)"
            if status == "timed":
                med, ci = solve_cells(r.get("sim_median_seconds"), r.get("sim_ci_low_seconds"),
                                      r.get("sim_ci_high_seconds"))
                if r.get("reproducible") == "False":
                    med += " (not reproducible)"
                rows.append([*lead, engine, seconds(r.get("presim_seconds")), med, ci])
                if r.get("sim_median_seconds"):
                    solve.setdefault((pos, setting), {})[r["engine"]] = \
                        float(r["sim_median_seconds"])
            elif not r.get("engine") and status == "pending":
                rows.append([*lead, "–", "", f"pending: {r.get('error') or 'no result yet'}",
                             ""])
            elif not r.get("engine"):
                what = (f"withheld: {r.get('error')}" if status == "withheld"
                        else f"timing failed: {status}")
                if status == "withheld" and (pos, setting) in attributed \
                        and "attributed" not in (r.get("error") or ""):
                    # Withheld when published; the DIFF has been attributed since.
                    what += ", since attributed to the reference; no timing in this snapshot"
                elif status == "withheld" and (pos, setting) in ours:
                    what += ", since found to be our harness's; no timing in this snapshot"
                rows.append([*lead, "–", "", what, ""])
                if status != "withheld":
                    failed.append(f"- #{pos} {problem}" + (f" [{setting}]" if multi else "")
                                  + f": {status}, {one_line(r.get('error'))}")
            else:
                rows.append([*lead, engine, "",
                             f"not timed: {NOT_TIMED.get(status, status)}", ""])
    lines = _table(header, align, rows)
    if failed:
        lines += ["", "Timing jobs that failed:", "", *failed]
    names = [e for e in engines if any(r.get("engine") == e for _, g in groups for r in g)]
    lines += _speedups(groups, solve, names, multi, level, capability)
    return lines


# The method of an engine whose method differs from BNGsim's in the same table.
METHODS = {"_central_fd": "central finite differences", "amici_adjoint": "adjoint",
           "amici_newton": "Newton, integration fallback",
           "amici_newton_only": "Newton only"}
RM_DRIVER_NOTE = ("rm_driver, RuleMonkey's own driver, runs the code BNGsim runs as "
                  "`nf_exact`: its times are shown, and divide nothing.")


def _method_label(engine: str, capability: str = "") -> str:
    """``roadrunner_central_fd (central finite differences)``, ``amici_adjoint
    (adjoint)``, network-free ``NFsim (standalone)``; any other engine as it is."""
    if capability == "nf" and engine == "nfsim":
        return "NFsim (standalone)"
    if capability == "fit" and engine == "bionetgen":
        return "PyBioNetFit"
    base = engine.split("@", 1)[0]
    for key, method in METHODS.items():
        if base.endswith(key) or base == key:
            return f"{engine} ({method})"
    return engine


def _shared_input(row: dict[str, str]) -> str:
    """The shared input step a timing row records beside BNGsim's pre-sim: ``netgen
    0.261`` (BNG2.pl's network generation) or ``xml 0.217`` (network-free, its BNG-XML),
    or blank."""
    for key, label in (("netgen_seconds", "netgen"), ("xml_seconds", "xml")):
        if row.get(key):
            return f"{label} {seconds(row[key])}"
    return ""


# Network-free: BNGsim's two engines, divided one by the other in the speedup view.
NF_SETTINGS = {"nf_reject": "NFsim vendored in BNGsim", "nf_exact": "RuleMonkey in BNGsim"}
NF_PAIR = "RuleMonkey vs NFsim (both in BNGsim)"


def _speedups(groups: list, solve: dict[tuple[int, str], dict[str, float]],
              engines: list[str], multi: bool, level: str = "###",
              capability: str = "") -> list[str]:
    """Each reference's solve median over BNGsim's, among timings of one quantity, each
    column naming its method where that differs from BNGsim's (``METHODS``): BNGsim's
    engine is its first one there (``bngsim``, ``bngsim_gradient``, ``bngsim_ode``;
    ``bngsim@nc=N`` for a reference at the same ``@nc=N``). Network-free, standalone
    NFsim divides both settings, BNGsim's two engines are divided one by the other
    (``NF_PAIR``, on the nf_exact row: nf_reject's time over nf_exact's), and rm_driver,
    the code BNGsim runs as nf_exact, divides nothing (``gather.like_for_like``).
    Derived from the table above, never stored."""
    from .gather import like_for_like

    own = [e for e in engines if e.startswith("bngsim") and "_central_fd" not in e]
    if not own:
        return []
    base = own[0].split("@", 1)[0]
    refs = [e for e in engines if not e.startswith("bngsim")]

    def ratio(times: dict[str, float], ref: str, setting: str) -> str:
        mine = base + (ref[ref.index("@"):] if "@" in ref else "")
        if ref in times and times.get(mine) and like_for_like(capability, setting, ref):
            return _ratio(times[ref] / times[mine])
        return ""

    def pair(pos: int, setting: str) -> str:
        """nf_reject's time over nf_exact's, BNGsim's own two engines on one member."""
        if capability != "nf" or setting != "nf_exact":
            return ""
        exact = (solve.get((pos, "nf_exact")) or {}).get(base)
        reject = (solve.get((pos, "nf_reject")) or {}).get(base)
        return _ratio(reject / exact) if exact and reject else ""

    rows = []
    for (pos, setting), g in groups:
        times = solve.get((pos, setting)) or {}
        cells = [ratio(times, r, setting) for r in refs] + [pair(pos, setting)]
        if any(cells):
            rows.append([str(pos), g[0]["problem"], *([setting] if multi else []), *cells])
    if not rows:
        return []
    names = [*refs, NF_PAIR]
    used = [i for i in range(len(names)) if any(r[-len(names) + i] for r in rows)]
    lead = 3 if multi else 2
    rows = [r[:lead] + [r[lead + i] for i in used] for r in rows]
    header = ["#", "model", *(["setting"] if multi else []),
              *(_method_label(names[i], capability) for i in used)]
    whose = ("BNGsim's (`bngsim`; for a reference at `@nc=N`, `bngsim@nc=N`)"
             if base == "bngsim" else f"BNGsim's (`{base}`)")
    like = {"nf": " Both BNGsim settings are divided by standalone NFsim (BNG2.pl running "
                  "NFsim, a fresh process for every trajectory, so its start-up is in its "
                  "time): `nf_reject`, the NFsim vendored in BNGsim, and `nf_exact`, "
                  f"RuleMonkey in BNGsim. *{NF_PAIR}* divides BNGsim's `nf_reject` time by its "
                  "`nf_exact` time on the same member (two timing jobs on one node type): "
                  f"above 1, its RuleMonkey is the faster. {RM_DRIVER_NOTE}",
            "sens": " A column computed by another method than BNGsim's says which: "
                    "central finite differences (2N plain solves by the engine it names, the "
                    "way a user of that engine gets the same sensitivities) or AMICI's "
                    "adjoint (another way to the same gradient)."}.get(capability, "")
    return (["", f"{level} Speedup (derived)", "",
             f"Each reference's solve median divided by {whose}, from the table above: "
             f"above 1, BNGsim solves faster. Pre-sim costs are not in it.{like}", ""]
            + _table(header, "rl" + ("l" if multi else "") + "r" * len(used), rows))


def snapshot_readme(snap: Snapshot, provisional: str | None = None) -> str:
    """The README of one snapshot, from its manifest and CSVs only: BNGsim's own
    result first, then each job's, what the references got wrong, and the timings.
    ``provisional``: why its release's results are provisional, if they are
    (published/provisional-releases.json)."""
    return "\n".join(_header(snap, provisional) + _headline(snap) + _correctness(snap)
                     + _timing(snap)) + "\n"


# --------------------------------------------------------------------------- #
# The index
# --------------------------------------------------------------------------- #
def index(published: Path, problems: list[specs.Problem], jobs: list, *,
          release: dict[str, str] | None, root: Path,
          snaps: dict[Path, Snapshot] | None = None) -> dict[str, Any]:
    """Every suite of specs.SUITES: its latest snapshot, the tally of its correctness
    outcomes, BNGsim's result (``bngsim_tally``) and the reference engines' failures,
    and its status (``bench.staleness``). ``snaps`` are the snapshots as their files
    are to be written (``generated``), read from disk where not given."""
    published = Path(published)
    snaps = snaps or {}
    found = snapshots(published)
    members = specs.suite_members(problems)
    pins = staleness.pins(root)
    skipped = staleness.skipped_releases(published)
    provisional = staleness.provisional_releases(published)
    suites = []
    for suite, (cap, formats) in specs.SUITES.items():
        entry: dict[str, Any] = {
            "suite": suite, "description": DESCRIPTIONS.get(suite, ""), "capability": cap,
            "formats": list(formats), "members": len(members.get(suite) or []),
        }
        paths = found.get(suite) or []
        if not paths:
            entry.update(snapshot=None, status=staleness.NOT_PUBLISHED, reasons=[], notes=[])
            suites.append(entry)
            continue
        snap = snaps.get(paths[-1]) or read_snapshot(paths[-1])
        m = snap.manifest
        outcomes = [j.get("outcome") for j in m.get("jobs") or []
                    if j.get("kind") == "correctness"]
        fails = collapse(reference_failures(snap.correctness))
        reasons, notes = staleness.assess(snap.path, problems, jobs, pins=pins,
                                          release=release, skipped=skipped)
        entry.update(
            snapshot=snap.path.relative_to(published).as_posix(),
            older=[p.relative_to(published).as_posix() for p in paths[:-1]],
            published=m.get("published"), bngsim=m.get("bngsim"),
            # Its release's results are provisional (published/provisional-releases.json);
            # it was published before every job had a result (its PENDING jobs).
            provisional=(m.get("bngsim") or {}).get("version") in provisional,
            partial=bool(m.get("partial")), pending=pending_jobs(m),
            job_recipe=_job_recipe(m),
            correctness={"jobs": len(outcomes),
                         "outcomes": dict(sorted(Counter(outcomes).items()))},
            bngsim_result=bngsim_tally(_groups(snap.correctness), m.get("capabilities") or []),
            reference_failures={"failures": len(fails),
                                "not_filed": sum(1 for f in fails if not f.get("issue"))},
            status=staleness.OUT_OF_DATE if reasons else staleness.CURRENT, reasons=reasons,
            notes=notes)
        suites.append(entry)
    # Standards conformance is a separate track (bench.standards): whole
    # published sets, not 10-member core suites.
    from . import standards

    # Parameter sharding is a separate BNGsim-only study (bench.sharding), like
    # standards and sweeps outside the core suites and their totals.
    from . import sharding

    return {"schema": INDEX_SCHEMA, "bngsim_release": release,
            "skipped_releases": skipped, "provisional_releases": provisional,
            "suites": suites, "standards": standards.index(published),
            "sweeps": sweeps_index(published),
            "sharding": sharding.index(published),
            "generated_by": "bench publish --index", "formats": FORMAT_DOC}


def _job_recipe(manifest: dict[str, Any]) -> str:
    """What a suite's correctness jobs are, in the reader's terms.

    ``10 jobs`` when each member has one; otherwise the settings that make more
    (``20 jobs (10 nf_exact + 10 nf_reject)``, ``15 jobs (10 auto + 5 fitted)``),
    or, where one setting has two jobs per member, what the second one is
    (``20 jobs (10 self-consistency + 10 with references)`` for ode-antimony).
    """
    jobs = [j for j in manifest.get("jobs") or [] if j.get("kind") == "correctness"]
    n = len(jobs)
    settings = Counter((j.get("job_id") or "").split("/")[3]
                       if len((j.get("job_id") or "").split("/")) > 3 else ""
                       for j in jobs)
    if len(settings) > 1:
        return f"{n} jobs (" + " + ".join(f"{count} {name}" for name, count in settings.items()) + ")"
    own = sum("bngsim-vs-bngsim" in (j.get("job_id") or "") for j in jobs)
    if own:
        return f"{n} jobs ({own} self-consistency + {n - own} with references)"
    return f"{n} jobs"


def _result_cell(t: dict[str, int]) -> str:
    """``correct 9 of 10 jobs; wrong 1``, declines and not judged only where there are any."""
    cell = f"correct {t[CORRECT]} of {t['jobs']} jobs; wrong {t[WRONG]}"
    if t.get(DECLINES):
        cell += f"; declines {t[DECLINES]}"
    if t.get("not_judged"):
        cell += f"; not judged {t['not_judged']}"
    if t.get(PENDING):
        cell += f"; pending {t[PENDING]}"
    return cell


def sweeps_index(published: Path | str) -> list[dict[str, Any]]:
    """Every published sweep section, for ``published/index.json`` and the
    landing page. A sweep is a whole-corpus comparison, not a core suite: its
    provenance names the corpus and build, and its rows carry its own outcomes.
    """
    published = Path(published)
    root = published / "sweeps"
    out = []
    if not root.is_dir():
        return out
    from . import plots

    for path in sorted(root.glob("*/bngsim-*/provenance.json")):
        try:
            prov = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        snap = path.parent
        outcomes: Counter = Counter()
        rows_csv = snap / "rows.csv"
        if rows_csv.is_file():
            try:
                outcomes.update(r.get("outcome") or "" for r in _read_csv(rows_csv)
                                if r.get("outcome"))
            except (OSError, csv.Error):
                pass
        out.append({
            "sweep": prov.get("sweep") or snap.parent.name,
            "title": prov.get("title"),
            "snapshot": snap.relative_to(published).as_posix(),
            "figure": plots.figure_for(prov.get("sweep") or snap.parent.name,
                                           partial=bool(prov.get("partial"))),
            "bngsim": prov.get("bngsim"),
            "corpus": prov.get("corpus"),
            "rows": prov.get("rows"),
            "timed": prov.get("timed"),
            "untimed": prov.get("untimed"),
            "partial": bool(prov.get("partial")),
            "outcomes": dict(sorted(outcomes.items())),
            "created": prov.get("created"),
        })
        # Full-corpus snapshots are the sweep's primary evidence; a targeted
    # partial build (e.g. the LAPACK evaluation) stays beside them without
    # becoming the row a reader or a test sees first.
    return sorted(out, key=lambda e: (e["sweep"], bool(e.get("partial"))))


def _sweeps_section(entries: list[dict[str, Any]]) -> list[str]:
    """The landing page's separate sweeps table and figures, empty when none."""
    if not entries:
        return []
    from . import plots

    rows = []
    for e in entries:
        b = e.get("bngsim") or {}
        corpus = e.get("corpus") or {}
        outcomes = e.get("outcomes") or {}
        n = sum(outcomes.values())
        result = f"{outcomes.get('PASS', 0)} of {n}" if n else "–"
        if e.get("partial"):
            result += "; **partial**"
        timed, untimed = e.get("timed") or 0, e.get("untimed") or 0
        total = e.get("rows") or (timed + untimed)
        timing = f"{timed} of {total}" if timed or untimed else "–"
        where = str(corpus.get("name") or "–")
        if corpus.get("n_models") is not None:
            where += f" ({corpus['n_models']})"
        figure = e.get("figure")
        rows.append([f"[{e['sweep']}]({e['snapshot']}/summary.md)", where,
                     f"{b.get('version')}, {str(b.get('build_commit'))[:12]}",
                     result, timing,
                     f"[rows.csv]({e['snapshot']}/rows.csv)",
                     f"[view](sweeps/{plots.FIGURE_DIR}/{figure})" if figure else "–"])
    figures = []
    for e in entries:
        name = e.get("figure")
        if name and name not in figures:
            figures.append(name)
    lines = ["", "## Sweeps", "",
             "Whole-corpus parity/timing, settings and structure sweeps, outside the "
             "core suites and their totals. `PASS rows` counts the outcome column of "
             "that sweep's `rows.csv`; the data column links the raw rows behind each "
             "figure, and its summary gives the protocol and the full outcome and "
             "attribution breakdown.", "",
             *_table(["sweep", "corpus (models)", "BNGsim", "PASS rows", "timed",
                      "data", "figure"], "llllrll", rows),
             ""]
    if figures:
        lines += ["### Sweep figures", ""]
        for name in figures:
            lines += [f"![{plots.FIGURES[name]}](sweeps/{plots.FIGURE_DIR}/{name})", ""]
    return lines


def _suite_details(snap: Snapshot, entry: dict[str, Any]) -> list[str]:
    """One suite's compact correctness and timing tables, collapsed. The full
    snapshot keeps every record, reference failure and timing quantity."""
    caps = snap.manifest.get("capabilities") or []
    groups = _groups(snap.correctness)
    multi = len({setting for (_, setting), _ in groups}) > 1
    engines = [e for e in _engine_order(
        {r["engine"] for r in snap.correctness if r.get("engine")}, snap.manifest)
        if not e.startswith("bngsim")]
    rows = []
    for (pos, setting), g in groups:
        by = {r.get("engine") or "": r for r in g}
        _, how = bngsim_result(g, caps)
        rows.append([str(pos), g[0]["problem"], *([setting] if multi else []),
                     RESULT_WORDS.get(how, how),
                     *(_verdict(by[e]) if e in by else "–" for e in engines)])
    lines = ["<details>"]
    t = entry.get("bngsim_result") or {}
    summary = f"{t.get('correct', 0)} of {t.get('jobs', 0)} correct"
    extra = []
    if t.get("wrong"):
        extra.append(f"{t['wrong']} wrong")
    if t.get("declines"):
        extra.append(f"{t['declines']} declines")
    if t.get("not_judged"):
        extra.append(f"{t['not_judged']} not judged")
    if extra:
        summary += "; " + ", ".join(extra)
    lines[0] = f"<details><summary><strong>{snap.suite}</strong> — {summary}</summary>"
    lines += ["",
              f"[Full snapshot]({entry['snapshot']}/) · correctness, records and every "
              "timing quantity.", ""]
    timing = _compact_timing(snap)
    if timing:
        caption = ("BNGsim's median warm solve is in seconds; each reference "
                   "column is that reference's time divided by BNGsim's (so 10 "
                   "means the reference took 10x as long, and 0.5 means it took "
                   "half as long). A timing is published only where BNGsim's "
                   "correctness job passed (or its references failed); where "
                   "there is none, the cell says why.")
        if "fit" in caps:
            caption += (" For end-to-end rows, the objective columns are the "
                        "final/best objective each fit found (lower is better); "
                        "fixed-point rows compare 21 shared parameter vectors, "
                        "so no single objective is shown.")
        lines += [caption, "", *timing]
    lines += ["", "</details>", ""]
    return lines


def _timing_status(row: dict[str, str]) -> str:
    """A timing cell for a row that was not timed: why, in a few words."""
    status = row.get("status") or ""
    if status == "withheld":
        return f"withheld: {row.get('error') or 'correctness'}"
    if status == "pending":
        return "pending"
    return NOT_TIMED.get(status, status) or "–"


def _fit_objectives(snap: Snapshot) -> dict[tuple[str, str, str], Any]:
    """Final/best objective of each end-to-end fit, from its job record.

    ``timing.csv`` deliberately holds times, not the fit's output. The compact
    landing-page table shows the two together, so it reads the small job records
    the snapshot already carries. A missing or unreadable record is simply not
    shown; the snapshot remains the authority.
    """
    out: dict[tuple[str, str, str], Any] = {}
    for entry in snap.manifest.get("jobs") or []:
        parts = (entry.get("job_id") or "").split("/")
        if len(parts) != 5 or parts[0] != "fit" or parts[4] != "timing":
            continue
        _, problem, engine, setting, _ = parts
        if setting == "fixed-points":
            continue
        try:
            record = json.loads((snap.path / entry["file"]).read_text(encoding="utf-8"))
        except (OSError, ValueError, KeyError):
            continue
        objective = (record.get("measurements") or {}).get("final_objective")
        if isinstance(objective, (int, float)):
            out[(problem, setting, engine)] = objective
    return out


def _objective(value: Any) -> str:
    """A final objective to six significant figures, or a dash when there is none."""
    return "–" if value is None else _sig(float(value), 6)


def _compact_timing(snap: Snapshot) -> list[str]:
    """One row per member: BNGsim's median warm solve (or why there is none) and
    each reference's ratio to it, for the snapshot's primary timing quantity."""
    if not snap.timing:
        return []
    from .gather import like_for_like

    primary = _quantity_order(snap.timing)[0]
    rows_all = [r for r in snap.timing
                if _quantity(r) == primary or not r.get("engine")]
    groups = _groups(rows_all)
    capability = next(iter(snap.manifest.get("capabilities") or []), "")
    engines = [e for e in _engine_order(
        {r["engine"] for r in rows_all if r.get("engine")}, snap.manifest)
        if not e.startswith("bngsim")]
    multi = len({setting for (_, setting), _ in groups}) > 1
    show_objectives = capability == "fit"
    objectives = _fit_objectives(snap) if show_objectives else {}
    rows = []
    for (pos, setting), g in groups:
        problem = g[0]["problem"]
        b = next((r for r in g if r.get("engine") == "bngsim"
                  and r.get("status") == "timed"), None)
        if b is not None:
            bngsim = seconds(b.get("sim_median_seconds"))
        else:
            br = next((r for r in g if r.get("engine") == "bngsim"), None)
            jr = next((r for r in g if not r.get("engine")), None)
            bngsim = _timing_status(br or jr or {})
        cells = []
        for e in engines:
            r = next((r for r in g if r.get("engine") == e), None)
            cell = "–"
            if r is not None:
                if r.get("status") == "timed" and b is not None \
                        and like_for_like(capability, setting, e):
                    try:
                        cell = _ratio(float(r["sim_median_seconds"])
                                      / float(b["sim_median_seconds"]))
                    except (KeyError, TypeError, ValueError, ZeroDivisionError):
                        cell = "–"
                elif r.get("status") != "timed":
                    cell = _timing_status(r)
            cells.append(cell)
        row = [str(pos), problem, *([setting] if multi else []), bngsim, *cells]
        if show_objectives:
            row.append(_objective(objectives.get((problem, setting, "bngsim"))))
            row.extend(_objective(objectives.get((problem, setting, e)))
                       for e in engines)
        rows.append(row)
    if not rows:
        return []
    lead = 3 if multi else 2
    n = len(engines)
    used = [i for i in range(n) if any(r[lead + 1 + i] != "–" for r in rows)]
    engines = [engines[i] for i in used]
    if show_objectives:
        rows = [r[:lead + 1] + [r[lead + 1 + i] for i in used]
                + [r[lead + 1 + n]] + [r[lead + 2 + n + i] for i in used]
                for r in rows]
    else:
        rows = [r[:lead + 1] + [r[lead + 1 + i] for i in used] for r in rows]
    headers = ["#", "model", *(["setting"] if multi else []), "BNGsim (s)",
               *(_fit_engine_label(e, capability) + " / BNGsim" for e in engines)]
    align = "rl" + ("l" if multi else "") + "r" + "r" * len(engines)
    if show_objectives:
        headers += ["BNGsim objective",
                    *(_fit_engine_label(e, capability) + " objective" for e in engines)]
        align += "r" * (1 + len(engines))
    return _table(headers, align, rows)


def _suite_tables(idx: dict[str, Any], published: Path | None) -> list[str]:
    """The landing page's collapsible per-suite tables, empty without the
    published directory (a synthetic index has no snapshots to read)."""
    if published is None:
        return []
    blocks = []
    for entry in idx.get("suites") or []:
        if not entry.get("snapshot"):
            continue
        snap = read_snapshot(Path(published) / entry["snapshot"])
        blocks.extend(_suite_details(snap, entry))
    if not blocks:
        return []
    return ["", "## Suite tables", "",
            "Compact correctness and timing tables for every published suite, "
            "collapsed so the page stays readable. Follow a suite's full snapshot "
            "for its records, reference failures and every timing quantity.", "",
            *blocks]


def _sharding_section(entries: list[dict[str, Any]]) -> list[str]:
    """The landing page's parameter-sharding section, empty when there is none."""
    if not entries:
        return []
    from . import plots

    rows = []
    for e in entries:
        b = e.get("bngsim") or {}
        correctness = e.get("correctness") or {}
        tally_text = ", ".join(f"{n} {k}" for k, n in sorted(correctness.items())) or "–"
        best = e.get("best_speedup")
        rows.append([
            f"[sharding]({e['snapshot']}/{README})",
            f"{b.get('version')}, {str(b.get('build_commit'))[:12]}",
            str(e.get("node_type") or "–"),
            f"{e.get('jobs', 0)} ({e.get('problems', 0)} problems)",
            str(e.get("configurations", 0)),
            tally_text,
            f"{_ratio(best)}×" if isinstance(best, (int, float)) else "–",
            f"[sharding.csv]({e.get('csv') or e['snapshot'] + '/sharding.csv'})",
        ])
    return ["", "## Parameter sharding", "",
            ("BNGsim's `compute_all_sensitivities` split into parameter chunks on "
             "one `.net`: the stitched tensor's agreement with the coupled serial "
             "solve, and wall/CPU time per distinct shard configuration, on a "
             "whole node. BNGsim-only, outside the core suites and their totals. "
             "Each snapshot has one row per problem, setting and actual "
             "`(chunk_size, n_chunks)` configuration (`sharding.csv`), the full "
             "scrubbed job records, and the best wall configuration and speedup "
             "per member."), "",
            *_table(["snapshot", "BNGsim", "timing node", "jobs", "configurations",
                     "correctness", "best speedup", "data"],
                    "lllrrrll", rows),
            "",
            (f"The newest snapshot's configurations, from its `sharding.csv`: (a) the "
             "wall-clock speedup over the coupled serial solve and (b) the parallel "
             "efficiency, speedup per worker, against the number of workers (one "
             "parameter chunk each). A member keeps its colour and marker in both "
             "panels; `auto` is solid, `fitted` dashed. Above 1× in (a), sharding "
             "beats the serial solve; on the dotted line, it scales perfectly."),
            "",
            f"![{plots.SHARDING_TITLE}](sharding/{plots.FIGURE_DIR}/{plots.SHARDING_FIGURE})",
            ""]


def _standards_section(entries: list[dict[str, Any]]) -> list[str]:
    """The index's standards-conformance section, empty when there is none."""
    if not entries:
        return []
    rows = []
    for e in entries:
        b = e.get("bngsim") or {}
        std = e.get("standard") or {}
        counts = e.get("counts") or {}
        official = counts.get("official") or {}
        fair = (counts.get("fair") or {}).get("summary") or {}
        fair_pass = (fair.get("bngsim") or {}).get("pass")
        outcomes = counts.get("outcomes") or {}
        match = official.get("match", outcomes.get("PASS", "–"))
        passed = fair_pass if fair_pass is not None else outcomes.get("PASS", "–")
        rows.append([f"[{e['name']}]({e['snapshot']}/{README})",
                     f"{b.get('version')}, {str(b.get('build_commit'))[:12]}",
                     f"{std.get('describe')} ({str(std.get('commit'))[:8]})",
                     str(match), str(passed)])
    # A set that runs BNGsim outside its defaults says so here, not only in its
    # own README: everywhere else every engine runs at its defaults.
    suite_conventions = sorted({e["name"] for e in entries
                                if e.get("conventions") == "sbml-test-suite"})
    note = ([f"{', '.join(suite_conventions)}: BNGsim runs in its SBML Test Suite "
             "conventions mode, a deliberate non-default mode, because the suite's "
             "expected values follow the SBML spec's constants (its `avogadro`). "
             "Its README says what the mode changes.", ""]
            if suite_conventions else [])
    return ["", "## Standards conformance", "",
            "Whole published conformance sets, outside the 10-member core suites. "
            "Each snapshot has the per-case rows and both scoring vocabularies.", "",
            *note,
            *_table(["standard", "BNGsim", "suite", "official Match", "fair pass"],
                    "lllrr", rows),
            ""]


def index_readme(idx: dict[str, Any], published: Path | None = None) -> str:
    rel = idx.get("bngsim_release") or {}
    seen = (f"Newest bngsim release on PyPI: {rel['version']} (looked up {rel['checked']})."
            if rel.get("version") else "Newest bngsim release on PyPI: not looked up.")
    if idx.get("skipped_releases"):
        seen += (f" Skipped on purpose ([{staleness.SKIPPED_FILE}]({staleness.SKIPPED_FILE}), "
                 "no snapshot is out of date for these): "
                 + ", ".join(idx["skipped_releases"]) + ".")
    rows = []
    stale_details = []
    total = Counter()
    n_fail = 0
    n_published = 0
    n_members = 0
    for e in idx["suites"]:
        if e.get("snapshot") is not None:
            n_members += e["members"]
        if e.get("snapshot") is None:
            rows.append([e["suite"], "–", "–", "–", "–", "not published"])
            continue
        n_published += 1
        b = e.get("bngsim") or {}
        t = e["bngsim_result"]
        total.update(t)
        f = e["reference_failures"]["failures"]
        n_fail += f
        readme = f"{e['snapshot']}/{README}"
        if e["status"] == staleness.CURRENT:
            status = "CURRENT" + (f" ({'; '.join(e['notes'])})" if e.get("notes") else "")
        else:
            status = f"**{e['status']}**"
            stale_details.append(f"- [{e['suite']}]({readme}): " + "; ".join(e["reasons"]))
        p = e.get("pending") or {}
        n_pending = (p.get("correctness") or 0) + (p.get("timing") or 0)
        marks = "".join(f", **{word}**" for word, on in
                        (("provisional", e.get("provisional")), ("partial", e.get("partial")))
                        if on) + (f" ({n_pending} job{'s' if n_pending != 1 else ''} pending)"
                                  if e.get("partial") else "")
        rows.append([f"[{e['suite']}]({readme})",
                     f"{e['members']} / {e['job_recipe']}",
                     f"{b.get('version')}, {str(e.get('published') or '')[:10]}{marks}",
                     f"[{_result_cell(t)}]({readme}#bngsims-result)",
                     f"[{f}]({readme}#what-the-reference-engines-got-wrong)", status])
    headline = []
    if n_published:
        parts = []
        if total["pass"]:
            parts.append(f"{total['pass']} with every reference agreeing")
        if total["reference_failed"]:
            parts.append(f"{total['reference_failed']} where a reference failed or was "
                         "refuted and every other one agrees")
        if total["attributed"]:
            parts.append(f"{total['attributed']} where every disagreement is the reference's, "
                         "or a convention's, by a reviewed attribution "
                         f"([{attribution.FILE}]({attribution.FILE}))")
        if total["harness_agreed"]:
            parts.append(f"{total['harness_agreed']} where another reference agrees and a "
                         "disagreement is our harness's "
                         f"([{attribution.FILE}]({attribution.FILE}))")
        headline = [
            f"Over the {n_published} published suites ({n_members} models, "
            f"{total['jobs']} correctness jobs):", "",
            f"- **BNGsim correct: {total[CORRECT]} of {total['jobs']} jobs**"
            + (f" ({'; '.join(parts)})" if parts else ""),
            f"- **BNGsim wrong: {total[WRONG]}** (a disagreement that stands, an error or a "
            "timeout; each suite's summary names and links each one)",
            f"- **BNGsim declines: {total[DECLINES]}** (it refuses the model or protocol, "
            "saying why)",
            *([f"- Not judged: {total['not_judged']}"] if total["not_judged"] else []),
            *([f"- Pending: {total[PENDING]} (jobs of a partial snapshot with no result yet, "
               "counted in no total above)"] if total[PENDING] else []),
            f"- Reference engines: {n_fail} failures of their own, by engine, with the "
            f"upstream issue of each: [{REFERENCE_FAILURES}]({REFERENCE_FAILURES})",
            ""]
    legend = [f"- {o}: {OUTCOME_MEANINGS[o]}" for o in OUTCOMES]
    # Each release whose results are provisional, first, in plain words.
    provisional = [f"**Provisional: the results of bngsim {v} are provisional**: "
                   f"{why.rstrip('.')}. "
                   f"([{staleness.PROVISIONAL_FILE}]({staleness.PROVISIONAL_FILE}); each "
                   "such suite is marked provisional below.)"
                   for v, why in sorted((idx.get("provisional_releases") or {}).items(),
                                        key=lambda kv: staleness.release_key(kv[0]) or ())]
    provisional = [x for line in provisional for x in (line, "")]
    lines = [
        "# Published results",
        "",
        "Our latest results, one snapshot per suite, each with its own summary (follow "
        "the suite name). Superseded snapshots are preserved in the "
        f"[archive]({ARCHIVE_README}); only the latest of each suite appears below. "
        "Generated by `bench publish --index` from the snapshots, "
        f"`problems/`, [{attribution.FILE}]({attribution.FILE}) and the code; do not edit. "
        f"The same index, machine-readable: [{INDEX_JSON}]({INDEX_JSON}); the files: "
        f"[{FORMAT_DOC}](../{FORMAT_DOC}).",
        "",
        *provisional,
        *headline,
        seen,
        "",
        *_table(["suite", "models / jobs", "snapshot", "BNGsim result",
                 "reference failures", "status"], "llllrl", rows),
        "",
        "*models / jobs*: the suite's members, then its correctness jobs, with the "
        "settings or reference sets that make more than one job per member. The "
        "BNGsim result column is a tally of those jobs.",
        "",
        *_suite_tables(idx, published),
        *_standards_section(idx.get("standards") or []),
        *_sweeps_section(idx.get("sweeps") or []),
        *_sharding_section(idx.get("sharding") or []),
        *(["<details>",
           f"<summary>Why {len(stale_details)} snapshot"
           f"{'s are' if len(stale_details) != 1 else ' is'} out of date</summary>", "",
           *stale_details,
           "</details>", ""] if stale_details else []),
        "*BNGsim*: correct where it agrees with every reference that ran (a reference that "
        "crashed, timed out or was refuted by two others is the reference's failure, and "
        "so is a disagreement a reviewed attribution puts on the reference); wrong where a "
        "disagreement stands, or it failed or ran out of time; declines where it refuses "
        "the model or protocol in its own words. *reference failures*: what the reference "
        "engines got wrong on their own, in the suite's summary and, every suite's, in "
        f"[{REFERENCE_FAILURES}]({REFERENCE_FAILURES}).",
        "",
        "A snapshot is OUT OF DATE when a newer bngsim release is on PyPI, or when what "
        "it measured differs from what the repository would measure now: the suite's "
        "members, a model file, a protocol, a verdict or the harness (problems/ and the "
        "code), or the engine versions the environment pins. Regenerating this page "
        "(`bench publish --index`) does not re-run the jobs; it only re-renders the "
        "summaries. `bench staleness` says why; a weekly workflow runs it and keeps "
        "one issue open while a suite is out of date.",
        "",
        "Outcome codes (one per correctness job, in each snapshot's correctness.csv), and "
        "how the summaries count them:",
        "",
        *legend,
    ]
    return "\n".join(lines) + "\n"


def archive_readme(idx: dict[str, Any]) -> str:
    """The superseded snapshots, and only those: the landing page's archive.

    They stay at their original paths, so links to them keep working, but they are
    not part of the latest results or their totals.
    """
    rows = []
    for e in idx["suites"]:
        for path in e.get("older") or []:
            label = path.split("/", 1)[-1]
            rows.append([e["suite"], f"[{label}](../{path}/{README})"])
    lines = [
        "# Archived results",
        "",
        "Superseded snapshots, kept unchanged for reproducibility at their original "
        f"paths. They are not part of the latest results or their totals: start at "
        f"[published results](../{README}).",
        "",
    ]
    if rows:
        lines += _table(["suite", "archived snapshot"], "ll", rows)
    else:
        lines.append("No older snapshots.")
    return "\n".join(lines) + "\n"


def status_of(idx: dict[str, Any] | None) -> list[tuple[Any, ...]] | None:
    """What an index says about each suite -- snapshot, status, reasons -- without
    the day the bngsim release was looked up."""
    if not idx:
        return None
    return [(e.get("suite"), e.get("snapshot"), e.get("status"), tuple(e.get("reasons") or ()),
             tuple(e.get("notes") or ())) for e in idx.get("suites") or []]


def committed_status(published: Path) -> list[tuple[Any, ...]] | None:
    """``status_of`` the committed published/index.json."""
    try:
        return status_of(json.loads((Path(published) / INDEX_JSON).read_text(encoding="utf-8")))
    except (OSError, ValueError):
        return None


def staleness_markdown(idx: dict[str, Any], *, shown: bool, link_base: str | None) -> str:
    """The out-of-date suites as markdown, for the issue the staleness workflow keeps:
    each with its latest snapshot and every reason. ``shown`` says whether the
    committed index already says so; ``link_base`` is the URL published/ paths are
    relative to (plain paths without it)."""
    rel = idx.get("bngsim_release") or {}
    stale = [e for e in idx["suites"] if e["status"] == staleness.OUT_OF_DATE]
    unpublished = [e["suite"] for e in idx["suites"] if e["status"] == staleness.NOT_PUBLISHED]

    def where(e: dict[str, Any]) -> str:
        label = e["snapshot"].split("/", 1)[-1]
        if link_base:
            return f"[{label}]({link_base.rstrip('/')}/{e['snapshot']}/{README})"
        return f"`published/{e['snapshot']}`"

    seen = (f"newest bngsim release on PyPI: {rel['version']}, looked up {rel['checked']}"
            if rel.get("version") else "bngsim release not looked up")
    if idx.get("skipped_releases"):
        seen += "; skipped on purpose: " + ", ".join(idx["skipped_releases"])
    lines = [f"{len(stale)} published suite{'s are' if len(stale) != 1 else ' is'} out of "
             f"date ({seen}).", ""]
    if stale:
        lines += _table(["suite", "snapshot", "why"], "lll",
                        [[e["suite"], where(e), "; ".join(e["reasons"])] for e in stale])
        lines.append("")
    if unpublished:
        lines += [f"Not published yet: {', '.join(unpublished)}.", ""]
    if not shown:
        lines += ["The committed `published/README.md` does not show this yet: run "
                  "`pixi run bench publish --index` and commit it.", ""]
    lines += ["To bring a suite up to date, re-run it (`bench submit SUITE`), publish it "
              "(`bench publish SUITE`) and commit `published/`. The staleness workflow "
              "(`.github/workflows/staleness.yml`) updates this issue every week and on "
              "every push to main, and closes it when every published suite is current."]
    return "\n".join(lines) + "\n"


def recorded_release(published: Path) -> dict[str, str] | None:
    """The bngsim release the committed index records, if any."""
    try:
        idx = json.loads((Path(published) / INDEX_JSON).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    rel = idx.get("bngsim_release")
    return rel if isinstance(rel, dict) and rel.get("version") else None


def generated(published: Path, problems: list[specs.Problem], jobs: list, *,
              release: dict[str, str] | None, root: Path) -> dict[Path, str]:
    """Every generated file under ``published`` and what it should hold."""
    from .publish import (CORRECTNESS_COLUMNS, EXTRA_TABLES, TIMING_COLUMNS, csv_text,
                          snapshot_extra_tables, snapshot_tables)

    published = Path(published)
    files = {}
    snaps: dict[Path, Snapshot] = {}
    provisional = staleness.provisional_releases(published)
    for paths in snapshots(published).values():
        for p in paths:
            # The CSVs from the snapshot's own records, then the README from them.
            corr, timing = snapshot_tables(p)
            texts = {"correctness.csv": csv_text(CORRECTNESS_COLUMNS, corr),
                     "timing.csv": csv_text(TIMING_COLUMNS, timing)}
            # The extra CSVs of the snapshot's capability (solver counters, PSA's
            # diagnostics), from the same records.
            texts.update({name: csv_text(EXTRA_TABLES[name][0], rows)
                          for name, rows in snapshot_extra_tables(p).items()})
            files.update({p / name: text for name, text in texts.items()})
            snap = read_snapshot(p)
            snap = Snapshot(p, snap.manifest, *(
                list(csv.DictReader(io.StringIO(texts[name])))
                for name in ("correctness.csv", "timing.csv")))
            snaps[p] = snap
            files[p / README] = snapshot_readme(
                snap, provisional.get((snap.manifest.get("bngsim") or {}).get("version")))
    idx = index(published, problems, jobs, release=release, root=root, snaps=snaps)
    files[published / INDEX_JSON] = json.dumps(idx, indent=1) + "\n"
    files[published / README] = index_readme(idx, published)
    # The superseded snapshots, reachable without crowding the latest results.
    files[published / ARCHIVE_README] = archive_readme(idx)
    # Every reference-engine failure, by engine, across the suites and screening.
    from . import ledger

    files.update(ledger.files(published, snaps, attribution.load(published),
                              staleness.pins(root)))
    # The sweep figures, from the same committed rows as the table above.
    from . import plots

    files.update(plots.generated(published))
    # The parameter-sharding figure, from the newest snapshot's committed CSV.
    files.update(plots.sharding_generated(published, idx.get("sharding") or []))
    return files


def differing(files: dict[Path, str]) -> list[Path]:
    """The generated files whose committed text is not what they should hold."""
    return [p for p, text in files.items()
            if not p.exists() or p.read_text(encoding="utf-8") != text]


def write(files: dict[Path, str]) -> list[Path]:
    """Write every file that differs; return those written."""
    changed = differing(files)
    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(files[p], encoding="utf-8")
    return changed
