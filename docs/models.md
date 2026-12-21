# Model catalog

`models/` is a generated reading view of `problems/core/`, beside `published/`,
`showcases/` and `features/`. It has one page per **pinned source model** (99),
not one per spec (109): a spec that reads the same file in a derived format, such
as the Antimony conversions, shares its source model's page and is listed in that
page's suites.

```sh
bench models index            # regenerate models/ from the specs + feature cache
bench models index --check    # report stale files; exit 1 (used by the tests)
bench models index --refresh  # recompute every feature from the pinned model files
bench models index --offline  # use the committed cache only; never download
```

## IDs and accessions

`catalog_id` is the stable short ID, shared with the paper where the model is the
same file:

- `B01`, `B02`, ... — a BNGL model;
- `S01`, `S02`, ... — an SBML model;
- `P01`, `P02`, ... — a PEtab problem.

The paper's IDs are used for the models it already names (43 of the 99). New
models are appended to their prefix and never renumbered, so a citation stays
valid. A source and its derived-format specs share one ID; `specs.load_all`
rejects an ID used for two different source files.

`accession` records the external identifier where one exists: a BioModels
accession (`BIOMD0000000462`) or a PEtab problem (`PEtab:Froehlich_CellSystems2018`).
BNGL models have none.

## What is computed

The specs hold the hand-written fields: title, bibliography, accession, source,
verification, suites and protocols. Counts and features are read from the pinned
model file, never typed into a spec:

- SBML (libSBML): species, reactions, parameters, compartments, assignment /
  rate / algebraic rules, function definitions, events, initial assignments,
  boundary-condition and amount-valued species;
- BNGL (the file's blocks): parameters, molecule types, seed species, observables,
  functions, reaction rules, compartments, energy patterns, and whether it is a
  network-free model (`nf` capability or `writeXML`).

The computed facts are cached in `models/cache.json`, keyed by the source's
sha256, so the catalog can be regenerated and checked without downloading the
models. A changed source hash has no cache entry: the consistency test fails and
says to run `bench models index --refresh`. The cache is generated, not
hand-edited.

## Pages

- `models/README.md` — every model, its format, computed size and suites;
- `models/<id>.md` — title, citation/DOI, source at its pinned commit, accession,
  verification, computed size/features, each suite's protocol and a link to that
  suite's published results;
- `models/index.json` — the same data, machine-readable;
- `models/cache.json` — the computed features, keyed by source sha256.

`tests/test_catalog.py` checks the feature extractors, ID uniqueness, the cache
round-trip, and that the committed pages are exactly what the specs and cache
generate.
