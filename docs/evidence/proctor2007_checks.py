"""Proctor 2007 (BIOMD0000000087): what libRoadRunner's and COPASI's DIFFs are made of.

Run from a checkout of this repository, in its environment, on a compute node, after
the ssa correctness job and an independent ensemble:

    pixi run python docs/evidence/exact_ssa.py telomere_uncapping_checkpoint_proctor2007 \\
        <correctness.npz> -n 20000 --save independent.npz
    pixi run python docs/evidence/proctor2007_checks.py <correctness.npz> independent.npz [n]

1. libRoadRunner ran its 4000 trajectories one after another on one RoadRunner, resetAll()
   before each. Its `recovery` at t = 432 is set against how the trajectory before it
   ended: the final values of the triggers of ssDNAremoval (Mec1RPAssDNA + RPAssDNA +
   ssDNA <= 1; it sets recovery = 1) and SphaseRecoveryCompleted (Rad17Utelo == 0; it sets
   recovery = 0), both true at t = 0. BNGsim and COPASI, the same way, as controls. Then
   the trajectories that follow one ending with the ssDNAremoval trigger true, against the
   independent SSA and BNGsim, and the rest against the independent SSA.
2. COPASI on the same model with every trigger's threshold moved by one half (X >= 800 to
   X > 799.5, X <= 1 to X < 1.5, X == 0 to X < 0.5, ...), the same trigger for whole
   molecule counts, n trajectories (default 2000) through the harness's COPASI adapter,
   against the independent SSA and BNGsim.
Each comparison is the harness's verdict (bench.stochastic.two_sample_verdict: alpha
0.001, 1999 relabellings).
"""
import multiprocessing as mp
import os
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from bench import fetch, specs, stochastic  # noqa: E402

HALF = {
    "Rad9KinaseActivation": "Mec1RPAssDNA > 799.5",
    "ssDNAremoval": "Mec1RPAssDNA + RPAssDNA + ssDNA < 1.5",
    "G2MRecoveryCompleted": "G2 > 0.5 && Rad17Utelo < 0.5",
    "SphaseRecoveryCompleted": "Rad17Utelo < 0.5",
    "G1CdkActivation": "G1cyclin > 100.5",
    "SCdkActivation": "Scyclin > 100.5",
    "G2CdkActivation": "G2cyclin > 100.5",
    "MCdkActivation": "Mcyclin > 100.5",
    "CellDeath": "Mec1RPAssDNA + RPAssDNA + ssDNA > 1999.5",
}
_HALF_FILE = None
_GRID = None


def _copasi(args):
    seeds, species = args
    from bench.capabilities.ssa import CopasiSSA
    c = CopasiSSA(_HALF_FILE, species, {s: s for s in species},
                  {"t_end": float(_GRID[-1]), "n_steps": len(_GRID) - 1})
    return np.stack([c.trajectory(s) for s in seeds])


def main() -> None:
    global _HALF_FILE, _GRID
    import libsbml

    stored, indep = sys.argv[1], sys.argv[2]
    n_cop = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    st = np.load(stored, allow_pickle=True)
    ind = np.load(indep, allow_pickle=True)["independent"].astype(float)
    species = [str(s) for s in st["species"]]
    t = st["time"].astype(float)
    ix = {s: i for i, s in enumerate(species)}

    def verdict(a, b, seed):
        v = stochastic.two_sample_verdict(a, b, alpha=0.001, permutations=1999,
                                          stop_exceedances=20, seed=seed, times=t,
                                          species=species)
        w = v.get("worst", {})
        return (f"{'PASS' if v['passed'] else 'DIFF'}, p = {v['p_value']:.4g}, z_max = "
                f"{v['z_max']:.2f} (worst: {w.get('species')} {w.get('statistic')} at t = "
                f"{w.get('time')})")

    print("1. recovery at t = 432, by how the trajectory before ended (independent SSA: "
          f"{ind[:, 1, ix['recovery']].mean():.4f})")
    print("| engine | before: ssDNAremoval trigger | before: SphaseRecoveryCompleted trigger "
          "| trajectories | P(recovery = 1 at t = 432) |")
    print("|---|---|---|--:|--:|")
    for e in ("roadrunner", "bngsim", "copasi"):
        a = st[e].astype(float)
        end = a[:, -1]
        rm = (end[:, ix["Mec1RPAssDNA"]] + end[:, ix["RPAssDNA"]] + end[:, ix["ssDNA"]]) <= 1
        sr = end[:, ix["Rad17Utelo"]] == 0
        rec = a[1:, 1, ix["recovery"]]
        for r in (True, False):
            for s in (True, False):
                m = (rm[:-1] == r) & (sr[:-1] == s)
                if m.any():
                    print(f"| {e} | {str(r).lower()} | {str(s).lower()} | {int(m.sum())} | "
                          f"{rec[m].mean():.4f} |")
        print(f"| {e} | (first trajectory) | | 1 | {a[0, 1, ix['recovery']]:.0f} |")
    rr, bn = st["roadrunner"].astype(float), st["bngsim"].astype(float)
    end = rr[:, -1]
    clean = np.r_[False, ((end[:, ix["Mec1RPAssDNA"]] + end[:, ix["RPAssDNA"]]
                           + end[:, ix["ssDNA"]]) <= 1)[:-1]]
    print(f"\nlibRoadRunner, the {int(clean.sum())} trajectories after one that ended with the "
          "ssDNAremoval trigger true:")
    print("  vs the independent SSA:", verdict(rr[clean], ind, 101))
    print("  vs BNGsim:             ", verdict(rr[clean], bn, 102))
    print(f"libRoadRunner, the other {int((~clean).sum())}, vs the independent SSA:",
          verdict(rr[~clean], ind, 103))

    problem = specs.load(ROOT / "problems" / "core"
                         / "telomere_uncapping_checkpoint_proctor2007.yaml")
    doc = libsbml.readSBMLFromFile(str(fetch.model_file(problem.source, ROOT / ".cache")))
    print("\n2. COPASI with every trigger's threshold moved by one half:")
    for ev in doc.getModel().getListOfEvents():
        old = libsbml.formulaToL3String(ev.getTrigger().getMath())
        ev.getTrigger().setMath(libsbml.parseL3Formula(HALF[ev.getId()]))
        print(f"  {ev.getId()}: {old} -> {HALF[ev.getId()]}")
    tmp = Path(tempfile.mkdtemp(prefix="proctor2007-", dir=os.environ.get("TMPDIR")))
    _HALF_FILE, _GRID = str(tmp / "BIOMD0000000087_half.xml"), t
    libsbml.writeSBMLToFile(doc, _HALF_FILE)
    seeds = [30000001 + i for i in range(n_cop)]
    with mp.get_context("fork").Pool(os.cpu_count()) as pool:
        cop = np.concatenate(pool.map(_copasi, [(seeds[i:i + 10], species)
                                                for i in range(0, n_cop, 10)]))
    stc = st["copasi"].astype(float)
    for s, i in (("budscar", 100), ("G1CdkA", 5), ("recovery", 1), ("Mec1RPAssDNA", 2)):
        print(f"  {s} at t = {t[i]:g}: COPASI as published {stc[:, i, ix[s]].mean():.4f}, "
              f"COPASI half-integer {cop[:, i, ix[s]].mean():.4f}, independent "
              f"{ind[:, i, ix[s]].mean():.4f}, BNGsim {bn[:, i, ix[s]].mean():.4f}")
    print(f"  COPASI half-integer ({n_cop}) vs the independent SSA:", verdict(cop, ind, 104))
    print(f"  COPASI half-integer ({n_cop}) vs BNGsim:             ", verdict(cop, bn, 105))


if __name__ == "__main__":
    main()
