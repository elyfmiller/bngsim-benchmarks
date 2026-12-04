"""Winter 2017 (BIOMD0000000627): libRoadRunner with and without a cap on its internal step.

Run from a checkout of this repository, in its environment:

    pixi run python docs/evidence/winter2017_maxstep.py

It reads the pinned SBML through the harness (``bench fetch`` downloads it), runs BNGsim and
libRoadRunner at the ode-sbml protocol (the SED-ML's: 0-400, output from 100, 1000 steps,
rtol 1e-6, atol 1e-9) with libRoadRunner's ``maximum_time_step`` at 0 (no cap, its default),
0.5 and 0.05, and prints species_24 around the stimulus the model's assignment rules switch on
from t = 197, and each run's worst error against BNGsim as a fraction of each species' peak.
Winter 2017 left the suite in December 2026, so its spec is read from the commit that last
held it.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from bench import specs  # noqa: E402
from bench.capabilities import ode  # noqa: E402

SPEC_COMMIT = "616cca6eb9f78eaa139de92bffbf3265896a51a4"
SPEC = "problems/core/brain_energy_metabolism_winter2017.yaml"


def main() -> None:
    text = subprocess.run(["git", "-C", str(ROOT), "show", f"{SPEC_COMMIT}:{SPEC}"],
                          capture_output=True, text=True, check=True).stdout
    with tempfile.TemporaryDirectory() as td:
        spec = Path(td) / Path(SPEC).name
        spec.write_text(text)
        problem = specs.load(spec)
        prep = ode._prepare_sbml(problem, {"cache_dir": ROOT / ".cache", "workdir": td})
        sbml, sids, proto = prep["sbml"], prep["species_ids"], prep["proto"]
        j = sids.index("species_24")
        b = ode.BngsimSBML(sbml, sids, proto)
        rb = b.run()
        bn, t = b.trajectory(rb), b.times(rb)
        out = {"bngsim": bn}
        for cap in (0.0, 0.5, 0.05):
            rr = ode.RoadRunnerSBML(sbml, sids, proto)
            rr.rr.getIntegrator().setValue("maximum_time_step", cap)
            out[f"rr max step {cap:g}"] = rr.trajectory(rr.run())
        print("| t | " + " | ".join(out) + " |")
        print("|--:|" + "--:|" * len(out))
        for k in range(len(t)):
            if 197.5 <= t[k] <= 201.5:
                print(f"| {t[k]:.1f} | " + " | ".join(f"{v[k, j]:.6g}" for v in out.values())
                      + " |")
        print()
        print("| run | max error / peak against BNGsim |")
        print("|---|--:|")
        for name, v in out.items():
            if name == "bngsim":
                continue
            peak = np.maximum(np.abs(bn).max(0), np.abs(v).max(0))
            peak[peak == 0] = 1
            print(f"| {name} | {float((np.abs(bn - v).max(0) / peak).max()):.2g} |")


if __name__ == "__main__":
    main()
