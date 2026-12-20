# BioNetGen 2.9.6 / NFsim 2.0.2 re-check

Date: 2026-12-20. Host: Linux x86-64 (RHEL 8-class, glibc 2.28), using the harness's
Rocky 9.5 glibc 2.34 / libstdc++ 3.4.29 loader swap. This is the pre-run validation for
lanl/bngsim-benchmarks#226; the full result republish belongs to the next bngsim release
run.

## Pins and loading

| asset | sha256 |
|---|---|
| `BioNetGen-2.9.6-linux.tar.gz` | `a3085ad30df037b1b117b8a82a7ff568c6b7112f281783755c4a0e29720bb648` |
| `BioNetGen-2.9.6-mac.tar.gz` | `00cde12a9df7fe6141fe9e14aa4024bbbc8467e968627c7f8e39656b7c8577e7` |

Both digests match GitHub's published asset digests; the macOS asset was also downloaded
and hashed here. `bench fetch-bionetgen` installs 2.9.6, and `bench doctor` reports
`BioNetGen 2.9.6`, `NFsim 2.0.2`, and `READY`. The Linux binaries still require glibc
2.34 and `GLIBCXX_3.4.29`, so the existing loader swap is unchanged. `fetch_bionetgen`
now clears `com.apple.quarantine` after unpacking on macOS; the macOS doctor run itself
is not available on this Linux host.

## Network generation

- Fröhlich 2023 (`mapk_adaptive_resistance_frohlich2023`): 2.9.6 generates 1612 species
  and 17516 reactions. Ignoring the version header and comment text, the `.net` content is
  identical to 2.9.5's; 2.9.6 adds unit annotations to parameter comments.
- Imoto 2026 (`ksr1_raf_mek_inhibitor_response_imoto2026`): 2.9.6 generates the same
  2709 species and 27457 reactions as the pinned spec records.
- A sweep-corpus generation check (all 895 unique `bngl-ode`, `bngl-nf` and `bngl-ssa`
  models, including the previously excluded ones) was started on the login node and
  stopped at the maintainer's request. It must be run on a compute node; the targeted
  Fröhlich and Imoto checks above are complete.

## NFsim behavior

- **Fractional seed counts changed.** A probe with `A() 1806.64` starts at 1807 on NFsim
  2.0.2, where 2.0.1 started it at 1806. NFsim 2.0.2 rounds half up, like BNGsim and
  run_network; RuleWorld/nfsim#160's truncation no longer reproduces. The harness already
  rounds every non-integer seed count half up for every engine before simulation, so its
  inputs are unchanged.
- **`$` clamps still hold.** A fixed-species probe gives Sink 0 and X 5 at t = 2 on both
  2.9.5 / NFsim 2.0.1 and 2.9.6 / NFsim 2.0.2, with the same seeded trajectory. Two Dolan
  2015 trajectories also complete with finite values on 2.0.2.
- **Arkin 1998's full circuit runs.** Two NFsim 2.0.2 trajectories complete all 210 steps
  with finite values, and BNG2.pl's XML matches the harness's.
- **Creamer 2012's `+` / `.` behavior is unchanged.** NFsim 2.0.2's release notes keep
  both enforced by default (`-no-bscb` restores the old behavior). Two seeded trajectories
  on the harness's protocol give the same final `AKT_T308` value on 2.0.1 and 2.0.2.

## Reference failures

- von Dassow 2000: run_network 2.9.6 fails with CVODE error -4 on the same
  148-species / 724-reaction derived network as 2.9.5. The expected-behavior attribution
  stands.
- The `upstream/groups.yaml` reasons for the Arkin, Dolan and Creamer NFsim findings now
  carry the 2.0.2 re-checks. The old NFsim 2.0.1 seed-rounding notes in
  `published/attributions.yaml` now say that 2.0.2 rounds half up; the historical p-values
  remain those of the runs that produced them.
- run_network 2.9.6 no longer dies when an edge-population prompt gets end-of-file
  (bionetgen#361): it completes without a reply. The two integration tests that asserted
  the old SIGSEGV now accept completion on 2.9.6 and keep the old assertion for older
  pins; the harness still answers the prompt as before.

## Corpus generation check

The full 895-model check is not complete. It was started on the login node and stopped
at the maintainer's request; run it through Slurm on a compute node before the release.
The pinned manifests are `sweeps/corpora/`; the completed targeted checks are above.
