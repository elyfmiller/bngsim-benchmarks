## rr-antimony: BNGsim vs libRoadRunner: ODE on the Antimony models of lanl/ssys

117 of 117 models have a correctness result: EXCEPTION 8, PASS 109.
Timed where both agreed: 109 models.
- other/bngsim warm solve, geometric mean 1.44 (95% CI 1.38-1.51; 109 models)
- other/bngsim pre-simulation, geometric mean 1.71 (95% CI 1.4-2.09; 109 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | timing |
|---|---:|---|---:|---:|---:|---:|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 0.03912 | 0.0008219 | 0.1004 | 0.001579 | PASS |
| ssys.test_models1.m02_logistic | 1 | PASS | 0.03931 | 0.0008162 | 0.1046 | 0.001588 | PASS |
| ssys.test_models1.m03_lotka_volterra | 2 | PASS | 0.04157 | 0.001542 | 0.1163 | 0.002163 | PASS |
| ssys.test_models1.m04_mass_action_branch | 4 | PASS | 0.04549 | 0.001225 | 0.1204 | 0.002215 | PASS |
| ssys.test_models1.m05_three_term_sum | 1 | PASS | 0.04008 | 0.001228 | 0.08378 | 0.002213 | PASS |
| ssys.test_models1.m06_feedback | 2 | PASS | 0.0456 | 0.0009229 | 0.145 | 0.001641 | PASS |
| ssys.test_models1.m07_sir | 3 | PASS | 0.0408 | 0.002063 | 0.09886 | 0.002998 | PASS |
| ssys.test_models1.m08_bertalanffy | 1 | PASS | 0.04395 | 0.001265 | 0.08626 | 0.002322 | PASS |
| ssys.test_models1.m09_a_plus_b_to_c | 3 | PASS | 0.03858 | 0.0007672 | 0.1246 | 0.001527 | PASS |
| ssys.test_models1.m10_van_der_pol | 2 | PASS | 0.04299 | 0.003138 | 0.1183 | 0.003244 | PASS |
| ssys.test_models1.m11_monod_chemostat | 2 | PASS | 0.04227 | 0.001106 | 0.1251 | 0.001796 | PASS |
| ssys.test_models1.m12_toy_mass_action | 2 | PASS | 0.04319 | 0.0009724 | 0.123 | 0.001619 | PASS |
| ssys.test_models1.m13_composite_func_decomp | 1 | PASS | 0.03804 | 0.001424 | 0.09037 | 0.002721 | PASS |
| ssys.test_models1.m14_michaelis_menten_prod_deg | 1 | PASS | 0.04059 | 0.0008539 | 0.1144 | 0.001571 | PASS |
| ssys.test_models1.m15_tryptophan_operon | 3 | PASS | 0.04959 | 0.001477 | 0.1133 | 0.002276 | PASS |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m17_central_t | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m18_goodwin | 3 | PASS | 0.04285 | 0.00217 | 0.1181 | 0.003042 | PASS |
| ssys.test_models1.m19_rm_predator_prey | 2 | PASS | 0.04552 | 0.00125 | 0.1294 | 0.001839 | PASS |
| ssys.test_models1.m20_briggs_haldane | 3 | PASS | 0.04224 | 0.001068 | 0.1331 | 0.001667 | PASS |
| ssys.test_models1.m21_haldane_chemostat | 2 | PASS | 0.04604 | 0.001203 | 0.133 | 0.001815 | PASS |
| ssys.test_models1.m22_brusselator | 2 | PASS | 0.0412 | 0.001986 | 0.1157 | 0.002523 | PASS |
| ssys.test_models1.m23_mwc | 11 | PASS | 0.1205 | 0.00159 | 0.2475 | 0.002112 | PASS |
| ssys.test_models1.m24_scalarexplog | 1 | PASS | 1.225 | 0.001413 | 0.121 | 0.002533 | PASS |
| ssys.test_models1.m25_cstr | 2 | PASS | 0.04588 | 0.001023 | 0.1256 | 0.001636 | PASS |
| ssys.test_models1.m26_cos_growth | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m27_spiral | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m28_torus | 3 | PASS | 0.04372 | 0.003464 | 0.08821 | 0.003851 | PASS |
| ssys.test_models1.m29_time_varying_beta | 4 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models2.s1987_4c_exp_composition | 1 | PASS | 0.9849 | 0.0006875 | 0.06983 | 0.001387 | PASS |
| ssys.test_models2.s1987_4d_sum_reduction | 1 | PASS | 0.03931 | 0.001862 | 0.1111 | 0.002956 | PASS |
| ssys.test_models2.s1987_5_cstr | 2 | PASS | 0.04427 | 0.00124 | 0.1163 | 0.002277 | PASS |
| ssys.test_models2.s1987_a1_exponential | 1 | PASS | 0.03728 | 0.001638 | 0.08214 | 0.002957 | PASS |
| ssys.test_models2.s1987_a2_riccati | 1 | PASS | 0.03837 | 0.00128 | 0.0654 | 0.0022 | PASS |
| ssys.test_models2.s1987_a3_cos_growth | 1 | PASS | 0.8993 | 0.001487 | 0.113 | 0.002144 | PASS |
| ssys.test_models2.s1987_a4_logistic | 1 | PASS | 0.03841 | 0.001234 | 0.09981 | 0.002475 | PASS |
| ssys.test_models2.s1987_a5_spiral | 1 | PASS | 0.04155 | 0.00136 | 0.1086 | 0.002678 | PASS |
| ssys.test_models2.s1987_b1_lotka_volterra | 2 | PASS | 0.04114 | 0.002275 | 0.1034 | 0.002779 | PASS |
| ssys.test_models2.s1987_b2_linear_chain | 3 | PASS | 0.03952 | 0.001472 | 0.0951 | 0.00257 | PASS |
| ssys.test_models2.s1987_b3_nonlinear_chain | 3 | PASS | 0.03913 | 0.001244 | 0.1076 | 0.001856 | PASS |
| ssys.test_models2.s1987_b4_torus | 3 | PASS | 0.04336 | 0.001075 | 0.1217 | 0.001411 | PASS |
| ssys.test_models2.s1987_b5_rigid_body | 3 | PASS | 0.03945 | 0.001789 | 0.1265 | 0.002301 | PASS |
| ssys.test_models2.s1987_b_binary | 3 | PASS | 0.04063 | 0.0009684 | 0.0804 | 0.001637 | PASS |
| ssys.test_models2.s1987_c1_decay_chain | 10 | PASS | 0.04646 | 0.002272 | 0.1031 | 0.002512 | PASS |
| ssys.test_models2.s1987_c2_decay_chain2 | 10 | PASS | 0.04812 | 0.001588 | 0.1289 | 0.001997 | PASS |
| ssys.test_models2.s1987_c3_parabolic_pde | 10 | PASS | 0.05615 | 0.001577 | 0.1626 | 0.001926 | PASS |
| ssys.test_models2.s1987_c_implicit_de | 2 | PASS | 0.03955 | 0.0008104 | 0.08402 | 0.001989 | PASS |
| ssys.test_models2.s1987_d1_orbit_e0.1 | 4 | PASS | 0.04873 | 0.00218 | 0.1471 | 0.002645 | PASS |
| ssys.test_models2.s1987_d2_orbit_e0.3 | 4 | PASS | 0.04612 | 0.002766 | 0.1338 | 0.002882 | PASS |
| ssys.test_models2.s1987_d3_orbit_e0.5 | 4 | PASS | 0.04854 | 0.003105 | 0.1247 | 0.003262 | PASS |
| ssys.test_models2.s1987_d4_orbit_e0.7 | 4 | PASS | 0.04593 | 0.003413 | 0.1039 | 0.003841 | PASS |
| ssys.test_models2.s1987_d5_orbit_e0.9 | 4 | PASS | 0.04685 | 0.002788 | 0.1315 | 0.003053 | PASS |
| ssys.test_models2.s1987_e1_bessel | 2 | PASS | 0.04081 | 0.001472 | 0.1066 | 0.00218 | PASS |
| ssys.test_models2.s1987_e2_van_der_pol | 2 | PASS | 0.03951 | 0.002608 | 0.09731 | 0.003054 | PASS |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS | 0.9163 | 0.004473 | 0.1266 | 0.005445 | PASS |
| ssys.test_models2.s1987_e4_falling_body | 2 | PASS | 0.03928 | 0.001345 | 0.09552 | 0.002593 | PASS |
| ssys.test_models2.s1987_e5_implicit | 2 | PASS | 0.04064 | 0.0007937 | 0.1131 | 0.001459 | PASS |
| ssys.test_models3.a2013_power_system_2machine | 4 | PASS | 1.54 | 0.002607 | 0.118 | 0.002622 | PASS |
| ssys.test_models3.a2013_power_system_3machine | 4 | PASS | 0.983 | 0.003082 | 0.1376 | 0.002921 | PASS |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS | 0.9255 | 0.001021 | 0.1177 | 0.001686 | PASS |
| ssys.test_models3.dn2015_planetary_motion | 2 | PASS | 0.04201 | 0.0008788 | 0.1165 | 0.001629 | PASS |
| ssys.test_models3.dn2015b_michaelis_menten | 1 | PASS | 0.04168 | 0.001087 | 0.1046 | 0.001718 | PASS |
| ssys.test_models3.dn2015b_sinx_recasting | 1 | PASS | 1.176 | 0.0009549 | 0.112 | 0.001678 | PASS |
| ssys.test_models3.hbf1998_brusselator | 2 | PASS | 0.04166 | 0.001994 | 0.08615 | 0.002739 | PASS |
| ssys.test_models3.hbf1998_morse_oscillator | 2 | PASS | 0.04117 | 0.002959 | 0.07957 | 0.003445 | PASS |
| ssys.test_models3.hbf1998_semiconductor_exciton | 2 | PASS | 0.04343 | 0.001023 | 0.1135 | 0.001689 | PASS |
| ssys.test_models3.hbf1998_three_wave | 3 | PASS | 0.05804 | 0.001122 | 0.1294 | 0.001107 | PASS |
| ssys.test_models3.i1988_metabolic_pathway | 9 | PASS | 0.07384 | 0.001959 | 0.2089 | 0.00209 | PASS |
| ssys.test_models3.kpw2024_exponential_lifting | 1 | PASS | 0.04199 | 0.0008825 | 0.09626 | 0.001554 | PASS |
| ssys.test_models3.ms2007_fermentation_yeast | 5 | PASS | 0.07212 | 0.003936 | 0.1877 | 0.003492 | PASS |
| ssys.test_models3.ms2007_mm_to_gma | 1 | PASS | 0.04028 | 0.0007945 | 0.1057 | 0.001518 | PASS |
| ssys.test_models3.ms2007_tryptophan_operon | 3 | PASS | 0.05743 | 0.001206 | 0.1403 | 0.002561 | PASS |
| ssys.test_models3.p2011_branched_sc | 4 | PASS | 0.08942 | 0.0009236 | 0.1963 | 0.000747 | PASS |
| ssys.test_models3.p2011_linear_pathway_mm | 2 | PASS | 0.05193 | 0.001128 | 0.1223 | 0.001598 | PASS |
| ssys.test_models3.pp2005_cstr_arrhenius | 2 | PASS | 0.0498 | 0.001123 | 0.1168 | 0.001978 | PASS |
| ssys.test_models3.pp2005_exponential_exact | 1 | PASS | 0.04074 | 0.001601 | 0.107 | 0.00273 | PASS |
| ssys.test_models3.rv1990_central_chisquared | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_f | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_t_density | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.s1988_monod_chemostat | 2 | PASS | 0.04212 | 0.001021 | 0.1144 | 0.001692 | PASS |
| ssys.test_models3.s1993_mixed_terms | 2 | PASS | 0.0487 | 0.001314 | 0.1096 | 0.001703 | PASS |
| ssys.test_models3.s1993_sum_radical | 1 | PASS | 0.03877 | 0.0009011 | 0.09709 | 0.001564 | PASS |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 0.0449 | 0.0008711 | 0.1192 | 0.001484 | PASS |
| ssys.test_models3.v1988a_sin_exp_system | 2 | PASS | 0.7929 | 0.001461 | 0.09019 | 0.00246 | PASS |
| ssys.test_models3.v1988a_weibull_growth | 1 | PASS | 0.04244 | 0.0009615 | 0.1106 | 0.001638 | PASS |
| ssys.test_models3.v1988b_exponential_ode | 1 | PASS | 0.03786 | 0.001032 | 0.1025 | 0.001756 | PASS |
| ssys.test_models3.v1988b_gma_to_ssystem | 3 | PASS | 0.04074 | 0.0008769 | 0.1167 | 0.00131 | PASS |
| ssys.test_models3.v1990_cooke_endemic | 3 | PASS | 0.0448 | 0.0009934 | 0.08921 | 0.001739 | PASS |
| ssys.test_models3.v1990_endemic_exp_infection | 2 | PASS | 0.04338 | 0.001211 | 0.132 | 0.001659 | PASS |
| ssys.test_models3.v1990_kemper_endemic | 3 | PASS | 0.04775 | 0.001522 | 0.1426 | 0.002614 | PASS |
| ssys.test_models3.v1992_blasius_equation | 3 | PASS | 0.03897 | 0.001164 | 0.119 | 0.001802 | PASS |
| ssys.test_models3.v1992_log_ode | 3 | PASS | 1.13 | 0.001375 | 0.1311 | 0.001967 | PASS |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 0.8231 | 0.002522 | 0.07887 | 0.002963 | PASS |
| ssys.test_models3.v1993_forced_oscillator | 2 | PASS | 0.9271 | 0.001688 | 0.1319 | 0.002356 | PASS |
| ssys.test_models3.v1993_rossler_band | 3 | PASS | 0.04083 | 0.001748 | 0.09868 | 0.002032 | PASS |
| ssys.test_models3.v2005_bistable_gene | 4 | PASS | 0.05175 | 0.002051 | 0.1168 | 0.002187 | PASS |
| ssys.test_models3.z2022_pll_converter | 2 | PASS | 1.214 | 0.001281 | 0.1432 | 0.001901 | PASS |
| ssys.test_models4.bergman1989 | 3 | PASS | 0.04271 | 0.0009482 | 0.12 | 0.00158 | PASS |
| ssys.test_models4.de_young1992 | 4 | PASS | 0.07371 | 0.00191 | 0.2313 | 0.00208 | PASS |
| ssys.test_models4.dreisigmeyer2008 | 3 | PASS | 0.05308 | 0.001088 | 0.1346 | 0.001083 | PASS |
| ssys.test_models4.fink2000 | 3 | PASS | 0.06607 | 0.002354 | 0.1857 | 0.002441 | PASS |
| ssys.test_models4.gardner2000 | 2 | PASS | 0.04239 | 0.001348 | 0.1307 | 0.001893 | PASS |
| ssys.test_models4.goldbeter1996 | 3 | PASS | 0.05204 | 0.005073 | 0.1297 | 0.005705 | PASS |
| ssys.test_models4.kholodenko2000 | 8 | PASS | 0.07217 | 0.001505 | 0.2047 | 0.00175 | PASS |
| ssys.test_models4.krishna2006 | 3 | PASS | 0.04408 | 0.00561 | 0.115 | 0.004914 | PASS |
| ssys.test_models4.lander2009 | 3 | PASS | 0.04694 | 0.001144 | 0.1281 | 0.001809 | PASS |
| ssys.test_models4.lev_bar-or2000 | 5 | PASS | 0.05719 | 0.003565 | 0.1305 | 0.004578 | PASS |
| ssys.test_models4.lipniacki2006 | 2 | PASS | 0.04135 | 0.001254 | 0.08819 | 0.002268 | PASS |
| ssys.test_models4.mangan2003 | 2 | PASS | 0.04588 | 0.001628 | 0.1131 | 0.002506 | PASS |
| ssys.test_models4.mcmillen2002 | 4 | PASS | 0.05807 | 0.001489 | 0.133 | 0.001445 | PASS |
| ssys.test_models4.mueller2006 | 6 | PASS | 0.0757 | 0.001658 | 0.1402 | 0.00182 | PASS |
| ssys.test_models4.ozbudak2004 | 2 | PASS | 0.04476 | 0.001409 | 0.1069 | 0.0025 | PASS |
| ssys.test_models4.rosenfeld2002 | 2 | PASS | 0.04184 | 0.001107 | 0.1111 | 0.001805 | PASS |
| ssys.test_models4.samoilov2005 | 6 | PASS | 0.05132 | 0.001217 | 0.1326 | 0.001317 | PASS |
| ssys.test_models4.selkov1968 | 2 | PASS | 0.04286 | 0.001443 | 0.1241 | 0.002026 | PASS |
| ssys.test_models4.weber2018 | 4 | PASS | 1.073 | 0.006657 | 0.1911 | 0.005341 | PASS |
| ssys.test_models4.xiong2018 | 3 | PASS | 0.04448 | 0.001726 | 0.1153 | 0.003013 | PASS |

