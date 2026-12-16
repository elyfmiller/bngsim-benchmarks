# Parameter sharding: bngsim 0.20.0 (ffa0ddc5ec43)

BNGsim's `compute_all_sensitivities` partitions one forward-sensitivity solve into parameter chunks, integrates each on a clone of the model and stitches the tensors. Each configuration is checked against the coupled serial solve (the correctness oracle) and timed against it; the plain solve is the floor every shard repeats. This is a BNGsim-only study, not a core suite.

- BNGsim: 0.20.0, build ffa0ddc5ec43
- Timing node: Intel(R) Xeon(R) CPU E5-2695 v4 @ 2.10GHz | x86_64 | Linux
- Published: 2026-12-16 21:24 UTC
- Jobs: 16 (8 correctness, 8 timing) on 6 problems; 42 shard configurations
- Shard grid: requested workers [1, 2, 3, 4, 5, 6], `chunk_size = ceil(N_p/requested)`, `n_workers = n_chunks`; duplicate configurations are measured once with their requested counts as aliases

`serial` is the coupled forward-sensitivity solve, `base` the same solve without sensitivities, and `band` is serial minus base. Wall and CPU are medians over the interleaved rounds; CPU includes every worker thread. A configuration is timed only where its stitched tensor reproduced the serial tensor; speedup is serial wall over the configuration's wall.

**Parameter sharding where it pays: wall and CPU time against workers** (members with a wall-clock speedup of at least 1.5× on two or more workers)

![Parameter sharding where it pays: wall and CPU time against workers](../figures/benefit.svg)

**Parameter sharding: speedup and parallel efficiency against workers** (every member)

![Parameter sharding: speedup and parallel efficiency against workers](../figures/speedup.svg)

## Best wall configuration per member

| problem | setting | chunks | chunk size | workers | serial s | best wall s | CPU s | speedup |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 2 | 7 | 2 | 0.03999 | 0.03293 | 0.05422 | 1.2× |
| igf1r_ligand_binding_erickson2019 | auto | 3 | 4 | 3 | 0.02853 | 0.01886 | 0.03639 | 1.5× |
| igf1r_ligand_binding_erickson2019 | fitted | 2 | 4 | 2 | 0.01509 | 0.01352 | 0.02188 | 1.1× |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 6 | 4 | 6 | 0.3310 | 0.1605 | 0.6849 | 2.1× |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 1 | 6 | 1 | 0.1491 | 0.08873 | 0.08828 | 1.7× |
| shp2_regulation_and_function_barua2007 | auto | 6 | 4 | 6 | 0.1811 | 0.09119 | 0.3826 | 2.0× |
| cell_cycle_oscillator_lang2024 | auto | 6 | 27 | 6 | 9.058 | 2.062 | 10.72 | 4.4× |
| combinatorial_egfr_signaling_blinov2006 | auto | 5 | 9 | 5 | 6.255 | 2.022 | 8.053 | 3.1× |

## Every shard configuration

`requested` lists every worker count that maps to the measured `(chunk_size, chunks)`; `best` marks the fastest configuration of its member and setting.

| problem | setting | requested | chunk size | chunks | workers | wall s | CPU s | speedup | best | correctness |
|---|---|--:|--:|--:|--:|--:|--:|--:|---|---|
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 1 | 13 | 1 | 1 | 0.04185 | 0.04151 | 0.96× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 2 | 7 | 2 | 2 | 0.03293 | 0.05422 | 1.2× | best | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 3 | 5 | 3 | 3 | 0.03334 | 0.06708 | 1.2× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 4 | 4 | 4 | 4 | 0.03568 | 0.07899 | 1.1× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 5 6 | 3 | 5 | 5 | 0.04540 | 0.09169 | 0.88× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 1 | 11 | 1 | 1 | 0.02929 | 0.02905 | 0.97× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 2 | 6 | 2 | 2 | 0.02038 | 0.03151 | 1.4× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 3 | 4 | 3 | 3 | 0.01886 | 0.03639 | 1.5× | best | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 4 5 | 3 | 4 | 4 | 0.01942 | 0.04036 | 1.5× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 6 | 2 | 6 | 6 | 0.02313 | 0.05141 | 1.2× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 1 | 7 | 1 | 1 | 0.01616 | 0.01602 | 0.93× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 2 | 4 | 2 | 2 | 0.01352 | 0.02188 | 1.1× | best | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 3 | 3 | 3 | 3 | 0.01366 | 0.02747 | 1.1× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 4 5 6 | 2 | 4 | 4 | 0.01536 | 0.03279 | 0.98× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 1 | 24 | 1 | 1 | 0.2820 | 0.2806 | 1.2× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 2 | 12 | 2 | 2 | 0.2359 | 0.4490 | 1.4× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 3 | 8 | 3 | 3 | 0.2129 | 0.5423 | 1.6× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 4 | 6 | 4 | 4 | 0.1871 | 0.5942 | 1.8× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 5 | 5 | 5 | 5 | 0.1689 | 0.6426 | 2.0× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 6 | 4 | 6 | 6 | 0.1605 | 0.6849 | 2.1× | best | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 1 | 6 | 1 | 1 | 0.08873 | 0.08828 | 1.7× | best | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 2 | 3 | 2 | 2 | 0.1012 | 0.1855 | 1.5× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 3 4 5 | 2 | 3 | 3 | 0.1000 | 0.2438 | 1.5× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 6 | 1 | 6 | 6 | 0.09301 | 0.3824 | 1.6× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 1 | 22 | 1 | 1 | 0.1408 | 0.1401 | 1.3× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 2 | 11 | 2 | 2 | 0.1427 | 0.2685 | 1.3× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 3 | 8 | 3 | 3 | 0.1197 | 0.2956 | 1.5× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 4 | 6 | 4 | 4 | 0.1024 | 0.3242 | 1.8× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 5 | 5 | 5 | 5 | 0.09529 | 0.3522 | 1.9× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 6 | 4 | 6 | 6 | 0.09119 | 0.3826 | 2.0× | best | PASS |
| cell_cycle_oscillator_lang2024 | auto | 1 | 158 | 1 | 1 | 8.873 | 8.842 | 1.0× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 2 | 79 | 2 | 2 | 4.539 | 8.818 | 2.0× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 3 | 53 | 3 | 3 | 3.410 | 9.589 | 2.7× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 4 | 40 | 4 | 4 | 2.542 | 9.484 | 3.6× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 5 | 32 | 5 | 5 | 2.245 | 10.14 | 4.0× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 6 | 27 | 6 | 6 | 2.062 | 10.72 | 4.4× | best | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 1 | 43 | 1 | 1 | 6.168 | 6.146 | 1.0× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 2 | 22 | 2 | 2 | 3.580 | 6.609 | 1.7× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 3 | 15 | 3 | 3 | 3.011 | 7.325 | 2.1× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 4 | 11 | 4 | 4 | 2.212 | 7.752 | 2.8× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 5 | 9 | 5 | 5 | 2.022 | 8.053 | 3.1× | best | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 6 | 8 | 6 | 6 | 2.024 | 9.202 | 3.1× |  | PASS |

The full scrubbed job records are in `jobs/`; the machine-readable rows are `sharding.csv`, and `manifest.json` names the build, host, protocol and every file's SHA-256.
