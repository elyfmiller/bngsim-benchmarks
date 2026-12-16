## rm-nfsim: RuleMonkey vs NFsim: BNGsim's two network-free engines (nf_exact vs nf_reject), standalone NFsim the tiebreaker and timed beside them

227 of 227 models have a correctness result: EXCEPTION 1, PASS 208, TIMEOUT 18.
Timed where both agreed: 208 models.
- nf_reject/nf_exact warm solve, geometric mean 1.22 (95% CI 1.13-1.33; 208 models)
- nf_reject/nf_exact own solve per trajectory (start-up left out), geometric mean 0.767 (95% CI 0.714-0.824; 208 models)
- nf_reject/nf_exact pre-simulation, geometric mean 0.992 (95% CI 0.991-0.993; 208 models)
- nfsim/nf_exact own solve per trajectory (start-up left out), geometric mean 1.19 (95% CI 1.06-1.33; 208 models)
- nfsim/nf_exact per trajectory, nfsim a fresh process each (start-up included), geometric mean 17.9 (95% CI 12.8-25.1; 208 models)
- nfsim/nf_reject own solve per trajectory (start-up left out), geometric mean 1.55 (95% CI 1.4-1.72; 208 models)
- nfsim/nf_reject per trajectory, nfsim a fresh process each (start-up included), geometric mean 14.6 (95% CI 10.9-19.6; 208 models)

| model | species | finding | nf_exact pre-sim s | nf_exact solve s per trajectory | nf_reject pre-sim s | nf_reject solve s per trajectory | nfsim pre-sim s | nfsim solve s per trajectory | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| bngl_library.dn2015b_michaelis_menten |  | PASS | 0.4574 | 0.00264 | 0.4531 | 0.00572 |  | 0.5023 | PASS |
| bngl_library.gardner2000 |  | PASS | 0.4187 | 0.005222 | 0.4149 | 0.004901 |  | 0.5191 | PASS |
| bngl_library.hbf1998_semiconductor_exciton |  | PASS | 0.466 | 0.02441 | 0.4608 | 0.05166 |  | 0.3386 | PASS |
| bngl_library.i1988_metabolic_pathway |  | PASS | 0.519 | 0.1394 | 0.5151 | 0.04617 |  | 0.3505 | PASS |
| bngl_library.krishna2006 |  | PASS | 0.4724 | 0.4504 | 0.4677 | 0.2279 |  | 0.5459 | PASS |
| bngl_library.m01_exp_decay |  | PASS | 0.4777 | 0.0004271 | 0.4727 | 0.0007859 |  | 0.4968 | PASS |
| bngl_library.m02_logistic |  | PASS | 0.4693 | 0.001314 | 0.4643 | 0.002164 |  | 0.573 | PASS |
| bngl_library.m03_lotka_volterra |  | PASS | 0.4819 | 0.001573 | 0.4777 | 0.003282 |  | 0.5194 | PASS |
| bngl_library.m04_mass_action_branch |  | PASS | 0.4203 | 0.000603 | 0.4164 | 0.001864 |  | 0.5219 | PASS |
| bngl_library.m06_feedback |  | PASS | 0.43 | 0.003906 | 0.4263 | 0.004778 |  | 0.5182 | PASS |
| bngl_library.m08_bertalanffy |  | PASS | 0.4574 | 0.3497 | 0.4513 | 0.2362 |  | 0.4608 | PASS |
| bngl_library.m09_a_plus_b_to_c |  | PASS | 0.439 | 0.001002 | 0.4356 | 0.002698 |  | 0.5142 | PASS |
| bngl_library.m11_monod_chemostat |  | PASS | 0.4723 | 0.1478 | 0.4675 | 0.05992 |  | 0.346 | PASS |
| bngl_library.m12_toy_mass_action |  | PASS | 0.3879 | 0.001145 | 0.3852 | 0.003137 |  | 0.5033 | PASS |
| bngl_library.m14_michaelis_menten_prod_deg |  | PASS | 0.4182 | 0.004225 | 0.4142 | 0.004249 |  | 0.5204 | PASS |
| bngl_library.m15_tryptophan_operon |  | PASS | 0.4771 | 0.002551 | 0.4751 | 0.00582 |  | 0.5297 | PASS |
| bngl_library.m18_goodwin |  | PASS | 0.4842 | 0.001707 | 0.4811 | 0.003113 |  | 0.5166 | PASS |
| bngl_library.m19_rm_predator_prey |  | PASS | 0.4749 | 0.00161 | 0.4712 | 0.004276 |  | 0.6144 | PASS |
| bngl_library.m20_briggs_haldane |  | PASS | 0.4707 | 0.00273 | 0.4669 | 0.003642 |  | 0.5227 | PASS |
| bngl_library.m22_brusselator |  | PASS | 0.497 | 0.001455 | 0.4927 | 0.002764 |  | 0.5151 | PASS |
| bngl_library.m23_mwc |  | PASS | 1.151 | 5.467 | 1.145 | 1.663 |  | 1.983 | PASS |
| bngl_library.mangan2003_coherentffl_and |  | PASS | 0.4682 | 0.001541 | 0.4646 | 0.004507 |  | 0.5867 | PASS |
| bngl_library.ms2007_mm_to_gma |  | PASS | 0.4757 | 0.03944 | 0.4702 | 0.02893 |  | 0.538 | PASS |
| bngl_library.ozbudak2004_lacoperon_simplified |  | PASS | 0.5652 | 0.001325 | 0.56 | 0.003833 |  | 0.5852 | PASS |
| bngl_library.p2011_linear_pathway_mm |  | PASS | 0.5213 | 0.001401 | 0.5181 | 0.003552 |  | 0.5739 | PASS |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | PASS | 0.5329 | 0.002398 | 0.5288 | 0.003642 |  | 0.6645 | PASS |
| bngl_library.s1987_a1_exponential |  | PASS | 0.5201 | 0.0008554 | 0.5149 | 0.001614 |  | 0.6333 | PASS |
| bngl_library.s1987_a4_logistic |  | PASS | 0.4908 | 0.002473 | 0.4865 | 0.003548 |  | 0.6173 | PASS |
| bngl_library.s1987_b1_lotka_volterra |  | PASS | 0.4475 | 0.09099 | 0.4427 | 0.09939 |  | 0.3775 | PASS |
| bngl_library.s1987_b2_linear_chain |  | PASS | 0.4997 | 0.009642 | 0.4963 | 0.007713 |  | 0.6136 | PASS |
| bngl_library.s1987_b3_nonlinear_chain |  | PASS | 0.5017 | 0.002039 | 0.4977 | 0.003715 |  | 0.6587 | PASS |
| bngl_library.s1987_c1_decay_chain |  | PASS | 0.5475 | 0.002548 | 0.5472 | 0.004628 |  | 0.5735 | PASS |
| bngl_library.s1987_c2_decay_chain2 |  | PASS | 0.5444 | 0.001505 | 0.5445 | 0.004408 |  | 0.5792 | PASS |
| bngl_library.s1987_c3_parabolic_pde |  | PASS | 0.5348 | 0.003661 | 0.5353 | 0.006413 |  | 0.567 | PASS |
| bngl_library.s1988_monod_chemostat |  | PASS | 0.4995 | 0.002072 | 0.4958 | 0.004164 |  | 0.6347 | PASS |
| bngl_library.selkov1968_glycolyticoscillator |  | PASS | 0.5024 | 0.001345 | 0.4988 | 0.003088 |  | 0.657 | PASS |
| bngl_library.v1988b_gma_to_ssystem |  | PASS | 0.6341 | 0.001315 | 0.6296 | 0.003362 |  | 0.6537 | PASS |
| bngl_models.my_models.nf.ba_mma_v1 |  | PASS | 1.115 | 2.348 | 1.105 | 2.449 |  | 3.166 | PASS |
| bngl_models.my_models.nf.blbr_immobilization_simple |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v10 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.bsa_v9 |  | PASS | 1.321 | 0.4078 | 1.318 | 0.9364 |  | 1.257 | PASS |
| bngl_models.my_models.nf.demo |  | PASS | 0.9659 | 0.04434 | 0.9604 | 0.04782 |  | 0.3278 | PASS |
| bngl_models.my_models.nf.egfr_oligo_v2 |  | PASS | 1.04 | 1.875 | 1.032 | 1.348 |  | 1.385 | PASS |
| bngl_models.my_models.nf.fcr |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.gene_expr_func_2 |  | PASS | 0.507 | 9.129 | 0.5017 | 5.267 |  | 5.289 | PASS |
| bngl_models.my_models.nf.il7_carmen |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | PASS | 1.191 | 3.367 | 1.183 | 3.997 |  | 4.129 | PASS |
| bngl_models.my_models.nf.local_func_bug |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.mm_approx |  | PASS | 1.177 | 0.004236 | 1.172 | 0.005533 |  | 0.5115 | PASS |
| bngl_models.my_models.nf.nlbr_v2 |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.oscillator |  | PASS | 0.5502 | 1.31 | 0.5395 | 0.5502 |  | 0.7265 | PASS |
| bngl_models.my_models.nf.probsp |  | PASS | 1.066 | 1.952 | 1.057 | 2.893 |  | 3.064 | PASS |
| bngl_models.my_models.nf.rab_01 |  | PASS | 0.9661 | 0.006994 | 0.9628 | 0.009454 |  | 0.5634 | PASS |
| bngl_models.my_models.nf.rag_ragulator_assembly |  | PASS | 0.5344 | 0.5356 | 0.5295 | 0.2861 |  | 0.5513 | PASS |
| bngl_models.my_models.nf.rings |  | PASS | 1.046 | 0.6077 | 1.03 | 1.043 |  | 1.237 | PASS |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | PASS | 1.221 | 1.563 | 1.207 | 4.622 |  | 4.309 | PASS |
| bngl_models.my_models.nf.simple_model_1 |  | PASS | 1.025 | 0.01188 | 1.019 | 0.0161 |  | 0.5306 | PASS |
| bngl_models.my_models.nf.test_8 |  | PASS | 0.6241 | 0.004863 | 0.6196 | 0.004938 |  | 0.6387 | PASS |
| bngl_models.my_models.nf.test_tfun_2 |  | PASS | 0.4684 | 0.1467 | 0.4632 | 0.3292 |  | 0.5844 | PASS |
| bngl_models.my_models.nf.testtlbr_v2 |  | PASS | 0.9634 | 0.4646 | 0.9564 | 1.822 |  | 1.769 | PASS |
| bngl_models.my_models.nf.tlbr_8 |  | PASS | 0.4704 | 0.1284 | 0.4655 | 0.3515 |  | 0.5425 | PASS |
| bngl_models.my_models.nf.xlink_v4_1 |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.nf.zeroorderrxn |  | PASS | 0.434 | 0.02188 | 0.4289 | 0.01434 |  | 0.5528 | PASS |
| bngl_models.my_models.ode.ad_3_state_free_expanding_nfs |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ampk_mtorc1_ulk1_v2 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.azd8055 |  | PASS | 0.5127 | 0.05425 | 0.5066 | 0.0395 |  | 0.3201 | PASS |
| bngl_models.my_models.ode.blbr_with_immobilization_2ndtest |  | PASS | 0.5605 | 5.586 | 0.5502 | 1.811 |  | 1.959 | PASS |
| bngl_models.my_models.ode.bsa_v4 |  | PASS | 1.157 | 0.4231 | 1.151 | 1.416 |  | 1.517 | PASS |
| bngl_models.my_models.ode.bsa_v6 |  | PASS | 1.321 | 0.912 | 1.317 | 3.935 |  | 4.315 | PASS |
| bngl_models.my_models.ode.cd3_cd28_bispecificab_v1 |  | PASS | 0.9944 | 5.225 | 0.9832 | 3.232 |  | 3.299 | PASS |
| bngl_models.my_models.ode.debug |  | PASS | 0.5416 | 3.869 | 0.532 | 2.111 |  | 2.074 | PASS |
| bngl_models.my_models.ode.debug_v3 |  | PASS | 0.4848 | 0.8843 | 0.4768 | 0.7571 |  | 0.935 | PASS |
| bngl_models.my_models.ode.error |  | PASS | 0.9795 | 0.07213 | 0.9741 | 0.0843 |  | 0.3661 | PASS |
| bngl_models.my_models.ode.gw80_2 |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.lengthdist |  | PASS | 0.5898 | 3.65 | 0.5848 | 0.4246 |  | 0.7187 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3b |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | PASS | 0.4681 | 0.003303 | 0.4662 | 0.00621 |  | 0.5774 | PASS |
| bngl_models.my_models.ode.overlap_rules2 |  | PASS | 0.4754 | 0.004472 | 0.4729 | 0.009499 |  | 0.5047 | PASS |
| bngl_models.my_models.ode.overlapping_rules |  | PASS | 1.003 | 0.5413 | 0.9946 | 0.5293 |  | 0.7927 | PASS |
| bngl_models.my_models.ode.population_scaling |  | TIMEOUT (nf_exact, nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.rab_v15.mlrules |  | PASS | 1.014 | 1.27 | 1.008 | 0.7782 |  | 0.9201 | PASS |
| bngl_models.my_models.ode.scaffold |  | PASS | 0.4465 | 0.01664 | 0.4443 | 0.04824 |  | 0.5294 | PASS |
| bngl_models.my_models.ode.scaling_example |  | TIMEOUT (nf_exact, nf_reject: MemoryError: std::bad_alloc) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| bngl_models.my_models.ode.sir_3 |  | PASS | 0.4759 | 0.006858 | 0.4715 | 0.01179 |  | 0.533 | PASS |
| bngl_models.my_models.ode.testrings_wsh |  | PASS | 0.6816 | 0.3301 | 0.6658 | 0.3002 |  | 0.5421 | PASS |
| bngl_models.my_models.ode.them_and_nm |  | PASS | 1.193 | 4.866 | 1.188 | 5.937 |  | 5.97 | PASS |
| bngl_models.my_models.ode.voodoo |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 100 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| curated.creamer_2012 |  | PASS | 4.222 | 0.4984 | 4.585 | 0.4876 |  | 2.077 | PASS |
| rulehub.bench_rulehub.example3_fit__patched |  | PASS | 0.9754 | 0.8621 | 0.9707 | 3.375 |  | 2.907 | PASS |
| rulehub.bench_rulehub.tcr_gen20ind9 |  | PASS | 2.008 | 9.842 | 2.008 | 7.336 |  | 6.865 | PASS |
| rulehub.bench_rulehub.tcr_iter28p4h2 |  | PASS | 1.86 | 9.783 | 1.85 | 7.731 |  | 7.171 | PASS |
| rulehub.bench_rulehub.tcr_iter9p44 |  | PASS | 1.776 | 9.302 | 1.779 | 6.986 |  | 6.278 | PASS |
| rulehub.published.goldstein1980.blbr_heterogeneity_goldstein1980 |  | PASS | 0.6251 | 0.2699 | 0.6229 | 0.2545 |  | 0.5076 | PASS |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | PASS | 0.5091 | 0.09321 | 0.508 | 0.117 |  | 0.3962 | PASS |
| rulehub.published.mitra2019.14-receptor-nf.fit_pso.receptor_nf_iter91p28 |  | PASS | 0.5398 | 0.02751 | 0.5339 | 0.02626 |  | 0.5338 | PASS |
| rulehub.published.mitra2019.26-tcr-sens.fit_ss.fit_edited |  | PASS | 0.641 | 0.02122 | 0.6583 | 0.0316 |  | 0.6133 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_ade.jobs_tofit_gen48ind13 |  | PASS | 0.5413 | 15.86 | 0.5319 | 7.235 |  | 6.548 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_de.jobs_tofit_gen34ind26 |  | PASS | 0.5266 | 15.43 | 0.5119 | 7.094 |  | 6.479 | PASS |
| rulehub.published.mitra2019.30-jobs.fit_pso.jobs_tofit_iter44p17 |  | PASS | 0.5035 | 13.9 | 0.4936 | 6.365 |  | 6.353 | PASS |
| rulehub.published.mitra2019.30-jobs.jobs_ground |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulehub.published.modelzap.model_zap |  | PASS | 2.662 | 11.26 | 2.737 | 8.768 |  | 8.658 | PASS |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | PASS | 0.5752 | 5.413 | 0.5631 | 7.902 |  | 6.451 | PASS |
| rulehub.published.posner2004.blbr_cooperativity_posner2004 |  | PASS | 1.122 | 0.9792 | 1.119 | 0.917 |  | 1.039 | PASS |
| rulehub.published.thomas2016.example6_ground_truth |  | PASS | 0.5254 | 0.101 | 0.5188 | 0.1401 |  | 0.3907 | PASS |
| rulehub.published.yang2008.tlbr_yang2008 |  | PASS | 0.5442 | 0.137 | 0.5387 | 0.2127 |  | 0.4681 | PASS |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | PASS | 0.4758 | 0.6299 | 0.4707 | 1.455 |  | 1.436 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.hbf1998_brusselator |  | PASS | 0.4313 | 0.04999 | 0.428 | 0.03986 |  | 0.3308 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.lipniacki2006 |  | PASS | 0.5056 | 0.06544 | 0.5007 | 0.03729 |  | 0.5577 | PASS |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | PASS | 0.5067 | 0.007908 | 0.5043 | 0.01197 |  | 0.5965 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a |  | PASS | 0.5344 | 0.02549 | 0.5284 | 0.01364 |  | 0.5794 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_1 |  | PASS | 0.487 | 0.08701 | 0.4845 | 0.05445 |  | 0.3385 | PASS |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | PASS | 0.5498 | 0.001769 | 0.5486 | 0.004685 |  | 0.64 | PASS |
| rulemonkey.tests.models.corpus.a_plus_b_rings |  | PASS | 0.479 | 0.1048 | 0.4744 | 0.08175 |  | 0.5705 | PASS |
| rulemonkey.tests.models.corpus.anx_noactivity |  | PASS | 0.5321 | 0.1479 | 0.5215 | 0.1685 |  | 0.446 | PASS |
| rulemonkey.tests.models.corpus.basictlbr |  | PASS | 1.059 | 0.005474 | 1.057 | 0.01342 |  | 0.5574 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004 |  | PASS | 1.047 | 0.9823 | 1.041 | 0.9456 |  | 1.041 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_cooperativity_posner2004_rings |  | PASS | 1.094 | 0.8555 | 1.087 | 0.7749 |  | 0.971 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_dembo1978_monovalent_inhibitor |  | PASS | 0.5192 | 2.924 | 0.5099 | 3.003 |  | 3.017 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_heterogeneity_goldstein1980 |  | PASS | 0.6846 | 0.2753 | 0.6807 | 0.2646 |  | 0.5091 | PASS |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | PASS | 0.5463 | 5.366 | 0.5368 | 7.661 |  | 6.412 | PASS |
| rulemonkey.tests.models.corpus.blbr |  | PASS | 0.4474 | 0.5061 | 0.4413 | 1.439 |  | 1.379 | PASS |
| rulemonkey.tests.models.corpus.e1 |  | PASS | 0.5097 | 5.062 | 0.5005 | 3.19 |  | 3.015 | PASS |
| rulemonkey.tests.models.corpus.e2 |  | PASS | 0.5278 | 6.566 | 0.518 | 4.704 |  | 4.34 | PASS |
| rulemonkey.tests.models.corpus.e3 |  | PASS | 0.6073 | 7.876 | 0.5958 | 5.919 |  | 5.461 | PASS |
| rulemonkey.tests.models.corpus.e4 |  | PASS | 0.4699 | 8.508 | 0.4655 | 7.128 |  | 6.584 | PASS |
| rulemonkey.tests.models.corpus.e5 |  | PASS | 0.6214 | 9.615 | 0.6097 | 8.586 |  | 7.747 | PASS |
| rulemonkey.tests.models.corpus.e6 |  | PASS | 0.6114 | 10.54 | 0.5979 | 9.847 |  | 9.024 | PASS |
| rulemonkey.tests.models.corpus.e7 |  | PASS | 0.5718 | 11.42 | 0.5602 | 11.25 |  | 10.23 | PASS |
| rulemonkey.tests.models.corpus.e8 |  | PASS | 0.6151 | 12.56 | 0.5928 | 12.63 |  | 11.73 | PASS |
| rulemonkey.tests.models.corpus.e9 |  | PASS | 0.6642 | 13.53 | 0.6638 | 14.2 |  | 12.66 | PASS |
| rulemonkey.tests.models.corpus.egfr_net |  | PASS | 0.6385 | 3.574 | 0.635 | 2.885 |  | 2.887 | PASS |
| rulemonkey.tests.models.corpus.egfr_nf_iter5p12h10 |  | PASS | 1.269 | 5.857 | 1.264 | 6.264 |  | 5.197 | PASS |
| rulemonkey.tests.models.corpus.example2_fit |  | PASS | 1.182 | 7.806 | 1.168 | 7.901 |  | 6.467 | PASS |
| rulemonkey.tests.models.corpus.example3_fit |  | PASS | 1.019 | 0.8595 | 1.013 | 3.379 |  | 2.908 | PASS |
| rulemonkey.tests.models.corpus.fceri_ji |  | PASS | 0.5985 | 15.42 | 0.5875 | 11.07 |  | 8.525 | PASS |
| rulemonkey.tests.models.corpus.gene_expr_func |  | PASS | 0.4487 | 0.000937 | 0.4453 | 0.003345 |  | 0.5865 | PASS |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | PASS | 0.444 | 0.09106 | 0.4428 | 0.2894 |  | 0.4894 | PASS |
| rulemonkey.tests.models.corpus.mlnr |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.nfsim_aggregation_gelation |  | PASS | 0.4975 | 1.743 | 0.4889 | 1.164 |  | 1.417 | PASS |
| rulemonkey.tests.models.corpus.nfsim_coarse_graining |  | PASS | 0.5054 | 0.0126 | 0.5039 | 0.01207 |  | 0.5404 | PASS |
| rulemonkey.tests.models.corpus.nfsim_dynamic_compartments |  | PASS | 0.4944 | 0.0235 | 0.4913 | 0.01247 |  | 0.6056 | PASS |
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | PASS | 0.6243 | 0.0006516 | 0.6233 | 0.003706 |  | 0.6614 | PASS |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | PASS | 0.4985 | 0.005097 | 0.496 | 0.006594 |  | 0.6418 | PASS |
| rulemonkey.tests.models.corpus.oscsystem |  | PASS | 0.4087 | 2.373 | 0.4031 | 0.6239 |  | 0.8076 | PASS |
| rulemonkey.tests.models.corpus.poly |  | PASS | 0.4691 | 0.262 | 0.4614 | 0.205 |  | 0.4594 | PASS |
| rulemonkey.tests.models.corpus.pushpull |  | PASS | 0.4956 | 8.804 | 0.4872 | 5.419 |  | 4.68 | PASS |
| rulemonkey.tests.models.corpus.receptor_nf_iter36p0h3 |  | PASS | 0.5093 | 0.02398 | 0.507 | 0.02709 |  | 0.5766 | PASS |
| rulemonkey.tests.models.corpus.rm_tlbr |  | TIMEOUT (nf_reject: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_reject))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.simple_nfsim |  | PASS | 0.5118 | 1.557 | 0.5027 | 1.12 |  | 1.191 | PASS |
| rulemonkey.tests.models.corpus.st |  | PASS | 0.4759 | 0.01193 | 0.4717 | 0.01009 |  | 0.6119 | PASS |
| rulemonkey.tests.models.corpus.st_multi_1 |  | PASS | 0.5021 | 0.05215 | 0.4962 | 0.03858 |  | 0.3202 | PASS |
| rulemonkey.tests.models.corpus.st_multi_2 |  | PASS | 0.502 | 0.2195 | 0.4953 | 0.1185 |  | 0.3903 | PASS |
| rulemonkey.tests.models.corpus.stiff |  | PASS | 0.4371 | 0.5932 | 0.4316 | 0.5846 |  | 0.8262 | PASS |
| rulemonkey.tests.models.corpus.t3 |  | TIMEOUT (nf_exact: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: ensemble of 50 (nf_exact))) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulemonkey.tests.models.corpus.tcr |  | PASS | 1.931 | 13.87 | 1.933 | 10.76 |  | 9.72 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen20ind9 |  | PASS | 1.722 | 0.8191 | 1.722 | 0.8 |  | 1.237 | PASS |
| rulemonkey.tests.models.corpus.tcr_gen27ind33 |  | PASS | 1.777 | 0.8851 | 1.777 | 0.829 |  | 1.273 | PASS |
| rulemonkey.tests.models.corpus.toy_jim |  | PASS | 0.5193 | 0.2128 | 0.5099 | 0.1347 |  | 0.4058 | PASS |
| rulemonkey.tests.models.corpus.tutorial_example |  | PASS | 0.5049 | 0.03013 | 0.5044 | 0.03406 |  | 0.5749 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_addbond_connected |  | PASS | 0.4238 | 0.009842 | 0.4202 | 0.00793 |  | 0.5916 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_localfcn_multisite |  | PASS | 0.5132 | 0.01316 | 0.511 | 0.01209 |  | 0.6743 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_multimol_unimol |  | PASS | 0.6363 | 0.007272 | 0.6333 | 0.008073 |  | 0.6112 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_shorthand_embed |  | PASS | 0.4709 | 0.009133 | 0.468 | 0.01036 |  | 0.6336 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_strict_product_plus |  | PASS | 0.5088 | 0.04281 | 0.5028 | 0.02532 |  | 0.6459 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | PASS | 0.4773 | 0.01253 | 0.4705 | 0.01478 |  | 0.6574 | PASS |
| rulemonkey.tests.models.feature_coverage.combo_synth_degrade_equilibrium |  | PASS | 0.5391 | 0.01146 | 0.535 | 0.01029 |  | 0.6442 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | PASS | 0.4659 | 0.006415 | 0.4632 | 0.01868 |  | 0.5951 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | PASS | 0.501 | 0.001263 | 0.4988 | 0.003972 |  | 0.6666 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | PASS | 0.5014 | 0.001216 | 0.498 | 0.00264 |  | 0.6531 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | PASS | 0.4792 | 0.001307 | 0.4752 | 0.002872 |  | 0.6567 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | PASS | 0.5129 | 0.001318 | 0.5097 | 0.00397 |  | 0.6555 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | PASS | 0.4953 | 0.003368 | 0.4926 | 0.005759 |  | 0.6476 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | PASS | 0.6001 | 0.004818 | 0.5988 | 0.006851 |  | 0.6421 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_oscillator |  | PASS | 0.504 | 0.005853 | 0.5006 | 0.00524 |  | 0.608 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | PASS | 0.5308 | 0.005463 | 0.5274 | 0.006978 |  | 0.6007 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | PASS | 0.4426 | 0.0007688 | 0.4392 | 0.002309 |  | 0.6479 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | PASS | 0.4815 | 0.001269 | 0.4789 | 0.003189 |  | 0.6041 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | PASS | 0.4839 | 0.001931 | 0.4812 | 0.003581 |  | 0.6344 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | PASS | 0.5232 | 0.003203 | 0.5214 | 0.005472 |  | 0.6319 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | PASS | 0.5344 | 0.001367 | 0.5306 | 0.002846 |  | 0.6511 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | PASS | 0.51 | 0.001795 | 0.5079 | 0.003598 |  | 0.629 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | PASS | 0.6516 | 0.003667 | 0.6488 | 0.005558 |  | 0.5824 | PASS |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | PASS | 0.4958 | 0.0008093 | 0.4921 | 0.002466 |  | 0.6359 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_blbr |  | PASS | 0.4541 | 0.01785 | 0.446 | 0.01821 |  | 0.5829 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_bond_wildcards |  | PASS | 0.5074 | 0.006297 | 0.5042 | 0.006491 |  | 0.6406 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | PASS | 0.5393 | 0.003324 | 0.5376 | 0.004956 |  | 0.5929 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | PASS | 0.5375 | 0.0009622 | 0.5327 | 0.002296 |  | 0.6509 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | PASS | 0.4896 | 0.003489 | 0.4856 | 0.005464 |  | 0.6504 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | PASS | 0.4788 | 0.004432 | 0.4762 | 0.006126 |  | 0.6637 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_complex_seed |  | PASS | 0.5306 | 0.006642 | 0.5269 | 0.006993 |  | 0.6551 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | PASS | 0.4877 | 0.002262 | 0.4838 | 0.002941 |  | 0.6544 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_continue |  | PASS | 0.5463 | 0.0258 | 0.5403 | 0.01329 |  | 0.6066 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_cooperative_binding |  | PASS | 0.4778 | 0.04171 | 0.4756 | 0.02857 |  | 0.5551 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | PASS | 0.4961 | 0.001465 | 0.4926 | 0.003476 |  | 0.6548 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | PASS | 0.5451 | 0.004928 | 0.543 | 0.01109 |  | 0.5304 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | PASS | 0.4178 | 0.00125 | 0.4137 | 0.00205 |  | 0.49 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | PASS | 0.5391 | 0.001735 | 0.5375 | 0.004176 |  | 0.5011 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | PASS | 0.4884 | 0.001401 | 0.485 | 0.003481 |  | 0.4952 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | PASS | 0.4583 | 0.0007279 | 0.4548 | 0.001731 |  | 0.5013 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | PASS | 0.532 | 0.001809 | 0.5299 | 0.003884 |  | 0.5054 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | PASS | 0.3892 | 0.002619 | 0.3859 | 0.003654 |  | 0.5069 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multi_site_binding |  | PASS | 0.4919 | 0.009236 | 0.4892 | 0.009022 |  | 0.5128 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_pattern_sym_nonreacting |  | PASS | 0.514 | 0.009924 | 0.5104 | 0.01049 |  | 0.4882 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_sym_obs |  | PASS | 0.49 | 0.1991 | 0.486 | 0.1109 |  | 0.3569 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multimol_unimol_unbind_sym |  | PASS | 0.437 | 0.004604 | 0.4342 | 0.004602 |  | 0.5411 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multisite_phospho |  | PASS | 0.5658 | 0.1065 | 0.5638 | 0.09588 |  | 0.3755 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | PASS | 0.4664 | 0.00207 | 0.4648 | 0.003705 |  | 0.499 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_perturbation |  | PASS | 0.4689 | 0.008975 | 0.4652 | 0.008661 |  | 0.5194 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_population_map |  | PASS | 0.4823 | 0.005843 | 0.4797 | 0.005849 |  | 0.5504 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_push_pull |  | PASS | 0.5125 | 0.0534 | 0.5063 | 0.03786 |  | 0.3161 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_dimerization |  | PASS | 0.4858 | 0.05744 | 0.4818 | 0.03577 |  | 0.3137 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | PASS | 0.4744 | 0.003342 | 0.4718 | 0.004874 |  | 0.5161 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_ring_closure |  | PASS | 0.468 | 0.005467 | 0.4653 | 0.00542 |  | 0.5565 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | PASS | 0.5 | 0.006859 | 0.4994 | 0.009047 |  | 0.5287 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_species_vs_molecules |  | PASS | 0.4704 | 0.003055 | 0.4669 | 0.003292 |  | 0.516 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | PASS | 0.4821 | 0.001358 | 0.479 | 0.002318 |  | 0.5096 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_stiff_system |  | PASS | 0.4637 | 0.1052 | 0.459 | 0.06987 |  | 0.335 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | PASS | 0.5096 | 0.001233 | 0.5047 | 0.001693 |  | 0.5023 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | PASS | 0.4788 | 0.01206 | 0.4768 | 0.02185 |  | 0.5222 | PASS |
| rulemonkey.tests.models.feature_coverage.ft_total_rate |  | EXCEPTION (nf_exact: ModelError: RuleMonkey cannot honor this BNG XML: RateLaw@totalrate: Rule 'RR1' (_R1) uses the TotalRate keyword, and it) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | PASS | 0.4997 | 0.02124 | 0.4943 | 0.03238 |  | 0.5291 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | PASS | 0.4749 | 0.01163 | 0.4713 | 0.01412 |  | 0.5124 | PASS |
| rulemonkey.tests.models.feature_coverage.nf_linear_polymer |  | PASS | 0.4191 | 0.008095 | 0.4161 | 0.008006 |  | 0.5099 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | PASS | 0.5256 | 0.2199 | 0.5178 | 0.3418 |  | 0.5406 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_long_polymer |  | PASS | 0.4701 | 0.2458 | 0.4642 | 0.2227 |  | 0.4491 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | PASS | 0.4722 | 0.09984 | 0.467 | 0.158 |  | 0.398 | PASS |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | PASS | 0.4785 | 0.09055 | 0.4736 | 0.1429 |  | 0.387 | PASS |

## BNGsim's network-free method (from rm-nfsim)

### network_free_method

The default, nf_reject, against nf_exact: timed on 208 models; it is the fastest on 83 and the fastest or within 10% of it on 99 (48%).
- `nf_exact`: timed on 208; time over the default's, geometric mean 0.816 (95% CI 0.752-0.886).

Where the default is not within 10% of the fastest:

| model | species | fastest | its time over the default's |
|---|---:|---|---:|
| rulemonkey.tests.models.corpus.nfsim_hybrid_particle_field |  | nf_exact | 0.176 |
| bngl_models.my_models.ode.bsa_v6 |  | nf_exact | 0.232 |
| rulemonkey.tests.models.corpus.example3_fit |  | nf_exact | 0.254 |
| bngl_models.my_models.nf.testtlbr_v2 |  | nf_exact | 0.255 |
| rulehub.bench_rulehub.example3_fit__patched |  | nf_exact | 0.255 |
| rulemonkey.tests.models.corpus.gene_expr_func |  | nf_exact | 0.28 |
| bngl_models.my_models.ode.bsa_v4 |  | nf_exact | 0.299 |
| rulemonkey.tests.models.corpus.isingspin_localfcn |  | nf_exact | 0.315 |
| rulemonkey.tests.models.feature_coverage.edg_compound_op_swap |  | nf_exact | 0.318 |
| bngl_library.m04_mass_action_branch |  | nf_exact | 0.323 |
| rulemonkey.tests.models.feature_coverage.edg_zero_rate_rule |  | nf_exact | 0.328 |
| rulemonkey.tests.models.feature_coverage.edg_fixed_competition |  | nf_exact | 0.332 |
| rulemonkey.tests.models.feature_coverage.edg_ring_break_constraint |  | nf_exact | 0.333 |
| bngl_models.my_models.nf.rings_v2_bnf_min |  | nf_exact | 0.338 |
| bngl_library.s1987_c2_decay_chain2 |  | nf_exact | 0.341 |
| bngl_library.mangan2003_coherentffl_and |  | nf_exact | 0.342 |
| rulemonkey.tests.models.feature_coverage.edg_branched_polymer |  | nf_exact | 0.343 |
| bngl_models.my_models.ode.scaffold |  | nf_exact | 0.345 |
| bngl_library.ozbudak2004_lacoperon_simplified |  | nf_exact | 0.346 |
| rulemonkey.tests.models.corpus.blbr |  | nf_exact | 0.352 |
| bngl_library.m12_toy_mass_action |  | nf_exact | 0.365 |
| bngl_models.my_models.nf.tlbr_8 |  | nf_exact | 0.365 |
| bngl_library.m09_a_plus_b_to_c |  | nf_exact | 0.371 |
| bngl_library.m19_rm_predator_prey |  | nf_exact | 0.377 |
| rulemonkey.tests.models.corpus.a_plus_a_mixed_2 |  | nf_exact | 0.378 |
| bngl_library.v1988b_gma_to_ssystem |  | nf_exact | 0.391 |
| bngl_library.p2011_linear_pathway_mm |  | nf_exact | 0.395 |
| rulemonkey.tests.models.feature_coverage.edg_seeded_ring |  | nf_exact | 0.398 |
| rulemonkey.tests.models.feature_coverage.ft_match_once |  | nf_exact | 0.403 |
| rulemonkey.tests.models.corpus.basictlbr |  | nf_exact | 0.408 |
| rulemonkey.tests.models.feature_coverage.ft_local_functions |  | nf_exact | 0.415 |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species |  | nf_exact | 0.419 |
| rulemonkey.tests.models.feature_coverage.ft_mm_ratelaw |  | nf_exact | 0.42 |
| rulemonkey.tests.models.feature_coverage.ft_delete_molecules |  | nf_exact | 0.422 |
| rulehub.tutorials.nativetutorials.blbr.blbr |  | nf_exact | 0.433 |
| bngl_models.my_models.nf.bsa_v9 |  | nf_exact | 0.435 |
| bngl_library.selkov1968_glycolyticoscillator |  | nf_exact | 0.436 |
| bngl_library.m15_tryptophan_operon |  | nf_exact | 0.438 |
| rulemonkey.tests.models.feature_coverage.ft_energy_patterns |  | nf_exact | 0.444 |
| bngl_models.my_models.nf.test_tfun_2 |  | nf_exact | 0.446 |
| rulemonkey.tests.models.feature_coverage.edg_dynamic_rate_zero_obs |  | nf_exact | 0.455 |
| rulemonkey.tests.models.feature_coverage.edg_double_state_change |  | nf_exact | 0.46 |
| bngl_library.dn2015b_michaelis_menten |  | nf_exact | 0.462 |
| rulemonkey.tests.models.feature_coverage.ft_multi_op_rule |  | nf_exact | 0.466 |
| bngl_models.my_models.ode.overlap_rules2 |  | nf_exact | 0.471 |
| bngl_library.hbf1998_semiconductor_exciton |  | nf_exact | 0.473 |
| bngl_library.m03_lotka_volterra |  | nf_exact | 0.479 |
| rulemonkey.tests.models.feature_coverage.edg_synth_bind_existing |  | nf_exact | 0.48 |
| bngl_library.s1988_monod_chemostat |  | nf_exact | 0.498 |
| rulemonkey.tests.models.feature_coverage.edg_synth_bonded_complex |  | nf_exact | 0.499 |
| bngl_library.m22_brusselator |  | nf_exact | 0.526 |
| bngl_library.s1987_a1_exponential |  | nf_exact | 0.53 |
| bngl_models.my_models.ode.ode_vs_nf_discrepancy |  | nf_exact | 0.532 |
| rulemonkey.tests.models.feature_coverage.edg_self_dimerize |  | nf_exact | 0.539 |
| bngl_library.m01_exp_decay |  | nf_exact | 0.543 |
| bngl_library.m18_goodwin |  | nf_exact | 0.548 |
| bngl_library.s1987_b3_nonlinear_chain |  | nf_exact | 0.549 |
| bngl_library.s1987_c1_decay_chain |  | nf_exact | 0.551 |
| rulemonkey.tests.models.feature_coverage.ft_tlbr |  | nf_exact | 0.552 |
| rulemonkey.tests.models.feature_coverage.ft_multistate |  | nf_exact | 0.559 |
| bngl_library.s1987_c3_parabolic_pde |  | nf_exact | 0.571 |
| bngl_models.my_models.ode.sir_3 |  | nf_exact | 0.582 |
| bngl_models.my_models.nf.rings |  | nf_exact | 0.583 |
| rulemonkey.tests.models.feature_coverage.edg_homotrimer_binding |  | nf_exact | 0.585 |
| rulemonkey.tests.models.feature_coverage.edg_state_increment_chain |  | nf_exact | 0.585 |
| rulemonkey.tests.models.feature_coverage.ft_state_wildcards |  | nf_exact | 0.586 |
| bngl_library.m02_logistic |  | nf_exact | 0.607 |
| rulemonkey.tests.models.feature_coverage.ft_functional_rate |  | nf_exact | 0.61 |
| rulemonkey.tests.models.feature_coverage.ss_symmetric_homopoly |  | nf_exact | 0.632 |
| rulemonkey.tests.models.feature_coverage.ss_tlbr_rings |  | nf_exact | 0.634 |
| rulemonkey.tests.models.feature_coverage.ft_clamped_species_strict |  | nf_exact | 0.639 |
| rulemonkey.tests.models.feature_coverage.ss_branching_aggregate |  | nf_exact | 0.643 |
| rulehub.published.yang2008.tlbr_yang2008 |  | nf_exact | 0.644 |
| rulemonkey.tests.models.feature_coverage.nf_branching_aggregate |  | nf_exact | 0.656 |
| bngl_library.rosenfeld2002_negativeautoregulation_2d |  | nf_exact | 0.658 |
| rulemonkey.tests.models.feature_coverage.edg_three_mol_pattern |  | nf_exact | 0.66 |
| rulemonkey.testing.issue_05_timing_horizon.models.samoilov2005_futilecycle |  | nf_exact | 0.661 |
| rulemonkey.tests.models.feature_coverage.ft_catalytic_unbinding |  | nf_exact | 0.671 |
| rulehub.published.mitra2019.26-tcr-sens.fit_ss.fit_edited |  | nf_exact | 0.672 |
| bngl_models.my_models.nf.probsp |  | nf_exact | 0.675 |
| rulehub.published.posner1995.blbr_rings_posner1995 |  | nf_exact | 0.685 |
| rulemonkey.tests.models.feature_coverage.ft_receptor_heterogeneity |  | nf_exact | 0.686 |
| bngl_library.s1987_a4_logistic |  | nf_exact | 0.697 |
| rulemonkey.tests.models.corpus.bench_blbr_rings_posner1995 |  | nf_exact | 0.7 |
| rulemonkey.tests.models.feature_coverage.edg_multi_pattern_obs |  | nf_exact | 0.703 |
| rulemonkey.tests.models.feature_coverage.ft_multi_product |  | nf_exact | 0.717 |
| rulehub.published.thomas2016.example6_ground_truth |  | nf_exact | 0.721 |
| rulemonkey.tests.models.feature_coverage.ft_competitive_binding |  | nf_exact | 0.723 |
| rulemonkey.tests.models.feature_coverage.ft_synthesis_degradation |  | nf_exact | 0.728 |
| bngl_models.my_models.nf.simple_model_1 |  | nf_exact | 0.738 |
| bngl_models.my_models.nf.rab_01 |  | nf_exact | 0.74 |
| bngl_library.m20_briggs_haldane |  | nf_exact | 0.75 |
| rulemonkey.tests.models.feature_coverage.ft_signaling_cascade |  | nf_exact | 0.758 |
| bngl_models.my_models.nf.mm_approx |  | nf_exact | 0.766 |
| rulemonkey.tests.models.feature_coverage.ft_conditional_rate |  | nf_exact | 0.769 |
| rulemonkey.tests.models.corpus.nfsim_ring_closure_polymer |  | nf_exact | 0.773 |
| rulemonkey.tests.models.feature_coverage.edg_pattern_local_fcn |  | nf_exact | 0.783 |
| rulehub.published.macken1982.tlbr_solution_macken1982 |  | nf_exact | 0.797 |
| bngl_library.m06_feedback |  | nf_exact | 0.817 |
| bngl_models.my_models.ode.them_and_nm |  | nf_exact | 0.82 |
| rulemonkey.tests.models.feature_coverage.nf_large_multivalent |  | nf_exact | 0.824 |
| bngl_models.my_models.nf.immob_equiv_lig_sites |  | nf_exact | 0.842 |
| rulemonkey.tests.models.feature_coverage.combo_symmetric_rings |  | nf_exact | 0.848 |
| bngl_models.my_models.ode.error |  | nf_exact | 0.856 |
| rulemonkey.tests.models.corpus.anx_noactivity |  | nf_exact | 0.877 |
| rulemonkey.tests.models.feature_coverage.combo_shorthand_embed |  | nf_exact | 0.881 |
| rulemonkey.tests.models.corpus.tutorial_example |  | nf_exact | 0.885 |
| rulemonkey.tests.models.corpus.receptor_nf_iter36p0h3 |  | nf_exact | 0.885 |
| rulemonkey.tests.models.feature_coverage.combo_multimol_unimol |  | nf_exact | 0.901 |

Structure not shown on 1 of 227 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

