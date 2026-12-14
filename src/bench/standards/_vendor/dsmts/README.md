# Vendored DSMTS corpus

Source: `sbmlteam/sbml-test-suite` at
`473e119dd57226c3a7a729d598f9007f06f781c3` (`3.4.0-36-g473e119dd`),
`cases/stochastic/00001`–`00039` (the DSMTS-proper cases).

- `cases/` — the 39 cases: one SBML level per case, its settings and its
  published `dsmts-*-mean.csv` / `dsmts-*-sd.csv` (156 files, 191 KB);
- `dsmts_index.json` — case metadata, settings, Z/Y ranges and the two
  bngsim annotations, from `lanl/bngsim` `v0.19.0`;
- `dsmts_manifest.json` — per-file upstream path and SHA-256, from
  `lanl/bngsim` `v0.19.0`;
- `LICENSE.txt`, `COPYING.txt` — the SBML Test Suite's LGPL terms.

The bytes are verified by `bench.dsmts.verify_corpus`; `bench standards dsmts
fetch` checks them against a fresh sparse checkout of the pinned upstream
commit. The 61 `StatisticalDistribution` cases (`00040`–`00100`) are not part of
this exact-SSA conformance set.
