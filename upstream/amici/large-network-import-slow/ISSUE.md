# SBML import of a network with many reactions spends hours finding the recursion depth of `w`: `dwdw` is copied into a dense matrix and multiplied densely

For a network with many reactions, `sbml2amici` does not finish code generation in over an hour, and the time goes to one step: after computing `dwdw`, `DEModel._derivative` finds the recursion depth of `w` by copying the sparsity pattern of `dwdw` into a dense `n_w x n_w` NumPy integer array and multiplying it by itself until the product is zero (`de_model.py`, lines 2266-2282 in 1.2.0; `_compute_w_recursion_depth` on `main`). With one flux per reaction, `n_w` exceeds the number of reactions, so the copy holds `n_w^2` entries made one by one through SymPy, and each product costs `n_w^3` integer operations, which NumPy does not hand to BLAS.

AMICI 1.2.0 (PyPI, and the same with three fixes from `main` backported), Python 3.12, Linux x86_64, one core of a Xeon E5-2695 v4.

## Repro

A synthetic network with `N` reactions `X_i -> P`, reaction `i` at rate `k*X_i*g`, where `g` is an assignment rule (`g = P`), so that `n_w = N + 1` and `dwdw` has `N` nonzero entries, imported with `generate_sensitivity_code=False, observation_model=[], compile=False`. The script below writes the SBML for each `N`, runs the import and reads AMICI's own step timings:

<!-- include repro.py -->

```
$ python repro.py --sizes 1000 2000 4000
amici 1.2.0
N =  1000: code generation    48.1 s; computing dwdw     4.7 s, dwdx    1.7 s, dxdotdw   11.9 s
N =  2000: code generation   189.3 s; computing dwdw    23.2 s, dwdx    5.4 s, dxdotdw   47.6 s
N =  4000: code generation  1411.4 s; computing dwdw   337.0 s, dwdx   18.8 s, dxdotdw  199.0 s
```

`dwdw` has only `N` nonzero entries, yet `computing dwdw` grows as `N^2.3` from 1000 to 2000 reactions and as `N^3.9` from 2000 to 4000, and the dense product it contains grows as `N^3`.

On a published network the cost is hours. Froehlich et al. 2023's MARM2 model (MAPK signaling under RAF and MEK inhibitors), as BioNetGen generates it from the authors' BNGL, has 1612 species, 17516 mass-action reactions, 414 parameters and 58 assignment rules, so `n_w = 17828`. On one core, `sbml2amici(..., generate_sensitivity_code=False)` with AMICI's defaults otherwise reached `computing dwdx` after 354 s; `smart_jacobian(w, w)` then took 330 s and turning the pattern into a dense array took another 474 s: a 17828 x 17828 object array of 2.5 GB, with 17154 nonzero entries among 318 million. Python stack samples every four minutes from 24 to 32 minutes were all at line 2276, `recursion = recursion.dot(nonzeros)`. A run without sampling was stopped at 85 minutes, still in code generation, its last finished step `computing dwdx` at 354 s. One product of two 17828 x 17828 `int64` arrays alone would take two to three and a half hours on that core, by timing the same operation at 500 to 2000 rows. A second network of the same kind (2709 species, 27457 reactions) was also stopped at 85 minutes, still in code generation, its last finished step `computing dwdx` at 678 s. I can share the MARM2 SBML file (24 MB, 0.44 MB gzipped); `repro.py --marm2` runs it.

## Expected

Code generation time that grows with the number of nonzero entries of `dwdw`, not with `n_w^3`. The depth is the longest path in the dependency graph of `w` that `dwdw`'s sparsity pattern describes, which a topological sort finds in time linear in its nonzeros; sparse products (`scipy.sparse`) would also avoid the dense arrays.

<!-- kit notes (not part of the issue; `tools/upstream_kits.py file` leaves this out)
Ledger rows: ode-net mapk_adaptive_resistance_frohlich2023 and ksr1_raf_mek_inhibitor_response_imoto2026, AMICI 1.1.0,
TIMEOUT 3600 s in "SBML import + C++ compile". The same dwdw code is in 1.1.0, stock 1.2.0, the patched 1.2.0
(v1.2.0-bench.2) and main 06c9c48 (2026-12-04).
Network files: BNGL-Models e1ea38c (same sha256 as the snapshot's), BNG2.pl 2.9.5 generate_network, exported to SBML by
bngsim 0.18.0 (bngsim.convert.write_sbml), as the ode-net job does. Imoto's SBML (34 MB) is not in the kit.
Evidence (scratch, kits-amici-b): run/imp-froh-1cpu (the MARM2 import, 85 min budget), run/imp-imoto-1cpu,
run/imp-froh-1cpu-stacks/out.at-cancel.txt (stack samples), run/dwdw-froh (dwdw probe), run/kit-synth/out.txt (the
synthetic table: repro.py --sizes 1000 2000 4000 on one core), run/synth/synth1.txt (the same model at N = 500,
1000, 2000 from bin/synthetic_dwdw.py), run/dense_int_dot_scaling.txt.
Searched for duplicates, 2026-12-04: gh search issues --repo AMICI-dev/AMICI "dwdw" | "nilpotent" | "nilpotency" |
"recursion depth" | "w_recursion_depth" | "large models" | "compilation" | "performance" | "import time" | "slow import";
gh search prs "dwdw": no issue about the dwdw depth computation. Related: #883 (open, "Parallelize model import": "For
large models, model import can take a couple of hours"), #3268 (closed; the reverted #3259 dense dtcldp blew up dwdp),
#1762 (closed, potential speedups for larger models). The large-model notebook
(doc/examples/example_large_models/example_performance_optimization.ipynb) does not mention this step.
-->
