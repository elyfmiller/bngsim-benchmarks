## rm-nfsim: RuleMonkey vs NFsim: BNGsim's two network-free engines (nf_exact vs nf_reject), standalone NFsim the tiebreaker and timed beside them

227 of 227 models have a correctness result: EXCEPTION 3, PASS 204, TIMEOUT 20.
Timed where both agreed: 204 models.
- nf_reject/nf_exact warm solve, geometric mean 1.21 (95% CI 1.11-1.31; 204 models)
- nf_reject/nf_exact own solve per trajectory (start-up left out), geometric mean 0.777 (95% CI 0.725-0.834; 204 models)
- nf_reject/nf_exact pre-simulation, geometric mean 1.01 (95% CI 1-1.01; 204 models)
- nfsim/nf_exact own solve per trajectory (start-up left out), geometric mean 1.15 (95% CI 1.02-1.29; 204 models)
- nfsim/nf_exact per trajectory, nfsim a fresh process each (start-up included), geometric mean 18.2 (95% CI 12.9-25.6; 204 models)
- nfsim/nf_reject own solve per trajectory (start-up left out), geometric mean 1.48 (95% CI 1.33-1.64; 204 models)
- nfsim/nf_reject per trajectory, nfsim a fresh process each (start-up included), geometric mean 15.1 (95% CI 11.2-20.3; 204 models)

| model | species | finding | nf_exact pre-sim s | nf_exact solve s per trajectory | nf_reject pre-sim s | nf_reject solve s per trajectory | nfsim pre-sim s | nfsim solve s per trajectory | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 0.4911 | 0.003353 | 0.49 | 0.005776 |  | 0.5008 | PASS |
| bngl_library.gardner2000 |  | PASS | 0.4053 | 0.004799 | 0.405 | 0.004712 |  | 0.5022 | PASS |
| bngl_library.hbf1998_semiconductor_exciton |  | PASS | 0.4422 | 0.023 | 0.442 | 0.05666 |  | 0.3313 | PASS |
| bngl_library.i1988_metabolic_pathway |  | PASS | 0.4186 | 0.1374 | 0.4253 | 0.0502 |  | 0.3478 | PASS |
| bngl_library.krishna2006 |  | PASS | 0.5043 | 0.4369 | 0.5019 | 0.2463 |  | 0.5436 | PASS |
| bngl_library.m01_exp_decay |  | PASS | 0.4528 | 0.0004868 | 0.4514 | 0.0009803 |  | 0.5267 | PASS |
| bngl_library.m02_logistic |  | PASS | 0.464 | 0.001144 | 0.4633 | 0.002008 |  | 0.5503 | PASS |
| bngl_library.m03_lotka_volterra |  | PASS | 0.6262 | 0.001435 | 0.6278 | 0.00285 |  | 0.5062 | PASS |
| bngl_library.m04_mass_action_branch |  | PASS | 0.476 | 0.000567 | 0.477 | 0.001601 |  | 0.5069 | PASS |
| bngl_library.m06_feedback |  | PASS | 0.6206 | 0.004217 | 0.6206 | 0.004837 |  | 0.5137 | PASS |
| bngl_library.m08_bertalanffy |  | PASS | 0.5238 | 0.3423 | 0.5227 | 0.2413 |  | 0.4693 | PASS |
| bngl_library.m09_a_plus_b_to_c |  | PASS | 0.4599 | 0.0009686 | 0.4604 | 0.002389 |  | 0.5573 | PASS |
| bngl_library.m11_monod_chemostat |  | PASS | 0.4649 | 0.1419 | 0.4625 | 0.06358 |  | 0.34 | PASS |
| bngl_library.m12_toy_mass_action |  | PASS | 0.6252 | 0.001233 | 0.6266 | 0.002971 |  | 0.5103 | PASS |
| bngl_library.m14_michaelis_menten_prod_deg |  | PASS | 0.4709 | 0.003209 | 0.4699 | 0.003363 |  | 0.5053 | PASS |
| bngl_library.m15_tryptophan_operon |  | PASS | 0.4846 | 0.002875 | 0.4869 | 0.005831 |  | 0.5295 | PASS |
| bngl_library.m18_goodwin |  | PASS | 0.4114 | 0.001637 | 0.4123 | 0.002878 |  | 0.5179 | PASS |
| bngl_library.m19_rm_predator_prey |  | PASS | 0.4661 | 0.001585 | 0.4671 | 0.003518 |  | 0.5729 | PASS |
| bngl_library.m20_briggs_haldane |  | PASS | 0.6394 | 0.002707 | 0.641 | 0.003973 |  | 0.526 | PASS |
| bngl_library.m22_brusselator |  | PASS | 0.4628 | 0.001721 | 0.4632 | 0.003035 |  | 0.5966 | PASS |
| bngl_library.m23_mwc |  | PASS | 0.9586 | 5.518 | 0.9607 | 2.014 |  | 1.972 | PASS |
| bngl_library.mangan2003_coherentffl_and |  | PASS | 0.5482 | 0.00122 | 0.5489 | 0.003562 |  | 0.4932 | PASS |
| bngl_library.ms2007_mm_to_gma |  | PASS | 0.64 | 0.03986 | 0.6368 | 0.02562 |  | 0.5337 | PASS |
| bngl_library.ozbudak2004_lacoperon_simplified |  | PASS | 0.5244 | 0.001149 | 0.5245 | 0.002883 |  | 0.4991 | PASS |
| bngl_library.p2011_linear_pathway_mm |  | PASS | 0.5528 | 0.001125 | 0.5527 | 0.002481 |  | 0.4919 | PASS |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | PASS | 0.6238 | 0.00188 | 0.6248 | 0.002839 |  | 0.5003 | PASS |
| bngl_library.s1987_a1_exponential |  | PASS | 0.6111 | 0.0006536 | 0.6095 | 0.001198 |  | 0.4945 | PASS |
| bngl_library.s1987_a4_logistic |  | PASS | 0.6168 | 0.001794 | 0.6158 | 0.002589 |  | 0.5238 | PASS |
| bngl_library.s1987_b1_lotka_volterra |  | PASS | 0.4699 | 0.09038 | 0.469 | 0.1055 |  | 0.373 | PASS |
| bngl_library.s1987_b2_linear_chain |  | PASS | 0.6411 | 0.007169 | 0.6416 | 0.006946 |  | 0.5305 | PASS |
| bngl_library.s1987_b3_nonlinear_chain |  | PASS | 0.6251 | 0.001294 | 0.625 | 0.002652 |  | 0.5025 | PASS |
| bngl_library.s1987_c1_decay_chain |  | PASS | 0.536 | 0.002983 | 0.5401 | 0.005188 |  | 0.5206 | PASS |
| bngl_library.s1987_c2_decay_chain2 |  | PASS | 0.5467 | 0.001349 | 0.5526 | 0.003932 |  | 0.5103 | PASS |
| bngl_library.s1987_c3_parabolic_pde |  | PASS | 0.5522 | 0.003681 | 0.5593 | 0.006432 |  | 0.5316 | PASS |
| bngl_library.s1988_monod_chemostat |  | PASS | 0.4629 | 0.001573 | 0.463 | 0.002583 |  | 0.5234 | PASS |
| bngl_library.selkov1968_glycolyticoscillator |  | PASS | 0.4702 | 0.00128 | 0.4708 | 0.002597 |  | 0.5892 | PASS |
| bngl_library.v1988b_gma_to_ssystem |  | PASS | 0.6232 | 0.001082 | 0.6244 | 0.002609 |  | 0.4906 | PASS |
| bngl_models.my_models.nf.ba_mma_v1 |  | PASS | 1.19 | 2.546 | 1.191 | 2.773 |  | 3.193 | PASS |
| bngl_models.my_models.nf.blbr_immobilization_simple |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v10 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v9 |  | PASS | 1.293 | 0.438 | 1.308 | 0.9066 |  | 1.239 | PASS |
| bngl_models.my_models.nf.demo |  | PASS | 1.158 | 0.03786 | 1.159 | 0.04196 |  | 0.3133 | PASS |
| bngl_models.my_models.nf.egfr_oligo_v2 |  | PASS | 0.9347 | 2.426 | 0.9387 | 1.39 |  | 1.389 | PASS |
| bngl_models.my_models.nf.fcr |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.gene_expr_func_2 |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.il7_carmen |  | EXCEPTION (nf_reject: SimulationError: NFsim initialization failed: NfsimSimulator: Failed to load XML file: /tmp/wish/bench-job-dqjp71qw/xml/) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | PASS | 1.141 | 3.685 | 1.165 | 4.351 |  | 4.088 | PASS |
| bngl_models.my_models.nf.local_func_bug |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.mm_approx |  | PASS | 1.248 | 0.003819 | 1.25 | 0.005742 |  | 0.5095 | PASS |
| bngl_models.my_models.nf.nlbr_v2 |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.538 | 1.345 | 0.5367 | 0.5608 |  | 0.7219 | PASS |
| bngl_models.my_models.nf.probsp |  | PASS | 0.9566 | 2.548 | 0.9554 | 3.684 |  | 3.071 | PASS |
| bngl_models.my_models.nf.rab_01 |  | PASS | 1.246 | 0.005759 | 1.248 | 0.009799 |  | 0.5208 | PASS |
| bngl_models.my_models.nf.rag_ragulator_assembly |  | PASS | 0.5583 | 0.5839 | 0.5589 | 0.3324 |  | 0.5524 | PASS |
| bngl_models.my_models.nf.rings |  | PASS | 0.9195 | 0.6091 | 0.9185 | 1.051 |  | 1.243 | PASS |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | PASS | 1.016 | 1.751 | 1.018 | 5.112 |  | 4.324 | PASS |
| bngl_models.my_models.nf.simple_model_1 |  | PASS | 1.076 | 0.01224 | 1.077 | 0.01572 |  | 0.5271 | PASS |
| bngl_models.my_models.nf.test_8 |  | PASS | 0.6291 | 0.003741 | 0.6303 | 0.004101 |  | 0.5028 | PASS |
| bngl_models.my_models.nf.test_tfun_2 |  | PASS | 0.4894 | 0.1511 | 0.4863 | 0.342 |  | 0.5831 | PASS |
| bngl_models.my_models.nf.testtlbr_v2 |  | PASS | 0.9376 | 0.4435 | 0.9375 | 1.621 |  | 1.782 | PASS |
| bngl_models.my_models.nf.tlbr_8 |  | PASS | 0.5404 | 0.1318 | 0.5414 | 0.3239 |  | 0.5504 | PASS |
| bngl_models.my_models.nf.xlink_v4_1 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.zeroorderrxn |  | PASS | 0.5233 | 0.02156 | 0.5221 | 0.01443 |  | 0.5675 | PASS |
| bngl_models.my_models.ode.ad_3_state_free_expanding_nfs |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ampk_mtorc1_ulk1_v2 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.azd8055 |  | PASS | 0.4949 | 0.0589 | 0.4973 | 0.04272 |  | 0.3196 | PASS |
| bngl_models.my_models.ode.blbr_with_immobilization_2ndtest |  | PASS | 0.5672 | 6.511 | 0.5694 | 2.118 |  | 1.964 | PASS |
| bngl_models.my_models.ode.bsa_v4 |  | PASS | 1.133 | 0.4413 | 1.136 | 1.335 |  | 1.509 | PASS |
| bngl_models.my_models.ode.bsa_v6 |  | PASS | 1.318 | 1.859 | 1.333 | 4.61 |  | 4.333 | PASS |
| bngl_models.my_models.ode.cd3_cd28_bispecificab_v1 |  | PASS | 1.127 | 5.998 | 1.125 | 3.826 |  | 3.365 | PASS |
| bngl_models.my_models.ode.debug |  | PASS | 0.5573 | 4.801 | 0.5581 | 2.189 |  | 1.98 | PASS |
| bngl_models.my_models.ode.debug_v3 |  | PASS | 0.641 | 0.9317 | 0.6367 | 0.8925 |  | 0.9561 | PASS |
| bngl_models.my_models.ode.error |  | PASS | 1.263 | 0.07561 | 1.261 | 0.1129 |  | 0.3796 | PASS |
| bngl_models.my_models.ode.gw80_2 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.lengthdist |  | PASS | 0.5867 | 4.657 | 0.5961 | 0.4922 |  | 0.743 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | PASS | 0.6346 | 0.003156 | 0.6394 | 0.005626 |  | 0.5318 | PASS |
| bngl_models.my_models.ode.overlap_rules2 |  | PASS | 0.4646 | 0.006304 | 0.4673 | 0.008611 |  | 0.5951 | PASS |
| bngl_models.my_models.ode.overlapping_rules |  | PASS | 1.379 | 0.6232 | 1.383 | 0.7479 |  | 0.7854 | PASS |
| bngl_models.my_models.ode.population_scaling |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.rab_v15.mlrules |  | PASS | 1.046 | 1.408 | 1.049 | 0.7806 |  | 0.9275 | PASS |
| bngl_models.my_models.ode.scaffold |  | PASS | 0.4776 | 0.02092 | 0.4785 | 0.05275 |  | 0.5638 | PASS |
| bngl_models.my_models.ode.scaling_example |  | EXCEPTION (nf_exact, nf_reject: MemoryError: std::bad_alloc) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| bngl_models.my_models.ode.sir_3 |  | PASS | 0.5357 | 0.005885 | 0.5376 | 0.01119 |  | 0.5114 | PASS |
| bngl_models.my_models.ode.testrings_wsh |  | PASS | 0.529 | 0.3452 | 0.5338 | 0.3354 |  | 0.5471 | PASS |
| bngl_models.my_models.ode.them_and_nm |  | PASS | 1.188 | 5.278 | 1.197 | 5.682 |  | 6.053 | PASS |
| bngl_models.my_models.ode.voodoo |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| curated.creamer_2012 |  | PASS | 4.218 | 0.8987 | 4.828 | 0.4671 |  | 2.074 | PASS |
| rulehub.bench_rulehub.example3_fit__patched |  | PASS | 1.288 | 0.8393 | 1.283 | 3.051 |  | 2.917 | PASS |
| rulehub.bench_rulehub.tcr_gen20ind9 |  | PASS | 1.889 | 11.91 | 1.959 | 8.114 |  | 6.801 | PASS |
| rulehub.bench_rulehub.tcr_iter28p4h2 |  | PASS | 1.918 | 11.64 | 1.985 | 8.264 |  | 7.15 | PASS |
| rulehub.bench_rulehub.tcr_iter9p44 |  | PASS | 1.693 | 10.57 | 1.759 | 7.33 |  | 6.259 | PASS |
| rulehub.published.goldstein1980.blbr_heterogeneity_goldstein1980 |  | PASS | 0.8009 | 0.3103 | 0.8176 | 0.2368 |  | 0.5022 | PASS |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | PASS | 0.4813 | 0.09344 | 0.4825 | 0.1152 |  | 0.3818 | PASS |
| rulehub.published.mitra2019.14-receptor-nf.fit_pso.receptor_nf_iter91p28 |  | PASS | 0.6536 | 0.03344 | 0.6579 | 0.02651 |  | 0.5523 | PASS |
| rulehub.published.mitra2019.26-tcr-sens.fit_ss.fit_edited |  | PASS | 0.5912 | 0.03075 | 0.6264 | 0.02943 |  | 0.5699 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_ade.jobs_tofit_gen48ind13 |  | PASS | 0.5242 | 14.97 | 0.5142 | 5.207 |  | 6.533 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_de.jobs_tofit_gen34ind26 |  | PASS | 0.4799 | 14.5 | 0.4787 | 5.184 |  | 6.456 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_pso.jobs_tofit_iter44p17 |  | PASS | 0.6534 | 13.94 | 0.6496 | 5.002 |  | 6.267 | PASS |
| rulehub.published.mitra2019.30-jobs.jobs_ground |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulehub.published.modelzap.model_zap |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | PASS | 0.551 | 5.536 | 0.5523 | 7.9 |  | 6.413 | PASS |
| rulehub.published.posner2004.blbr_cooperativity_posner2004 |  | PASS | 1.14 | 1.126 | 1.153 | 0.844 |  | 1.054 | PASS |
| rulehub.published.thomas2016.example6_ground_truth |  | PASS | 0.4877 | 0.111 | 0.49 | 0.1475 |  | 0.3907 | PASS |
| rulehub.published.yang2008.tlbr_yang2008 |  | PASS | 0.6429 | 0.1384 | 0.6424 | 0.2182 |  | 0.4569 | PASS |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | PASS | 0.5328 | 0.6104 | 0.5328 | 1.382 |  | 1.432 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.hbf1998_brusselator |  | PASS | 0.5421 | 0.04904 | 0.5427 | 0.04279 |  | 0.3259 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.lipniacki2006 |  | PASS | 0.6276 | 0.06512 | 0.6247 | 0.03846 |  | 0.5337 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | PASS | 0.5351 | 0.007665 | 0.5381 | 0.01104 |  | 0.5473 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a |  | PASS | 0.6214 | 0.02116 | 0.6189 | 0.01503 |  | 0.5155 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_1 |  | PASS | 0.4687 | 0.09087 | 0.4697 | 0.06 |  | 0.3197 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | PASS | 0.4784 | 0.001672 | 0.4843 | 0.004043 |  | 0.5617 | PASS |
| rulemonkey.tests.models.corpus.a_plus_b_rings |  | PASS | 0.6422 | 0.1047 | 0.641 | 0.07738 |  | 0.5569 | PASS |
| rulemonkey.tests.models.corpus.anx_noactivity |  | PASS | 0.6611 | 0.1884 | 0.6624 | 0.1902 |  | 0.4415 | PASS |
| rulemonkey.tests.models.corpus.basictlbr |  | PASS | 1.016 | 0.006314 | 1.018 | 0.0159 |  | 0.5327 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004 |  | PASS | 1.149 | 1.137 | 1.161 | 0.9528 |  | 1.043 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004_rings |  | PASS | 1.075 | 1.04 | 1.083 | 0.8379 |  | 0.9722 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_dembo1978_monovalent_inhibitor |  | PASS | 0.5367 | 2.901 | 0.5371 | 3.332 |  | 2.993 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_heterogeneity_goldstein1980 |  | PASS | 0.6326 | 0.3212 | 0.6482 | 0.247 |  | 0.5041 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | PASS | 0.6674 | 5.491 | 0.6628 | 8.1 |  | 6.389 | PASS |
| rulemonkey.tests.models.corpus.blbr |  | PASS | 0.5254 | 0.5052 | 0.5255 | 1.438 |  | 1.392 | PASS |
| rulemonkey.tests.models.corpus.e1 |  | PASS | 0.5148 | 5.399 | 0.5117 | 3.852 |  | 3.006 | PASS |
| rulemonkey.tests.models.corpus.e2 |  | PASS | 0.651 | 6.554 | 0.6525 | 5.031 |  | 4.224 | PASS |
| rulemonkey.tests.models.corpus.e3 |  | PASS | 0.6611 | 8.124 | 0.6645 | 6.424 |  | 5.348 | PASS |
| rulemonkey.tests.models.corpus.e4 |  | PASS | 0.56 | 9.408 | 0.5672 | 8.145 |  | 6.506 | PASS |
| rulemonkey.tests.models.corpus.e5 |  | PASS | 0.4625 | 10.64 | 0.4709 | 8.969 |  | 7.718 | PASS |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.5586 | 11.51 | 0.5647 | 10.32 |  | 8.911 | PASS |
| rulemonkey.tests.models.corpus.e7 |  | PASS | 0.5898 | 12.37 | 0.6 | 11.66 |  | 10.17 | PASS |
| rulemonkey.tests.models.corpus.e8 |  | PASS | 0.7496 | 13.54 | 0.7586 | 13.17 |  | 11.73 | PASS |
| rulemonkey.tests.models.corpus.e9 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.egfr_net |  | PASS | 0.7395 | 4.761 | 0.7565 | 3.152 |  | 2.831 | PASS |
| rulemonkey.tests.models.corpus.egfr_nf_iter5p12h10 |  | PASS | 1.145 | 7.301 | 1.16 | 6.466 |  | 5.1 | PASS |
| rulemonkey.tests.models.corpus.example2_fit |  | PASS | 1.364 | 9.347 | 1.375 | 7.734 |  | 6.393 | PASS |
| rulemonkey.tests.models.corpus.example3_fit |  | PASS | 0.9908 | 0.8686 | 0.9874 | 3.215 |  | 2.892 | PASS |
| rulemonkey.tests.models.corpus.fceri_ji |  | PASS | 0.5479 | 16.9 | 0.5603 | 9.945 |  | 8.533 | PASS |
| rulemonkey.tests.models.corpus.gene_expr_func |  | PASS | 0.6341 | 0.0007351 | 0.6363 | 0.002522 |  | 0.5022 | PASS |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | PASS | 0.6705 | 0.1104 | 0.6772 | 0.2872 |  | 0.4837 | PASS |
| rulemonkey.tests.models.corpus.mlnr |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.nfsim_aggregation_gelation |  | PASS | 0.4878 | 1.779 | 0.4873 | 1.48 |  | 1.422 | PASS |
| rulemonkey.tests.models.corpus.nfsim_coarse_graining |  | PASS | 0.6366 | 0.01058 | 0.6428 | 0.01249 |  | 0.5125 | PASS |
| rulemonkey.tests.models.corpus.nfsim_dynamic_compartments |  | PASS | 0.637 | 0.02054 | 0.6354 | 0.01166 |  | 0.5095 | PASS |
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | PASS | 0.5091 | 0.0005047 | 0.5148 | 0.00261 |  | 0.5352 | PASS |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | PASS | 0.4674 | 0.004027 | 0.4709 | 0.005094 |  | 0.5189 | PASS |
| rulemonkey.tests.models.corpus.oscsystem |  | PASS | 0.4845 | 2.381 | 0.4821 | 0.7392 |  | 0.8059 | PASS |
| rulemonkey.tests.models.corpus.poly |  | PASS | 0.4708 | 0.2587 | 0.47 | 0.1543 |  | 0.452 | PASS |
| rulemonkey.tests.models.corpus.pushpull |  | PASS | 0.4811 | 8.708 | 0.4791 | 5.96 |  | 4.641 | PASS |
| rulemonkey.tests.models.corpus.receptor_nf_iter36p0h3 |  | PASS | 0.666 | 0.02734 | 0.6648 | 0.02949 |  | 0.5368 | PASS |
| rulemonkey.tests.models.corpus.rm_tlbr |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.simple_nfsim |  | PASS | 0.6397 | 1.661 | 0.6353 | 1.28 |  | 1.191 | PASS |
| rulemonkey.tests.models.corpus.st |  | PASS | 0.6207 | 0.009794 | 0.6212 | 0.009468 |  | 0.5481 | PASS |
| rulemonkey.tests.models.corpus.st_multi_1 |  | PASS | 0.4653 | 0.06105 | 0.4645 | 0.04263 |  | 0.3096 | PASS |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.4658 | 0.247 | 0.4638 | 0.1369 |  | 0.3796 | PASS |
| rulemonkey.tests.models.corpus.stiff |  | PASS | 0.4715 | 0.8934 | 0.4693 | 0.8559 |  | 0.8198 | PASS |
| rulemonkey.tests.models.corpus.t3 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.tcr |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.tcr_gen20ind9 |  | PASS | 1.658 | 0.9769 | 1.727 | 0.8257 |  | 1.218 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen27ind33 |  | PASS | 1.641 | 1.055 | 1.71 | 0.8806 |  | 1.258 | PASS |
| rulemonkey.tests.models.corpus.toy_jim |  | PASS | 0.4348 | 0.2164 | 0.4389 | 0.1348 |  | 0.3949 | PASS |
| rulemonkey.tests.models.corpus.tutorial_example |  | PASS | 0.6552 | 0.03481 | 0.656 | 0.03474 |  | 0.5338 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_addbond_connected |  | PASS | 0.625 | 0.007791 | 0.6286 | 0.006344 |  | 0.4964 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_localfcn_multisite |  | PASS | 0.6389 | 0.01008 | 0.6469 | 0.008441 |  | 0.52 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_multimol_unimol |  | PASS | 0.4542 | 0.005873 | 0.4589 | 0.006456 |  | 0.5041 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_shorthand_embed |  | PASS | 0.5589 | 0.006665 | 0.5623 | 0.007197 |  | 0.5189 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_strict_product_plus |  | PASS | 0.4761 | 0.04003 | 0.4779 | 0.02912 |  | 0.5222 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | PASS | 0.4602 | 0.009433 | 0.4625 | 0.01326 |  | 0.5067 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_synth_degrade_equilibrium |  | PASS | 0.4623 | 0.007439 | 0.4648 | 0.008075 |  | 0.4972 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | PASS | 0.4412 | 0.005804 | 0.4431 | 0.01539 |  | 0.5185 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | PASS | 0.4307 | 0.001057 | 0.4343 | 0.003546 |  | 0.5822 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | PASS | 0.4548 | 0.001043 | 0.4564 | 0.002217 |  | 0.5784 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | PASS | 0.4692 | 0.0009979 | 0.4706 | 0.0021 |  | 0.5218 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | PASS | 0.6248 | 0.0008471 | 0.627 | 0.002485 |  | 0.5064 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | PASS | 0.4698 | 0.002943 | 0.4725 | 0.004405 |  | 0.5172 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | PASS | 0.5955 | 0.00375 | 0.5995 | 0.005804 |  | 0.523 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_oscillator |  | PASS | 0.4442 | 0.004357 | 0.4463 | 0.005459 |  | 0.5084 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | PASS | 0.5282 | 0.004528 | 0.53 | 0.00683 |  | 0.5062 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | PASS | 0.4579 | 0.000595 | 0.4602 | 0.00166 |  | 0.49 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.5363 | 0.001258 | 0.5386 | 0.003172 |  | 0.5848 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | PASS | 0.4748 | 0.001584 | 0.4775 | 0.002919 |  | 0.5152 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | PASS | 0.4741 | 0.0024 | 0.4793 | 0.004022 |  | 0.5213 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | PASS | 0.4687 | 0.001007 | 0.4707 | 0.002051 |  | 0.5005 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | PASS | 0.4665 | 0.001281 | 0.4695 | 0.002537 |  | 0.4999 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | PASS | 0.4748 | 0.003189 | 0.481 | 0.004599 |  | 0.5158 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | PASS | 0.4592 | 0.0007378 | 0.4605 | 0.002195 |  | 0.5664 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_blbr |  | PASS | 0.4723 | 0.01582 | 0.4744 | 0.01945 |  | 0.5116 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_bond_wildcards |  | PASS | 0.4654 | 0.004949 | 0.4679 | 0.0047 |  | 0.5195 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | PASS | 0.4672 | 0.002744 | 0.4726 | 0.004457 |  | 0.5148 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | PASS | 0.4699 | 0.0006209 | 0.4696 | 0.001542 |  | 0.5152 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | PASS | 0.4642 | 0.004174 | 0.4631 | 0.004809 |  | 0.5627 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | PASS | 0.4817 | 0.003333 | 0.4858 | 0.004843 |  | 0.5103 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_complex_seed |  | PASS | 0.463 | 0.005295 | 0.4644 | 0.005648 |  | 0.5338 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | PASS | 0.5036 | 0.001955 | 0.5034 | 0.002624 |  | 0.5943 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_continue |  | PASS | 0.4434 | 0.02122 | 0.4444 | 0.0151 |  | 0.5009 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_cooperative_binding |  | PASS | 0.4316 | 0.04633 | 0.4342 | 0.02992 |  | 0.5171 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | PASS | 0.4913 | 0.001279 | 0.4942 | 0.002784 |  | 0.5324 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | PASS | 0.4473 | 0.004966 | 0.4519 | 0.009146 |  | 0.5089 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | PASS | 0.6202 | 0.001555 | 0.6204 | 0.002263 |  | 0.5594 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | PASS | 0.6358 | 0.001684 | 0.6408 | 0.004553 |  | 0.4978 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | PASS | 0.457 | 0.001608 | 0.4583 | 0.003945 |  | 0.497 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | PASS | 0.5336 | 0.0007168 | 0.533 | 0.001847 |  | 0.5126 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | PASS | 0.486 | 0.002124 | 0.4815 | 0.004155 |  | 0.5598 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | PASS | 0.5287 | 0.002977 | 0.5322 | 0.004151 |  | 0.5155 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.542 | 0.008464 | 0.5432 | 0.009784 |  | 0.5026 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_pattern_sym_nonreacting |  | PASS | 0.6406 | 0.01162 | 0.6422 | 0.009637 |  | 0.4923 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_sym_obs |  | PASS | 0.5221 | 0.2032 | 0.5184 | 0.1137 |  | 0.357 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_unimol_unbind_sym |  | PASS | 0.6277 | 0.003703 | 0.6306 | 0.004201 |  | 0.4869 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multisite_phospho |  | PASS | 0.5569 | 0.1241 | 0.5698 | 0.1038 |  | 0.3741 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | PASS | 0.4372 | 0.002188 | 0.4409 | 0.003838 |  | 0.5277 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_perturbation |  | PASS | 0.5052 | 0.008737 | 0.5066 | 0.00915 |  | 0.5097 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_population_map |  | PASS | 0.5036 | 0.005635 | 0.5073 | 0.006548 |  | 0.5067 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_push_pull |  | PASS | 0.4759 | 0.05357 | 0.4793 | 0.04235 |  | 0.3068 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_dimerization |  | PASS | 0.5287 | 0.04256 | 0.5281 | 0.04056 |  | 0.3084 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | PASS | 0.6382 | 0.00348 | 0.6436 | 0.004919 |  | 0.5576 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_ring_closure |  | PASS | 0.6258 | 0.005175 | 0.629 | 0.00494 |  | 0.503 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | PASS | 0.488 | 0.007059 | 0.4955 | 0.009465 |  | 0.5257 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_species_vs_molecules |  | PASS | 0.4634 | 0.003894 | 0.4649 | 0.004411 |  | 0.5496 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | PASS | 0.5335 | 0.001483 | 0.535 | 0.002692 |  | 0.5082 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_stiff_system |  | PASS | 0.427 | 0.1079 | 0.4279 | 0.07476 |  | 0.33 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | PASS | 0.4626 | 0.001609 | 0.4619 | 0.002201 |  | 0.5077 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | PASS | 0.4656 | 0.01338 | 0.467 | 0.02189 |  | 0.5181 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_total_rate |  | EXCEPTION (nf_exact: RuntimeError: RuleMonkey cannot honor this BNG XML: RateLaw@totalrate: Rule 'RR1' (_R1) uses the TotalRate keyword, and ) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | PASS | 0.4663 | 0.02369 | 0.4667 | 0.03365 |  | 0.5413 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | PASS | 0.6277 | 0.01128 | 0.6307 | 0.01358 |  | 0.496 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_linear_polymer |  | PASS | 0.6274 | 0.00883 | 0.6298 | 0.00786 |  | 0.4965 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | PASS | 0.4697 | 0.2285 | 0.4659 | 0.3185 |  | 0.5342 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_long_polymer |  | PASS | 0.6497 | 0.2667 | 0.6452 | 0.2266 |  | 0.438 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | PASS | 0.6262 | 0.1009 | 0.6236 | 0.159 |  | 0.3914 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.4637 | 0.09199 | 0.4643 | 0.1283 |  | 0.3785 | PASS |

## BNGsim's network-free method (from rm-nfsim)

### network_free_method

The default, nf_reject, against nf_exact: timed on 204 models; it is the fastest on 80 and the fastest or within 10% of it on 91 (45%).
- `nf_exact`: timed on 204; time over the default's, geometric mean 0.828 (95% CI 0.764-0.898).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | nf_exact | 0.193 |
| rulemonkey.tests.models.corpus.example3_fit |  | nf_exact | 0.27 |
| bngl_models.my_models.nf.testtlbr_v2 |  | nf_exact | 0.274 |
| rulehub.bench_rulehub.example3_fit__patched |  | nf_exact | 0.275 |
| rulemonkey.tests.models.corpus.gene_expr_func |  | nf_exact | 0.292 |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | nf_exact | 0.298 |
| bngl_models.my_models.ode.bsa_v4 |  | nf_exact | 0.331 |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | nf_exact | 0.336 |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | nf_exact | 0.341 |
| bngl_library.mangan2003_coherentffl_and |  | nf_exact | 0.342 |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | nf_exact | 0.343 |
| bngl_library.s1987_c2_decay_chain2 |  | nf_exact | 0.343 |
| rulemonkey.tests.models.corpus.blbr |  | nf_exact | 0.351 |
| bngl_library.m04_mass_action_branch |  | nf_exact | 0.354 |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | nf_exact | 0.358 |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | nf_exact | 0.37 |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | nf_exact | 0.377 |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | nf_exact | 0.384 |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | nf_exact | 0.388 |
| bngl_models.my_models.ode.scaffold |  | nf_exact | 0.396 |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | nf_exact | 0.396 |
| rulemonkey.tests.models.corpus.basictlbr |  | nf_exact | 0.397 |
| bngl_library.ozbudak2004_lacoperon_simplified |  | nf_exact | 0.399 |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | nf_exact | 0.403 |
| bngl_models.my_models.ode.bsa_v6 |  | nf_exact | 0.403 |
| bngl_library.m09_a_plus_b_to_c |  | nf_exact | 0.405 |
| bngl_library.hbf1998_semiconductor_exciton |  | nf_exact | 0.406 |
| bngl_models.my_models.nf.tlbr_8 |  | nf_exact | 0.407 |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | nf_exact | 0.408 |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | nf_exact | 0.413 |
| bngl_library.v1988b_gma_to_ssystem |  | nf_exact | 0.415 |
| bngl_library.m12_toy_mass_action |  | nf_exact | 0.415 |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | nf_exact | 0.442 |
| bngl_models.my_models.nf.test_tfun_2 |  | nf_exact | 0.442 |
| bngl_library.m19_rm_predator_prey |  | nf_exact | 0.45 |
| bngl_library.p2011_linear_pathway_mm |  | nf_exact | 0.453 |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | nf_exact | 0.459 |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | nf_exact | 0.471 |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | nf_exact | 0.475 |
| bngl_models.my_models.nf.bsa_v9 |  | nf_exact | 0.483 |
| bngl_library.s1987_b3_nonlinear_chain |  | nf_exact | 0.488 |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | nf_exact | 0.491 |
| bngl_library.selkov1968_glycolyticoscillator |  | nf_exact | 0.493 |
| bngl_library.m15_tryptophan_operon |  | nf_exact | 0.493 |
| bngl_library.m01_exp_decay |  | nf_exact | 0.497 |
| bngl_library.m03_lotka_volterra |  | nf_exact | 0.503 |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | nf_exact | 0.505 |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | nf_exact | 0.511 |
| bngl_models.my_models.ode.sir_3 |  | nf_exact | 0.526 |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | nf_exact | 0.543 |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | nf_exact | 0.543 |
| bngl_library.s1987_a1_exponential |  | nf_exact | 0.546 |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | nf_exact | 0.551 |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | nf_exact | 0.561 |
| bngl_library.m22_brusselator |  | nf_exact | 0.567 |
| bngl_library.m18_goodwin |  | nf_exact | 0.569 |
| bngl_library.m02_logistic |  | nf_exact | 0.57 |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | nf_exact | 0.57 |
| bngl_library.s1987_c3_parabolic_pde |  | nf_exact | 0.572 |
| bngl_library.s1987_c1_decay_chain |  | nf_exact | 0.575 |
| bngl_models.my_models.nf.rings |  | nf_exact | 0.58 |
| bngl_library.dn2015b_michaelis_menten |  | nf_exact | 0.581 |
| bngl_models.my_models.nf.rab_01 |  | nf_exact | 0.588 |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | nf_exact | 0.597 |
| bngl_library.s1988_monod_chemostat |  | nf_exact | 0.609 |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | nf_exact | 0.611 |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | nf_exact | 0.616 |
| rulehub.published.yang2008.tlbr_yang2008 |  | nf_exact | 0.634 |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | nf_exact | 0.635 |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | nf_exact | 0.646 |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | nf_exact | 0.662 |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | nf_exact | 0.663 |
| bngl_models.my_models.nf.mm_approx |  | nf_exact | 0.665 |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | nf_exact | 0.668 |
| bngl_models.my_models.ode.error |  | nf_exact | 0.669 |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | nf_exact | 0.678 |
| bngl_library.m20_briggs_haldane |  | nf_exact | 0.681 |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | nf_exact | 0.687 |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | nf_exact | 0.688 |
| bngl_models.my_models.nf.probsp |  | nf_exact | 0.692 |
| bngl_library.s1987_a4_logistic |  | nf_exact | 0.693 |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | nf_exact | 0.693 |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | nf_exact | 0.694 |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | nf_exact | 0.701 |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | nf_exact | 0.704 |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | nf_exact | 0.708 |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | nf_exact | 0.711 |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | nf_exact | 0.717 |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | nf_exact | 0.717 |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | nf_exact | 0.718 |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | nf_exact | 0.731 |
| bngl_models.my_models.ode.overlap_rules2 |  | nf_exact | 0.732 |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | nf_exact | 0.745 |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | nf_exact | 0.746 |
| rulehub.published.thomas2016.example6_ground_truth |  | nf_exact | 0.752 |
| bngl_models.my_models.nf.simple_model_1 |  | nf_exact | 0.779 |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | nf_exact | 0.791 |
| rulemonkey.tests.models.feature_coverage.edg_oscillator |  | nf_exact | 0.798 |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | nf_exact | 0.811 |
| rulemonkey.tests.models.feature_coverage.ft_blbr |  | nf_exact | 0.813 |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | nf_exact | 0.831 |
| bngl_models.my_models.ode.overlapping_rules |  | nf_exact | 0.833 |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | nf_exact | 0.847 |
| rulemonkey.tests.models.corpus.nfsim_coarse_graining |  | nf_exact | 0.847 |
| bngl_library.s1987_b1_lotka_volterra |  | nf_exact | 0.857 |
| rulemonkey.tests.models.feature_coverage.ft_population_map |  | nf_exact | 0.861 |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | nf_exact | 0.865 |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | nf_exact | 0.868 |
| rulemonkey.tests.models.corpus.bench_blbr_dembo1978_monovalent_inhibitor |  | nf_exact | 0.871 |
| bngl_library.m06_feedback |  | nf_exact | 0.872 |
| rulemonkey.tests.models.feature_coverage.ft_multimol_unimol_unbind_sym |  | nf_exact | 0.882 |
| rulemonkey.tests.models.feature_coverage.ft_species_vs_molecules |  | nf_exact | 0.883 |
| bngl_models.my_models.nf.demo |  | nf_exact | 0.902 |

Structure not shown on 1 of 227 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

