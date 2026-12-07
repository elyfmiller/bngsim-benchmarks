"""ss-net's Imoto 2026: the engine-free conservation check, as the harness read the .net
and with each fixed species read as fixed.

    pixi run python docs/evidence/imoto2026_clamped_drug.py MODEL.net RECORD.json

MODEL.net is the network BNG2.pl generates from the pinned model (its actions replaced
by the protocol's `generate_network({overwrite=>1})`); RECORD.json is the published
correctness record (published/ss-net/bngsim-0.19.0-a8bc81b4e217/jobs/steady_state/
ksr1_raf_mek_inhibitor_response_imoto2026/.../newton/correctness.json), which holds
BNGsim's steady states at the 20 points. The checks are the harness's own
(bench.capabilities.steady.network_checks and engine_free), run on those states twice:
as the harness read the .net in the run (a `$` only at the start of a name marked a
species fixed), and as the reader reads it now, with every `@compartment::$Species`
fixed (issue #131).
"""
import json
import os
import re
import sys

# One BLAS thread, as the run's jobs had: the conservation laws are a basis of a null
# space, which the SVD may return rotated with another thread count, and a failing law's
# reported defect depends on the basis (a law that holds holds in every basis).
for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(var, "1")

import numpy as np  # noqa: E402

from bench import netfile  # noqa: E402
from bench.capabilities import steady  # noqa: E402

net_path, rec_path = sys.argv[1], sys.argv[2]
text = open(net_path, encoding="utf-8").read()
rec = json.load(open(rec_path, encoding="utf-8"))
m = rec["measurements"]
pts = m["points"]
names = m["states"]["bngsim"]["species"]
states = np.asarray(m["states"]["bngsim"]["values"], dtype=float)
atol = 1e-8  # the protocol's
print(f"{len(pts)} points, {len(names)} species")
written = [line.split()[1] for line in text.split("begin species")[1].split("end species")[0]
           .strip().splitlines()]
print("fixed species in the .net:", [s for s in written if "$" in s])


def check(label):
    prep = steady.network_checks(text, pts, names)
    prep["species_names"] = names
    prep["residual_floor_initial"] = True
    prep["conservation_atol"] = steady.VERDICT["atol_factor"] * atol
    net = prep["point_networks"][0]
    out = steady.engine_free(states, prep)
    c, r = out["conservation"], out["residual"]
    print(f"\n{label}")
    print("  species read as fixed:", [net.species[i] for i, f in enumerate(net.fixed) if f])
    print(f"  conservation: {c['n_laws']} laws, worst {c['max']:.10g} at point {c['worst_point']}"
          f" (tolerance {c['tol']:g}): {'PASS' if c['passed'] else 'FAIL'}")
    print("  per point:", " ".join(f"{v:.1e}" for v in c["per_point"]))
    print(f"  residual: worst {r['max']:.2g}: {'PASS' if r['passed'] else 'FAIL'}")


read = netfile.parse


def parse_as_run(text, overrides=None):
    """netfile.parse as the run read a .net: a species was fixed only where a `$`
    starts its name, so `@compartment::$Species` was read as a free one."""
    n = read(text) if overrides is None else read(text, overrides)
    for i, s in enumerate(written):
        if n.fixed[i] and not s.startswith("$"):
            n.species[i], n.fixed[i] = s, False
    return n


netfile.parse = parse_as_run
check("as the harness read the .net in the run")
netfile.parse = read
check("as the reader reads it now: @compartment::$Species fixed")

# The law the first reading adds: the drug's total, free and bound. Clamped, the free
# drug stays at RAFi1_0, so the total grows by what is bound.
count = np.array([len(re.findall(r"RAFi1\(", s)) for s in names], dtype=float)
free = names.index("@cell::RAFi1(raf)")
print("\nRAFi1_0   free RAFi1   bound RAFi1 (molecules x amount)")
for p, x in zip(pts, states):
    print(f"{p['RAFi1_0']:7g}   {x[free]:10.6g}   {count @ x - x[free]:.6g}")
