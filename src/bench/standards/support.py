"""Per-engine support declarations for the SBML Test Suite.

The official database's green/red display is over the tests an engine declares it
supports; an engine's unsupported tags are part of its submission, not a failure.
For a cross-engine comparison that must be kept apart from pass/fail, or else an
engine that declines a construct looks worse than one that attempts it and gets
it wrong.

The declarations below are the public submissions' (versions and dates recorded),
which is what the official table uses. BNGsim's current runtime SSOT is recorded
beside them, so a change in the installed BNGsim is visible. Outcomes are measured
on the versions this benchmark runs; the declarations are provenance, not a claim
about those versions.

Two BNGsim configurations are measured. ``bngsim`` is the suite-conventions mode
of the public submission; ``bngsim_default`` is the same engine at its own
defaults. The public submission's tag-level ``AlgebraicRule`` declaration is
exact only in suite mode, which refuses an empty rule too. At BNGsim's defaults
an empty rule is a supported no-op, so that configuration is classified from the
engine's own clean refusals rather than from the tag list.
"""

from __future__ import annotations

import re
from typing import Any

# The fair runner's failure statuses (bench.standards._vendor.fair). Kept here so
# support accounting does not import the engine adapters.
FAIL_STATUSES = ("load_fail", "sim_fail", "value_mismatch", "var_missing",
                 "shape_mismatch", "harness_error")

# Public SBML Test Suite Database submissions, with the tags each declares
# unsupported. The database is the official green/red source; these are the
# versions it holds, not necessarily the versions the benchmark runs.
DATABASE = {
    "bngsim": {
        "version": "0.11.31", "submitted": "2026-07-06",
        "url": "https://sbml.bioquant.uni-heidelberg.de/submission/details/72",
        "tags": ("AlgebraicRule", "CSymbolDelay", "FastReaction",
                 "MultipleFastReactions", "fbc"),
    },
    "rr": {
        "version": "2.2.0", "submitted": "2025-08-23",
        "url": "https://sbml.bioquant.uni-heidelberg.de/submission/details/67",
        "tags": ("AlgebraicRule", "CSymbolDelay", "FastReaction",
                 "VolumeConcentrationRates", "AssignedVariableStoichiometry"),
    },
    "amici": {
        "version": "1.0.1", "submitted": "2026-04-27",
        "url": "https://sbml.bioquant.uni-heidelberg.de/submission/details/71",
        "tags": ("BoundEqual", "BoundGreaterEqual", "BoundLessEqual", "CSymbolDelay",
                 "DelayInEventAssignment", "DelayInTrigger", "EventIsNotPersistent",
                 "EventWithDelay", "FastReaction", "FluxBound", "FluxObjective",
                 "MaximizeObjective", "MinimizeObjective", "MultipleFastReactions",
                 "NonStrict", "Objective", "RandomEventExecution",
                 "StoichiometryMath", "fbc"),
    },
    "copasi": {
        "version": "4.34.251", "submitted": "2022-01-13",
        "url": "https://sbml.bioquant.uni-heidelberg.de/submission/details/62",
        # The submission writes the last tag "fbc.."; the suite's tag is "fbc".
        "tags": ("AlgebraicRule", "CSymbolDelay", "CSymbolRateOf",
                 "AssignedVariableStoichiometry", "FastReaction",
                 "VolumeConcentrationRates", "L3v2MathML", "BoolNumericSwap", "fbc"),
    },
}

# A clean, engine-declared "unsupported construct" refusal, not any load failure.
# The phrases are the adapters' own refusals (BNGsim: "cannot faithfully
# simulate" / "cannot honor"; RoadRunner: "Unable to support"; AMICI/COPASI:
# "not supported" / "unsupported"), not a crash or an incorrect answer.
_REFUSAL_RX = re.compile(
    r"unable to support|cannot faithfully simulate|cannot honor|"
    r"\bnot supported\b|\bunsupported\b|does not support|"
    r"delay differential|algebraic rule|fast-equilibrium|no DDE/DAE|"
    r"not yet implemented|cannot simulate|bng3_events|"
    r"fast=\"true\" reaction|only supported for|only allows event assignments|"
    r"AMICI can not parse",
    re.I,
)


def declared_tags(engine: str) -> tuple[str, ...]:
    """The tags ``engine`` declares unsupported in its public submission.

    BNGsim's defaults run has no separate public submission: its tag-level
    declaration cannot distinguish an empty AlgebraicRule, which it supports,
    from a non-empty one, which it refuses. It is classified from its errors.
    """
    return tuple(DATABASE.get(engine, {}).get("tags") or ())


def current_bngsim_tags() -> tuple[str, ...]:
    """The installed BNGsim's own unsupported-tag SSOT, for provenance."""
    try:
        from bngsim import _sbml_unsupported
        return tuple(_sbml_unsupported.unsupported_tags())
    except Exception:  # noqa: BLE001 - bngsim is optional outside a run
        return ()


def matches_unsupported(case_tags: list[str], declared: tuple[str, ...]) -> bool:
    """The official runner's tag match: a declared bare tag matches a case tag
    exactly, or the prefix of a ``prefix:suffix`` case tag."""
    tags = set(case_tags)
    prefixes = {t.split(":", 1)[0] for t in case_tags if ":" in t}
    return any(tag in tags or tag in prefixes for tag in declared)


def is_comp(case: dict[str, Any]) -> bool:
    """A hierarchical (comp) case: outside the shared core comparison."""
    return any(str(t).startswith("comp:") for t in case.get("tags") or [])


def is_refusal(engine: str, case: dict[str, Any]) -> bool:
    """Whether ``engine`` cleanly refused the case as an unsupported construct.

    Only an engine's own refusal counts. A generic load/sim failure is an
    attempted failure, not an unsupported case.
    """
    status = case.get(f"{engine}_status")
    if status not in FAIL_STATUSES:
        return False
    return bool(_REFUSAL_RX.search(str(case.get(f"{engine}_error") or "")))


def case_support(case: dict[str, Any], engine: str) -> str:
    """``comp`` for a hierarchical case, else ``unsupported`` where the engine's
    declaration or a clean measured refusal covers it, else ``supported``."""
    if is_comp(case):
        return "comp"
    if matches_unsupported(case.get("tags") or [], declared_tags(engine)):
        return "unsupported"
    return "unsupported" if is_refusal(engine, case) else "supported"


def _counts(cases: list[dict[str, Any]], engine: str) -> dict[str, Any]:
    declared_tags_for_engine = declared_tags(engine)
    supported = unsupported = declared = refused = passed = failed = other = 0
    for case in cases:
        is_declared = matches_unsupported(case.get("tags") or [],
                                          declared_tags_for_engine)
        is_refused = is_refusal(engine, case)
        if is_declared or is_refused:
            unsupported += 1
            if is_declared:
                declared += 1
            else:
                refused += 1
            continue
        supported += 1
        status = case.get(f"{engine}_status")
        if status == "pass":
            passed += 1
        elif status in FAIL_STATUSES:
            failed += 1
        else:
            other += 1
    attempted = passed + failed
    return {
        "supported": supported, "unsupported": unsupported,
        "declared_unsupported": declared, "refusal_unsupported": refused,
        "pass": passed, "fail": failed, "other": other,
        "supported_pass": (passed / attempted) if attempted else None,
    }


def _tag_support(cases: list[dict[str, Any]], engines: list[str]) -> dict[str, Any]:
    """The same support accounting per suite tag, for each engine."""
    tags = sorted({tag for case in cases for tag in (case.get("tags") or [])})
    return {
        tag: {engine: _counts([case for case in cases
                               if tag in (case.get("tags") or [])], engine)
              for engine in engines}
        for tag in tags
    }


def _source(engine: str) -> dict[str, Any]:
    if engine == "bng3":
        return {"basis": "no public SBML Test Suite Database submission; "
                          "measured clean refusals"}
    key = "bngsim" if engine == "bngsim_default" else engine
    source = {k: v for k, v in DATABASE.get(key, {}).items() if k != "tags"}
    if engine == "bngsim_default":
        source["basis"] = ("measured clean refusals; the suite-conventions "
                           "tag declaration is not applied")
    else:
        source["basis"] = "public tag declaration plus measured clean refusals"
    return source


def support_summary(payload: dict[str, Any]) -> dict[str, Any]:
    """Per-engine declared support and measured pass/fail over supported cases.

    ``core`` excludes the hierarchical comp cases: the other submissions do not
    cover comp, so including them would compare BNGsim's extra coverage against
    engines that never declared it. ``comp`` reports them apart. Out-of-scope
    cases (not TimeCourse, no settings/results) are skipped for every engine and
    are in neither table. ``tag_support`` is the same accounting per suite tag.
    """
    engines = payload.get("engines") or ["bngsim"]
    cases = [c for c in payload.get("cases") or [] if c.get("status") != "skipped"]
    core = [c for c in cases if not is_comp(c)]
    comp = [c for c in cases if is_comp(c)]
    return {
        "core": {engine: _counts(core, engine) for engine in engines},
        "comp": {"cases": len(comp),
                 **{engine: _counts(comp, engine) for engine in engines}},
        "tag_support": _tag_support(core, engines),
        "sources": {engine: _source(engine) for engine in engines},
        "bngsim_runtime_tags": list(current_bngsim_tags()),
    }