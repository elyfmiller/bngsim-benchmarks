# Parameter sharding: bngsim 0.19.0 (a8bc81b4e217)

BNGsim's `compute_all_sensitivities` partitions one forward-sensitivity solve into parameter chunks, integrates each on a clone of the model and stitches the tensors. Each configuration is checked against the coupled serial solve (the correctness oracle) and timed against it; the plain solve is the floor every shard repeats. This is a BNGsim-only study, not a core suite.

- BNGsim: 0.19.0, build a8bc81b4e217
- Timing node: Intel(R) Xeon(R) CPU E5-2695 v4 @ 2.10GHz | x86_64 | Linux
- Published: 2026-12-14 05:45 UTC
- Jobs: 16 (8 correctness, 8 timing) on 6 problems; 42 shard configurations
- Shard grid: requested workers [1, 2, 3, 4, 5, 6], `chunk_size = ceil(N_p/requested)`, `n_workers = n_chunks`; duplicate configurations are measured once with their requested counts as aliases

`serial` is the coupled forward-sensitivity solve, `base` the same solve without sensitivities, and `band` is serial minus base. Wall and CPU are medians over the interleaved rounds; CPU includes every worker thread. A configuration is timed only where its stitched tensor reproduced the serial tensor; speedup is serial wall over the configuration's wall.

## Best wall configuration per member

| problem | setting | chunks | chunk size | workers | serial s | best wall s | CPU s | speedup |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 1 | 13 | 1 | 0.05467 | 0.05658 | 0.05606 | 0.97× |
| igf1r_ligand_binding_erickson2019 | auto | 1 | 11 | 1 | 0.06416 | 0.06507 | 0.06435 | 0.99× |
| igf1r_ligand_binding_erickson2019 | fitted | 1 | 7 | 1 | 0.05268 | 0.05378 | 0.05312 | 0.98× |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 1 | 24 | 1 | 0.3570 | 0.3096 | 0.3081 | 1.2× |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 1 | 6 | 1 | 0.1825 | 0.1180 | 0.1172 | 1.5× |
| shp2_regulation_and_function_barua2007 | auto | 6 | 4 | 6 | 0.2197 | 0.1340 | 0.5031 | 1.6× |
| cell_cycle_oscillator_lang2024 | auto | 6 | 27 | 6 | 12.27 | 2.779 | 14.79 | 4.4× |
| combinatorial_egfr_signaling_blinov2006 | auto | 6 | 8 | 6 | 8.768 | 2.711 | 13.50 | 3.2× |

## Every shard configuration

`requested` lists every worker count that maps to the measured `(chunk_size, chunks)`; `best` marks the fastest configuration of its member and setting.

| problem | setting | requested | chunk size | chunks | workers | wall s | CPU s | speedup | best | correctness |
|---|---|--:|--:|--:|--:|--:|--:|--:|---|---|
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 1 | 13 | 1 | 1 | 0.05658 | 0.05606 | 0.97× | best | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 2 | 7 | 2 | 2 | 0.06261 | 0.08270 | 0.87× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 3 | 5 | 3 | 3 | 0.07881 | 0.1093 | 0.69× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 4 | 4 | 4 | 4 | 0.09655 | 0.1361 | 0.57× |  | PASS |
| nfkb_reduced_onoff_jaruszewiczblonska2023 | auto | 5 6 | 3 | 5 | 5 | 0.1198 | 0.1623 | 0.46× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 1 | 11 | 1 | 1 | 0.06507 | 0.06435 | 0.99× | best | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 2 | 6 | 2 | 2 | 0.09603 | 0.1057 | 0.67× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 3 | 4 | 3 | 3 | 0.1357 | 0.1506 | 0.47× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 4 5 | 3 | 4 | 4 | 0.1764 | 0.1947 | 0.36× |  | PASS |
| igf1r_ligand_binding_erickson2019 | auto | 6 | 2 | 6 | 6 | 0.2587 | 0.2852 | 0.25× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 1 | 7 | 1 | 1 | 0.05378 | 0.05312 | 0.98× | best | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 2 | 4 | 2 | 2 | 0.09244 | 0.09960 | 0.57× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 3 | 3 | 3 | 3 | 0.1332 | 0.1451 | 0.40× |  | PASS |
| igf1r_ligand_binding_erickson2019 | fitted | 4 5 6 | 2 | 4 | 4 | 0.1761 | 0.1914 | 0.30× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 1 | 24 | 1 | 1 | 0.3096 | 0.3081 | 1.2× | best | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 2 | 12 | 2 | 2 | 0.3500 | 0.5779 | 1.0× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 3 | 8 | 3 | 3 | 0.3607 | 0.6919 | 0.99× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 4 | 6 | 4 | 4 | 0.3858 | 0.7918 | 0.93× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 5 | 5 | 5 | 5 | 0.4158 | 0.8868 | 0.86× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | auto | 6 | 4 | 6 | 6 | 0.4741 | 0.9847 | 0.75× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 1 | 6 | 1 | 1 | 0.1180 | 0.1172 | 1.5× | best | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 2 | 3 | 2 | 2 | 0.2026 | 0.2868 | 0.90× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 3 4 5 | 2 | 3 | 3 | 0.2521 | 0.3948 | 0.72× |  | PASS |
| multisite_egfr_phosphorylation_salazarcavazos2020 | fitted | 6 | 1 | 6 | 6 | 0.4150 | 0.6945 | 0.44× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 1 | 22 | 1 | 1 | 0.1705 | 0.1697 | 1.3× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 2 | 11 | 2 | 2 | 0.1693 | 0.3165 | 1.3× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 3 | 8 | 3 | 3 | 0.1440 | 0.3536 | 1.5× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 4 | 6 | 4 | 4 | 0.1348 | 0.4215 | 1.6× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 5 | 5 | 5 | 5 | 0.1345 | 0.4599 | 1.6× |  | PASS |
| shp2_regulation_and_function_barua2007 | auto | 6 | 4 | 6 | 6 | 0.1340 | 0.5031 | 1.6× | best | PASS |
| cell_cycle_oscillator_lang2024 | auto | 1 | 158 | 1 | 1 | 12.30 | 12.26 | 1.0× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 2 | 79 | 2 | 2 | 6.806 | 13.08 | 1.8× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 3 | 53 | 3 | 3 | 4.856 | 13.40 | 2.5× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 4 | 40 | 4 | 4 | 3.674 | 13.64 | 3.3× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 5 | 32 | 5 | 5 | 3.197 | 14.24 | 3.8× |  | PASS |
| cell_cycle_oscillator_lang2024 | auto | 6 | 27 | 6 | 6 | 2.779 | 14.79 | 4.4× | best | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 1 | 43 | 1 | 1 | 8.354 | 8.324 | 1.0× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 2 | 22 | 2 | 2 | 5.025 | 9.664 | 1.7× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 3 | 15 | 3 | 3 | 3.971 | 10.10 | 2.2× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 4 | 11 | 4 | 4 | 3.171 | 11.60 | 2.8× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 5 | 9 | 5 | 5 | 2.927 | 12.81 | 3.0× |  | PASS |
| combinatorial_egfr_signaling_blinov2006 | auto | 6 | 8 | 6 | 6 | 2.711 | 13.50 | 3.2× | best | PASS |

The full scrubbed job records are in `jobs/`; the machine-readable rows are `sharding.csv`, and `manifest.json` names the build, host, protocol and every file's SHA-256.
