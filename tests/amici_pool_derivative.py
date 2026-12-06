"""Run by tests/test_amici_cache.py (integration): whether AMICI's import pool's workers
differentiate a power as its importing process does, under AMICI's patch of sympy's
Pow derivative. Prints one JSON line."""

import json
import os

import sympy as sp
from amici._symbolic import sympy_utils as su


def is_patched(_):
    return sp.Pow._eval_derivative is su._custom_pow_eval_derivative


@su._monkeypatch_sympy
def look(f, x):
    here = is_patched(0)
    there = su._get_pool(2).map(is_patched, [0, 1])
    patched = f.diff(x)
    elems = [(0, 0, f, x)] * max(16, su._MIN_PARALLEL_ELEMENTS)  # enough for the pool
    pooled = dict(su._get_pool(2).starmap(su._jacobian_element, elems))[(0, 0)]
    return here, there, patched, pooled


if __name__ == "__main__":
    os.environ["AMICI_IMPORT_NPROCS"] = "2"
    x, K, h = sp.symbols("x K h")
    here, there, patched, pooled = look((10**(-K) * x) ** (10**h), x)
    print(json.dumps({"importer_patched": here, "workers_patched": there,
                      "worker_divides_by_x": sp.denom(sp.together(pooled)).has(x),
                      "importer_divides_by_x": sp.denom(sp.together(patched)).has(x)}))
