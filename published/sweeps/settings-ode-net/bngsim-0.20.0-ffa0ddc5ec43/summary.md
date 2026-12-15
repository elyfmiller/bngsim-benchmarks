## settings-ode-net: BNGsim's ODE settings against its defaults on BNG .net networks

585 of 585 models have a correctness result: BAD_TEST 17, DIFF 3, EXCEPTION 1, PASS 564.
Timed: 567.

### backend

BNGsim's default against exprtk, cc, mir: timed on 567 models; it is the fastest on 530 and the fastest or within 10% of it on 564 (99%).
- `exprtk`: timed on 567; time over the default's, geometric mean 1.35 (95% CI 1.33-1.38); failed on 1.
- `cc`: timed on 0 where it is not the default's configuration; ran as the default on 567 (left out); failed on 1.
- `mir`: timed on 567; time over the default's, geometric mean 1.06 (95% CI 1.05-1.07); failed on 1.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| bngl_models.my_models.ode.test_7 | 1 | exprtk | 0.839 |
| rulehub.examples.biology.cd40signaling.cd40-signaling | 14 | mir | 0.902 |
| rulehub.examples.ml.mlqlearning.ml_q_learning | 5 | mir | 0.904 |

### linear_solver

BNGsim's default against dense, lapack_dense, klu: timed on 565 models; it is the fastest on 253 and the fastest or within 10% of it on 447 (79%). On 2 more timed models no alternative was timed in a configuration of its own; they are left out.
- `dense`: timed on 89 where it is not the default's configuration; time over the default's, geometric mean 2.12 (95% CI 1.83-2.44); ran as the default on 478 (left out); failed on 1.
- `lapack_dense`: timed on 0; not available in this bngsim build.
- `klu`: timed on 476 where it is not the default's configuration; time over the default's, geometric mean 0.957 (95% CI 0.946-0.969); ran as the default on 89 (left out); **changed the answer on 2**; failed on 1.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulehub.examples.biology.fgfsignalingpathway.fgf-signaling-pathway | 86 | klu | 0.563 |
| bngl_models.my_models.ode.fceri_ji_red_3 | 172 | klu | 0.596 |
| rulehub.published.rulebasedegfrtutorial.rule_based_egfr_tutorial | 106 | klu | 0.6 |
| rulehub.examples.ml.nnxor.nn_xor | 15 | klu | 0.618 |
| rulehub.examples.biology.egfrsignalingpathway.egfr-signaling-pathway | 66 | klu | 0.681 |
| rulehub.examples.biology.cd40signaling.cd40-signaling | 14 | klu | 0.696 |
| rulehub.examples.biology.wntbetacateninsignaling.wnt-beta-catenin-signaling | 32 | klu | 0.701 |
| rulehub.examples.biology.aktsignaling.akt-signaling | 20 | klu | 0.709 |
| bngl_models.my_models.ode.motivating_example_cbngl_2 | 78 | klu | 0.715 |
| rulehub.examples.biology.vegfangiogenesis.vegf-angiogenesis | 21 | klu | 0.719 |
| bngl_models.my_models.ode.test2 | 18 | klu | 0.729 |
| rulehub.examples.biology.bmpsignaling.bmp-signaling | 19 | klu | 0.729 |
| rulehub.published.kocieniewski2012.kocieniewski_2012 | 85 | klu | 0.73 |
| bngl_models.my_models.ode.rag_ragulator_assembly_v4 | 15 | klu | 0.736 |
| rulehub.published.mitra2019.18-mapk.fit_ss.scaff-22_tofit_iter28p2h5 | 85 | klu | 0.736 |
| bngl_models.my_models.ode.person_v1 | 30 | klu | 0.736 |
| rulehub.tutorials.motivatingexample.motivating_example | 78 | klu | 0.736 |
| bngl_models.my_models.ode.pattern_counting | 58 | klu | 0.737 |
| bngl_models.my_models.ode.motivating_example_2 | 78 | klu | 0.738 |
| rulehub.published.mitra2019.18-mapk.fit_ade.scaff-22_tofit_gen25ind40 | 85 | klu | 0.74 |
| rulehub.examples.biology.dnadamagerepair.dna-damage-repair | 18 | klu | 0.749 |
| bngl_models.my_models.ode.italymodel_v7 | 29 | klu | 0.75 |
| bngl_models.my_models.ode.test | 42 | klu | 0.751 |
| rulehub.published.mitra2019.18-mapk.scaff-22_ground | 85 | klu | 0.756 |
| bngl_models.my_models.ode.scaff_22_ground_1 | 85 | klu | 0.758 |
| rulehub.tutorials.motivatingexamplecbngl.motivating_example_cbngl | 78 | klu | 0.764 |
| rulehub.tutorials.egfrnetred.egfr_net_red | 40 | klu | 0.765 |
| rulehub.examples.biology.allostericactivation.allosteric-activation | 19 | klu | 0.768 |
| bngl_models.my_models.ode.egfr_net_red_1 | 40 | klu | 0.782 |
| bngl_models.my_models.ode.simple_muliligand_model_ss_1 | 62 | klu | 0.782 |
| rulehub.published.mitra2019.18-mapk.fit_pso.scaff-22_tofit_iter17p14 | 85 | klu | 0.786 |
| bngl_models.my_models.ode.pbpk_v2 | 7 | klu | 0.791 |
| bngl_models.my_models.ode.ige_v3_it_works | 63 | klu | 0.799 |
| bngl_models.my_models.ode.after_bunching | 97 | klu | 0.799 |
| rulehub.published.mitra2019.15-igf1r.fit_de.igf1r_fit_all_gen19ind47 | 27 | klu | 0.8 |
| rulehub.examples.wacky.wackytrafficjamasep.wacky_traffic_jam_asep | 32 | klu | 0.802 |
| bngl_models.my_models.ode.cam_kras4b_pi3k_v5 | 45 | klu | 0.805 |
| bngl_models.my_models.ode.mi_2nd_demo_v1 | 19 | klu | 0.806 |
| rulehub.examples.biology.complementactivationcascade.complement-activation-cascade | 14 | klu | 0.808 |
| bngl_models.my_models.ode.mi_2nd_demo_v2b | 21 | klu | 0.809 |
| rulehub.published.mitra2019.15-igf1r.fit_pso.igf1r_fit_all_iter16p0 | 27 | klu | 0.809 |
| rulehub.examples.biology.chemotaxissignaltransduction.chemotaxis-signal-transduction | 13 | klu | 0.81 |
| bngl_models.my_models.ode.rassosgdp_v2 | 27 | klu | 0.812 |
| rulehub.examples.biology.bcrsignaling.bcr-signaling | 14 | klu | 0.812 |
| rulehub.examples.biology.bloodcoagulationthrombin.blood-coagulation-thrombin | 15 | klu | 0.814 |
| bngl_models.my_models.ode.dimer_phos2 | 16 | klu | 0.815 |
| rulehub.examples.biology.erknucleartranslocation.erk-nuclear-translocation | 13 | klu | 0.817 |
| rulehub.published.mitra2019.18-mapk.fit_de.scaff-22_tofit_gen11ind20 | 85 | klu | 0.821 |
| rulehub.tutorials.nativetutorials.visualize.visualize | 15 | klu | 0.821 |
| bngl_models.my_models.ode.before_scaling | 31 | klu | 0.824 |
| rulehub.examples.genetics.geneticbistabilityenergy.genetic_bistability_energy | 12 | klu | 0.824 |
| bngl_models.my_models.ode.sensitivity_1 | 19 | klu | 0.827 |
| bngl_models.my_models.ode.sos_with_4_prs_sites | 90 | klu | 0.828 |
| bngl_models.my_models.ode.simple_cbngl | 25 | klu | 0.829 |
| rulehub.published.vilar2002c.vilar_2002c | 12 | klu | 0.836 |
| bngl_models.my_models.ode.eff_val | 10 | klu | 0.843 |
| bngl_models.my_models.ode.example | 19 | klu | 0.843 |
| bngl_models.my_models.ode.model_1 | 29 | klu | 0.845 |
| bngl_models.my_models.ode.rag_ragulator_assembly_v2 | 15 | klu | 0.846 |
| rulehub.examples.biology.autophagyregulation.autophagy-regulation | 11 | klu | 0.846 |
| rulehub.examples.biology.bistabletoggleswitch.bistable-toggle-switch | 12 | klu | 0.846 |
| rulehub.examples.biology.mtorc2signaling.mtorc2-signaling | 15 | klu | 0.848 |
| bngl_models.my_models.ode.inhibitors_1 | 13 | klu | 0.85 |
| rulehub.published.harmon2017.antigen_pulses_harmon2017 | 23 | klu | 0.851 |
| rulehub.published.mitra2019rab.rab_mon1ccz1_ox | 38 | klu | 0.851 |
| rulehub.examples.biology.hedgehogsignalingpathway.hedgehog-signaling-pathway | 14 | klu | 0.852 |
| rulehub.examples.biology.repressilatoroscillator.repressilator-oscillator | 12 | klu | 0.852 |
| bngl_models.my_models.ode.test_7 | 1 | klu | 0.854 |
| rulehub.examples.biology.calcineurinnfatpathway.calcineurin-nfat-pathway | 11 | klu | 0.859 |
| bngl_models.my_models.ode.flu_dynamics_v1 | 14 | klu | 0.86 |
| rulehub.examples.biology.circadianoscillator.circadian-oscillator | 9 | klu | 0.86 |
| bngl_models.my_models.ode.models_c_smallest | 16 | klu | 0.861 |
| rulehub.examples.biology.gpcrdesensitizationarrestin.gpcr-desensitization-arrestin | 14 | klu | 0.861 |
| bngl_models.my_models.ode.df3_assembly_surface | 13 | klu | 0.864 |
| bngl_models.my_models.ode.repressilator_3 | 15 | klu | 0.864 |
| rulehub.published.mitra2019.15-igf1r.fit_ss.igf1r_fit_all_iter6p1h4 | 27 | klu | 0.864 |
| rulehub.tutorials.example1.example1 | 14 | klu | 0.865 |
| bngl_models.my_models.ode.binding_dnp_bsa | 17 | klu | 0.87 |
| bngl_models.my_models.ode.ras_wt_in_vitro | 13 | klu | 0.87 |
| bngl_models.my_models.ode.test_fixed_1 | 12 | klu | 0.871 |
| rulehub.published.mitra2019rab.rab_wt | 38 | klu | 0.872 |
| rulehub.published.salazar-cavazos2019.190127_cho_ha_egfr_l858r | 75 | klu | 0.873 |
| rulehub.examples.biology.smadtgfbetasignaling.smad-tgf-beta-signaling | 8 | klu | 0.873 |
| bngl_models.my_models.ode.rasraf_cbngl_ebngl_v3 | 12 | klu | 0.875 |
| bngl_models.my_models.ode.nsrr_no | 21 | klu | 0.877 |
| rulehub.examples.biology.il6jakstatpathway.il6-jak-stat-pathway | 28 | klu | 0.879 |
| rulehub.published.mitra2019rab.rab_rab5_ox | 38 | klu | 0.882 |
| rulehub.examples.biology.ampksignaling.ampk-signaling | 11 | klu | 0.882 |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_epigen | 75 | klu | 0.883 |
| bngl_models.my_models.ode.test_6 | 12 | klu | 0.883 |
| bngl_models.my_models.ode.rab_v3 | 11 | klu | 0.884 |
| rulehub.tutorials.nativetutorials.organelletransport.organelle_transport | 11 | klu | 0.884 |
| rulehub.published.vilar2002b.vilar_2002b | 10 | klu | 0.884 |
| rulehub.examples.biology.plateletactivation.platelet-activation | 10 | klu | 0.885 |
| rulehub.published.hlavacek2001.kinetic_proofreading_hlavacek2001 | 9 | klu | 0.885 |
| bngl_models.my_models.ode.hiv_v1 | 11 | klu | 0.886 |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_v1 | 14 | klu | 0.886 |
| bngl_models.my_models.ode.raf_dimerization_only_v1 | 12 | klu | 0.887 |
| rulehub.published.mitra2019.06-degranulation.fit_de.model_tofit_gen212ind104 | 23 | klu | 0.887 |
| rulehub.examples.biology.oxidativestressresponse.oxidative-stress-response | 8 | klu | 0.887 |
| bngl_models.my_models.ode.check_scaling | 10 | klu | 0.89 |
| rulehub.examples.biology.cellcyclecheckpoint.cell-cycle-checkpoint | 20 | klu | 0.891 |
| rulehub.tutorials.nativetutorials.organelletransportstruct.organelle_transport_struct | 11 | klu | 0.892 |
| rulehub.published.mitra2019likelihood.model_ground | 23 | klu | 0.896 |
| bngl_models.my_models.ode.tace_module | 14 | klu | 0.896 |
| rulehub.examples.biology.endosomalsortingrab.endosomal-sorting-rab | 10 | klu | 0.898 |
| bngl_models.my_models.ode.eff_val_v4 | 15 | klu | 0.898 |
| bngl_models.my_models.ode.simple1 | 14 | klu | 0.899 |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_more_complete_scheme | 10 | klu | 0.901 |
| rulehub.published.pybionetgen.core.model.model | 23 | klu | 0.901 |
| bngl_models.my_models.ode.catalysis | 10 | klu | 0.902 |
| bngl_models.my_models.ode.residence_time | 10 | klu | 0.903 |
| bngl_models.my_models.ode.harmonicoscillator | 26 | klu | 0.903 |
| bngl_models.my_models.ode.kp | 38 | klu | 0.904 |
| rulehub.examples.biology.synapticplasticityltp.synaptic-plasticity-ltp | 10 | klu | 0.904 |
| rulehub.examples.biology.ranklranksignaling.rankl-rank-signaling | 10 | klu | 0.905 |
| rulehub.examples.biology.tnfinducedapoptosis.tnf-induced-apoptosis | 10 | klu | 0.905 |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | klu | 0.906 |

### jacobian

BNGsim's default against fd: timed on 561 models; it is the fastest on 354 and the fastest or within 10% of it on 556 (99%). On 6 more timed models no alternative was timed in a configuration of its own; they are left out.
- `fd`: timed on 561 where it is not the default's configuration; time over the default's, geometric mean 1.14 (95% CI 1.11-1.17); ran as the default on 5 (left out); **changed the answer on 1**; failed on 1.

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulehub.examples.ml.nnxor.nn_xor | 15 | fd | 0.694 |
| bngl_models.my_models.ode.test_7 | 1 | fd | 0.816 |
| bngl_models.my_models.ode.italymodel_v7 | 29 | fd | 0.862 |
| rulehub.published.mitra2019.15-igf1r.fit_de.igf1r_fit_all_gen19ind47 | 27 | fd | 0.879 |
| rulehub.examples.biology.cd40signaling.cd40-signaling | 14 | fd | 0.89 |

### klu_ordering

klu_amd, klu_colamd: not available in this bngsim build, so no comparison (the variants are recorded as unavailable).

Structure not shown on 22 of 585 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

