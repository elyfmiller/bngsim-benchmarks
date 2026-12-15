## bngsim-nfsim: BNGsim's NFsim (nf_reject) vs standalone NFsim, as BioNetGen runs it: network-free on BNG-XML

227 of 227 models have a correctness result: DIFF 1, PASS 211, TIMEOUT 15.
DIFF attributions by the sweep's checks: not_reproduced 1.
Timed where both agreed: 211 models.
- nfsim/nf_reject own solve per trajectory (start-up left out), geometric mean 1.51 (95% CI 1.36-1.66; 211 models)
- nfsim/nf_reject per trajectory, nfsim a fresh process each (start-up included), geometric mean 14 (95% CI 10.4-18.7; 211 models)

| model | species | finding | nf_reject pre-sim s | nf_reject solve s per trajectory | nfsim pre-sim s | nfsim solve s per trajectory | timing |
|---|---:|---|---:|---:|---:|---:|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 0.4698 | 0.006019 |  | 0.5293 | PASS |
| bngl_library.gardner2000 |  | PASS | 0.4716 | 0.004832 |  | 0.5331 | PASS |
| bngl_library.hbf1998_semiconductor_exciton |  | PASS | 0.5056 | 0.06898 |  | 0.5913 | PASS |
| bngl_library.i1988_metabolic_pathway |  | PASS | 0.582 | 0.04622 |  | 0.352 | PASS |
| bngl_library.krishna2006 |  | PASS | 0.4685 | 0.2325 |  | 0.5447 | PASS |
| bngl_library.m01_exp_decay |  | PASS | 0.5282 | 0.0009336 |  | 0.583 | PASS |
| bngl_library.m02_logistic |  | PASS | 0.4606 | 0.001846 |  | 0.5295 | PASS |
| bngl_library.m03_lotka_volterra |  | PASS | 0.4614 | 0.002966 |  | 0.5468 | PASS |
| bngl_library.m04_mass_action_branch |  | PASS | 0.4716 | 0.00193 |  | 0.5103 | PASS |
| bngl_library.m06_feedback |  | PASS | 0.4614 | 0.004249 |  | 0.524 | PASS |
| bngl_library.m08_bertalanffy |  | PASS | 0.4587 | 0.2311 |  | 0.4701 | PASS |
| bngl_library.m09_a_plus_b_to_c |  | PASS | 0.4703 | 0.002637 |  | 0.5874 | PASS |
| bngl_library.m11_monod_chemostat |  | PASS | 0.4358 | 0.09056 |  | 0.599 | PASS |
| bngl_library.m12_toy_mass_action |  | PASS | 0.4931 | 0.003081 |  | 0.5309 | PASS |
| bngl_library.m14_michaelis_menten_prod_deg |  | PASS | 0.4795 | 0.004207 |  | 0.5069 | PASS |
| bngl_library.m15_tryptophan_operon |  | PASS | 0.487 | 0.006288 |  | 0.522 | PASS |
| bngl_library.m18_goodwin |  | PASS | 0.4446 | 0.003068 |  | 0.5182 | PASS |
| bngl_library.m19_rm_predator_prey |  | PASS | 0.4257 | 0.003228 |  | 0.5286 | PASS |
| bngl_library.m20_briggs_haldane |  | PASS | 0.5018 | 0.003535 |  | 0.5248 | PASS |
| bngl_library.m22_brusselator |  | PASS | 0.4917 | 0.002938 |  | 0.5741 | PASS |
| bngl_library.m23_mwc |  | PASS | 1.066 | 1.737 |  | 1.989 | PASS |
| bngl_library.mangan2003_coherentffl_and |  | PASS | 0.4662 | 0.003387 |  | 0.5138 | PASS |
| bngl_library.ms2007_mm_to_gma |  | PASS | 0.5217 | 0.02826 |  | 0.5654 | PASS |
| bngl_library.ozbudak2004_lacoperon_simplified |  | PASS | 0.4632 | 0.002981 |  | 0.5093 | PASS |
| bngl_library.p2011_linear_pathway_mm |  | PASS | 0.6372 | 0.003126 |  | 0.5584 | PASS |
| bngl_library.rosenfeld2002_negativeautoregulation_2d | 2 | DIFF: not reproduced (fresh draw) |  |  |  |  | withheld: correctness DIFF |
| bngl_library.s1987_a1_exponential |  | PASS | 0.4569 | 0.00131 |  | 0.5124 | PASS |
| bngl_library.s1987_a4_logistic |  | PASS | 0.4826 | 0.002832 |  | 0.5081 | PASS |
| bngl_library.s1987_b1_lotka_volterra |  | PASS | 0.4666 | 0.09945 |  | 0.3729 | PASS |
| bngl_library.s1987_b2_linear_chain |  | PASS | 0.4403 | 0.007346 |  | 0.5105 | PASS |
| bngl_library.s1987_b3_nonlinear_chain |  | PASS | 0.6285 | 0.002969 |  | 0.5009 | PASS |
| bngl_library.s1987_c1_decay_chain |  | PASS | 0.4858 | 0.005414 |  | 0.5255 | PASS |
| bngl_library.s1987_c2_decay_chain2 |  | PASS | 0.5218 | 0.00455 |  | 0.5241 | PASS |
| bngl_library.s1987_c3_parabolic_pde |  | PASS | 0.4993 | 0.007184 |  | 0.5493 | PASS |
| bngl_library.s1988_monod_chemostat |  | PASS | 0.4932 | 0.002938 |  | 0.5118 | PASS |
| bngl_library.selkov1968_glycolyticoscillator |  | PASS | 0.4412 | 0.002282 |  | 0.5076 | PASS |
| bngl_library.v1988b_gma_to_ssystem |  | PASS | 0.4181 | 0.003019 |  | 0.5634 | PASS |
| bngl_models.my_models.nf.ba_mma_v1 |  | PASS | 1.219 | 2.451 |  | 3.228 | PASS |
| bngl_models.my_models.nf.blbr_immobilization_simple |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v10 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v9 |  | PASS | 1.307 | 0.9197 |  | 1.236 | PASS |
| bngl_models.my_models.nf.demo |  | PASS | 0.9266 | 0.05197 |  | 0.5565 | PASS |
| bngl_models.my_models.nf.egfr_oligo_v2 |  | PASS | 1.016 | 1.374 |  | 1.394 | PASS |
| bngl_models.my_models.nf.fcr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.gene_expr_func_2 |  | PASS | 0.5068 | 5.201 |  | 5.229 | PASS |
| bngl_models.my_models.nf.il7_carmen |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | PASS | 1.208 | 3.803 |  | 4.014 | PASS |
| bngl_models.my_models.nf.local_func_bug |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.mm_approx |  | PASS | 1.044 | 0.006435 |  | 0.6028 | PASS |
| bngl_models.my_models.nf.nlbr_v2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.4993 | 0.5359 |  | 0.7158 | PASS |
| bngl_models.my_models.nf.probsp |  | PASS | 0.8822 | 2.891 |  | 3.048 | PASS |
| bngl_models.my_models.nf.rab_01 |  | PASS | 1.022 | 0.01015 |  | 0.516 | PASS |
| bngl_models.my_models.nf.rag_ragulator_assembly |  | PASS | 0.5542 | 0.2821 |  | 0.5538 | PASS |
| bngl_models.my_models.nf.rings |  | PASS | 1.034 | 1.14 |  | 1.238 | PASS |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | PASS | 1.128 | 4.566 |  | 4.315 | PASS |
| bngl_models.my_models.nf.simple_model_1 |  | PASS | 0.962 | 0.01663 |  | 0.5368 | PASS |
| bngl_models.my_models.nf.test_8 |  | PASS | 0.4711 | 0.00509 |  | 0.555 | PASS |
| bngl_models.my_models.nf.test_tfun_2 |  | PASS | 0.4866 | 0.3354 |  | 0.5829 | PASS |
| bngl_models.my_models.nf.testtlbr_v2 |  | PASS | 0.8825 | 1.8 |  | 1.782 | PASS |
| bngl_models.my_models.nf.tlbr_8 |  | PASS | 0.4275 | 0.3357 |  | 0.55 | PASS |
| bngl_models.my_models.nf.xlink_v4_1 |  | PASS | 1.162 | 7.843 |  | 8.169 | PASS |
| bngl_models.my_models.nf.zeroorderrxn |  | PASS | 0.5054 | 0.01641 |  | 0.5903 | PASS |
| bngl_models.my_models.ode.ad_3_state_free_expanding_nfs |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ampk_mtorc1_ulk1_v2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.azd8055 |  | PASS | 0.4814 | 0.0624 |  | 0.568 | PASS |
| bngl_models.my_models.ode.blbr_with_immobilization_2ndtest |  | PASS | 0.4759 | 1.606 |  | 1.945 | PASS |
| bngl_models.my_models.ode.bsa_v4 |  | PASS | 1.228 | 1.419 |  | 1.486 | PASS |
| bngl_models.my_models.ode.bsa_v6 |  | PASS | 1.254 | 3.874 |  | 4.276 | PASS |
| bngl_models.my_models.ode.cd3_cd28_bispecificab_v1 |  | PASS | 1.017 | 3.079 |  | 3.31 | PASS |
| bngl_models.my_models.ode.debug |  | PASS | 0.4958 | 2.236 |  | 1.966 | PASS |
| bngl_models.my_models.ode.debug_v3 |  | PASS | 0.4231 | 0.7844 |  | 0.9375 | PASS |
| bngl_models.my_models.ode.error |  | PASS | 1.017 | 0.08972 |  | 0.362 | PASS |
| bngl_models.my_models.ode.gw80_2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.lengthdist |  | PASS | 0.5696 | 0.4108 |  | 0.7063 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | PASS | 0.4512 | 0.007051 |  | 0.5661 | PASS |
| bngl_models.my_models.ode.overlap_rules2 |  | PASS | 0.4859 | 0.01127 |  | 0.5208 | PASS |
| bngl_models.my_models.ode.overlapping_rules |  | PASS | 0.987 | 0.5292 |  | 0.7791 | PASS |
| bngl_models.my_models.ode.population_scaling |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.rab_v15.mlrules |  | PASS | 1.02 | 0.7715 |  | 0.9139 | PASS |
| bngl_models.my_models.ode.scaffold |  | PASS | 0.4989 | 0.05183 |  | 0.5642 | PASS |
| bngl_models.my_models.ode.scaling_example |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.sir_3 |  | PASS | 0.4902 | 0.01103 |  | 0.5253 | PASS |
| bngl_models.my_models.ode.testrings_wsh |  | PASS | 0.512 | 0.2491 |  | 0.5419 | PASS |
| bngl_models.my_models.ode.them_and_nm |  | PASS | 1.292 | 6.561 |  | 5.916 | PASS |
| bngl_models.my_models.ode.voodoo |  | PASS | 0.5394 | 6.984 |  | 7.388 | PASS |
| curated.creamer_2012 |  | PASS | 4.699 | 0.4736 |  | 2.053 | PASS |
| rulehub.bench_rulehub.example3_fit__patched |  | PASS | 1.013 | 3.414 |  | 2.958 | PASS |
| rulehub.bench_rulehub.tcr_gen20ind9 |  | PASS | 1.854 | 6.407 |  | 6.848 | PASS |
| rulehub.bench_rulehub.tcr_iter28p4h2 |  | PASS | 1.804 | 7.898 |  | 7.068 | PASS |
| rulehub.bench_rulehub.tcr_iter9p44 |  | PASS | 1.724 | 5.942 |  | 6.21 | PASS |
| rulehub.published.goldstein1980.blbr_heterogeneity_goldstein1980 |  | PASS | 0.6545 | 0.271 |  | 0.5081 | PASS |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | PASS | 0.567 | 0.1124 |  | 0.3871 | PASS |
| rulehub.published.mitra2019.14-receptor-nf.fit_pso.receptor_nf_iter91p28 |  | PASS | 0.4926 | 0.02563 |  | 0.5623 | PASS |
| rulehub.published.mitra2019.26-tcr-sens.fit_ss.fit_edited |  | PASS | 0.605 | 0.03236 |  | 0.5943 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_ade.jobs_tofit_gen48ind13 |  | PASS | 0.5103 | 7.276 |  | 6.547 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_de.jobs_tofit_gen34ind26 |  | PASS | 0.7265 | 7.074 |  | 6.427 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_pso.jobs_tofit_iter44p17 |  | PASS | 0.523 | 6.414 |  | 6.256 | PASS |
| rulehub.published.mitra2019.30-jobs.jobs_ground |  | PASS | 0.4795 | 13.5 |  | 12.93 | PASS |
| rulehub.published.modelzap.model_zap |  | PASS | 2.244 | 9.392 |  | 8.634 | PASS |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | PASS | 0.5091 | 7.93 |  | 6.341 | PASS |
| rulehub.published.posner2004.blbr_cooperativity_posner2004 |  | PASS | 1.144 | 0.9301 |  | 1.058 | PASS |
| rulehub.published.thomas2016.example6_ground_truth |  | PASS | 0.4664 | 0.1357 |  | 0.4033 | PASS |
| rulehub.published.yang2008.tlbr_yang2008 |  | PASS | 0.4076 | 0.2117 |  | 0.4699 | PASS |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | PASS | 0.4781 | 1.446 |  | 1.432 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.hbf1998_brusselator |  | PASS | 0.4698 | 0.06283 |  | 0.6093 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.lipniacki2006 |  | PASS | 0.4681 | 0.04031 |  | 0.5757 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | PASS | 0.4998 | 0.0127 |  | 0.5451 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a |  | PASS | 0.4639 | 0.01677 |  | 0.5586 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_1 |  | PASS | 0.4787 | 0.08605 |  | 0.594 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | PASS | 0.5522 | 0.003391 |  | 0.5116 | PASS |
| rulemonkey.tests.models.corpus.a_plus_b_rings |  | PASS | 0.5461 | 0.07755 |  | 0.5678 | PASS |
| rulemonkey.tests.models.corpus.anx_noactivity |  | PASS | 0.5158 | 0.167 |  | 0.4452 | PASS |
| rulemonkey.tests.models.corpus.basictlbr |  | PASS | 1.031 | 0.01287 |  | 0.5299 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004 |  | PASS | 1.047 | 0.9169 |  | 1.044 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004_rings |  | PASS | 1.104 | 0.8388 |  | 0.9721 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_dembo1978_monovalent_inhibitor |  | PASS | 0.4915 | 2.99 |  | 3.003 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_heterogeneity_goldstein1980 |  | PASS | 0.6213 | 0.2724 |  | 0.5061 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | PASS | 0.5308 | 7.982 |  | 6.369 | PASS |
| rulemonkey.tests.models.corpus.blbr |  | PASS | 0.504 | 1.432 |  | 1.382 | PASS |
| rulemonkey.tests.models.corpus.e1 |  | PASS | 0.5147 | 3.424 |  | 2.992 | PASS |
| rulemonkey.tests.models.corpus.e2 |  | PASS | 0.4967 | 4.731 |  | 4.219 | PASS |
| rulemonkey.tests.models.corpus.e3 |  | PASS | 0.4291 | 6.306 |  | 5.355 | PASS |
| rulemonkey.tests.models.corpus.e4 |  | PASS | 0.4739 | 7.079 |  | 6.576 | PASS |
| rulemonkey.tests.models.corpus.e5 |  | PASS | 0.5873 | 9.274 |  | 7.753 | PASS |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.6544 | 10.49 |  | 8.925 | PASS |
| rulemonkey.tests.models.corpus.e7 |  | PASS | 0.6204 | 12.04 |  | 10.1 | PASS |
| rulemonkey.tests.models.corpus.e8 |  | PASS | 0.6386 | 12.74 |  | 11.54 | PASS |
| rulemonkey.tests.models.corpus.e9 |  | PASS | 0.683 | 14.31 |  | 12.83 | PASS |
| rulemonkey.tests.models.corpus.egfr_net |  | PASS | 0.5993 | 3.259 |  | 2.859 | PASS |
| rulemonkey.tests.models.corpus.egfr_nf_iter5p12h10 |  | PASS | 1.235 | 6.22 |  | 5.189 | PASS |
| rulemonkey.tests.models.corpus.example2_fit |  | PASS | 1.179 | 7.918 |  | 6.393 | PASS |
| rulemonkey.tests.models.corpus.example3_fit |  | PASS | 1.075 | 3.37 |  | 2.921 | PASS |
| rulemonkey.tests.models.corpus.fceri_ji |  | PASS | 0.6093 | 11.9 |  | 8.495 | PASS |
| rulemonkey.tests.models.corpus.gene_expr_func |  | PASS | 0.512 | 0.003316 |  | 0.5141 | PASS |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | PASS | 0.5209 | 0.2951 |  | 0.4887 | PASS |
| rulemonkey.tests.models.corpus.mlnr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.nfsim_aggregation_gelation |  | PASS | 0.536 | 1.16 |  | 1.436 | PASS |
| rulemonkey.tests.models.corpus.nfsim_coarse_graining |  | PASS | 0.5151 | 0.01226 |  | 0.5217 | PASS |
| rulemonkey.tests.models.corpus.nfsim_dynamic_compartments |  | PASS | 0.4892 | 0.01555 |  | 0.5078 | PASS |
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | PASS | 0.4754 | 0.003157 |  | 0.5218 | PASS |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | PASS | 0.4945 | 0.004209 |  | 0.5109 | PASS |
| rulemonkey.tests.models.corpus.oscsystem |  | PASS | 0.494 | 0.618 |  | 0.8134 | PASS |
| rulemonkey.tests.models.corpus.poly |  | PASS | 0.549 | 0.1996 |  | 0.4556 | PASS |
| rulemonkey.tests.models.corpus.pushpull |  | PASS | 0.4816 | 5.367 |  | 4.664 | PASS |
| rulemonkey.tests.models.corpus.receptor_nf_iter36p0h3 |  | PASS | 0.5696 | 0.02783 |  | 0.5437 | PASS |
| rulemonkey.tests.models.corpus.rm_tlbr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.simple_nfsim |  | PASS | 0.5113 | 1.124 |  | 1.194 | PASS |
| rulemonkey.tests.models.corpus.st |  | PASS | 0.4611 | 0.008453 |  | 0.5358 | PASS |
| rulemonkey.tests.models.corpus.st_multi_1 |  | PASS | 0.5173 | 0.05768 |  | 0.582 | PASS |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.5007 | 0.1189 |  | 0.3838 | PASS |
| rulemonkey.tests.models.corpus.stiff |  | PASS | 0.4995 | 0.6049 |  | 0.8219 | PASS |
| rulemonkey.tests.models.corpus.t3 |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.tcr |  | PASS | 1.895 | 10.39 |  | 9.668 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen20ind9 |  | PASS | 1.843 | 0.7405 |  | 1.238 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen27ind33 |  | PASS | 1.877 | 0.7829 |  | 1.273 | PASS |
| rulemonkey.tests.models.corpus.toy_jim |  | PASS | 0.5242 | 0.135 |  | 0.3994 | PASS |
| rulemonkey.tests.models.corpus.tutorial_example |  | PASS | 0.5239 | 0.03461 |  | 0.5604 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_addbond_connected |  | PASS | 0.5162 | 0.006741 |  | 0.519 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_localfcn_multisite |  | PASS | 0.4882 | 0.009435 |  | 0.5233 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_multimol_unimol |  | PASS | 0.5176 | 0.006209 |  | 0.5212 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_shorthand_embed |  | PASS | 0.4941 | 0.008762 |  | 0.5284 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_strict_product_plus |  | PASS | 0.5081 | 0.02603 |  | 0.5361 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | PASS | 0.4501 | 0.01195 |  | 0.5263 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_synth_degrade_equilibrium |  | PASS | 0.5554 | 0.007926 |  | 0.5087 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | PASS | 0.4664 | 0.01725 |  | 0.525 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | PASS | 0.4739 | 0.002559 |  | 0.5079 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | PASS | 0.4716 | 0.00221 |  | 0.5271 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | PASS | 0.4685 | 0.002485 |  | 0.5338 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | PASS | 0.4759 | 0.003047 |  | 0.5172 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | PASS | 0.477 | 0.004238 |  | 0.5046 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | PASS | 0.5031 | 0.007086 |  | 0.5936 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_oscillator |  | PASS | 0.5146 | 0.007419 |  | 0.6394 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | PASS | 0.4759 | 0.006417 |  | 0.5044 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | PASS | 0.47 | 0.001721 |  | 0.4963 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.4784 | 0.002001 |  | 0.5019 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | PASS | 0.4973 | 0.002696 |  | 0.4999 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | PASS | 0.4848 | 0.004143 |  | 0.5164 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | PASS | 0.4927 | 0.002203 |  | 0.496 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | PASS | 0.4939 | 0.002568 |  | 0.5166 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | PASS | 0.483 | 0.004828 |  | 0.5024 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | PASS | 0.462 | 0.002074 |  | 0.5179 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_blbr |  | PASS | 0.4925 | 0.01913 |  | 0.5132 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_bond_wildcards |  | PASS | 0.4956 | 0.004969 |  | 0.5141 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | PASS | 0.4857 | 0.004289 |  | 0.5181 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | PASS | 0.4895 | 0.001918 |  | 0.5097 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | PASS | 0.4834 | 0.004723 |  | 0.5111 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | PASS | 0.4724 | 0.005018 |  | 0.5544 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_complex_seed |  | PASS | 0.4695 | 0.005745 |  | 0.536 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | PASS | 0.5318 | 0.002484 |  | 0.5389 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_continue |  | PASS | 0.4686 | 0.01715 |  | 0.5087 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_cooperative_binding |  | PASS | 0.3973 | 0.0291 |  | 0.5193 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | PASS | 0.4352 | 0.002917 |  | 0.5135 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | PASS | 0.4239 | 0.01103 |  | 0.5227 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | PASS | 0.4918 | 0.002502 |  | 0.5345 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | PASS | 0.4827 | 0.005132 |  | 0.5395 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | PASS | 0.4466 | 0.003504 |  | 0.5279 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | PASS | 0.4927 | 0.002383 |  | 0.5198 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | PASS | 0.4867 | 0.003923 |  | 0.5293 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | PASS | 0.4983 | 0.004337 |  | 0.5352 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.5189 | 0.01022 |  | 0.5312 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_pattern_sym_nonreacting |  | PASS | 0.5552 | 0.009682 |  | 0.5142 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_sym_obs |  | PASS | 0.5059 | 0.1206 |  | 0.3677 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_unimol_unbind_sym |  | PASS | 0.4883 | 0.004418 |  | 0.5112 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multisite_phospho |  | PASS | 0.4664 | 0.1001 |  | 0.3861 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | PASS | 0.4368 | 0.003218 |  | 0.5027 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_perturbation |  | PASS | 0.6263 | 0.01145 |  | 0.6575 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_population_map |  | PASS | 0.5025 | 0.006979 |  | 0.6178 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_push_pull |  | PASS | 0.5362 | 0.06118 |  | 0.5846 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_dimerization |  | PASS | 0.4983 | 0.05744 |  | 0.5939 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | PASS | 0.4948 | 0.006273 |  | 0.6643 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_ring_closure |  | PASS | 0.5248 | 0.005446 |  | 0.5539 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | PASS | 0.4948 | 0.00953 |  | 0.5769 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_species_vs_molecules |  | PASS | 0.4864 | 0.003549 |  | 0.6469 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | PASS | 0.5385 | 0.003272 |  | 0.6041 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_stiff_system |  | PASS | 0.4227 | 0.06828 |  | 0.3343 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | PASS | 0.4921 | 0.002816 |  | 0.6531 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | PASS | 0.5278 | 0.02469 |  | 0.5411 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_total_rate |  | PASS | 0.6497 | 0.003064 |  | 0.5102 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | PASS | 0.6519 | 0.03364 |  | 0.5295 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | PASS | 0.4653 | 0.01613 |  | 0.5131 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_linear_polymer |  | PASS | 0.4997 | 0.008501 |  | 0.5091 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | PASS | 0.5005 | 0.3438 |  | 0.5437 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_long_polymer |  | PASS | 0.4913 | 0.2214 |  | 0.4431 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | PASS | 0.4748 | 0.1568 |  | 0.4059 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.4704 | 0.143 |  | 0.3874 | PASS |

Structure not shown on 1 of 227 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

