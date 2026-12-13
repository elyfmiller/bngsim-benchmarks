"""The six analytic forward-sensitivity edge cases.

Each case is a hand-written ``.net`` with a closed-form sensitivity (or a
conservation-law invariant), so each engine is scored against the truth rather
than against the other. The SBML both engines read is generated from the same
``.net`` by ``bngsim.convert.net_to_sbml``; the cases that need an
``initialAssignment`` have it written explicitly and verified before either
engine runs.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import numpy as np

# How far an engine may sit from the closed form and still be called correct.
TOL = 1e-6
RTOL = ATOL = 1e-10


@dataclass
class Case:
    id: str
    feature: str  # the assumption this case breaks
    net: str  # the .net text, written verbatim
    params: list[str]  # parameters to differentiate
    t_end: float
    # oracle(t, species_names, param_values) -> (n_t, n_species, n_params)
    oracle: Callable[[np.ndarray, list[str], dict[str, float]], np.ndarray]
    n_points: int = 50
    notes: str = ""
    # Set when the closed form is an identity the tensor must satisfy (a
    # conservation law) rather than a value for every cell.
    invariant: Callable[[np.ndarray, list[str]], float] | None = None
    param_values: dict[str, float] = field(default_factory=dict)
    # Parameters the case exists to present to AMICI as the TARGET of an SBML
    # initialAssignment, with its formula. bngsim's net_to_sbml decides for itself
    # what to fold: 0.17 folds a constant expression such as ``6.0*1.0`` into the
    # parameter's value, which silently removed the construct ic_const_assignment
    # is about, and AMICI then "passed" a case that no longer tested anything. The
    # SBML is given these assignments explicitly, and the run refuses if they are
    # not there (_require_assignments).
    assigned: dict[str, str] = field(default_factory=dict)


def _net(params: dict[str, str], species: list[tuple[str, str]],
         reactions: list[tuple[str, str, str]]) -> str:
    """Assemble a ``.net`` from parameter, species and reaction triples.

    ``species`` entries are ``(pattern, initial)`` where the initial may be a
    parameter name — that is the construct several of these cases exist to test.
    ``reactions`` entries are ``(reactants, products, rate)`` using 1-based
    species indices, with ``0`` meaning none.
    """
    p = "\n".join(f"    {i + 1} {k}  {v}" for i, (k, v) in enumerate(params.items()))
    s = "\n".join(f"    {i + 1} {pat}  {init}" for i, (pat, init) in enumerate(species))
    r = "\n".join(f"    {i + 1} {a} {b} {rate}" for i, (a, b, rate) in enumerate(reactions))
    return (f"begin parameters\n{p}\nend parameters\n"
            f"begin species\n{s}\nend species\n"
            f"begin reactions\n{r}\nend reactions\n")


# ─── P1: a parameter reaching the dynamics only through an initial condition ─

_P1_K, _P1_X0 = 0.37, 5.0


def _p1_oracle(t: np.ndarray, names: list[str], pv: dict[str, float]) -> np.ndarray:
    """dX/dX0 = exp(-k t); dX/dk = -t X0 exp(-k t)."""
    k, x0 = pv["k"], pv["X0"]
    out = np.zeros((len(t), len(names), 2))
    out[:, 0, 0] = np.exp(-k * t)              # d/dX0
    out[:, 0, 1] = -t * x0 * np.exp(-k * t)    # d/dk
    return out


P1 = Case(
    id="ic_only",
    feature="Parameter entering only through an initial condition",
    net=_net({"k": str(_P1_K), "X0": str(_P1_X0)}, [("X()", "X0")], [("1", "0", "k")]),
    params=["X0", "k"],
    t_end=6.0,
    oracle=_p1_oracle,
    param_values={"k": _P1_K, "X0": _P1_X0},
    notes=("df/dX0 is identically zero and the entire answer is the seed "
           "yS(0) = 1, so an engine that drives everything from df/dp returns "
           "zero. This is the AMICI x0 constant-folding failure "
           "(AMICI-dev/AMICI#3214) in its smallest possible form."),
)

# ─── P7: a parameter in BOTH a rate law and an initial condition ─────────────

_P7_K = 0.41


def _p7_oracle(t: np.ndarray, names: list[str], pv: dict[str, float]) -> np.ndarray:
    """X(t) = k exp(-k t), so dX/dk = exp(-k t) (1 - k t)."""
    k = pv["k"]
    out = np.zeros((len(t), len(names), 1))
    out[:, 0, 0] = np.exp(-k * t) * (1.0 - k * t)
    return out


P7 = Case(
    id="ic_and_rate",
    feature="Parameter in both a rate law and an initial condition",
    net=_net({"k": str(_P7_K)}, [("X()", "k")], [("1", "0", "k")]),
    params=["k"],
    t_end=8.0,
    oracle=_p7_oracle,
    param_values={"k": _P7_K},
    notes=("The two contributions must be added. An engine that handles the "
           "initial-condition seed and an ordinary rate constant separately can "
           "still apply one path and not the other, and the result is a "
           "plausible curve rather than a zero, so it survives eyeballing."),
)

# ─── P3: parameters spanning many orders of magnitude ───────────────────────

_P3 = {"kfast": 1.0e3, "kmid": 1.0e0, "kslow": 1.0e-3}


def _p3_oracle(t: np.ndarray, names: list[str], pv: dict[str, float]) -> np.ndarray:
    """Three independent decays, one per parameter: dSi/dki = -t Si0 exp(-ki t)."""
    out = np.zeros((len(t), len(names), 3))
    for j, key in enumerate(("kfast", "kmid", "kslow")):
        k = pv[key]
        out[:, j, j] = -t * 1.0 * np.exp(-k * t)
    return out


P3 = Case(
    id="scale_spread",
    feature="Rate constants spanning six orders of magnitude",
    net=_net(
        {k: repr(v) for k, v in _P3.items()},
        [("A()", "1.0"), ("B()", "1.0"), ("C()", "1.0")],
        [("1", "0", "kfast"), ("2", "0", "kmid"), ("3", "0", "kslow")],
    ),
    params=["kfast", "kmid", "kslow"],
    t_end=5.0,
    oracle=_p3_oracle,
    param_values=_P3,
    notes=("The slow column's sensitivity is many decades below the fast one's "
           "at every time. A shared absolute tolerance, or an error control "
           "that treats the tensor as one object, truncates the small column "
           "silently while the large one looks fine."),
)

# ─── P2: a conserved total ──────────────────────────────────────────────────

_P2 = {"kon": 0.25, "koff": 0.1}


def _p2_invariant(sx: np.ndarray, names: list[str]) -> float:
    """A + AB is conserved, so d(A + AB)/dp must be zero for every rate constant.

    An identity rather than a value: it holds at every output time whatever the
    trajectory does, and it catches an error that per-species comparison cannot,
    because an engine can be individually plausible on each species while
    violating the sum.
    """
    ia, iab = names.index("A()"), names.index("AB()")
    return float(np.max(np.abs(sx[:, ia, :] + sx[:, iab, :])))


P2 = Case(
    id="conserved_total",
    feature="Sensitivities of a conserved total must cancel",
    net=_net(
        {k: repr(v) for k, v in _P2.items()},
        [("A()", "3.0"), ("B()", "2.0"), ("AB()", "0.0")],
        [("1,2", "3", "kon"), ("3", "1,2", "koff")],
    ),
    params=["kon", "koff"],
    t_end=20.0,
    oracle=lambda t, names, pv: np.zeros((len(t), len(names), 2)),
    invariant=_p2_invariant,
    param_values=_P2,
    notes=("Neither total depends on a rate constant, so both sensitivity sums "
           "are identically zero however the binding proceeds."),
)

# ─── P1b: the nested case — an IC parameter that is itself derived ───────────

_P1B_K, _P1B_BASE = 0.29, 4.0


def _p1b_oracle(t: np.ndarray, names: list[str], pv: dict[str, float]) -> np.ndarray:
    """X(t) = base exp(-k t), so dX/dbase = exp(-k t)."""
    out = np.zeros((len(t), len(names), 1))
    out[:, 0, 0] = np.exp(-pv["k"] * t)
    return out


P1B = Case(
    id="ic_nested",
    feature="Initial-condition parameter that is itself a derived expression",
    net=_net(
        {"k": str(_P1B_K), "base": str(_P1B_BASE), "X0": "base*1.0"},
        [("X()", "X0")],
        [("1", "0", "k")],
    ),
    params=["base"],
    t_end=7.0,
    oracle=_p1b_oracle,
    assigned={"X0": "base*1.0"},
    param_values={"k": _P1B_K, "base": _P1B_BASE},
    notes=("The distinguishing case for AMICI-dev/AMICI#3214. `ic_only` shows "
           "AMICI handles a plain constant referenced by a species initial "
           "assignment, so that issue is not a general failure for "
           "initial-condition parameters. Here the chain is two assignments "
           "deep: `base` defines `X0`, which defines the species. jakstat's "
           "`init_STAT` has exactly this shape, because antimony emits every "
           "parameter assignment as an initialAssignment."),
)

# ─── P1c: differentiating a constant-valued assignment target ───────────────

_P1C_K, _P1C_X0 = 0.33, 6.0


def _p1c_oracle(t: np.ndarray, names: list[str], pv: dict[str, float]) -> np.ndarray:
    """X(t) = X0 exp(-k t), so dX/dX0 = exp(-k t)."""
    out = np.zeros((len(t), len(names), 1))
    out[:, 0, 0] = np.exp(-pv["k"] * t)
    return out


P1C = Case(
    id="ic_const_assignment",
    feature="Differentiating a parameter whose own assignment has a constant RHS",
    net=_net(
        {"k": str(_P1C_K), "X0": f"{_P1C_X0}*1.0"},
        [("X()", "X0")],
        [("1", "0", "k")],
    ),
    params=["X0"],
    t_end=7.0,
    oracle=_p1c_oracle,
    assigned={"X0": f"{_P1C_X0}*1.0"},
    param_values={"k": _P1C_K, "X0": _P1C_X0},
    notes=("jakstat's `init_STAT` shape exactly: the estimated parameter is "
           "itself the target of an assignment whose right-hand side references "
           "no other parameter, so it looks foldable, and it is also what a "
           "species initial condition is defined from. `ic_only` and "
           "`ic_nested` isolate the two halves of this and both pass, so if "
           "AMICI-dev/AMICI#3214 reproduces anywhere small, it is here."),
)

CASES: list[Case] = [P1, P1B, P1C, P7, P3, P2]
CASES_BY_ID = {c.id: c for c in CASES}


def _reldev(truth: np.ndarray, got: np.ndarray) -> float:
    """Max relative deviation from the closed form, over cells that carry signal.

    Gated on the *analytic* value, which is the one thing here known to be
    right — so unlike a cross-engine score there is no question of which side
    sets the gate.
    """
    peak = float(np.max(np.abs(truth)))
    if peak == 0.0:
        return float(np.max(np.abs(got)))  # truth is zero: any deviation is error
    sig = np.abs(truth) >= 1e-6 * peak
    denom = np.maximum(np.abs(truth), peak * 1e-12)
    return float(np.max(np.abs(got - truth)[sig] / denom[sig]))



def _require_assignments(sbml: Path, assigned: dict[str, str]) -> None:
    """Make each parameter in ``assigned`` the target of an initialAssignment.

    Adds the assignment where the conversion folded it away, keeps one the
    conversion wrote, and raises if the document still lacks one: a case that has
    lost its construct must fail loudly, not score a pass.
    """
    if not assigned:
        return
    import libsbml

    doc = libsbml.readSBMLFromFile(str(sbml))
    if doc.getNumErrors(libsbml.LIBSBML_SEV_ERROR) or doc.getModel() is None:
        raise RuntimeError(f"{sbml.name}: libSBML cannot read it: "
                           f"{doc.getErrorLog().toString().strip()[:300]}")
    model = doc.getModel()
    for pid, formula in assigned.items():
        if model.getParameter(pid) is None:
            raise RuntimeError(f"{sbml.name}: no parameter {pid} to assign")
        if model.getAssignmentRuleByVariable(pid) is not None:
            # A rule target is already an assignment, and SBML forbids giving it
            # an initialAssignment too; the case's construct is present.
            continue
        if model.getInitialAssignmentBySymbol(pid) is None:
            ia = model.createInitialAssignment()
            ia.setSymbol(pid)
            math = libsbml.parseL3Formula(formula)
            if math is None:
                raise RuntimeError(f"cannot parse {formula!r} for {pid}")
            ia.setMath(math)
    libsbml.writeSBMLToFile(doc, str(sbml))
    check = libsbml.readSBMLFromFile(str(sbml)).getModel()
    lost = [p for p in assigned if check.getInitialAssignmentBySymbol(p) is None
            and check.getAssignmentRuleByVariable(p) is None]
    if lost:
        raise RuntimeError(f"{sbml.name}: {lost} are not initialAssignment targets")


def oracle_sbml(case: Case, directory: Path) -> Path:
    """The SBML for ``case``, with its required assignment constructs."""
    import bngsim.convert as convert

    directory.mkdir(parents=True, exist_ok=True)
    net = directory / f"{case.id}.net"
    net.write_text(case.net, encoding="utf-8")
    sbml = directory / f"{case.id}.xml"
    convert.net_to_sbml(net, out_path=sbml, validate="L1")
    _require_assignments(sbml, case.assigned)
    return sbml



def score(case: Case, got: dict) -> dict:
    """Score one engine's tensor against the case's own oracle."""
    t, names = got["t"], got["species"]
    # Align the engine's parameter order onto the case's.
    # Engines may report a parameter under a mangled name (see run_amici); match
    # on the suffix so the case's own ordering still drives the comparison.
    def _find(name: str) -> int:
        for i, p in enumerate(got["params"]):
            if p == name or p == f"amici_{name}":
                return i
        raise KeyError(f"{name} absent from {got['params']}")

    idx = [_find(p) for p in case.params]
    sx = got["sx"][:, :, idx]

    out: dict = {"n_species": len(names), "n_params": len(case.params)}
    if case.invariant is not None:
        residual = case.invariant(sx, names)
        out.update({"kind": "invariant", "residual": residual,
                    "passes": residual <= TOL})
        return out
    truth = case.oracle(t, names, case.param_values)
    dev = _reldev(truth, sx)
    out.update({"kind": "closed_form", "max_rel_dev": dev, "passes": dev <= TOL})
    return out



__all__ = ["Case", "CASES", "CASES_BY_ID", "TOL", "RTOL", "ATOL",
           "oracle_sbml", "score"]
