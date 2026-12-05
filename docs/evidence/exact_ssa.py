"""An exact stochastic simulation (Gillespie's direct method) of an SBML model, written
for checking the engines' SSA on SBML events and independent of every engine compared:
libsbml only parses the file.

    pixi run python docs/evidence/exact_ssa.py <problem id> <correctness.npz> [-n N]

simulates N trajectories (seeds 70000001 + i) of the problem's pinned SBML on the stored
job's species and time grid, then compares each engine's stored ensemble with them by
the harness's own verdict (bench.stochastic.two_sample_verdict: permutation max-T on
per-cell means and variances, alpha 0.001, 1999 relabellings) and prints the cells
named with --cells. ``correctness.npz`` is the ssa correctness job's stored record
(results/ssa/<problem>/<engines>/auto/correctness.npz).

Scope: what the checked models use, and nothing silently beyond it: species amounts in
molecules (every compartment of size 1), kinetic laws (function definitions expanded by
libsbml), global and local parameters, parameters an event changes, and events with no
delay (or delay 0) and no priority. Anything else raises.

Event semantics (SBML; Level 3 terms): an event fires when its trigger goes from false
to true; the value it had just before t = 0 is its trigger's initialValue as libsbml
reads it (an SBML Level 2 file has no such attribute, and libsbml reads true, so a
trigger already true at t = 0 does not fire then). A trigger on time alone, `time > c`
or `time >= c`, fires at exactly t = c. A state trigger is checked after every reaction
and after every event (an event's assignments can trigger another); events that fire
together run in document order, until no trigger changes. Trajectory i uses
random.Random(base + i).
"""
from __future__ import annotations

import math
import random
import sys
from dataclasses import dataclass

import libsbml

_REL = {libsbml.AST_RELATIONAL_GT: ">", libsbml.AST_RELATIONAL_GEQ: ">=",
        libsbml.AST_RELATIONAL_LT: "<", libsbml.AST_RELATIONAL_LEQ: "<=",
        libsbml.AST_RELATIONAL_EQ: "==", libsbml.AST_RELATIONAL_NEQ: "!="}


class Unsupported(RuntimeError):
    pass


@dataclass
class TimeEvent:
    index: int
    time: float


def _num(x: float) -> str:
    return repr(float(x))


class Codegen:
    """libsbml AST -> a Python expression over x[i] (species amounts), q[j] (parameters
    that events change) and t. Every name must be a known id; anything else raises."""

    def __init__(self, sym: dict[str, str]):
        self.sym = sym

    def __call__(self, n, local: dict[str, float] | None = None) -> str:
        local = local or {}
        T = n.getType()
        k = [n.getChild(i) for i in range(n.getNumChildren())]
        if n.isNumber():
            if T == libsbml.AST_RATIONAL:
                return _num(n.getNumerator() / n.getDenominator())
            return _num(n.getValue())
        if T == libsbml.AST_NAME_TIME:
            return "t"
        if T == libsbml.AST_NAME:
            name = n.getName()
            if name in local:
                return _num(local[name])
            if name not in self.sym:
                raise Unsupported(f"unknown name {name!r}")
            return self.sym[name]
        if T == libsbml.AST_PLUS:
            return "(" + " + ".join(self(c, local) for c in k) + ")" if k else "0.0"
        if T == libsbml.AST_TIMES:
            return "(" + " * ".join(self(c, local) for c in k) + ")" if k else "1.0"
        if T == libsbml.AST_MINUS:
            return f"(-{self(k[0], local)})" if len(k) == 1 else \
                f"({self(k[0], local)} - {self(k[1], local)})"
        if T == libsbml.AST_DIVIDE:
            return f"({self(k[0], local)} / {self(k[1], local)})"
        if T in (libsbml.AST_POWER, libsbml.AST_FUNCTION_POWER):
            return f"({self(k[0], local)} ** {self(k[1], local)})"
        if T in _REL:
            if len(k) != 2:
                raise Unsupported("relational with other than two arguments")
            return f"({self(k[0], local)} {_REL[T]} {self(k[1], local)})"
        if T == libsbml.AST_LOGICAL_AND:
            return "(" + " and ".join(self(c, local) for c in k) + ")"
        if T == libsbml.AST_LOGICAL_OR:
            return "(" + " or ".join(self(c, local) for c in k) + ")"
        if T == libsbml.AST_LOGICAL_NOT:
            return f"(not {self(k[0], local)})"
        if T == libsbml.AST_CONSTANT_TRUE:
            return "True"
        if T == libsbml.AST_CONSTANT_FALSE:
            return "False"
        raise Unsupported(f"AST node type {T} ({libsbml.formulaToL3String(n)})")


def _const_value(m, node) -> float | None:
    if node is None:
        return None
    if node.isNumber():
        return float(node.getValue())
    if node.getType() == libsbml.AST_NAME:
        p = m.getParameter(node.getName())
        if p is not None and p.getConstant():
            return float(p.getValue())
    return None


class Model:
    def __init__(self, path: str, *, initial_value: bool | None = None):
        doc = libsbml.readSBMLFromFile(path)
        if doc.getModel() is None:
            raise Unsupported("libsbml cannot read the file")
        props = libsbml.ConversionProperties()
        props.addOption("expandFunctionDefinitions", True)
        if doc.convert(props) != libsbml.LIBSBML_OPERATION_SUCCESS:
            raise Unsupported("cannot expand function definitions")
        m = doc.getModel()
        self.level = doc.getLevel()
        if m.getNumRules() or m.getNumInitialAssignments() or m.getNumConstraints():
            raise Unsupported("rules, initial assignments or constraints")
        size = {}
        for c in m.getListOfCompartments():
            s = c.getSize() if c.isSetSize() else 1.0
            if not math.isclose(s, 1.0):
                raise Unsupported(f"compartment {c.getId()} of size {s}")
            size[c.getId()] = 1.0
        self.species = [s.getId() for s in m.getListOfSpecies()]
        six = {sid: i for i, sid in enumerate(self.species)}
        self.x0 = []
        self.fixed = set()
        for s in m.getListOfSpecies():
            if s.isSetInitialAmount():
                a = s.getInitialAmount()
            elif s.isSetInitialConcentration():
                a = s.getInitialConcentration() * size[s.getCompartment()]
            else:
                raise Unsupported(f"species {s.getId()} has no initial value")
            self.x0.append(float(a))
            if s.getBoundaryCondition() or s.getConstant():
                self.fixed.add(six[s.getId()])
        # Parameters an event changes are state (q); every other one is a constant.
        assigned = {a.getVariable() for e in m.getListOfEvents()
                    for a in e.getListOfEventAssignments()}
        self.qnames = [p.getId() for p in m.getListOfParameters() if p.getId() in assigned]
        qix = {p: j for j, p in enumerate(self.qnames)}
        self.q0 = [float(m.getParameter(p).getValue()) for p in self.qnames]
        sym = {sid: f"x[{i}]" for sid, i in six.items()}  # size 1: amount = concentration
        sym.update({p: f"q[{j}]" for p, j in qix.items()})
        for p in m.getListOfParameters():
            if p.getId() not in qix:
                sym[p.getId()] = _num(p.getValue())
        for c, v in size.items():
            sym[c] = _num(v)
        gen = Codegen(sym)
        # Reactions: propensity code and net change of every non-fixed species.
        props_src, self.changes = [], []
        for r in m.getListOfReactions():
            kl = r.getKineticLaw()
            local = {p.getId(): p.getValue() for p in kl.getListOfParameters()}
            if self.level >= 3:
                local.update({p.getId(): p.getValue() for p in kl.getListOfLocalParameters()})
            props_src.append(gen(kl.getMath(), local))
            net: dict[int, float] = {}
            for sign, refs in ((-1, r.getListOfReactants()), (1, r.getListOfProducts())):
                for ref in refs:
                    i = six[ref.getSpecies()]
                    net[i] = net.get(i, 0) + sign * ref.getStoichiometry()
            self.changes.append([(i, d) for i, d in net.items() if d and i not in self.fixed])
        self.reactions = [r.getId() for r in m.getListOfReactions()]
        self._props = eval(compile("lambda x, q, t: [" + ", ".join(props_src) + "]",
                                   "<propensities>", "eval"))
        # Events.
        self.events, self.time_events, trig_src, asg = [], [], [], []
        for k, e in enumerate(m.getListOfEvents()):
            self.events.append(e.getId())
            if e.isSetDelay():
                d = _const_value(m, e.getDelay().getMath())
                if d != 0.0:
                    raise Unsupported(f"event {e.getId()} has a delay")
            if self.level >= 3 and e.isSetPriority():
                raise Unsupported(f"event {e.getId()} has a priority")
            tm = e.getTrigger().getMath()
            tt = self._time_trigger(m, tm)
            if tt is not None:
                self.time_events.append(TimeEvent(k, tt))
                trig_src.append("False")  # fired by the clock, not by the state
            else:
                trig_src.append(gen(tm))
            one = []
            for a in e.getListOfEventAssignments():
                v = a.getVariable()
                f = eval(compile("lambda x, q, t: " + gen(a.getMath()), "<a>", "eval"))
                if v in six:
                    one.append(("x", six[v], f))
                elif v in qix:
                    one.append(("q", qix[v], f))
                else:
                    raise Unsupported(f"event assigns {v}, neither a species nor a parameter")
            asg.append(one)
        for src in trig_src:
            if "t" in [tok for tok in src.replace("(", " ").replace(")", " ").split()]:
                raise Unsupported("a state trigger that also reads time")
        self._triggers = eval(compile("lambda x, q, t: [" + ", ".join(trig_src) + "]",
                                      "<triggers>", "eval")) if trig_src else (lambda x, q, t: [])
        self.assignments = asg
        iv = [e.getTrigger().getInitialValue() for e in m.getListOfEvents()]
        self.initial_value = [initial_value if initial_value is not None else v for v in iv]

    @staticmethod
    def _time_trigger(m, tm) -> float | None:
        if tm.getType() in (libsbml.AST_RELATIONAL_GT, libsbml.AST_RELATIONAL_GEQ) \
                and tm.getNumChildren() == 2 and tm.getChild(0).getType() == libsbml.AST_NAME_TIME:
            return _const_value(m, tm.getChild(1))
        return None

    # ------------------------------------------------------------------ #
    def _fire(self, idx: list[int], x: list, q: list, t: float, fired: list[int]) -> None:
        for k in idx:
            vals = [(kind, i, f(x, q, t)) for kind, i, f in self.assignments[k]]
            for kind, i, v in vals:
                (x if kind == "x" else q)[i] = float(v)
            fired[k] += 1

    def _cascade(self, prev: list[bool], x: list, q: list, t: float,
                 fired: list[int]) -> list[bool]:
        """Fire every state event whose trigger went false -> true, until none does."""
        for _ in range(1000):
            now = self._triggers(x, q, t)
            up = [k for k, (a, b) in enumerate(zip(prev, now)) if b and not a]
            prev = now
            if not up:
                return prev
            self._fire(up, x, q, t, fired)
        raise RuntimeError("more than 1000 rounds of events at one instant")

    def trajectory(self, seed: int, grid: list[float]) -> tuple[list[list[float]], int, list[int]]:
        rng = random.Random(seed)
        x, q, t = list(self.x0), list(self.q0), 0.0
        fired = [0] * len(self.events)
        time_ev = sorted(self.time_events, key=lambda e: e.time)
        # initialValue: the trigger's value just before t = 0.
        prev = [bool(v) for v in self.initial_value]
        for te in time_ev:
            prev[te.index] = False
        prev = self._cascade(prev, x, q, t, fired)
        out, gi, n_rx = [], 0, 0
        props, changes = self._props, self.changes
        t_end = grid[-1]
        pending = [te for te in time_ev if te.time >= 0.0]
        # a time trigger `time > c` with c < 0 or already true at 0 would need initialValue
        if any(te.time <= 0.0 for te in time_ev):
            raise Unsupported("a time event at or before t = 0")
        while True:
            a = props(x, q, t)
            a0 = math.fsum(a)
            tau = -math.log(1.0 - rng.random()) / a0 if a0 > 0 else math.inf
            t_new = t + tau
            te = pending[0].time if pending else math.inf
            stop = min(t_new, te, t_end)
            while gi < len(grid) and grid[gi] <= stop:
                out.append(list(x))
                gi += 1
            if te < t_new and te <= t_end:
                t = te
                ev = pending.pop(0)
                self._fire([ev.index], x, q, t, fired)
                prev = self._cascade(prev, x, q, t, fired)
                continue
            if t_new > t_end:
                break
            t = t_new
            r = rng.random() * a0
            acc, j = 0.0, -1
            for k, ak in enumerate(a):
                acc += ak
                if r < acc:
                    j = k
                    break
            if j < 0:  # round-off: the last reaction that can fire
                j = max(k for k, ak in enumerate(a) if ak > 0)
            for i, d in changes[j]:
                x[i] += d
            n_rx += 1
            if self.assignments:
                prev = self._cascade(prev, x, q, t, fired)
        while gi < len(grid):
            out.append(list(x))
            gi += 1
        return out, n_rx, fired


# ---------------------------------------------------------------------- #
_MODEL: Model | None = None


def _init(path: str, initial_value):
    global _MODEL
    _MODEL = Model(path, initial_value=initial_value)


def _work(args):
    seeds, grid, cols = args
    import numpy as np
    arr, nrx, fired = [], [], []
    for s in seeds:
        o, n, f = _MODEL.trajectory(s, grid)
        arr.append(np.asarray(o, dtype=float)[:, cols])
        nrx.append(n)
        fired.append(f)
    return np.stack(arr), np.asarray(nrx), np.asarray(fired)


def ensemble(path: str, species: list[str], grid, n: int, base_seed: int, *,
             processes: int, initial_value: bool | None = None, chunk: int = 50):
    """(n, n_grid, n_species) for the named species, the reaction counts, and how many
    times each event fired, per trajectory."""
    import multiprocessing as mp

    import numpy as np

    m = Model(path, initial_value=initial_value)
    cols = [m.species.index(s) for s in species]
    seeds = [base_seed + i for i in range(n)]
    tasks = [(seeds[i:i + chunk], list(map(float, grid)), cols) for i in range(0, n, chunk)]
    with mp.get_context("fork").Pool(processes, initializer=_init,
                                     initargs=(path, initial_value)) as pool:
        parts = pool.map(_work, tasks)
    return (np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts]),
            np.concatenate([p[2] for p in parts]), m)


# ---------------------------------------------------------------------- #
def main() -> None:
    import argparse
    import os
    from pathlib import Path

    import numpy as np

    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "src"))
    from bench import fetch, specs, stochastic

    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("problem")
    ap.add_argument("stored", help="the ssa correctness job's correctness.npz")
    ap.add_argument("-n", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=70000001)
    ap.add_argument("--cells", default="", help="species@time,... to print")
    ap.add_argument("--save", help="write the ensemble to this .npz")
    args = ap.parse_args()
    problem = specs.load(root / "problems" / "core" / f"{args.problem}.yaml")
    sbml = str(fetch.model_file(problem.source, root / ".cache"))
    st = np.load(args.stored, allow_pickle=True)
    species = [str(s) for s in st["species"]]
    t = st["time"].astype(float)
    keep = st["keep"].astype(bool) if "keep" in st else np.ones(t.size, bool)
    arr, nrx, fired, m = ensemble(sbml, species, t, args.n, args.seed,
                                  processes=os.cpu_count() or 1)
    print(f"{args.problem}: {args.n} independent trajectories; reactions per trajectory: "
          f"mean {nrx.mean():.0f}, max {nrx.max()}; events fired per trajectory: "
          + ", ".join(f"{e} {v:.3g}" for e, v in zip(m.events, fired.mean(0))))
    if args.save:
        np.savez_compressed(args.save, independent=arr.astype(np.int32),
                            species=np.array(species), time=t)
    engines = {k: st[k].astype(float) for k in ("bngsim", "roadrunner", "copasi", "run_network")
               if k in st}
    for c in filter(None, args.cells.split(",")):
        s, at = c.split("@")
        j, i = species.index(s), int(np.argmin(np.abs(t - float(at))))
        line = [f"independent {arr[:, i, j].mean():.4f} +- "
                f"{arr[:, i, j].std(ddof=1) / np.sqrt(len(arr)):.4f}"]
        line += [f"{e} {a[:, i, j].mean():.4f} +- {a[:, i, j].std(ddof=1) / np.sqrt(len(a)):.4f}"
                 for e, a in engines.items()]
        print(f"  {s} at t = {t[i]:g}: " + "; ".join(line))
    for k, (e, a) in enumerate(engines.items()):
        v = stochastic.two_sample_verdict(a[:, keep], arr[:, keep].astype(float), alpha=0.001,
                                          permutations=1999, stop_exceedances=20,
                                          seed=12345 + k, times=t[keep], species=species)
        w = v.get("worst", {})
        print(f"  {e} ({len(a)}) vs independent: {'PASS' if v['passed'] else 'DIFF'}, "
              f"p = {v['p_value']:.4g}, z_max = {v['z_max']:.2f} (worst: {w.get('species')} "
              f"{w.get('statistic')} at t = {w.get('time')}; cells flagged: "
              f"{v.get('n_flagged') or 0})")


if __name__ == "__main__":
    main()
