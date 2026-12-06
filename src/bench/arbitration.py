"""Arbitration of a sweep's DIFF: which engine is wrong (docs/sweeps.md §4).

A sweep compares BNGsim with one other engine. When they disagree, the correctness
job runs **checks** that can each name the wrong side, and this module combines
what they say. Each check is a record

    {"check": <name>, "votes": [<engine> | "both" | "neither"], "evidence": <text>}

with an empty ``votes`` when the check decided nothing (it did not run, or it agrees
with both engines, or with neither). The checks the sweeps run:

- **a third engine** at the protocol's settings, compared with each side: agreeing
  with one and not the other votes against the other;
- **a tight-tolerance re-run** of both sides: where the two re-runs agree, their
  common answer is the converged solution, and a side whose protocol run is off it
  is wrong at the protocol's tolerance (both sides off it: ``both``);
- **a capped-step re-run** of both sides at the protocol's tolerances, the step at
  most a tenth of the output interval: where the two agree, a side whose protocol
  run is off their answer stepped over a feature of the solution (what showed
  libRoadRunner and COPASI stepping over Winter 2017's stimulus);
- for a stochastic comparison, **a fresh draw** of both ensembles from new seeds:
  a disagreement that does not recur is a false alarm of the test (``neither``).

The combination is deliberately strict: the DIFF is **attributed** when at least one
check voted and every vote names the same side; it is **unattributed** otherwise --
no check decided, or two checks name different sides -- and the record says which,
for manual triage. Nothing is attributed silently, and the outcome stays DIFF either
way (a DIFF is never masked); the attribution is what the row reports beside it.
"""

from __future__ import annotations

from typing import Any

# Bump when the combination rule changes: part of every sweep correctness definition.
ATTRIBUTION_VERSION = 1
ATTRIBUTED = "attributed"
UNATTRIBUTED = "unattributed"
NOT_REPRODUCED = "not_reproduced"
BOTH = "both"
NEITHER = "neither"


def check(name: str, votes: list[str] | None = None, evidence: str = "",
          **extra: Any) -> dict[str, Any]:
    """One check's record."""
    return {"check": name, "votes": sorted(set(votes or [])), "evidence": evidence, **extra}


def third_engine(name: str, agrees_bngsim: bool | None, agrees_other: bool | None,
                 other: str, *, system: str = "bngsim") -> dict[str, Any]:
    """A third engine's vote from its agreement with each side (None: not compared).
    ``system`` names BNGsim's side (the network-free sweep's is ``nf_exact``)."""
    label = f"third engine {name}"
    shown = "BNGsim" if system == "bngsim" else system
    if agrees_bngsim is None or agrees_other is None:
        return check(label, [], f"{name} did not give a comparable result")
    if agrees_bngsim and not agrees_other:
        return check(label, [other], f"{name} agrees with {shown} and not with {other}")
    if agrees_other and not agrees_bngsim:
        return check(label, [system], f"{name} agrees with {other} and not with {shown}")
    if agrees_bngsim and agrees_other:
        return check(label, [], f"{name} agrees with both")
    return check(label, [], f"{name} agrees with neither")


def consensus(label: str, rerun_agree: bool | None, bngsim_on: bool | None,
              other_on: bool | None, other: str, what: str, *,
              system: str = "bngsim") -> dict[str, Any]:
    """A re-run of both sides (``what``: "at tight tolerances", "with a capped step").

    ``rerun_agree``: whether the two re-runs agree with each other (None: one or both
    did not run). ``bngsim_on`` / ``other_on``: whether each side's protocol run
    agrees with the re-runs' common answer."""
    if rerun_agree is None:
        return check(label, [], f"the re-runs {what} did not both complete")
    if not rerun_agree:
        return check(label, [], f"the disagreement persists {what}")
    off = [n for n, on in ((system, bngsim_on), (other, other_on)) if on is False]
    if len(off) == 2:
        return check(label, [BOTH], f"the re-runs {what} agree, and both protocol runs are "
                     "off their answer")
    if off:
        side = "BNGsim" if off[0] == "bngsim" else off[0]
        return check(label, off, f"the re-runs {what} agree, and {side}'s protocol run is "
                     "off their answer")
    return check(label, [], f"the re-runs {what} agree, and each protocol run is within "
                 "tolerance of their answer")


def combine(checks: list[dict[str, Any]]) -> dict[str, Any]:
    """The attribution from every check's votes (see the module docstring)."""
    voting = [c for c in checks if c.get("votes")]
    if not voting:
        return {"status": UNATTRIBUTED, "wrong": None, "basis": [],
                "reason": "no check decided", "version": ATTRIBUTION_VERSION,
                "checks": checks}
    sides = {tuple(c["votes"]) for c in voting}
    if len(sides) > 1:
        return {"status": UNATTRIBUTED, "wrong": None, "basis": [c["check"] for c in voting],
                "reason": "checks disagree: " + "; ".join(
                    f"{c['check']} -> {'/'.join(c['votes'])}" for c in voting),
                "version": ATTRIBUTION_VERSION, "checks": checks}
    (votes,) = sides
    wrong = votes[0] if len(votes) == 1 else "/".join(votes)
    status = NOT_REPRODUCED if wrong == NEITHER else ATTRIBUTED
    return {"status": status, "wrong": None if wrong == NEITHER else wrong,
            "basis": [c["check"] for c in voting],
            "reason": "; ".join(c["evidence"] for c in voting),
            "version": ATTRIBUTION_VERSION, "checks": checks}


def label(attr: dict[str, Any] | None) -> str:
    """A short cell for a report: ``roadrunner wrong (third engine amici; tight)``,
    ``unattributed (checks disagree ...)``, ``not reproduced``."""
    if not attr:
        return ""
    st = attr.get("status")
    if st == ATTRIBUTED:
        basis = ", ".join(attr.get("basis") or [])
        return f"{attr.get('wrong')} wrong ({basis})"
    if st == NOT_REPRODUCED:
        return "not reproduced (" + ", ".join(attr.get("basis") or []) + ")"
    return f"unattributed ({attr.get('reason')})"
