## bngsim-nfsim: BNGsim's NFsim (nf_reject) vs standalone NFsim, as BioNetGen runs it: network-free on BNG-XML

227 of 227 models have a correctness result: BAD_TEST 1, PASS 207, REFERENCE_FAILED 4, TIMEOUT 15.
Timed where both agreed: 207 models.
- nfsim/nf_reject own solve per trajectory (start-up left out), geometric mean 1.46 (95% CI 1.32-1.62; 207 models)
- nfsim/nf_reject per trajectory, nfsim a fresh process each (start-up included), geometric mean 14.5 (95% CI 10.8-19.5; 207 models)

| model | species | finding | nf_reject pre-sim s | nf_reject solve s per trajectory | nfsim pre-sim s | nfsim solve s per trajectory | timing |
|---|---:|---|---:|---:|---:|---:|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 0.4942 | 0.007187 |  | 0.6478 | PASS |
| bngl_library.gardner2000 |  | PASS | 0.497 | 0.006944 |  | 0.6832 | PASS |
| bngl_library.hbf1998_semiconductor_exciton |  | PASS | 0.4752 | 0.07523 |  | 0.6134 | PASS |
| bngl_library.i1988_metabolic_pathway |  | PASS | 0.728 | 0.07621 |  | 0.6352 | PASS |
| bngl_library.krishna2006 |  | PASS | 0.4898 | 0.243 |  | 0.548 | PASS |
| bngl_library.m01_exp_decay |  | PASS | 0.4677 | 0.001135 |  | 0.6398 | PASS |
| bngl_library.m02_logistic |  | PASS | 0.6474 | 0.002477 |  | 0.6552 | PASS |
| bngl_library.m03_lotka_volterra |  | PASS | 0.5127 | 0.003959 |  | 0.6644 | PASS |
| bngl_library.m04_mass_action_branch |  | PASS | 0.4754 | 0.002329 |  | 0.6553 | PASS |
| bngl_library.m06_feedback |  | PASS | 0.4049 | 0.006127 |  | 0.6803 | PASS |
| bngl_library.m08_bertalanffy |  | PASS | 0.6336 | 0.2412 |  | 0.4675 | PASS |
| bngl_library.m09_a_plus_b_to_c |  | PASS | 0.503 | 0.003345 |  | 0.6519 | PASS |
| bngl_library.m11_monod_chemostat |  | PASS | 0.5076 | 0.0971 |  | 0.6182 | PASS |
| bngl_library.m12_toy_mass_action |  | PASS | 0.4697 | 0.003909 |  | 0.6467 | PASS |
| bngl_library.m14_michaelis_menten_prod_deg |  | PASS | 0.6686 | 0.0041 |  | 0.5191 | PASS |
| bngl_library.m15_tryptophan_operon |  | PASS | 0.646 | 0.006385 |  | 0.5274 | PASS |
| bngl_library.m18_goodwin |  | PASS | 0.4749 | 0.003031 |  | 0.5193 | PASS |
| bngl_library.m19_rm_predator_prey |  | PASS | 0.4694 | 0.003323 |  | 0.5118 | PASS |
| bngl_library.m20_briggs_haldane |  | PASS | 0.6304 | 0.00391 |  | 0.5427 | PASS |
| bngl_library.m22_brusselator |  | PASS | 0.4655 | 0.003022 |  | 0.5164 | PASS |
| bngl_library.m23_mwc |  | PASS | 0.901 | 2.068 |  | 1.986 | PASS |
| bngl_library.mangan2003_coherentffl_and |  | PASS | 0.633 | 0.003974 |  | 0.5448 | PASS |
| bngl_library.ms2007_mm_to_gma |  | PASS | 0.6254 | 0.02665 |  | 0.5397 | PASS |
| bngl_library.ozbudak2004_lacoperon_simplified |  | PASS | 0.6353 | 0.002997 |  | 0.5164 | PASS |
| bngl_library.p2011_linear_pathway_mm |  | PASS | 0.4949 | 0.002883 |  | 0.5036 | PASS |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | PASS | 0.4836 | 0.002525 |  | 0.5051 | PASS |
| bngl_library.s1987_a1_exponential |  | PASS | 0.4859 | 0.001135 |  | 0.5007 | PASS |
| bngl_library.s1987_a4_logistic |  | PASS | 0.4621 | 0.002126 |  | 0.4982 | PASS |
| bngl_library.s1987_b1_lotka_volterra |  | PASS | 0.4721 | 0.1051 |  | 0.3728 | PASS |
| bngl_library.s1987_b2_linear_chain |  | PASS | 0.4665 | 0.007546 |  | 0.5234 | PASS |
| bngl_library.s1987_b3_nonlinear_chain |  | PASS | 0.4618 | 0.002787 |  | 0.5685 | PASS |
| bngl_library.s1987_c1_decay_chain |  | PASS | 0.4916 | 0.005342 |  | 0.5201 | PASS |
| bngl_library.s1987_c2_decay_chain2 |  | PASS | 0.5201 | 0.004132 |  | 0.5289 | PASS |
| bngl_library.s1987_c3_parabolic_pde |  | PASS | 0.5476 | 0.006167 |  | 0.5358 | PASS |
| bngl_library.s1988_monod_chemostat |  | PASS | 0.4681 | 0.003157 |  | 0.5209 | PASS |
| bngl_library.selkov1968_glycolyticoscillator |  | PASS | 0.5255 | 0.002892 |  | 0.5897 | PASS |
| bngl_library.v1988b_gma_to_ssystem |  | PASS | 0.4638 | 0.002752 |  | 0.5136 | PASS |
| bngl_models.my_models.nf.ba_mma_v1 |  | PASS | 1.17 | 2.674 |  | 3.21 | PASS |
| bngl_models.my_models.nf.blbr_immobilization_simple |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v10 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v9 |  | PASS | 1.544 | 0.8937 |  | 1.236 | PASS |
| bngl_models.my_models.nf.demo |  | PASS | 0.9354 | 0.05668 |  | 0.5771 | PASS |
| bngl_models.my_models.nf.egfr_oligo_v2 |  | PASS | 1.143 | 1.378 |  | 1.383 | PASS |
| bngl_models.my_models.nf.fcr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.gene_expr_func_2 |  | REFERENCE_FAILED (nfsim: ValueError: the number of columns changed from 5 to 7 at row 4860; use `usecols` to select a subset and avoid this error) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.nf.il7_carmen |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | PASS | 1.203 | 4.295 |  | 4.076 | PASS |
| bngl_models.my_models.nf.local_func_bug |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.mm_approx |  | PASS | 1.286 | 0.007395 |  | 0.6576 | PASS |
| bngl_models.my_models.nf.nlbr_v2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.6757 | 0.5406 |  | 0.7242 | PASS |
| bngl_models.my_models.nf.probsp |  | PASS | 0.9843 | 3.526 |  | 3.077 | PASS |
| bngl_models.my_models.nf.rab_01 |  | PASS | 0.9064 | 0.01029 |  | 0.5246 | PASS |
| bngl_models.my_models.nf.rag_ragulator_assembly |  | PASS | 0.5877 | 0.3041 |  | 0.5546 | PASS |
| bngl_models.my_models.nf.rings |  | PASS | 1.294 | 1.22 |  | 1.242 | PASS |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | REFERENCE_FAILED (nfsim: RuntimeError: BNG2.pl/NFsim failed: ABORT: /tmp/wish/bench-job-2ei33d7y/nfsim/nfsim/bngpath/bin/NFsim -xml ./model_nfp0.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.nf.simple_model_1 |  | PASS | 1.015 | 0.01561 |  | 0.6043 | PASS |
| bngl_models.my_models.nf.test_8 |  | PASS | 0.5333 | 0.005424 |  | 0.6547 | PASS |
| bngl_models.my_models.nf.test_tfun_2 |  | PASS | 0.5325 | 0.3416 |  | 0.5828 | PASS |
| bngl_models.my_models.nf.testtlbr_v2 |  | PASS | 1.091 | 1.696 |  | 1.783 | PASS |
| bngl_models.my_models.nf.tlbr_8 |  | PASS | 0.6675 | 0.314 |  | 0.549 | PASS |
| bngl_models.my_models.nf.xlink_v4_1 |  | BAD_TEST (nf_reject, nfsim: SimulationError: NFsim initialization failed: NfsimSimulator: Failed to load XML file: /tmp/wish/bench-job-_gkun331/xml.) |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.nf.zeroorderrxn |  | PASS | 0.4901 | 0.01652 |  | 0.5812 | PASS |
| bngl_models.my_models.ode.ad_3_state_free_expanding_nfs |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ampk_mtorc1_ulk1_v2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.azd8055 |  | PASS | 0.5503 | 0.06436 |  | 0.5958 | PASS |
| bngl_models.my_models.ode.blbr_with_immobilization_2ndtest |  | PASS | 0.455 | 1.898 |  | 1.937 | PASS |
| bngl_models.my_models.ode.bsa_v4 |  | PASS | 1.29 | 1.317 |  | 1.502 | PASS |
| bngl_models.my_models.ode.bsa_v6 |  | PASS | 1.582 | 4.179 |  | 4.284 | PASS |
| bngl_models.my_models.ode.cd3_cd28_bispecificab_v1 |  | REFERENCE_FAILED (nfsim: RuntimeError: BNG2.pl/NFsim failed: ABORT: /tmp/wish/bench-job-giu_d_ud/nfsim/nfsim/bngpath/bin/NFsim -xml ./model_nfp0.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.debug |  | PASS | 0.6595 | 2.211 |  | 1.957 | PASS |
| bngl_models.my_models.ode.debug_v3 |  | PASS | 0.537 | 0.9113 |  | 0.9385 | PASS |
| bngl_models.my_models.ode.error |  | PASS | 0.9751 | 0.09153 |  | 0.361 | PASS |
| bngl_models.my_models.ode.gw80_2 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.lengthdist |  | PASS | 0.5832 | 0.4492 |  | 0.7052 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | PASS | 0.4862 | 0.005755 |  | 0.4989 | PASS |
| bngl_models.my_models.ode.overlap_rules2 |  | REFERENCE_FAILED (nfsim: crashed: unreadable result (JSONDecodeError: Expecting value: line 1 column 1 (char 0); stopped in: ensemble of 100)) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.overlapping_rules |  | PASS | 1.031 | 0.552 |  | 0.7793 | PASS |
| bngl_models.my_models.ode.population_scaling |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.rab_v15.mlrules |  | PASS | 1.173 | 0.7983 |  | 0.9104 | PASS |
| bngl_models.my_models.ode.scaffold |  | PASS | 0.5682 | 0.05119 |  | 0.5443 | PASS |
| bngl_models.my_models.ode.scaling_example |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.sir_3 |  | PASS | 0.4318 | 0.01255 |  | 0.5114 | PASS |
| bngl_models.my_models.ode.testrings_wsh |  | PASS | 0.498 | 0.2891 |  | 0.5391 | PASS |
| bngl_models.my_models.ode.them_and_nm |  | PASS | 1.169 | 5.839 |  | 5.92 | PASS |
| bngl_models.my_models.ode.voodoo |  | PASS | 0.5005 | 8.048 |  | 7.364 | PASS |
| curated.creamer_2012 |  | PASS | 4.736 | 0.4613 |  | 2.058 | PASS |
| rulehub.bench_rulehub.example3_fit__patched |  | PASS | 1.287 | 3.181 |  | 2.911 | PASS |
| rulehub.bench_rulehub.tcr_gen20ind9 |  | PASS | 1.826 | 7.758 |  | 6.706 | PASS |
| rulehub.bench_rulehub.tcr_iter28p4h2 |  | PASS | 1.838 | 6.928 |  | 7.071 | PASS |
| rulehub.bench_rulehub.tcr_iter9p44 |  | PASS | 1.89 | 7.123 |  | 6.189 | PASS |
| rulehub.published.goldstein1980.blbr_heterogeneity_goldstein1980 |  | PASS | 0.6691 | 0.2449 |  | 0.5083 | PASS |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | PASS | 0.4891 | 0.1114 |  | 0.384 | PASS |
| rulehub.published.mitra2019.14-receptor-nf.fit_pso.receptor_nf_iter91p28 |  | PASS | 0.4651 | 0.02591 |  | 0.5287 | PASS |
| rulehub.published.mitra2019.26-tcr-sens.fit_ss.fit_edited |  | PASS | 0.6616 | 0.02948 |  | 0.5878 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_ade.jobs_tofit_gen48ind13 |  | PASS | 0.4876 | 5.839 |  | 6.528 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_de.jobs_tofit_gen34ind26 |  | PASS | 0.6573 | 5.697 |  | 6.404 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_pso.jobs_tofit_iter44p17 |  | PASS | 0.5498 | 5.572 |  | 6.282 | PASS |
| rulehub.published.mitra2019.30-jobs.jobs_ground |  | PASS | 0.6559 | 10.31 |  | 12.83 | PASS |
| rulehub.published.modelzap.model_zap |  | PASS | 2.818 | 8.003 |  | 8.615 | PASS |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | PASS | 0.503 | 7.788 |  | 6.407 | PASS |
| rulehub.published.posner2004.blbr_cooperativity_posner2004 |  | PASS | 1.077 | 0.939 |  | 1.046 | PASS |
| rulehub.published.thomas2016.example6_ground_truth |  | PASS | 0.6499 | 0.1448 |  | 0.3891 | PASS |
| rulehub.published.yang2008.tlbr_yang2008 |  | PASS | 0.4271 | 0.2122 |  | 0.4684 | PASS |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | PASS | 0.406 | 1.45 |  | 1.43 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.hbf1998_brusselator |  | PASS | 0.4705 | 0.06418 |  | 0.5815 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.lipniacki2006 |  | PASS | 0.5189 | 0.0403 |  | 0.5493 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | PASS | 0.4831 | 0.01181 |  | 0.5154 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a |  | PASS | 0.4936 | 0.01627 |  | 0.5015 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_1 |  | PASS | 0.4785 | 0.09123 |  | 0.57 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | PASS | 0.4805 | 0.003305 |  | 0.4966 | PASS |
| rulemonkey.tests.models.corpus.a_plus_b_rings |  | PASS | 0.5177 | 0.07617 |  | 0.5525 | PASS |
| rulemonkey.tests.models.corpus.anx_noactivity |  | PASS | 0.6723 | 0.1785 |  | 0.434 | PASS |
| rulemonkey.tests.models.corpus.basictlbr |  | PASS | 1.011 | 0.01546 |  | 0.5254 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004 |  | PASS | 1.171 | 0.9402 |  | 1.047 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004_rings |  | PASS | 1.137 | 0.8611 |  | 0.9594 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_dembo1978_monovalent_inhibitor |  | PASS | 0.6643 | 3.285 |  | 3.13 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_heterogeneity_goldstein1980 |  | PASS | 0.6439 | 0.248 |  | 0.5019 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | PASS | 0.5357 | 7.667 |  | 6.396 | PASS |
| rulemonkey.tests.models.corpus.blbr |  | PASS | 0.6388 | 1.466 |  | 1.377 | PASS |
| rulemonkey.tests.models.corpus.e1 |  | PASS | 0.4702 | 3.777 |  | 2.985 | PASS |
| rulemonkey.tests.models.corpus.e2 |  | PASS | 0.685 | 5.03 |  | 4.258 | PASS |
| rulemonkey.tests.models.corpus.e3 |  | PASS | 0.7092 | 6.725 |  | 5.388 | PASS |
| rulemonkey.tests.models.corpus.e4 |  | PASS | 0.5736 | 7.596 |  | 6.479 | PASS |
| rulemonkey.tests.models.corpus.e5 |  | PASS | 0.7477 | 9.719 |  | 7.786 | PASS |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.644 | 11.12 |  | 8.96 | PASS |
| rulemonkey.tests.models.corpus.e7 |  | PASS | 0.6046 | 12.63 |  | 10.29 | PASS |
| rulemonkey.tests.models.corpus.e8 |  | PASS | 0.6535 | 14.27 |  | 11.74 | PASS |
| rulemonkey.tests.models.corpus.e9 |  | PASS | 0.5973 | 14.69 |  | 12.81 | PASS |
| rulemonkey.tests.models.corpus.egfr_net |  | PASS | 0.6926 | 2.791 |  | 2.834 | PASS |
| rulemonkey.tests.models.corpus.egfr_nf_iter5p12h10 |  | PASS | 1.266 | 6.194 |  | 5.14 | PASS |
| rulemonkey.tests.models.corpus.example2_fit |  | PASS | 1.357 | 8.069 |  | 6.353 | PASS |
| rulemonkey.tests.models.corpus.example3_fit |  | PASS | 1.069 | 3.169 |  | 2.926 | PASS |
| rulemonkey.tests.models.corpus.fceri_ji |  | PASS | 0.7659 | 10.17 |  | 8.427 | PASS |
| rulemonkey.tests.models.corpus.gene_expr_func |  | PASS | 0.4812 | 0.002847 |  | 0.5257 | PASS |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | PASS | 0.5313 | 0.2904 |  | 0.4861 | PASS |
| rulemonkey.tests.models.corpus.mlnr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.nfsim_aggregation_gelation |  | PASS | 0.5481 | 1.466 |  | 1.418 | PASS |
| rulemonkey.tests.models.corpus.nfsim_coarse_graining |  | PASS | 0.4843 | 0.01179 |  | 0.5226 | PASS |
| rulemonkey.tests.models.corpus.nfsim_dynamic_compartments |  | PASS | 0.394 | 0.01539 |  | 0.5158 | PASS |
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | PASS | 0.5223 | 0.003105 |  | 0.517 | PASS |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | PASS | 0.4835 | 0.005296 |  | 0.5143 | PASS |
| rulemonkey.tests.models.corpus.oscsystem |  | PASS | 0.4416 | 0.6992 |  | 0.8071 | PASS |
| rulemonkey.tests.models.corpus.poly |  | PASS | 0.6312 | 0.1539 |  | 0.4486 | PASS |
| rulemonkey.tests.models.corpus.pushpull |  | PASS | 0.4377 | 6.223 |  | 4.643 | PASS |
| rulemonkey.tests.models.corpus.receptor_nf_iter36p0h3 |  | PASS | 0.4712 | 0.02888 |  | 0.52 | PASS |
| rulemonkey.tests.models.corpus.rm_tlbr |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.simple_nfsim |  | PASS | 0.4702 | 1.261 |  | 1.185 | PASS |
| rulemonkey.tests.models.corpus.st |  | PASS | 0.3849 | 0.009463 |  | 0.5151 | PASS |
| rulemonkey.tests.models.corpus.st_multi_1 |  | PASS | 0.6373 | 0.06239 |  | 0.5637 | PASS |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.4762 | 0.134 |  | 0.3808 | PASS |
| rulemonkey.tests.models.corpus.stiff |  | PASS | 0.6269 | 0.6918 |  | 0.8205 | PASS |
| rulemonkey.tests.models.corpus.t3 |  | TIMEOUT (nf_reject, nfsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.tcr |  | PASS | 1.862 | 10.52 |  | 9.689 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen20ind9 |  | PASS | 1.844 | 0.789 |  | 1.232 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen27ind33 |  | PASS | 1.754 | 0.8362 |  | 1.252 | PASS |
| rulemonkey.tests.models.corpus.toy_jim |  | PASS | 0.5045 | 0.1395 |  | 0.3952 | PASS |
| rulemonkey.tests.models.corpus.tutorial_example |  | PASS | 0.6716 | 0.03492 |  | 0.5388 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_addbond_connected |  | PASS | 0.5317 | 0.005298 |  | 0.5303 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_localfcn_multisite |  | PASS | 0.483 | 0.01097 |  | 0.5156 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_multimol_unimol |  | PASS | 0.6477 | 0.007725 |  | 0.5254 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_shorthand_embed |  | PASS | 0.6438 | 0.00933 |  | 0.5216 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_strict_product_plus |  | PASS | 0.4899 | 0.02913 |  | 0.5488 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | PASS | 0.5001 | 0.01334 |  | 0.5047 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_synth_degrade_equilibrium |  | PASS | 0.4648 | 0.01004 |  | 0.5253 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | PASS | 0.4678 | 0.01806 |  | 0.5102 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | PASS | 0.499 | 0.003202 |  | 0.5184 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | PASS | 0.6237 | 0.001946 |  | 0.5441 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | PASS | 0.5745 | 0.002053 |  | 0.5326 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | PASS | 0.4343 | 0.003459 |  | 0.5957 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | PASS | 0.6321 | 0.00511 |  | 0.5604 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | PASS | 0.6594 | 0.005053 |  | 0.5159 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_oscillator |  | PASS | 0.4768 | 0.005074 |  | 0.5266 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | PASS | 0.4714 | 0.008087 |  | 0.6229 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | PASS | 0.6255 | 0.001844 |  | 0.5079 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.4773 | 0.002343 |  | 0.5092 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | PASS | 0.4951 | 0.003146 |  | 0.5648 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | PASS | 0.5205 | 0.005581 |  | 0.5888 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | PASS | 0.4729 | 0.002883 |  | 0.6442 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | PASS | 0.4732 | 0.002737 |  | 0.5635 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | PASS | 0.6598 | 0.004864 |  | 0.5276 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | PASS | 0.521 | 0.001804 |  | 0.4999 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_blbr |  | PASS | 0.5375 | 0.02108 |  | 0.5144 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_bond_wildcards |  | PASS | 0.5002 | 0.005745 |  | 0.5257 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | PASS | 0.6573 | 0.004282 |  | 0.52 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | PASS | 0.6362 | 0.002245 |  | 0.581 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | PASS | 0.479 | 0.004397 |  | 0.536 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | PASS | 0.4755 | 0.005718 |  | 0.5627 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_complex_seed |  | PASS | 0.4711 | 0.006354 |  | 0.5673 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | PASS | 0.6261 | 0.001985 |  | 0.5177 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_continue |  | PASS | 0.4666 | 0.01553 |  | 0.5106 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_cooperative_binding |  | PASS | 0.4766 | 0.0294 |  | 0.5356 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | PASS | 0.4381 | 0.002961 |  | 0.5187 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | PASS | 0.4708 | 0.0112 |  | 0.533 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | PASS | 0.4556 | 0.002359 |  | 0.5869 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | PASS | 0.495 | 0.005094 |  | 0.5475 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | PASS | 0.4907 | 0.00368 |  | 0.5048 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | PASS | 0.5193 | 0.002367 |  | 0.5483 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | PASS | 0.513 | 0.004997 |  | 0.615 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | PASS | 0.6324 | 0.003963 |  | 0.5119 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.6321 | 0.01135 |  | 0.5457 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_pattern_sym_nonreacting |  | PASS | 0.4638 | 0.01131 |  | 0.5157 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_sym_obs |  | PASS | 0.509 | 0.1131 |  | 0.3656 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_unimol_unbind_sym |  | PASS | 0.4707 | 0.004942 |  | 0.543 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multisite_phospho |  | PASS | 0.55 | 0.1054 |  | 0.3836 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | PASS | 0.4757 | 0.005001 |  | 0.57 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_perturbation |  | PASS | 0.5424 | 0.01072 |  | 0.5057 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_population_map |  | PASS | 0.4752 | 0.006058 |  | 0.5141 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_push_pull |  | PASS | 0.5086 | 0.06745 |  | 0.5695 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_dimerization |  | PASS | 0.5145 | 0.06248 |  | 0.5621 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | PASS | 0.6507 | 0.005378 |  | 0.584 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_ring_closure |  | PASS | 0.5232 | 0.006637 |  | 0.6353 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | PASS | 0.5311 | 0.009583 |  | 0.5223 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_species_vs_molecules |  | PASS | 0.4897 | 0.003325 |  | 0.5403 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | PASS | 0.545 | 0.002338 |  | 0.5229 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_stiff_system |  | PASS | 0.6333 | 0.07735 |  | 0.3303 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | PASS | 0.4571 | 0.002321 |  | 0.5135 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | PASS | 0.6359 | 0.02125 |  | 0.5351 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_total_rate |  | PASS | 0.4697 | 0.002869 |  | 0.5359 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | PASS | 0.4723 | 0.03295 |  | 0.5204 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | PASS | 0.4603 | 0.01332 |  | 0.5142 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_linear_polymer |  | PASS | 0.4906 | 0.009475 |  | 0.5192 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | PASS | 0.4134 | 0.315 |  | 0.5326 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_long_polymer |  | PASS | 0.4686 | 0.2317 |  | 0.4386 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | PASS | 0.5277 | 0.1599 |  | 0.3899 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.4917 | 0.1286 |  | 0.3796 | PASS |

Structure not shown on 1 of 227 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

