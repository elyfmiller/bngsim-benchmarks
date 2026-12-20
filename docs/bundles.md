# Result bundles

A **result bundle** is a portable, checksummed package of one complete set of results
for one BNGsim build, made by `bench bundle` (docs/DESIGN.md §6.3). It is what a
release or a paper repository can consume without the checkout, `results/` tree or
cluster that produced the numbers.

Bundles are release assets, not files to commit. Raw results, with their local paths
and host names, stay out of git history.

## Commands

```
pixi run bench bundle create --out /path/to/bundle
pixi run bench bundle validate /path/to/bundle
```

`create` takes the same job patterns as `bench run`, plus `--jobs-from FILE` for an
exact list and `--all` to include opt-in and showcase jobs. A suite name selects its
members' jobs. With no pattern it selects the routine jobs, as `bench run` does.
`--reports DIR` copies an existing gathered-reports directory instead of generating
one.

Sweeps are separate because their results live in `results/sweeps/`:

```
pixi run bench bundle create --sweeps rr-sbml,amici-ode-sbml --out /path/to/bundle
pixi run bench bundle create --sweeps-only --sweeps rr-sbml --out /path/to/bundle
```

`--sweeps` names the sweeps to include (their jobs come from the pinned corpora in
`--sweeps-root`, default `sweeps/`); `--sweeps-results` names their results
(default `RESULTS/sweeps`). `--sweeps-only` leaves out the suite jobs.

`validate` exits 0 when the bundle is intact and 1 with a reason otherwise.

## What is in a bundle

```
manifest.json          schema, BNGsim build, suite/sweep membership, every file's
                       size and SHA-256
summary.md             a rendered summary of the bundled jobs and timing node types
results/               one scrubbed JSON record per selected job, and its stored
                       trajectories (.npz) where the record names one
reports/               gathered reports for the selected jobs (or --reports)
environment/
  lock.json            BNGsim build, environment fingerprints, engine versions and
                       the lock files' hashes
  pixi.toml            the environment specification, when the checkout has one
  pixi.lock            the environment lock, when the checkout has one
hardware.json          the records' node types and hardware, without host names or
                       scheduler job ids
```

`manifest.json`'s `jobs` list names each job, its kind, its result file, its
SHA-256, its suite membership and, for a sweep job, its sweep. `suites` and
`sweeps` map each name to its job ids. `files` covers every file except the
manifest itself.

## What creation refuses

- a selected job with no result, or with a result that is stale for the current
  job definitions and environment;
- results from more than one BNGsim build, or records that name no build;
- a trajectory file that is missing or whose SHA-256 is not the one its record
  names;
- local information the scrub cannot remove: a host name, a scheduler job id, a
  home-relative path, or a local path in a report or lock file.

A timing result is judged current on the node type where it was measured, as
`bench publish` does, so a bundle can be made on a login node or another node type.

The scrub rewrites paths in the checkout to `.` and removes host names, scheduler
ids and BioNetGen paths. `bench bundle validate` checks the same things again,
together with every file's size and SHA-256 and the absence of extra files.

## Consuming a bundle

On another checkout, with neither the original `results/` nor its environment:

```
pixi run bench bundle validate /path/to/bundle
```

Validation needs only the bundle. It checks the manifest schema, the file set, each
file's size and SHA-256, that every job names its result, and that no host
identifier or local path survived. A release or paper repository can then read
`results/`, `reports/`, `environment/lock.json` and `hardware.json` directly.

The manifest is not signed. A consumer that needs authenticity should compare the
release asset with the checksum published on the release page; validation proves
that the bundle is complete and unchanged since its manifest was written, not who
wrote it.