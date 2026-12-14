# Standards-layer problem specs

The 39 `dsmts_NNNNN.yaml` files are generated from the pinned DSMTS index and
per-file manifest by:

```sh
python tools/build_dsmts_specs.py
```

Do not edit them by hand. Each case's SBML, published mean/sd CSVs, settings,
Z/Y acceptance ranges and source hashes come from
`sbmlteam/sbml-test-suite@473e119d` (`cases/stochastic/00001`–`00039`). The
corpus itself is vendored under `src/bench/standards/_vendor/dsmts/` with its
LGPL licenses, and can be re-verified against the pinned upstream checkout with
`bench standards dsmts fetch`.

These are opt-in jobs: `bench submit 'dsmts/'` runs them, an ordinary `bench run`
does not. See `docs/standards.md`.
