# Times, model by model

Every suite's times for bngsim 0.20.0, one number per cell, the fastest in each row in bold. [README.md](README.md) summarizes them, and each suite's own page (linked under its heading) has the full record: every engine's load, compile and first run, the number of timed runs and the confidence interval of each median.

How to read the speedup at the foot of each table: each number is how many times faster BNGsim was than the simulator in that column: the other simulator's time divided by BNGsim's, on the same model. **Above 1× means BNGsim was faster; below 1× means it was slower.** A cell gives the median over the suite's cases (a case is one model, or one model in one setting or at one PSA level), the lowest and highest ratios in brackets, and in how many cases BNGsim was faster. Only cases where both simulators gave a correct answer are compared. Where either one gave no usable answer (too slow, a crash, a wrong answer), the count is given after the semicolon, and those cases are not in the median. A cell also says where a time could not be checked for correctness (a whole fit, an adjoint gradient) or is an estimate (finite differences, from the simulator's plain runs).

A cell without a time says why: too slow (the simulator did not finish within its time limit), crash, did not converge, unsupported (the simulator, or our code for running it, cannot run the model faithfully), withheld (BNGsim's answer had not passed its check when the timing ran), or – (the simulator does not apply to the model). A ✗ marks the time of a wrong answer, which is never compared.

Contents: [fit-net (objective at 21 fixed points)](#fit-net-parameter-fitting-pybionetfit-with-bngsim-against-pybionetfit-with-bionetgen-2-objective-at-21-fixed-points) · [fit-net (one whole fit)](#fit-net-parameter-fitting-pybionetfit-with-bngsim-against-pybionetfit-with-bionetgen-2-one-whole-fit) · [ode-net](#ode-net-ode-simulation-of-bionetgen-networks-net) · [ode-sbml](#ode-sbml-ode-simulation-of-sbml-models) · [ssa-sbml](#ssa-sbml-exact-stochastic-simulation-ssa-of-sbml-models) · [ss-net](#ss-net-steady-states-of-net-networks) · [ss-sbml](#ss-sbml-steady-states-of-sbml-models) · [ssa-net](#ssa-net-exact-stochastic-simulation-ssa-of-net-networks) · [psa-net](#psa-net-partial-scaling-stochastic-simulation-psa-of-net-networks) · [sens-net](#sens-net-forward-sensitivities-of-net-networks) · [sens-net (gradient)](#sens-net-gradient-of-a-log-likelihood-net-networks) · [ode-antimony](#ode-antimony-ode-simulation-of-antimony-models) · [sens-sbml](#sens-sbml-forward-sensitivities-of-sbml-models) · [nf-xml-aggregation (RuleMonkey in BNGsim)](#nf-xml-aggregation-network-free-simulation-of-aggregation-models-rulemonkey-in-bngsim) · [nf-xml-aggregation (NFsim built into BNGsim)](#nf-xml-aggregation-network-free-simulation-of-aggregation-models-nfsim-built-into-bngsim) · [nf-xml-signaling (RuleMonkey in BNGsim)](#nf-xml-signaling-network-free-simulation-of-signaling-models-rulemonkey-in-bngsim) · [nf-xml-signaling (NFsim built into BNGsim)](#nf-xml-signaling-network-free-simulation-of-signaling-models-nfsim-built-into-bngsim) · [Sweeps](#sweeps) · [Parameter sharding](#parameter-sharding)

## Suites

### fit-net: parameter fitting: PyBioNetFit with BNGsim against PyBioNetFit with BioNetGen 2 (objective at 21 fixed points)

This suite tests parameter fitting with PyBioNetFit (PyBNF), with BNGsim or BioNetGen simulating the model, on curated fitting problems from BNGL-Models. Full record: [bngsim-0.20.0-ffa0ddc5ec43](fit-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Time** per evaluation of the objective:

| model | PyBioNetFit + BNGsim | PyBioNetFit + BioNetGen 2 |
|---|--:|--:|
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Erickson-2019/igf1r/igf1r.bngl) | **146 ms** | 2.62 s |
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | **74.9 ms** | 1.37 s |
| [Kirsch 2020 (binding)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **38.5 ms** | 740 ms |
| [Kirsch 2020 (phosphorylation)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/ppatf2_phospho/ppatf2_phospho.bngl) | **52.2 ms** | 921 ms |
| [Lin 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Lin-2021/nyc_multiphase/nyc_multiphase.bngl) | **63.8 ms** | 748 ms |
| [Salazar-Cavazos 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Salazar-Cavazos-2019/egfr_simpull/egfr_simpull.bngl) | **116 ms** | 1.21 s |
| [Zhang 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Zhang-2023/tumor_growth/tumor_growth.bngl) | **85.9 ms** | 3.21 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | **111 ms** | 1.04 s |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | **142 ms** | 1.28 s |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133/cstar_skmel133.bngl) | **118 ms** | 1.54 s |
| **BNGsim speedup** |  | **15×** [9.0×, 37×]<br><sub>faster on 10 of 10</sub> |

Both columns run PyBioNetFit, the same fitting program: with BNGsim, or with BioNetGen (run_network) simulating the model.


### fit-net: parameter fitting: PyBioNetFit with BNGsim against PyBioNetFit with BioNetGen 2 (one whole fit)

This suite tests parameter fitting with PyBioNetFit (PyBNF), with BNGsim or BioNetGen simulating the model, on curated fitting problems from BNGL-Models. Full record: [bngsim-0.20.0-ffa0ddc5ec43](fit-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Time** per fit:

| model | PyBioNetFit + BNGsim | PyBioNetFit + BioNetGen 2 |
|---|--:|--:|
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Erickson-2019/igf1r/igf1r.bngl) | **19.2 min** | 3.54 h |
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | **20.3 min** | 2.53 h |
| [Kirsch 2020 (binding)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **38.8 s** | 2.51 min |
| [Kirsch 2020 (phosphorylation)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/ppatf2_phospho/ppatf2_phospho.bngl) | **25.4 s** | 1.76 min |
| [Lin 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Lin-2021/nyc_multiphase/nyc_multiphase.bngl) | **6.47 min** | 30.3 min |
| [Salazar-Cavazos 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Salazar-Cavazos-2019/egfr_simpull/egfr_simpull.bngl) | **2.51 min** | 16.9 min |
| [Zhang 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Zhang-2023/tumor_growth/tumor_growth.bngl) | 13.4 min | too slow |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | **1.15 min** | 3.80 min |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | **1.33 min** | 4.43 min |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133/cstar_skmel133.bngl) | **1.06 min** | 5.33 min |
| **BNGsim speedup** |  | **4.7×** [3.3×, 11×]<br><sub>faster on 9 of 9; 1 too slow; times not checked for correctness</sub> |

Both columns run PyBioNetFit, the same fitting program: with BNGsim, or with BioNetGen (run_network) simulating the model.


### ode-net: ODE simulation of BioNetGen networks (.net)

This suite tests simulation with ordinary differential equations (ODEs) of reaction networks (.net files) that BioNetGen generates from published BNGL models. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ode-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI | BioNetGen 3 |
|---|--:|--:|--:|--:|--:|--:|
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024.bngl) | **3.14 ms** | 27.7 ms | 4.78 ms | 53.4 ms | 10.2 ms | 203 ms |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 4.64 ms | 36.8 ms | **4.51 ms** | 38.1 ms | 7.59 ms | 39.4 ms |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | **7.78 ms** | 65.8 ms | 11.2 ms | 285 ms | 22.8 ms | 123 ms |
| [Kocieniewski 2013](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mek_isoform_erk_feedback_miller2026/mek_isoform_erk_feedback_miller2026_kocieniewski2013.bngl) | **11.3 ms** | 145 ms | 33.9 ms | 1.73 s | 36.3 ms | 196 ms |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | **6.33 ms** | 83.5 ms | 16.2 ms | 563 ms | 14.4 ms | 251 ms |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | **180 ms** | 969 ms | 409 ms | 8.04 s | 209 ms | 1.17 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | **259 ms** | 593 ms | 630 ms | 3.93 s | 1.30 s | 1.71 s |
| [Zhang 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/endothelial_vegfr2_and_cd47_signaling_zhang2023/endothelial_vegfr2_and_cd47_signaling_zhang2023.bngl) | **379 ms** | 1.34 min | 1.47 s | 1.97 min | too slow | 1.82 min |
| [Fröhlich 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_adaptive_resistance_frohlich2023/mapk_adaptive_resistance_frohlich2023_preeq.bngl) | **1.38 s** | 2.20 min | 24.2 s | 22.9 min | too slow | crash |
| [Imoto 2026](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/ksr1_raf_mek_inhibitor_response_imoto2026/ksr1_raf_mek_inhibitor_response_imoto2026.bngl) | **4.34 s** | 6.55 min | 3.27 min | too slow | too slow | did not converge |
| **BNGsim speedup** |  | **11×** [2.3×, 212×]<br><sub>faster on 10 of 10</sub> | **2.5×** [0.97×, 45×]<br><sub>faster on 9 of 10</sub> | **45×** [8.2×, 994×]<br><sub>faster on 9 of 9; 1 too slow</sub> | **2.9×** [1.2×, 5.0×]<br><sub>faster on 7 of 7; 3 too slow</sub> | **17×** [6.5×, 287×]<br><sub>faster on 8 of 8; 1 crash, 1 did not converge</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI | BioNetGen 3 |
|---|--:|--:|--:|--:|--:|--:|
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024.bngl) | 1.12 s | 784 ms | **784 ms** | 946 ms | 28.7 s | 1.10 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 1.85 s | **1.33 s** | 1.45 s | 1.56 s | 31.6 s | 1.34 s |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | 4.89 s | **2.13 s** | 2.69 s | 2.98 s | 38.7 s | 2.18 s |
| [Kocieniewski 2013](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mek_isoform_erk_feedback_miller2026/mek_isoform_erk_feedback_miller2026_kocieniewski2013.bngl) | 7.09 s | **2.46 s** | 3.18 s | 5.36 s | 49.2 s | 2.59 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | 8.65 s | **3.18 s** | 4.57 s | 5.21 s | 1.04 min | 3.50 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 22.3 s | **5.98 s** | 21.7 s | 26.2 s | 4.31 min | 6.25 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | 28.3 s | **9.24 s** | 27.2 s | 26.7 s | 4.73 min | 10.4 s |
| [Zhang 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/endothelial_vegfr2_and_cd47_signaling_zhang2023/endothelial_vegfr2_and_cd47_signaling_zhang2023.bngl) | **51.6 s** | 1.69 min | 57.9 s | 3.17 min | too slow | 2.19 min |
| [Fröhlich 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_adaptive_resistance_frohlich2023/mapk_adaptive_resistance_frohlich2023_preeq.bngl) | **2.20 min** | 2.77 min | 6.05 min | 30.4 min | too slow | crash |
| [Imoto 2026](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/ksr1_raf_mek_inhibitor_response_imoto2026/ksr1_raf_mek_inhibitor_response_imoto2026.bngl) | **5.72 min** | 7.34 min | 14.2 min | too slow | too slow | did not converge |
| **BNGsim speedup** |  | **0.55×** [0.27×, 2.0×]<br><sub>faster on 3 of 10</sub> | **0.87×** [0.45×, 2.7×]<br><sub>faster on 3 of 10</sub> | **0.84×** [0.60×, 14×]<br><sub>faster on 3 of 9; 1 too slow</sub> | **10×** [6.9×, 26×]<br><sub>faster on 7 of 7; 3 too slow</sub> | **0.43×** [0.28×, 2.6×]<br><sub>faster on 1 of 8; 1 crash, 1 did not converge</sub> |

</details>

BioNetGen 2 (run_network) and BioNetGen 3 cannot keep a model loaded between runs: each of their runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.


### ode-sbml: ODE simulation of SBML models

This suite tests ODE simulation of published SBML models, read as they are. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ode-sbml/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI | BioNetGen 3 |
|---|--:|--:|--:|--:|--:|--:|
| [Yuraszeck 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000542/BIOMD0000000542_url.xml) | **2.80 ms** | 126 ms | 4.55 ms | 57.2 ms | 7.34 ms | 794 ms |
| [Pappalardo 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000666/BIOMD0000000666_url.xml) | 6.22 ms | 172 ms | **5.53 ms** | 48.2 ms | 11.2 ms | 947 ms |
| [Krohn 2011](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000618/BIOMD0000000618_url.xml) | **3.96 ms** | 102 ms | 7.00 ms | 53.5 ms | 8.08 ms | 368 ms |
| [Hat 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000943/Hat2016.xml) | 15.7 ms | – | **10.4 ms** | 103 ms | 18.3 ms | – |
| [Iwamoto 2011](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000939/Iwamoto2010.xml) | **6.29 ms** | 173 ms | 6.93 ms | 91.7 ms | 11.5 ms | 759 ms |
| [Gianì 2019](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000883/Giani2019.xml) | 9.68 ms | 223 ms | **7.69 ms** | 89.1 ms | 12.7 ms | 1.21 s |
| [Sass 2009](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000575/BIOMD0000000575_url.xml) | **2.20 ms** | 164 ms | 3.32 ms | 52.1 ms | 11.2 ms | 904 ms |
| [Nishio 2008](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000571/BIOMD0000000571_url.xml) | 8.61 ms | 194 ms | **7.19 ms** | 115 ms | 13.2 ms | 538 ms |
| [Verma 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000834/Verma2016.xml) | **9.21 ms** | 203 ms | 11.4 ms | 113 ms | 11.8 ms | 1.62 s |
| [Ouzounoglou 2014](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000559/BIOMD0000000559_url.xml) | **2.62 ms** | 157 ms | 5.56 ms | 105 ms | 24.3 ms | 113 ms |
| **BNGsim speedup** |  | **27×** [22×, 75×]<br><sub>faster on 9 of 9</sub> | **1.2×** [0.66×, 2.1×]<br><sub>faster on 6 of 10</sub> | **13×** [6.6×, 40×]<br><sub>faster on 10 of 10</sub> | **1.8×** [1.2×, 9.3×]<br><sub>faster on 10 of 10</sub> | **125×** [43×, 411×]<br><sub>faster on 9 of 9</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI | BioNetGen 3 |
|---|--:|--:|--:|--:|--:|--:|
| [Yuraszeck 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000542/BIOMD0000000542_url.xml) | 258 ms | **129 ms** | 130 ms | 396 ms | 30.1 s | 860 ms |
| [Pappalardo 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000666/BIOMD0000000666_url.xml) | 213 ms | 264 ms | **139 ms** | 304 ms | 27.9 s | 1.03 s |
| [Krohn 2011](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000618/BIOMD0000000618_url.xml) | 184 ms | 163 ms | **124 ms** | 334 ms | 32.2 s | 461 ms |
| [Hat 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000943/Hat2016.xml) | 2.09 s | – | **234 ms** | 541 ms | 30.8 s | – |
| [Iwamoto 2011](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000939/Iwamoto2010.xml) | 696 ms | **175 ms** | 258 ms | 572 ms | 29.8 s | 1.14 s |
| [Gianì 2019](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000883/Giani2019.xml) | 323 ms | 333 ms | **226 ms** | 537 ms | 31.4 s | 1.21 s |
| [Sass 2009](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000575/BIOMD0000000575_url.xml) | 434 ms | 250 ms | **227 ms** | 500 ms | 33.2 s | 905 ms |
| [Nishio 2008](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000571/BIOMD0000000571_url.xml) | 1.08 s | 379 ms | **215 ms** | 542 ms | 31.8 s | 535 ms |
| [Verma 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000834/Verma2016.xml) | 794 ms | **206 ms** | 215 ms | 564 ms | 35.7 s | 1.70 s |
| [Ouzounoglou 2014](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000559/BIOMD0000000559_url.xml) | 350 ms | **161 ms** | 304 ms | 691 ms | 31.9 s | 246 ms |
| **BNGsim speedup** |  | **0.50×** [0.25×, 1.2×]<br><sub>faster on 2 of 9</sub> | **0.51×** [0.11×, 0.87×]<br><sub>faster on 0 of 10</sub> | **1.3×** [0.26×, 2.0×]<br><sub>faster on 6 of 10</sub> | **83×** [15×, 175×]<br><sub>faster on 10 of 10</sub> | **2.1×** [0.50×, 4.8×]<br><sub>faster on 7 of 9</sub> |

</details>

BioNetGen 2 (run_network) and BioNetGen 3 cannot keep a model loaded between runs: each of their runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.


### ssa-sbml: exact stochastic simulation (SSA) of SBML models

This suite tests exact stochastic simulation (Gillespie's algorithm) of published SBML models, with amounts taken as molecule counts. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ssa-sbml/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI |
|---|--:|--:|--:|--:|
| [Evans 2008](https://raw.githubusercontent.com/sbmlteam/sbml-test-suite/473e119dd57226c3a7a729d598f9007f06f781c3/cases/stochastic/00035/00035-sbml-l3v2.xml) | 391 µs | 12.2 ms | **327 µs** | 394 µs |
| [Proctor 2012](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000462/BIOMD0000000462_url.xml) | 748 ms | – | **393 ms** | 1.19 s |
| [Elowitz 2000](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000012/BIOMD0000000012_url.xml) | 365 ms | – | 126 ms | **60.9 ms** |
| [Proctor 2017](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000862/Proctor2017_model0.xml) | 27.9 ms | – | 5.89 ms ✗ | **5.58 ms** |
| [Vilar 2002](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000035/BIOMD0000000035_url.xml) | **126 ms** | 337 ms | 276 ms | 218 ms |
| [Passos 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000287/BIOMD0000000287_url.xml) | 2.88 min | – | 1.21 min | **59.2 s** |
| [Besozzi 2012](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000478/BIOMD0000000478_url.xml) | 40.5 s | – | 30.9 s | **16.5 s** |
| [Proctor 2007 (proteasome)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000105/BIOMD0000000105_url.xml) | 126 ms | – | **60.1 ms** | 72.7 ms |
| [Proctor 2007 (telomere)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000087/BIOMD0000000087_url.xml) | 283 ms | – | 51.0 ms ✗ | 2.76 s ✗ |
| [Proctor 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000293/BIOMD0000000293_url.xml) | 40.8 s | – | 29.6 s | **9.98 s** |
| **BNGsim speedup** |  | **9.1×** [2.7×, 31×]<br><sub>faster on 2 of 2</sub> | **0.62×** [0.35×, 2.2×]<br><sub>faster on 1 of 8; 2 wrong answer</sub> | **0.41×** [0.17×, 1.7×]<br><sub>faster on 3 of 9; 1 wrong answer</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI |
|---|--:|--:|--:|--:|
| [Evans 2008](https://raw.githubusercontent.com/sbmlteam/sbml-test-suite/473e119dd57226c3a7a729d598f9007f06f781c3/cases/stochastic/00035/00035-sbml-l3v2.xml) | **52.7 ms** | 1.29 s | 63.3 ms | 74.5 ms |
| [Proctor 2012](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000462/BIOMD0000000462_url.xml) | 15.9 s | – | **7.82 s** | 23.9 s |
| [Elowitz 2000](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000012/BIOMD0000000012_url.xml) | 38.8 s | – | 12.8 s | **6.30 s** |
| [Proctor 2017](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000862/Proctor2017_model0.xml) | 4.35 s | – | 627 ms ✗ | **643 ms** |
| [Vilar 2002](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000035/BIOMD0000000035_url.xml) | **13.5 s** | 33.7 s | 28.2 s | 22.2 s |
| [Passos 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000287/BIOMD0000000287_url.xml) | 3.04 min | – | 1.21 min | **1.00 min** |
| [Besozzi 2012](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000478/BIOMD0000000478_url.xml) | 41.3 s | – | 31.0 s | **16.8 s** |
| [Proctor 2007 (proteasome)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000105/BIOMD0000000105_url.xml) | 13.1 s | – | **6.27 s** | 7.60 s |
| [Proctor 2007 (telomere)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000087/BIOMD0000000087_url.xml) | 6.30 s | – | 1.14 s ✗ | 53.6 s ✗ |
| [Proctor 2010](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000293/BIOMD0000000293_url.xml) | 44.0 s | – | 30.4 s | **10.8 s** |
| **BNGsim speedup** |  | **7.8×** [2.5×, 25×]<br><sub>faster on 2 of 2</sub> | **0.58×** [0.33×, 2.1×]<br><sub>faster on 2 of 8; 2 wrong answer</sub> | **0.41×** [0.15×, 1.7×]<br><sub>faster on 3 of 9; 1 wrong answer</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.


### ss-net: steady states of .net networks

This suite tests steady-state calculation for reaction networks (.net files) that BioNetGen generates from published BNGL models. Each model has two tests of the same BNGsim calculation. The amici-direct test adds AMICI's two Newton-solver modes to the reference simulators of the other test. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ss-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|--:|
| [Gardner 2000](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/genetic_switch_gardner2000/genetic_switch_gardner2000.bngl) | **157 ms** | 1.36 s | wrong answer | wrong answer | 283 ms |
| [Dreisigmeyer 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lac_operon_dreisigmeyer2008/lac_operon_dreisigmeyer2008.bngl) | 111 ms | 1.64 s | **79.0 ms** | 190 ms | 135 ms |
| [Hlavacek 2001](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/kinetic_proofreading_hlavacek2001/kinetic_proofreading_hlavacek2001.bngl) | 22.4 ms | 189 ms | **1.35 ms** | 26.7 ms | 23.3 ms |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | 24.3 ms | 119 ms | **2.00 ms** | 49.2 ms | 29.6 ms |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 102 ms | 463 ms | wrong answer | did not converge | **81.1 ms** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | 611 ms | 2.35 s | **258 ms** | did not converge | 317 ms |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_pp1.bngl) | **829 ms** | 2.38 s | wrong answer | 14.1 s | 1.18 s |
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | 663 ms | 3.96 s | wrong answer | did not converge | **424 ms** |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | 182 ms | 848 ms | **139 ms** | 5.90 min | wrong answer |
| [Barua 2013](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/beta_catenin_destruction_complex_barua2013/beta_catenin_destruction_complex_barua2013.bngl) | 5.53 s | 18.5 s | did not converge | did not converge | **1.69 s** |
| **BNGsim speedup** |  | **4.8×** [2.9×, 15×]<br><sub>faster on 10 of 10</sub> | **0.42×** [0.060×, 0.77×]<br><sub>faster on 0 of 5; 1 did not converge, 4 wrong answer</sub> | **2.0×** [1.2×, 1950×]<br><sub>faster on 5 of 5; 4 did not converge, 1 wrong answer</sub> | **1.0×** [0.30×, 1.8×]<br><sub>faster on 5 of 9; 1 wrong answer</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|--:|
| [Gardner 2000](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/genetic_switch_gardner2000/genetic_switch_gardner2000.bngl) | **1.28 s** | 2.10 s | wrong answer | wrong answer | 28.9 s |
| [Dreisigmeyer 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lac_operon_dreisigmeyer2008/lac_operon_dreisigmeyer2008.bngl) | 1.14 s | 2.27 s | **805 ms** | 891 ms | 28.4 s |
| [Hlavacek 2001](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/kinetic_proofreading_hlavacek2001/kinetic_proofreading_hlavacek2001.bngl) | 1.59 s | 1.40 s | 1.33 s | **1.32 s** | 28.1 s |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | 1.31 s | **1.07 s** | 1.08 s | 1.10 s | 27.9 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 2.19 s | **1.87 s** | wrong answer | did not converge | 30.5 s |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | 5.19 s | **4.13 s** | 6.99 s | did not converge | 39.0 s |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_pp1.bngl) | 1.64 min | **48.5 s** | wrong answer | 1.03 min | 1.83 min |
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **8.43 s** | 10.1 s | wrong answer | did not converge | 44.4 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | 9.36 s | **4.02 s** | 39.4 s | 6.36 min | wrong answer |
| [Barua 2013](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/beta_catenin_destruction_complex_barua2013/beta_catenin_destruction_complex_barua2013.bngl) | **40.9 s** | 42.3 s | did not converge | did not converge | 4.15 min |
| **BNGsim speedup** |  | **0.87×** [0.43×, 2.0×]<br><sub>faster on 4 of 10</sub> | **0.84×** [0.71×, 4.2×]<br><sub>faster on 2 of 5; 1 did not converge, 4 wrong answer</sub> | **0.83×** [0.63×, 41×]<br><sub>faster on 1 of 5; 4 did not converge, 1 wrong answer</sub> | **14×** [1.1×, 25×]<br><sub>faster on 9 of 9; 1 wrong answer</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.

AMICI is run in its default mode, which integrates to the steady state; its Newton-solver modes are on the suite's own page.


### ss-sbml: steady states of SBML models

This suite tests steady-state calculation for published SBML models, read as they are. Each model has two tests of the same BNGsim calculation. The amici-direct test adds AMICI's two Newton-solver modes to the reference simulators of the other test. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ss-sbml/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|--:|
| [Baker 2013](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000550/BIOMD0000000550_url.xml) | 26.5 ms | 265 ms | **16.9 ms** | 28.5 ms | 26.8 ms |
| [Tyson 2003 (negative feedback)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000309/BIOMD0000000309_url.xml) | 13.6 ms | 216 ms | 208 ms | 18.9 ms | **12.0 ms** |
| [Tyson 2003 (activation)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000311/BIOMD0000000311_url.xml) | 14.9 ms | 229 ms | 219 ms | 30.0 ms | **13.1 ms** |
| [Tyson 2003 (inhibition)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000310/BIOMD0000000310_url.xml) | 13.9 ms | 222 ms | 225 ms | 22.1 ms | **11.8 ms** |
| [Markevich 2004 (ordered)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000027/BIOMD0000000027_url.xml) | **19.6 ms** | 262 ms | 229 ms | 47.5 ms | 20.3 ms |
| [Markevich 2004 (two kinases)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000031/BIOMD0000000031_url.xml) | 17.9 ms | 264 ms | 232 ms | 40.6 ms | **17.5 ms** |
| [Chickarmane 2006](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000204/BIOMD0000000204_url.xml) | **24.3 ms** | 338 ms | 289 ms | 66.7 ms | 24.7 ms |
| [Markevich 2004 (random)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000028/BIOMD0000000028_url.xml) | 44.1 ms | 223 ms | 728 ms | 180 ms | **37.9 ms** |
| [Blasi 2016](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Blasi_CellSystems2016/model_Blasi_CellSystems2016.xml) | 1.71 ms | 31.8 ms | **390 µs** | 42.8 ms | 1.29 ms |
| [Ralser 2007](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000247/BIOMD0000000247_url.xml) | 132 ms | 1.06 s | 149 ms | 16.2 s | **71.2 ms** |
| **BNGsim speedup** |  | **14×** [5.0×, 19×]<br><sub>faster on 10 of 10</sub> | **12×** [0.23×, 16×]<br><sub>faster on 8 of 10</sub> | **2.3×** [1.1×, 123×]<br><sub>faster on 10 of 10</sub> | **0.88×** [0.54×, 1.0×]<br><sub>faster on 3 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|--:|
| [Baker 2013](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000550/BIOMD0000000550_url.xml) | **76.0 ms** | 260 ms | 82.1 ms | 79.3 ms | 24.3 s |
| [Tyson 2003 (negative feedback)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000309/BIOMD0000000309_url.xml) | **101 ms** | 288 ms | 598 ms | 103 ms | 31.1 s |
| [Tyson 2003 (activation)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000311/BIOMD0000000311_url.xml) | 107 ms | 152 ms | 385 ms | **102 ms** | 30.2 s |
| [Tyson 2003 (inhibition)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000310/BIOMD0000000310_url.xml) | **111 ms** | 195 ms | 595 ms | 114 ms | 30.2 s |
| [Markevich 2004 (ordered)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000027/BIOMD0000000027_url.xml) | 124 ms | 349 ms | 617 ms | **116 ms** | 31.7 s |
| [Markevich 2004 (two kinases)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000031/BIOMD0000000031_url.xml) | 117 ms | 360 ms | 611 ms | **106 ms** | 32.1 s |
| [Chickarmane 2006](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000204/BIOMD0000000204_url.xml) | **167 ms** | 355 ms | 741 ms | 173 ms | 32.7 s |
| [Markevich 2004 (random)](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000028/BIOMD0000000028_url.xml) | **127 ms** | 345 ms | 1.47 s | 314 ms | 25.9 s |
| [Blasi 2016](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Blasi_CellSystems2016/model_Blasi_CellSystems2016.xml) | 143 ms | **39.3 ms** | 179 ms | 189 ms | 27.9 s |
| [Ralser 2007](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000247/BIOMD0000000247_url.xml) | 609 ms | 1.06 s | **306 ms** | 16.3 s | 44.6 s |
| **BNGsim speedup** |  | **2.4×** [0.27×, 3.4×]<br><sub>faster on 9 of 10</sub> | **4.7×** [0.50×, 12×]<br><sub>faster on 9 of 10</sub> | **1.0×** [0.91×, 27×]<br><sub>faster on 7 of 10</sub> | **264×** [73×, 320×]<br><sub>faster on 10 of 10</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.

AMICI is run in its default mode, which integrates to the steady state; its Newton-solver modes are on the suite's own page.


### ssa-net: exact stochastic simulation (SSA) of .net networks

This suite tests exact stochastic simulation (Gillespie's algorithm) of reaction networks (.net files) that BioNetGen generates from published BNGL models. Full record: [bngsim-0.20.0-ffa0ddc5ec43](ssa-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI |
|---|--:|--:|--:|--:|
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl) | **401 µs** | 12.8 ms | 561 µs | 1.37 ms |
| [McKane 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/demographic_noise_predator_prey_cycles_mckane2005/demographic_noise_predator_prey_cycles_mckane2005.bngl) | **25.9 ms** | 117 ms | 42.4 ms | 50.9 ms |
| [Shahrezaei 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/three_stage_stochastic_gene_expression_shahrezaei2008/three_stage_stochastic_gene_expression_shahrezaei2008.bngl) | **440 µs** | 13.5 ms | 760 µs | 1.90 ms |
| [Hlavacek 2001](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/kinetic_proofreading_hlavacek2001/kinetic_proofreading_hlavacek2001.bngl) | **9.89 ms** | 55.7 ms | 21.7 ms | 19.8 ms |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl) | **126 ms** | 369 ms | 299 ms | 230 ms |
| [Munsky 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/two_state_gene_expression_noise_munsky2012/two_state_gene_expression_noise_munsky2012.bngl) | 1.32 ms | 10.2 ms | **1.07 ms** | 9.46 ms |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 49.1 s | 47.1 s | 2.73 min | **30.4 s** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | **3.56 s** | 6.01 s | 8.49 s | 5.83 s |
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **946 µs** | 17.3 ms | 6.96 ms | 135 ms |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | **2.25 s** | 7.00 s | 40.3 s | 28.5 s |
| **BNGsim speedup** |  | **5.0×** [0.96×, 32×]<br><sub>faster on 9 of 10</sub> | **2.3×** [0.81×, 18×]<br><sub>faster on 9 of 10</sub> | **2.6×** [0.62×, 142×]<br><sub>faster on 9 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim | BioNetGen 2 (run_network) | libRoadRunner | COPASI |
|---|--:|--:|--:|--:|
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl) | **686 ms** | 1.97 s | 696 ms | 780 ms |
| [McKane 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/demographic_noise_predator_prey_cycles_mckane2005/demographic_noise_predator_prey_cycles_mckane2005.bngl) | 1.21 s | 1.93 s | **1.03 s** | 1.15 s |
| [Shahrezaei 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/three_stage_stochastic_gene_expression_shahrezaei2008/three_stage_stochastic_gene_expression_shahrezaei2008.bngl) | 1.12 s | 2.19 s | **935 ms** | 1.05 s |
| [Hlavacek 2001](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/kinetic_proofreading_hlavacek2001/kinetic_proofreading_hlavacek2001.bngl) | **2.77 s** | 7.13 s | 3.27 s | 3.10 s |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl) | **2.94 s** | 4.71 s | 3.98 s | 3.33 s |
| [Munsky 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/two_state_gene_expression_noise_munsky2012/two_state_gene_expression_noise_munsky2012.bngl) | 927 ms | 2.60 s | **920 ms** | 2.24 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 51.4 s | 48.5 s | 2.76 min | **32.5 s** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | **16.4 s** | 20.6 s | 26.2 s | 21.2 s |
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **6.67 s** | 7.95 s | 7.25 s | 20.3 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 14.0 s | **12.9 s** | 1.03 min | 47.7 s |
| **BNGsim speedup** |  | **1.6×** [0.92×, 2.9×]<br><sub>faster on 8 of 10</sub> | **1.1×** [0.83×, 4.4×]<br><sub>faster on 7 of 10</sub> | **1.1×** [0.63×, 3.4×]<br><sub>faster on 7 of 10</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.


### psa-net: partial-scaling stochastic simulation (PSA) of .net networks

This suite tests partial scaling (PSA), an approximate stochastic method, on reaction networks (.net files) that BioNetGen generates from published BNGL models. Full record: [bngsim-0.20.0-ffa0ddc5ec43](psa-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim | BioNetGen 2 (run_network) |
|---|--:|--:|
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 10 | **2.84 ms** | 16.4 ms |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 30 | **2.91 ms** | 17.1 ms |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 100 | **3.28 ms** | 17.3 ms |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 300 | **3.68 ms** | 17.3 ms |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 1000 | **3.96 ms** | 18.1 ms |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 10 | 5.48 s | **5.14 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 30 | 5.58 s | **4.93 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 100 | 5.68 s | **4.86 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 300 | 5.46 s | **5.00 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 1000 | 5.48 s | **4.84 s** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 10 | **290 ms** | 303 ms |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 30 | 396 ms | **377 ms** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 100 | 425 ms | **400 ms** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 300 | **431 ms** | 438 ms |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 1000 | 468 ms | **458 ms** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 10 | 6.28 s | **5.01 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 30 | 7.46 s | **6.93 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 100 | 9.84 s | **8.78 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 300 | 14.2 s | **14.1 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 1000 | **30.0 s** | 32.1 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 10 | **1.14 s** | 1.25 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 30 | **2.11 s** | 2.20 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 100 | **4.88 s** | 4.94 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 300 | **8.90 s** | 9.58 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 1000 | 26.4 s | **24.4 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 10 | **720 ms** | 1.26 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 30 | **1.38 s** | 1.89 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 100 | **1.39 s** | 1.90 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 300 | **1.37 s** | 1.90 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 1000 | **1.38 s** | 1.91 s |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 10 | 38.0 s | **26.0 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 30 | 51.0 s | **31.3 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 100 | 53.4 s | **32.9 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 300 | 1.00 min | **37.1 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 1000 | 1.26 min | **47.5 s** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 10 | 1.06 s | **514 ms** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 30 | 1.30 s | **700 ms** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 100 | 1.13 s | **812 ms** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 300 | 937 ms | **825 ms** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 1000 | **1.24 s** | 1.40 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 10 | **6.43 s** | 8.09 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 30 | **6.06 s** | 8.03 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 100 | **6.07 s** | 8.14 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 300 | **6.22 s** | 8.04 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 1000 | **6.22 s** | 8.17 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 10 | **9.32 s** | 11.2 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 30 | 17.9 s | **16.9 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 100 | 34.5 s | **26.5 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 300 | 59.9 s | **40.5 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 1000 | 1.73 min | **1.09 min** |
| **BNGsim speedup** |  | **0.99×** [0.49×, 5.9×]<br><sub>faster on 24 of 50</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim | BioNetGen 2 (run_network) |
|---|--:|--:|
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 10 | **960 ms** | 2.38 s |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 30 | **966 ms** | 2.33 s |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 100 | **1.01 s** | 2.46 s |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 300 | **958 ms** | 2.44 s |
| [Lin 2016](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/bursty_autoregulated_gene_expression_lin2016/bursty_autoregulated_gene_expression_lin2016.bngl), N_c = 1000 | **949 ms** | 2.47 s |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 10 | 6.32 s | **5.82 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 30 | 6.29 s | **5.65 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 100 | 6.29 s | **5.62 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 300 | 6.11 s | **5.93 s** |
| [Samoilov 2005](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_induced_bistable_futile_cycle_samoilov2005/noise_induced_bistable_futile_cycle_samoilov2005_unordered_pair.bngl), N_c = 1000 | 6.13 s | **5.48 s** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 10 | **2.12 s** | 2.18 s |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 30 | **2.62 s** | 2.62 s |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 100 | 2.73 s | **2.66 s** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 300 | 2.88 s | **2.83 s** |
| [Vilar 2002](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/noise_resistant_circadian_oscillator_vilar2002/noise_resistant_circadian_oscillator_vilar2002.bngl), N_c = 1000 | 2.98 s | **2.96 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 10 | 7.53 s | **6.39 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 30 | 8.86 s | **8.15 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 100 | 11.3 s | **10.1 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 300 | 15.5 s | **15.5 s** |
| [Kochanczyk 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_relaxation_oscillations_kochanczyk2017/mapk_relaxation_oscillations_kochanczyk2017.bngl), N_c = 1000 | **31.4 s** | 33.2 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 10 | **2.26 s** | 2.44 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 30 | **3.23 s** | 3.29 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 100 | 6.05 s | **6.05 s** |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 300 | **10.2 s** | 10.7 s |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl), N_c = 1000 | 27.4 s | **25.6 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 10 | **8.52 s** | 13.8 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 30 | **15.5 s** | 20.3 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 100 | **16.0 s** | 20.1 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 300 | **15.4 s** | 20.1 s |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl), N_c = 1000 | **15.4 s** | 20.1 s |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 10 | 44.1 s | **27.9 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 30 | 55.2 s | **33.6 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 100 | 58.5 s | **35.1 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 300 | 1.05 min | **39.0 s** |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl), N_c = 1000 | 1.30 min | **49.6 s** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 10 | 1.65 min | **1.63 min** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 30 | 1.66 min | **1.64 min** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 100 | 1.65 min | **1.64 min** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 300 | 1.65 min | **1.64 min** |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007_benchmark.bngl), N_c = 1000 | **1.65 min** | 1.66 min |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 10 | **12.3 s** | 14.2 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 30 | **12.1 s** | 14.0 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 100 | **12.1 s** | 14.0 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 300 | **12.2 s** | 14.0 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl), N_c = 1000 | **12.2 s** | 14.2 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 10 | **17.9 s** | 19.4 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 30 | 26.8 s | **25.1 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 100 | 44.2 s | **35.9 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 300 | 1.15 min | **49.1 s** |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl), N_c = 1000 | 1.86 min | **1.22 min** |
| **BNGsim speedup** |  | **1.0×** [0.60×, 2.6×]<br><sub>faster on 23 of 50</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.

Each line is one model at one population level N_c, both simulators running PSA at that level; a time is compared only where the two simulators' answers agreed.


### sens-net: forward sensitivities of .net networks

This suite tests forward sensitivity analysis of reaction networks (.net files) that BioNetGen generates from published BNGL models. This method computes the derivatives of a model's solution with respect to its parameters by solving extra equations along with the model. Sensitivities are computed for every independent parameter (auto) and, where the original study fitted fewer than 10 parameters, separately for those (fitted). Full record: [bngsim-0.20.0-ffa0ddc5ec43](sens-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | BioNetGen 2 (run_network) | COPASI | AMICI |
|---|--:|--:|--:|--:|
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | **15.5 ms** | 277 ms | wrong answer | 31.3 ms |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **10.5 ms** | 235 ms | crash | 28.0 ms |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **5.56 ms** | 147 ms | wrong answer | 19.8 ms |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **53.1 ms** | 1.18 s | – | 112 ms |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **21.7 ms** | 315 ms | – | 63.3 ms |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **185 ms** | 3.59 s | too slow | 646 ms |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **56.8 ms** | 884 ms | wrong answer | 271 ms |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133_bmra_exact/cstar_skmel133_bmra_exact.bngl) | **372 ms** | 8.80 s | – | 576 ms |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | **92.7 ms** | 3.74 s | too slow | 225 ms |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | **2.85 s** | 38.7 s | – | 3.35 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | **312 ms** | 3.53 s | – | 635 ms |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | **5.56 s** | 1.52 min | – | 6.71 s |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | **619 ms** | 7.99 s | – | 1.32 s |
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024_fitted.bngl) | **8.72 s** | 1.90 min | too slow | did not converge |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | **6.00 s** | 2.81 min | too slow | 19.5 s |
| **BNGsim speedup** |  | **18×** [11×, 40×]<br><sub>faster on 15 of 15; time estimated from plain runs</sub> | no time to compare<br><sub>4 too slow, 1 crash, 3 wrong answer</sub> | **2.3×** [1.2×, 4.8×]<br><sub>faster on 14 of 14; 1 did not converge</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | BioNetGen 2 (run_network) | COPASI | AMICI |
|---|--:|--:|--:|--:|
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | 2.71 s | **1.11 s** | wrong answer | 32.1 s |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | 4.26 s | **1.47 s** | crash | 30.1 s |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | 3.99 s | **1.31 s** | wrong answer | 29.7 s |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | 3.68 s | **3.04 s** | – | 30.7 s |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | 3.80 s | **1.65 s** | – | 30.6 s |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | 15.3 s | **5.80 s** | too slow | 48.3 s |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | 15.1 s | **2.76 s** | wrong answer | 47.5 s |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133_bmra_exact/cstar_skmel133_bmra_exact.bngl) | **7.92 s** | 10.6 s | – | 51.3 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | 15.6 s | **7.24 s** | too slow | 57.0 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | **19.5 s** | 41.1 s | – | 54.2 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | 15.7 s | **5.67 s** | – | 50.1 s |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | **19.8 s** | 1.61 min | – | 1.19 min |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | 15.1 s | **10.9 s** | – | 1.21 min |
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024_fitted.bngl) | **15.9 s** | 1.90 min | too slow | did not converge |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | **52.2 s** | 2.95 min | too slow | 5.35 min |
| **BNGsim speedup** |  | **0.46×** [0.18×, 7.2×]<br><sub>faster on 5 of 15; time estimated from plain runs</sub> | no time to compare<br><sub>4 too slow, 1 crash, 3 wrong answer</sub> | **5.4×** [2.8×, 12×]<br><sub>faster on 14 of 14; 1 did not converge</sub> |

</details>

BioNetGen 2 (run_network) cannot keep a model loaded between runs: each of its runs starts the program again or reads the model file again, as its users run it, and its repeat-run time includes that.

BioNetGen 2 (run_network) has no forward sensitivities of its own here, so its time is that of central finite differences: 2N of its plain runs for N parameters, which is how its users get the same derivatives.


### sens-net: gradient of a log-likelihood, .net networks

This suite tests forward sensitivity analysis of reaction networks (.net files) that BioNetGen generates from published BNGL models. This method computes the derivatives of a model's solution with respect to its parameters by solving extra equations along with the model. Sensitivities are computed for every independent parameter (auto) and, where the original study fitted fewer than 10 parameters, separately for those (fitted). Full record: [bngsim-0.20.0-ffa0ddc5ec43](sens-net/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | AMICI |
|---|--:|--:|
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | **15.6 ms** | 37.8 ms |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **10.4 ms** | 58.7 ms |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **5.68 ms** | 62.7 ms |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **53.1 ms** | 73.5 ms |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **22.9 ms** | 105 ms |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **187 ms** | 1.04 s |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **57.4 ms** | 1.04 s |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133_bmra_exact/cstar_skmel133_bmra_exact.bngl) | **376 ms** | 1.69 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | **93.8 ms** | 2.11 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | – | crash |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | – | crash |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | – | crash |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | – | crash |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | 6.04 s | **6.01 s** |
| **BNGsim speedup** |  | **5.0×** [1.0×, 22×]<br><sub>faster on 9 of 10; times not checked for correctness</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | AMICI |
|---|--:|--:|
| [Jaruszewicz-Blonska 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Jaruszewicz-Blonska-2023/reduced_onoff/reduced_onoff.bngl) | **2.70 s** | 32.2 s |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **4.16 s** | 30.2 s |
| [Erickson 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/igf1r_ligand_binding_erickson2019/igf1r_ligand_binding_erickson2019.bngl) | **3.88 s** | 29.8 s |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **3.75 s** | 30.7 s |
| [Kirsch 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Kirsch-2020/p38atf2_binding/p38atf2_binding.bngl) | **3.81 s** | 30.6 s |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **15.3 s** | 48.6 s |
| [Salazar-Cavazos 2020](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/multisite_egfr_phosphorylation_salazarcavazos2020/multisite_egfr_phosphorylation_salazarcavazos2020.bngl) | **15.0 s** | 48.3 s |
| [Rukhlenko 2022 (SKMEL-133)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_skmel133_bmra_exact/cstar_skmel133_bmra_exact.bngl) | **7.90 s** | 52.4 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | **15.6 s** | 58.7 s |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | – | crash |
| [Rukhlenko 2022 (TrkA)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trka/cstar_trka.bngl) | – | crash |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | – | crash |
| [Rukhlenko 2022 (TrkB)](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/pybnf-jobs/Rukhlenko-2022/cstar_trkb/cstar_trkb.bngl) | – | crash |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | **52.4 s** | 5.12 min |
| **BNGsim speedup** |  | **6.9×** [3.2×, 12×]<br><sub>faster on 10 of 10; times not checked for correctness</sub> |

</details>

AMICI computes the gradient by its adjoint method; BNGsim computes it from its forward sensitivities.


### ode-antimony: ODE simulation of Antimony models

This suite tests ODE simulation of Antimony files converted from ode-net and ode-sbml models. Each model has two tests: BNGsim on the Antimony file against BNGsim on the original file (self-consistency), and BNGsim against the reference simulators (with references). Full record: [bngsim-0.20.0-ffa0ddc5ec43](ode-antimony/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024.bngl) | 5.71 ms | **4.82 ms** | 52.7 ms | 10.2 ms |
| [Pappalardo 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000666/BIOMD0000000666_url.xml) | 6.02 ms | **5.65 ms** | crash | 11.7 ms |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | **7.99 ms** | 11.7 ms | 290 ms | 21.9 ms |
| [Hat 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000943/Hat2016.xml) | 14.4 ms | **10.4 ms** | 106 ms | 18.8 ms |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | **9.16 ms** | 15.8 ms | 566 ms | 14.3 ms |
| [Gianì 2019](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000883/Giani2019.xml) | 9.89 ms | **7.67 ms** | 88.1 ms | 11.8 ms |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | **259 ms** | 634 ms | 3.92 s | 1.31 s |
| [Nishio 2008](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000571/BIOMD0000000571_url.xml) | 8.60 ms | **7.24 ms** | 112 ms | 12.9 ms |
| [Fröhlich 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_adaptive_resistance_frohlich2023/mapk_adaptive_resistance_frohlich2023_preeq.bngl) | **1.74 s** | 24.4 s | too slow | too slow |
| [Ouzounoglou 2014](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000559/BIOMD0000000559_url.xml) | **2.58 ms** | 5.56 ms | 105 ms | 22.7 ms |
| **BNGsim speedup** |  | **1.2×** [0.72×, 14×]<br><sub>faster on 5 of 10</sub> | **14×** [7.3×, 62×]<br><sub>faster on 8 of 8; 1 too slow, 1 crash</sub> | **1.8×** [1.2×, 8.8×]<br><sub>faster on 9 of 9; 1 too slow</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | libRoadRunner | COPASI | AMICI |
|---|--:|--:|--:|--:|
| [Lang 2024](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/cell_cycle_oscillator_lang2024/cell_cycle_oscillator_lang2024.bngl) | 1.22 s | **849 ms** | 1.03 s | 28.2 s |
| [Pappalardo 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000666/BIOMD0000000666_url.xml) | 923 ms | **285 ms** | crash | 28.7 s |
| [Kocieniewski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/scaffolded_mapk_cascade_kocieniewski2012/scaffolded_mapk_cascade_kocieniewski2012.bngl) | 5.56 s | **3.19 s** | 3.68 s | 40.0 s |
| [Hat 2016](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000943/Hat2016.xml) | 1.74 s | **365 ms** | 746 ms | 32.0 s |
| [Barua 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/shp2_regulation_and_function_barua2007/shp2_regulation_and_function_barua2007.bngl) | 10.9 s | **5.89 s** | 6.66 s | 1.05 min |
| [Gianì 2019](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000883/Giani2019.xml) | 1.56 s | **483 ms** | 776 ms | 31.7 s |
| [Blinov 2006](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/combinatorial_egfr_signaling_blinov2006/combinatorial_egfr_signaling_blinov2006.bngl) | 38.2 s | **32.3 s** | 33.7 s | 4.87 min |
| [Nishio 2008](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000571/BIOMD0000000571_url.xml) | 2.40 s | **443 ms** | 719 ms | 33.5 s |
| [Fröhlich 2023](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/mapk_adaptive_resistance_frohlich2023/mapk_adaptive_resistance_frohlich2023_preeq.bngl) | **3.99 min** | 7.45 min | too slow | too slow |
| [Ouzounoglou 2014](https://raw.githubusercontent.com/sys-bio/temp-biomodels/6a09daf46af1bb89e4857436b623a7b8720863ad/final/BIOMD0000000559/BIOMD0000000559_url.xml) | 1.54 s | **530 ms** | 850 ms | 32.3 s |
| **BNGsim speedup** |  | **0.43×** [0.18×, 1.9×]<br><sub>faster on 1 of 10</sub> | **0.58×** [0.30×, 0.88×]<br><sub>faster on 0 of 8; 1 too slow, 1 crash</sub> | **18×** [5.8×, 31×]<br><sub>faster on 9 of 9; 1 too slow</sub> |

</details>


### sens-sbml: forward sensitivities of SBML models

This suite tests forward sensitivity analysis of SBML models from the PEtab benchmark collection. Full record: [bngsim-0.20.0-ffa0ddc5ec43](sens-sbml/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per run:

| model | BNGsim | libRoadRunner | AMICI |
|---|--:|--:|--:|
| [Armistead 2024](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Armistead_CellDeathDis2024/model_Armistead_CellDeathDis2024.xml) | **7.29 ms** | 27.9 ms | 17.1 ms |
| [Boehm 2014](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Boehm_JProteomeRes2014/model_Boehm_JProteomeRes2014.xml) | **6.14 ms** | 12.7 ms | 15.3 ms |
| [Sneyd 2002](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Sneyd_PNAS2002/model_Sneyd_PNAS2002.xml) | **46.1 ms** | 131 ms | 81.0 ms |
| [Fujita 2010](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Fujita_SciSignal2010/model_Fujita_SciSignal2010.xml) | **69.9 ms** | 155 ms | 159 ms |
| [Raia 2011](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Raia_CancerResearch2011/model_Raia_CancerResearch2011.xml) | **58.5 ms** | 148 ms | 130 ms |
| [Giordano 2020](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Giordano_Nature2020/model_Giordano_Nature2020.xml) | 35.3 ms | 133 ms | **30.9 ms** |
| [Zheng 2012](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Zheng_PNAS2012/model_Zheng_PNAS2012.xml) | **57.0 ms** | 161 ms | 67.7 ms |
| [Bachmann 2011](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Bachmann_MSB2011/model_Bachmann_MSB2011.xml) | **1.08 s** | 1.70 s | 1.26 s |
| [Smith 2013](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Smith_BMCSystBiol2013/model_Smith_BMCSystBiol2013.xml) | 14.1 s | 11.3 s | **6.77 s** |
| [Lucarelli 2018](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Lucarelli_CellSystems2018/model_Lucarelli_CellSystems2018.xml) | **1.11 s** | 3.09 s | 1.70 s |
| **BNGsim speedup** |  | **2.7×** [0.80×, 3.8×]<br><sub>faster on 9 of 10; time estimated from plain runs</sub> | **1.6×** [0.48×, 2.5×]<br><sub>faster on 8 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one run</summary>

| model | BNGsim | libRoadRunner | AMICI |
|---|--:|--:|--:|
| [Armistead 2024](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Armistead_CellDeathDis2024/model_Armistead_CellDeathDis2024.xml) | 721 ms | **112 ms** | 29.6 s |
| [Boehm 2014](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Boehm_JProteomeRes2014/model_Boehm_JProteomeRes2014.xml) | 803 ms | **79.4 ms** | 30.6 s |
| [Sneyd 2002](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Sneyd_PNAS2002/model_Sneyd_PNAS2002.xml) | 1.93 s | **409 ms** | 30.0 s |
| [Fujita 2010](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Fujita_SciSignal2010/model_Fujita_SciSignal2010.xml) | 847 ms | **487 ms** | 34.3 s |
| [Raia 2011](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Raia_CancerResearch2011/model_Raia_CancerResearch2011.xml) | 858 ms | **409 ms** | 30.7 s |
| [Giordano 2020](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Giordano_Nature2020/model_Giordano_Nature2020.xml) | 2.62 s | **295 ms** | 33.8 s |
| [Zheng 2012](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Zheng_PNAS2012/model_Zheng_PNAS2012.xml) | 2.24 s | **349 ms** | 32.6 s |
| [Bachmann 2011](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Bachmann_MSB2011/model_Bachmann_MSB2011.xml) | 3.23 s | **2.33 s** | 37.6 s |
| [Smith 2013](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Smith_BMCSystBiol2013/model_Smith_BMCSystBiol2013.xml) | 28.0 s | **11.5 s** | 53.6 s |
| [Lucarelli 2018](https://raw.githubusercontent.com/Benchmarking-Initiative/Benchmark-Models-PEtab/4d2085084b289f6215a95475b1ee639fd7d42283/Benchmark-Models/Lucarelli_CellSystems2018/model_Lucarelli_CellSystems2018.xml) | **3.27 s** | 5.03 s | 46.4 s |
| **BNGsim speedup** |  | **0.30×** [0.099×, 1.5×]<br><sub>faster on 1 of 10; time estimated from plain runs</sub> | **15×** [1.9×, 41×]<br><sub>faster on 10 of 10</sub> |

</details>

libRoadRunner has no forward sensitivities of its own here, so its time is that of central finite differences: 2N of its plain runs for N parameters, which is how its users get the same derivatives.


### nf-xml-aggregation: network-free simulation of aggregation models (RuleMonkey in BNGsim)

This suite tests network-free simulation of multivalent aggregation models, read from the BioNetGen XML files generated from published BNGL models. Network-free simulation applies the rules of a model directly, without generating its reaction network. Each model is tested with both of BNGsim's network-free methods: nf_reject, which uses the NFsim code built into BNGsim, and nf_exact, which uses the built-in RuleMonkey code. Full record: [bngsim-0.20.0-ffa0ddc5ec43](nf-xml-aggregation/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim (RuleMonkey) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Goldstein 1980](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_heterogeneity_goldstein1980/blbr_heterogeneity_goldstein1980.bngl) | **275 ms** | 633 ms |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | 14.1 s | **7.91 s** |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | 1.28 s | **915 ms** |
| [Macken 1982](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_solution_macken1982/tlbr_solution_macken1982.bngl) | **89.7 ms** | 395 ms |
| [Yang 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_yang2008/tlbr_yang2008.bngl) | **136 ms** | 467 ms |
| [Dembo 1978](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_dembo1978/blbr_dembo1978.bngl) | **2.00 s** | 2.78 s |
| [Posner 1995](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_rings_posner1995/blbr_rings_posner1995.bngl) | **5.64 s** | 6.38 s |
| [Monine 2010](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_steric_monine2010/tlbr_steric_monine2010.bngl) | **995 ms** | 3.47 s |
| [Posner 2004](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_cooperativity_posner2004/blbr_cooperativity_posner2004.bngl) | **973 ms** | 1.07 s |
| [Mitra 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/egfr_oligomerization_mitra2019/egfr_oligomerization_mitra2019.bngl) | 45.6 s | **28.5 s** |
| **BNGsim speedup** |  | **1.3×** [0.56×, 4.4×]<br><sub>faster on 7 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim (RuleMonkey) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Goldstein 1980](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_heterogeneity_goldstein1980/blbr_heterogeneity_goldstein1980.bngl) | **6.40 s** | 10.2 s |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | 28.7 s | **15.8 s** |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | 28.6 s | **18.0 s** |
| [Macken 1982](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_solution_macken1982/tlbr_solution_macken1982.bngl) | **2.87 s** | 7.72 s |
| [Yang 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_yang2008/tlbr_yang2008.bngl) | **3.58 s** | 9.31 s |
| [Dembo 1978](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_dembo1978/blbr_dembo1978.bngl) | **21.1 s** | 27.9 s |
| [Posner 1995](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_rings_posner1995/blbr_rings_posner1995.bngl) | **29.0 s** | 31.7 s |
| [Monine 2010](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_steric_monine2010/tlbr_steric_monine2010.bngl) | **11.5 s** | 35.2 s |
| [Posner 2004](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_cooperativity_posner2004/blbr_cooperativity_posner2004.bngl) | 21.0 s | **20.7 s** |
| [Mitra 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/egfr_oligomerization_mitra2019/egfr_oligomerization_mitra2019.bngl) | 1.60 min | **56.0 s** |
| **BNGsim speedup** |  | **1.2×** [0.55×, 3.1×]<br><sub>faster on 6 of 10</sub> |

</details>

BioNetGen 2 (NFsim) is the standalone NFsim program, run the way its users run it: BNG2.pl starts it as a new process for each trajectory, so its time includes that start-up. BNGsim's two methods run in the same process throughout.


### nf-xml-aggregation: network-free simulation of aggregation models (NFsim built into BNGsim)

This suite tests network-free simulation of multivalent aggregation models, read from the BioNetGen XML files generated from published BNGL models. Network-free simulation applies the rules of a model directly, without generating its reaction network. Each model is tested with both of BNGsim's network-free methods: nf_reject, which uses the NFsim code built into BNGsim, and nf_exact, which uses the built-in RuleMonkey code. Full record: [bngsim-0.20.0-ffa0ddc5ec43](nf-xml-aggregation/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim (NFsim) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Goldstein 1980](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_heterogeneity_goldstein1980/blbr_heterogeneity_goldstein1980.bngl) | **273 ms** | 511 ms |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | 8.56 s | **7.84 s** |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | **757 ms** | 916 ms |
| [Macken 1982](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_solution_macken1982/tlbr_solution_macken1982.bngl) | **121 ms** | 393 ms |
| [Yang 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_yang2008/tlbr_yang2008.bngl) | **214 ms** | 473 ms |
| [Dembo 1978](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_dembo1978/blbr_dembo1978.bngl) | 2.96 s | **2.78 s** |
| [Posner 1995](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_rings_posner1995/blbr_rings_posner1995.bngl) | 7.75 s | **6.32 s** |
| [Monine 2010](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_steric_monine2010/tlbr_steric_monine2010.bngl) | 3.84 s | **3.41 s** |
| [Posner 2004](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_cooperativity_posner2004/blbr_cooperativity_posner2004.bngl) | **933 ms** | 1.04 s |
| [Mitra 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/egfr_oligomerization_mitra2019/egfr_oligomerization_mitra2019.bngl) | 36.9 s | **28.4 s** |
| **BNGsim speedup** |  | **1.0×** [0.77×, 3.3×]<br><sub>faster on 5 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim (NFsim) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Goldstein 1980](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_heterogeneity_goldstein1980/blbr_heterogeneity_goldstein1980.bngl) | **6.41 s** | 10.1 s |
| [Rubenstein 2007](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/prion_nucleated_polymerization_rubenstein2007/prion_nucleated_polymerization_rubenstein2007.bngl) | 19.7 s | **15.7 s** |
| [McMillan 2021](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tnf_tnfr1_sequential_binding_mcmillan2021/tnf_tnfr1_sequential_binding_mcmillan2021.bngl) | **16.7 s** | 20.0 s |
| [Macken 1982](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_solution_macken1982/tlbr_solution_macken1982.bngl) | **3.28 s** | 7.72 s |
| [Yang 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_yang2008/tlbr_yang2008.bngl) | **5.23 s** | 13.2 s |
| [Dembo 1978](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_dembo1978/blbr_dembo1978.bngl) | 30.3 s | **28.6 s** |
| [Posner 1995](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_rings_posner1995/blbr_rings_posner1995.bngl) | 42.0 s | **31.4 s** |
| [Monine 2010](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tlbr_steric_monine2010/tlbr_steric_monine2010.bngl) | 41.9 s | **34.3 s** |
| [Posner 2004](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/blbr_cooperativity_posner2004/blbr_cooperativity_posner2004.bngl) | **20.1 s** | 20.8 s |
| [Mitra 2019](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/egfr_oligomerization_mitra2019/egfr_oligomerization_mitra2019.bngl) | 1.31 min | **57.9 s** |
| **BNGsim speedup** |  | **0.99×** [0.74×, 2.5×]<br><sub>faster on 5 of 10</sub> |

</details>

BioNetGen 2 (NFsim) is the standalone NFsim program, run the way its users run it: BNG2.pl starts it as a new process for each trajectory, so its time includes that start-up. BNGsim's two methods run in the same process throughout.


### nf-xml-signaling: network-free simulation of signaling models (RuleMonkey in BNGsim)

This suite tests network-free simulation of signaling and gene circuit models, read from the BioNetGen XML files generated from published BNGL models. Each model is tested with both of BNGsim's network-free methods: nf_reject, which uses the NFsim code built into BNGsim, and nf_exact, which uses the built-in RuleMonkey code. Full record: [bngsim-0.20.0-ffa0ddc5ec43](nf-xml-signaling/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim (RuleMonkey) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **28.4 ms** | 535 ms |
| [Cortes 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lambda_switch_cortes2017/lambda_switch_cortes2017_pergenome.bngl) | 1.01 s | **876 ms** |
| [Arkin 1998](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e511c4acb367898758dc7794ed89157428d73cb9/models/lambda_switch_arkin1998/lambda_switch_arkin1998_fullcircuit_exact.bngl) | 3.78 s | **3.20 s** |
| [Dolan 2015](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/dc5c8a028485c8fcd206d26a667f166a40cccd92/models/p53_nhej_dolan2015/p53_nhej_dolan2015.bngl) | **12.9 s** | 29.9 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 19.5 s | **10.0 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl) | **818 ms** | 1.11 s |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_nfsim.bngl) | **96.0 ms** | 427 ms |
| [Chylek 2014](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_chylek2014/tcr_signaling_chylek2014.bngl) | 24.2 s | **15.3 s** |
| [Creamer 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/erbb_receptor_signaling_creamer2012/erbb_receptor_signaling_creamer2012.bngl) | 30.8 s | **18.2 s** |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 1.05 min | **32.5 s** |
| **BNGsim speedup** |  | **0.85×** [0.51×, 19×]<br><sub>faster on 4 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim (RuleMonkey) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **3.72 s** | 59.7 s |
| [Cortes 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lambda_switch_cortes2017/lambda_switch_cortes2017_pergenome.bngl) | 22.0 s | **17.6 s** |
| [Arkin 1998](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e511c4acb367898758dc7794ed89157428d73cb9/models/lambda_switch_arkin1998/lambda_switch_arkin1998_fullcircuit_exact.bngl) | 13.1 s | **9.63 s** |
| [Dolan 2015](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/dc5c8a028485c8fcd206d26a667f166a40cccd92/models/p53_nhej_dolan2015/p53_nhej_dolan2015.bngl) | **20.6 s** | 29.9 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 20.1 s | **9.94 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl) | **5.59 s** | 5.63 s |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_nfsim.bngl) | **3.43 s** | 8.69 s |
| [Chylek 2014](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_chylek2014/tcr_signaling_chylek2014.bngl) | 25.8 s | **15.2 s** |
| [Creamer 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/erbb_receptor_signaling_creamer2012/erbb_receptor_signaling_creamer2012.bngl) | 35.0 s | **18.1 s** |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 1.13 min | **33.0 s** |
| **BNGsim speedup** |  | **0.77×** [0.49×, 16×]<br><sub>faster on 4 of 10</sub> |

</details>

BioNetGen 2 (NFsim) is the standalone NFsim program, run the way its users run it: BNG2.pl starts it as a new process for each trajectory, so its time includes that start-up. BNGsim's two methods run in the same process throughout.


### nf-xml-signaling: network-free simulation of signaling models (NFsim built into BNGsim)

This suite tests network-free simulation of signaling and gene circuit models, read from the BioNetGen XML files generated from published BNGL models. Each model is tested with both of BNGsim's network-free methods: nf_reject, which uses the NFsim code built into BNGsim, and nf_exact, which uses the built-in RuleMonkey code. Full record: [bngsim-0.20.0-ffa0ddc5ec43](nf-xml-signaling/bngsim-0.20.0-ffa0ddc5ec43/README.md).

**Repeat runs** (the model already loaded and, where the simulator compiles it, compiled), per trajectory:

| model | BNGsim (NFsim) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **75.2 ms** | 481 ms |
| [Cortes 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lambda_switch_cortes2017/lambda_switch_cortes2017_pergenome.bngl) | **796 ms** | 883 ms |
| [Arkin 1998](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e511c4acb367898758dc7794ed89157428d73cb9/models/lambda_switch_arkin1998/lambda_switch_arkin1998_fullcircuit_exact.bngl) | **3.14 s** | 3.21 s |
| [Dolan 2015](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/dc5c8a028485c8fcd206d26a667f166a40cccd92/models/p53_nhej_dolan2015/p53_nhej_dolan2015.bngl) | **2.44 s** | 30.0 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 13.7 s | **10.1 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl) | **646 ms** | 1.11 s |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_nfsim.bngl) | **169 ms** | 430 ms |
| [Chylek 2014](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_chylek2014/tcr_signaling_chylek2014.bngl) | 19.6 s | **15.1 s** |
| [Creamer 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/erbb_receptor_signaling_creamer2012/erbb_receptor_signaling_creamer2012.bngl) | 18.4 s | **18.1 s** |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 42.6 s | **32.8 s** |
| **BNGsim speedup** |  | **1.1×** [0.73×, 12×]<br><sub>faster on 6 of 10</sub> |

<details>
<summary>One run from scratch (load the model, compile it where the simulator does, and run it once), for one ensemble of trajectories</summary>

| model | BNGsim (NFsim) | BioNetGen 2 (NFsim) |
|---|--:|--:|
| [Dushek 2011](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/membrane_anchored_multisite_phosphorylation_dushek2011/membrane_anchored_multisite_phosphorylation_dushek2011.bngl) | **8.56 s** | 35.7 s |
| [Cortes 2017](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/lambda_switch_cortes2017/lambda_switch_cortes2017_pergenome.bngl) | **16.9 s** | 17.4 s |
| [Arkin 1998](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e511c4acb367898758dc7794ed89157428d73cb9/models/lambda_switch_arkin1998/lambda_switch_arkin1998_fullcircuit_exact.bngl) | 10.6 s | **9.59 s** |
| [Dolan 2015](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/dc5c8a028485c8fcd206d26a667f166a40cccd92/models/p53_nhej_dolan2015/p53_nhej_dolan2015.bngl) | **11.8 s** | 30.1 s |
| [Faeder 2003](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/early_fceri_signaling_faeder2003/early_fceri_signaling_faeder2003.bngl) | 14.8 s | **9.89 s** |
| [Rohrs 2018](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/car_cd3zeta_phosphorylation_rohrs2018/car_cd3zeta_phosphorylation_rohrs2018.bngl) | **4.73 s** | 5.59 s |
| [Michalski 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/camkii_holoenzyme_activation_michalski2012/camkii_holoenzyme_activation_michalski2012_nfsim.bngl) | **4.57 s** | 8.53 s |
| [Chylek 2014](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_chylek2014/tcr_signaling_chylek2014.bngl) | 21.6 s | **15.3 s** |
| [Creamer 2012](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/erbb_receptor_signaling_creamer2012/erbb_receptor_signaling_creamer2012.bngl) | 23.2 s | **18.1 s** |
| [Lipniacki 2008](https://raw.githubusercontent.com/wshlavacek/BNGL-Models/e1ea38cf2f14aad7d770188a142118ab61c02ace/models/tcr_signaling_bistability_lipniacki2008/tcr_signaling_bistability_lipniacki2008.bngl) | 42.6 s | **32.6 s** |
| **BNGsim speedup** |  | **0.97×** [0.67×, 4.2×]<br><sub>faster on 5 of 10</sub> |

</details>

BioNetGen 2 (NFsim) is the standalone NFsim program, run the way its users run it: BNG2.pl starts it as a new process for each trajectory, so its time includes that start-up. BNGsim's two methods run in the same process throughout.


## Sweeps

A sweep compares BNGsim with another simulator, or compares two settings of BNGsim, on every model in a large collection (a corpus), such as BioModels. Sweeps are not counted in the totals above. In each timing figure, a point is one model on which the two answers agreed, and the axes are logarithmic. Where an axis label says start-up included, the simulator was started as a new process for each run, and its time includes that start-up. The table below the figures lists the sweeps.

**BNGsim compared with BioNetGen 2 (run_network, and NFsim).** Sweeps: bngsim-nfsim, bngsim-run_network and bngsim-run_network-ssa.

![BNGsim compared with BioNetGen 2 (run_network, and NFsim)](sweeps/figures/legacy-parity.svg)

**BNGsim compared with BioNetGen 3.** Sweeps: bngsim-bng3-net and bngsim-bng3-sbml.

![BNGsim compared with BioNetGen 3](sweeps/figures/bng3-parity.svg)

**BNGsim compared with libRoadRunner.** Sweeps: rr-antimony, rr-net and rr-sbml.

![BNGsim compared with libRoadRunner](sweeps/figures/rr-parity.svg)

**BNGsim compared with COPASI.** Sweep: copasi-sbml.

![BNGsim compared with COPASI](sweeps/figures/copasi-parity.svg)

**BNGsim compared with AMICI.** Sweeps: amici-ode-sbml, amici-sens-antimony, amici-sens-net and amici-sens-sbml.

![BNGsim compared with AMICI](sweeps/figures/amici-parity.svg)

**BNGsim (RuleMonkey) compared with BNGsim (NFsim) and BioNetGen 2 (NFsim).** Sweep: rm-nfsim.

![BNGsim (RuleMonkey) compared with BNGsim (NFsim) and BioNetGen 2 (NFsim)](sweeps/figures/network-free.svg)

**BNGsim's default settings compared with the alternatives.** Sweeps: settings-ode-net, settings-ode-sbml, settings-sens-net and settings-sens-sbml.

![BNGsim's default settings compared with the alternatives](sweeps/figures/settings.svg)

**Size and structure of the models in each corpus.** Sweeps: structure-biomodels, structure-bngl-nf, structure-bngl-ode, structure-bngl-ssa and structure-ssys.

![Size and structure of the models in each corpus](sweeps/figures/structure.svg)

<details><summary>The 23 sweeps behind the figures</summary>

Agree gives the number of models on which the answers agreed (the rows of the sweep's rows.csv with the outcome PASS), and timed gives the number with a time. In a settings sweep, a model is still timed when one alternative setting disagrees with the default, so timed can be larger than agree. The summary of each sweep says how it was run and gives every outcome.

| sweep | corpus (models) | agree | timed | data | figure |
|---|---|--:|--:|---|---|
| [amici-ode-sbml](sweeps/amici-ode-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 861 of 992 | 861 of 992 | [rows.csv](sweeps/amici-ode-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/amici-parity.svg) |
| [amici-sens-antimony](sweeps/amici-sens-antimony/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | ssys (117) | 109 of 117 | 72 of 117 | [rows.csv](sweeps/amici-sens-antimony/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/amici-parity.svg) |
| [amici-sens-net](sweeps/amici-sens-net/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 460 of 585 | 456 of 585 | [rows.csv](sweeps/amici-sens-net/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/amici-parity.svg) |
| [amici-sens-sbml](sweeps/amici-sens-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 718 of 992 | 713 of 992 | [rows.csv](sweeps/amici-sens-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/amici-parity.svg) |
| [bngsim-bng3-net](sweeps/bngsim-bng3-net/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 551 of 585 | 551 of 585 | [rows.csv](sweeps/bngsim-bng3-net/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/bng3-parity.svg) |
| [bngsim-bng3-sbml](sweeps/bngsim-bng3-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 778 of 992 | 778 of 992 | [rows.csv](sweeps/bngsim-bng3-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/bng3-parity.svg) |
| [bngsim-nfsim](sweeps/bngsim-nfsim/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-nf (227) | 211 of 227 | 211 of 227 | [rows.csv](sweeps/bngsim-nfsim/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/legacy-parity.svg) |
| [bngsim-run_network](sweeps/bngsim-run_network/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 560 of 585 | 560 of 585 | [rows.csv](sweeps/bngsim-run_network/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/legacy-parity.svg) |
| [bngsim-run_network-ssa](sweeps/bngsim-run_network-ssa/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ssa (425) | 416 of 425 | 416 of 425 | [rows.csv](sweeps/bngsim-run_network-ssa/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/legacy-parity.svg) |
| [copasi-sbml](sweeps/copasi-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 939 of 992 | 939 of 992 | [rows.csv](sweeps/copasi-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/copasi-parity.svg) |
| [rm-nfsim](sweeps/rm-nfsim/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-nf (227) | 208 of 227 | 208 of 227 | [rows.csv](sweeps/rm-nfsim/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/network-free.svg) |
| [rr-antimony](sweeps/rr-antimony/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | ssys (117) | 109 of 117 | 109 of 117 | [rows.csv](sweeps/rr-antimony/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/rr-parity.svg) |
| [rr-net](sweeps/rr-net/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 560 of 585 | 560 of 585 | [rows.csv](sweeps/rr-net/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/rr-parity.svg) |
| [rr-sbml](sweeps/rr-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 926 of 992 | 926 of 992 | [rows.csv](sweeps/rr-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/rr-parity.svg) |
| [settings-ode-net](sweeps/settings-ode-net/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 564 of 585 | 567 of 585 | [rows.csv](sweeps/settings-ode-net/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/settings.svg) |
| [settings-ode-sbml](sweeps/settings-ode-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 942 of 992 | 947 of 992 | [rows.csv](sweeps/settings-ode-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/settings.svg) |
| [settings-sens-net](sweeps/settings-sens-net/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 539 of 585 | 543 of 585 | [rows.csv](sweeps/settings-sens-net/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/settings.svg) |
| [settings-sens-sbml](sweeps/settings-sens-sbml/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 804 of 992 | 809 of 992 | [rows.csv](sweeps/settings-sens-sbml/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/settings.svg) |
| [structure-biomodels](sweeps/structure-biomodels/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | biomodels (992) | 958 of 992 | – | [rows.csv](sweeps/structure-biomodels/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/structure.svg) |
| [structure-bngl-nf](sweeps/structure-bngl-nf/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-nf (227) | 226 of 227 | – | [rows.csv](sweeps/structure-bngl-nf/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/structure.svg) |
| [structure-bngl-ode](sweeps/structure-bngl-ode/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ode (585) | 563 of 585 | – | [rows.csv](sweeps/structure-bngl-ode/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/structure.svg) |
| [structure-bngl-ssa](sweeps/structure-bngl-ssa/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | bngl-ssa (425) | 417 of 425 | – | [rows.csv](sweeps/structure-bngl-ssa/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/structure.svg) |
| [structure-ssys](sweeps/structure-ssys/bngsim-0.20.0-ffa0ddc5ec43/summary.md) | ssys (117) | 117 of 117 | – | [rows.csv](sweeps/structure-ssys/bngsim-0.20.0-ffa0ddc5ec43/rows.csv) | [view](sweeps/figures/structure.svg) |

</details>

## Parameter sharding

BNGsim computes sensitivities, the derivatives of a model's solution with respect to its parameters, by solving one extra set of equations for each parameter along with the model. It can divide the parameters into groups and solve the groups in parallel, which we call parameter sharding. We checked each way of dividing the parameters against the undivided calculation on one core, and we timed it against that calculation on a whole computer. These tests run only BNGsim and are not counted in the totals above. All 8 correctness tests passed. The [full results](sharding/bngsim-0.20.0-ffa0ddc5ec43/README.md) and the data ([sharding.csv](sharding/bngsim-0.20.0-ffa0ddc5ec43/sharding.csv)) give every configuration.

**Wall-clock and CPU time of parameter sharding where it pays.** This figure shows the models for which sharding pays, that is, for which it is at least 1.5 times faster than the undivided calculation with two or more workers (parallel processes). The CPU time is summed over all workers.

![Wall-clock and CPU time of parameter sharding where it pays](sharding/figures/benefit.svg)

**Speedup and parallel efficiency of parameter sharding.** This figure shows every model, including the small ones for which sharding costs more than it saves (a speedup below 1 in panel a). Points on the dotted line show perfect scaling. For multisite_egfr_phosphorylation_salazarcavazos2020 (fitted, 6 parameters), shp2_regulation_and_function_barua2007 (auto, 22 parameters) and multisite_egfr_phosphorylation_salazarcavazos2020 (auto, 24 parameters), one group on one worker, which is not sharding, was already 1.17 to 1.68 times as fast as the undivided calculation, so part of the speedup in panel a is not parallel work. Panel b measures every configuration against that one-group run.

![Speedup and parallel efficiency of parameter sharding](sharding/figures/speedup.svg)
