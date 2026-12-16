## amici-sens-antimony: BNGsim vs AMICI: ODE and forward sensitivities on the Antimony models of lanl/ssys

117 of 117 models have a correctness result: BAD_TEST 1, EXCEPTION 7, PASS 109.
Timed where both agreed: 72 models.
- other/bngsim warm solve, geometric mean 3.2 (95% CI 2.94-3.49; 72 models)
- other/bngsim pre-simulation, geometric mean 13.3 (95% CI 12.8-13.9; 72 models)
- other_ode/bngsim_ode warm solve, geometric mean 5.37 (95% CI 4.97-5.81; 72 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 1.491 | 0.001138 | 20.17 | 0.003615 | 0.2908 | 0.0005001 | PASS |
| ssys.test_models1.m02_logistic | 1 | PASS | 1.674 | 0.001748 | 20.25 | 0.005473 | 0.3151 | 0.0006134 | PASS |
| ssys.test_models1.m03_lotka_volterra | 2 | PASS | 1.397 | 0.008005 | 21.06 | 0.02414 | 0.2421 | 0.001305 | PASS |
| ssys.test_models1.m04_mass_action_branch | 4 | PASS | 1.857 | 0.003234 | 21.6 | 0.01915 | 0.3278 | 0.0008101 | PASS |
| ssys.test_models1.m05_three_term_sum | 1 | PASS | 1.48 | 0.002729 | 22.54 | 0.008519 | 0.2618 | 0.0007744 | PASS |
| ssys.test_models1.m06_feedback | 2 | PASS | 1.312 | 0.002098 | 21.81 | 0.008211 | 0.2432 | 0.0005681 | PASS |
| ssys.test_models1.m07_sir | 3 | PASS | 1.691 | 0.003164 | 21.92 | 0.01212 | 0.3022 | 0.0009767 | PASS |
| ssys.test_models1.m08_bertalanffy | 1 | PASS | 1.76 | 0.001734 | 20.87 | 0.005532 | 0.2461 | 0.0005609 | PASS |
| ssys.test_models1.m09_a_plus_b_to_c | 3 | PASS | 1.473 | 0.001101 | 22.78 | 0.005196 | 0.2957 | 0.0004945 | PASS |
| ssys.test_models1.m10_van_der_pol | 2 | PASS | 1.765 | 0.007708 | 22.02 | 0.02155 | 0.2751 | 0.002595 | PASS |
| ssys.test_models1.m11_monod_chemostat | 2 | PASS | 1.71 | 0.003425 | 21.55 | 0.01232 | 0.3741 | 0.0009449 | PASS |
| ssys.test_models1.m12_toy_mass_action | 2 | PASS | 1.445 | 0.002264 | 19.86 | 0.00942 | 0.3255 | 0.0005569 | PASS |
| ssys.test_models1.m13_composite_func_decomp | 1 | PASS | 1.503 | 0.001485 | 21.65 | 0.004092 | 0.3229 | 0.000603 | PASS |
| ssys.test_models1.m14_michaelis_menten_prod_deg | 1 | PASS | 1.461 | 0.001955 | 20.44 | 0.007326 | 0.3091 | 0.0005485 | PASS |
| ssys.test_models1.m15_tryptophan_operon | 3 | PASS | 1.543 | 0.003324 | 20.8 | 0.01358 | 0.2853 | 0.0005863 | PASS |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m17_central_t | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m18_goodwin | 3 | PASS | 1.487 | 0.01241 | 21.48 | 0.0352 | 0.2518 | 0.001177 | PASS |
| ssys.test_models1.m19_rm_predator_prey | 2 | PASS | 1.415 | 0.006491 | 21.8 | 0.02304 | 0.2812 | 0.001098 | PASS |
| ssys.test_models1.m20_briggs_haldane | 3 | PASS | 1.688 | 0.003945 | 20.62 | 0.01558 | 0.2686 | 0.0009074 | PASS |
| ssys.test_models1.m21_haldane_chemostat | 2 | PASS | 1.837 | 0.004164 | 24.17 | 0.01538 | 0.2623 | 0.0006809 | PASS |
| ssys.test_models1.m22_brusselator | 2 | PASS | 1.413 | 0.007086 | 23.86 | 0.01894 | 0.2421 | 0.001691 | PASS |
| ssys.test_models1.m23_mwc | 11 | PASS | 2.822 | 0.004302 | 24.17 | 0.02861 | 0.3049 | 0.0008727 | PASS |
| ssys.test_models1.m24_scalarexplog | 1 | PASS | 1.589 | 0.001455 | 19.87 | 0.003815 | 0.2535 | 0.0005789 | PASS |
| ssys.test_models1.m25_cstr | 2 | PASS | 1.322 | 0.004016 | 21.46 | 0.01446 | 0.267 | 0.000611 | PASS |
| ssys.test_models1.m26_cos_growth | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m27_spiral | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m28_torus | 3 | PASS |  |  |  |  | 0.449 | 0.002445 | PASS |
| ssys.test_models1.m29_time_varying_beta | 4 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| ssys.test_models2.s1987_4c_exp_composition | 1 | PASS | 1.499 | 0.001017 | 20.73 | 0.003567 | 0.326 | 0.0004414 | PASS |
| ssys.test_models2.s1987_4d_sum_reduction | 1 | PASS |  |  |  |  | 0.2768 | 0.001546 | PASS |
| ssys.test_models2.s1987_5_cstr | 2 | PASS | 1.523 | 0.003695 | 19.73 | 0.01263 | 0.2428 | 0.0007272 | PASS |
| ssys.test_models2.s1987_a1_exponential | 1 | PASS |  |  |  |  | 0.2788 | 0.001646 | PASS |
| ssys.test_models2.s1987_a2_riccati | 1 | PASS |  |  |  |  | 0.2543 | 0.001626 | PASS |
| ssys.test_models2.s1987_a3_cos_growth | 1 | PASS |  |  |  |  | 1.394 | 0.001385 | PASS |
| ssys.test_models2.s1987_a4_logistic | 1 | PASS |  |  |  |  | 0.2562 | 0.0007633 | PASS |
| ssys.test_models2.s1987_a5_spiral | 1 | PASS |  |  |  |  | 0.258 | 0.001174 | PASS |
| ssys.test_models2.s1987_b1_lotka_volterra | 2 | PASS |  |  |  |  | 0.2527 | 0.001933 | PASS |
| ssys.test_models2.s1987_b2_linear_chain | 3 | PASS |  |  |  |  | 0.2858 | 0.00139 | PASS |
| ssys.test_models2.s1987_b3_nonlinear_chain | 3 | PASS |  |  |  |  | 0.2835 | 0.001755 | PASS |
| ssys.test_models2.s1987_b4_torus | 3 | PASS |  |  |  |  | 0.3311 | 0.00151 | PASS |
| ssys.test_models2.s1987_b5_rigid_body | 3 | PASS |  |  |  |  | 0.2821 | 0.001541 | PASS |
| ssys.test_models2.s1987_b_binary | 3 | PASS |  |  |  |  | 0.3332 | 0.001344 | PASS |
| ssys.test_models2.s1987_c1_decay_chain | 10 | PASS |  |  |  |  | 0.3572 | 0.001427 | PASS |
| ssys.test_models2.s1987_c2_decay_chain2 | 10 | PASS |  |  |  |  | 0.3348 | 0.001135 | PASS |
| ssys.test_models2.s1987_c3_parabolic_pde | 10 | PASS |  |  |  |  | 0.3388 | 0.001161 | PASS |
| ssys.test_models2.s1987_c_implicit_de | 2 | PASS | 1.273 | 0.0008142 | 18.97 | 0.004601 | 0.2956 | 0.0003637 | PASS |
| ssys.test_models2.s1987_d1_orbit_e0.1 | 4 | PASS | 1.603 | 0.00479 | 20.86 | 0.01122 | 0.3738 | 0.001198 | PASS |
| ssys.test_models2.s1987_d2_orbit_e0.3 | 4 | PASS | 1.808 | 0.005513 | 19.92 | 0.01159 | 0.3049 | 0.001465 | PASS |
| ssys.test_models2.s1987_d3_orbit_e0.5 | 4 | PASS | 1.506 | 0.009628 | 21.97 | 0.01983 | 0.3297 | 0.00244 | PASS |
| ssys.test_models2.s1987_d4_orbit_e0.7 | 4 | PASS | 1.56 | 0.0066 | 20.49 | 0.0142 | 0.3515 | 0.001833 | PASS |
| ssys.test_models2.s1987_d5_orbit_e0.9 | 4 | PASS | 1.637 | 0.005333 | 19.82 | 0.01056 | 0.3299 | 0.001572 | PASS |
| ssys.test_models2.s1987_e1_bessel | 2 | PASS |  |  |  |  | 0.2854 | 0.001262 | PASS |
| ssys.test_models2.s1987_e2_van_der_pol | 2 | PASS |  |  |  |  | 0.3786 | 0.004005 | PASS |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS |  |  |  |  | 1.532 | 0.002229 | PASS |
| ssys.test_models2.s1987_e4_falling_body | 2 | PASS |  |  |  |  | 0.284 | 0.001223 | PASS |
| ssys.test_models2.s1987_e5_implicit | 2 | PASS |  |  |  |  | 0.297 | 0.0004871 | PASS |
| ssys.test_models3.a2013_power_system_2machine | 4 | PASS |  |  |  |  | 1.44 | 0.003153 | PASS |
| ssys.test_models3.a2013_power_system_3machine | 4 | PASS |  |  |  |  | 1.396 | 0.002218 | PASS |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS |  |  |  |  | 1.26 | 0.001501 | PASS |
| ssys.test_models3.dn2015_planetary_motion | 2 | PASS |  |  |  |  | 0.2899 | 0.0008602 | PASS |
| ssys.test_models3.dn2015b_michaelis_menten | 1 | PASS |  |  |  |  | 0.299 | 0.00159 | PASS |
| ssys.test_models3.dn2015b_sinx_recasting | 1 | PASS |  |  |  |  | 1.207 | 0.001492 | PASS |
| ssys.test_models3.hbf1998_brusselator | 2 | PASS | 1.522 | 0.003029 | 20.39 | 0.009154 | 0.2296 | 0.0008485 | PASS |
| ssys.test_models3.hbf1998_morse_oscillator | 2 | PASS |  |  |  |  | 0.2466 | 0.003116 | PASS |
| ssys.test_models3.hbf1998_semiconductor_exciton | 2 | PASS | 1.543 | 0.003464 | 19.83 | 0.01069 | 0.2638 | 0.0006176 | PASS |
| ssys.test_models3.hbf1998_three_wave | 3 | PASS |  |  |  |  | 0.3624 | 0.0008884 | PASS |
| ssys.test_models3.i1988_metabolic_pathway | 9 | PASS | 1.967 | 0.02589 | 23.46 | 0.1121 | 0.3602 | 0.0009205 | PASS |
| ssys.test_models3.kpw2024_exponential_lifting | 1 | PASS |  |  |  |  | 0.2731 | 0.001329 | PASS |
| ssys.test_models3.ms2007_fermentation_yeast | 5 | PASS | 2.479 | 0.05679 | 22.29 | 0.02961 | 0.3927 | 0.001823 | PASS |
| ssys.test_models3.ms2007_mm_to_gma | 1 | PASS | 1.341 | 0.002687 | 21.07 | 0.01054 | 0.2419 | 0.0007331 | PASS |
| ssys.test_models3.ms2007_tryptophan_operon | 3 | PASS | 1.462 | 0.002982 | 20.42 | 0.01608 | 0.2769 | 0.0006501 | PASS |
| ssys.test_models3.p2011_branched_sc | 4 | PASS | 1.738 | 0.004014 | 19.98 | 0.007063 | 0.3227 | 0.0004632 | PASS |
| ssys.test_models3.p2011_linear_pathway_mm | 2 | PASS |  |  |  |  | 0.3044 | 0.001381 | PASS |
| ssys.test_models3.pp2005_cstr_arrhenius | 2 | PASS | 1.847 | 0.005222 | 26.99 | 0.02307 | 0.2973 | 0.0007306 | PASS |
| ssys.test_models3.pp2005_exponential_exact | 1 | PASS |  |  |  |  | 0.3118 | 0.001379 | PASS |
| ssys.test_models3.rv1990_central_chisquared | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_f | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_t_density | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.s1988_monod_chemostat | 2 | PASS | 1.485 | 0.002677 | 20.47 | 0.009333 | 0.3239 | 0.0005994 | PASS |
| ssys.test_models3.s1993_mixed_terms | 2 | PASS |  |  |  |  | 0.334 | 0.001102 | PASS |
| ssys.test_models3.s1993_sum_radical | 1 | PASS |  |  |  |  | 0.2359 | 0.000849 | PASS |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 1.463 | 0.003476 | 20.46 | 0.01678 | 0.2572 | 0.0007196 | PASS |
| ssys.test_models3.v1988a_sin_exp_system | 2 | PASS |  |  |  |  | 1.29 | 0.001384 | PASS |
| ssys.test_models3.v1988a_weibull_growth | 1 | PASS | 1.939 | 0.004788 | 22.5 | 0.01241 | 0.3601 | 0.0008363 | PASS |
| ssys.test_models3.v1988b_exponential_ode | 1 | PASS |  |  |  |  | 0.2541 | 0.001619 | PASS |
| ssys.test_models3.v1988b_gma_to_ssystem | 3 | PASS | 1.733 | 0.001487 | 25.42 | 0.005764 | 0.3265 | 0.0004856 | PASS |
| ssys.test_models3.v1990_cooke_endemic | 3 | PASS | 1.347 | 0.003526 | 22.02 | 0.01625 | 0.29 | 0.0007416 | PASS |
| ssys.test_models3.v1990_endemic_exp_infection | 2 | PASS | 1.906 | 0.01126 | 20.96 | 0.02609 | 0.2753 | 0.000997 | PASS |
| ssys.test_models3.v1990_kemper_endemic | 3 | PASS | 1.412 | 0.003125 | 22.28 | 0.01719 | 0.2622 | 0.0007063 | PASS |
| ssys.test_models3.v1992_blasius_equation | 3 | PASS | 1.323 | 0.001718 | 20.57 | 0.006134 | 0.2403 | 0.0006522 | PASS |
| ssys.test_models3.v1992_log_ode | 3 | PASS |  |  |  |  | 1.583 | 0.0007719 | PASS |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 1.28 | 0.003788 | 21.09 | 0.009295 | 0.2742 | 0.001348 | PASS |
| ssys.test_models3.v1993_forced_oscillator | 2 | PASS | 1.411 | 0.004064 | 20.21 | 0.01298 | 0.3245 | 0.001422 | PASS |
| ssys.test_models3.v1993_rossler_band | 3 | PASS | 1.346 | 0.002342 | 20.03 | 0.00742 | 0.2446 | 0.0006732 | PASS |
| ssys.test_models3.v2005_bistable_gene | 4 | PASS | 1.621 | 0.005581 | 22.82 | 0.01222 | 0.2819 | 0.0008925 | PASS |
| ssys.test_models3.z2022_pll_converter | 2 | PASS | 1.664 | 0.004468 | 20.82 | 0.01547 | 0.3239 | 0.001045 | PASS |
| ssys.test_models4.bergman1989 | 3 | PASS | 1.625 | 0.002397 | 25.72 | 0.01137 | 0.3159 | 0.00053 | PASS |
| ssys.test_models4.de_young1992 | 4 | PASS | 2.217 | 0.01185 | 21.14 | 0.0468 | 0.3325 | 0.0008371 | PASS |
| ssys.test_models4.dreisigmeyer2008 | 3 | PASS | 2.607 | 0.01122 | 26.97 | 0.02802 | 0.3533 | 0.0008419 | PASS |
| ssys.test_models4.fink2000 | 3 | PASS | 2.197 | 0.01835 | 24.57 | 0.05477 | 0.3374 | 0.001083 | PASS |
| ssys.test_models4.gardner2000 | 2 | PASS | 1.45 | 0.008727 | 20.54 | 0.02012 | 0.2541 | 0.001206 | PASS |
| ssys.test_models4.goldbeter1996 | 3 | PASS | 1.553 | 0.03627 | 23.82 | 0.09917 | 0.2746 | 0.002645 | PASS |
| ssys.test_models4.kholodenko2000 | 8 | PASS | 2.855 | 0.01916 | 23.71 | 0.09251 | 0.2853 | 0.0007388 | PASS |
| ssys.test_models4.krishna2006 | 3 | PASS | 1.419 | 0.01953 | 21.08 | 0.03815 | 0.2874 | 0.002972 | PASS |
| ssys.test_models4.lander2009 | 3 | PASS | 1.641 | 0.003983 | 24.24 | 0.01799 | 0.2583 | 0.0006733 | PASS |
| ssys.test_models4.lev_bar-or2000 | 5 | PASS | 1.83 | 0.04536 | 25.23 | 0.1112 | 0.2829 | 0.001669 | PASS |
| ssys.test_models4.lipniacki2006 | 2 | PASS | 1.655 | 0.002238 | 21.05 | 0.009977 | 0.2865 | 0.0006009 | PASS |
| ssys.test_models4.mangan2003 | 2 | PASS | 2.087 | 0.006503 | 20.4 | 0.01514 | 0.275 | 0.0006775 | PASS |
| ssys.test_models4.mcmillen2002 | 4 | PASS | 2.175 | 0.009758 | 25.01 | 0.02055 | 0.4059 | 0.0007314 | PASS |
| ssys.test_models4.mueller2006 | 6 | PASS | 2.611 | 0.01116 | 22.12 | 0.02419 | 0.3948 | 0.0007893 | PASS |
| ssys.test_models4.ozbudak2004 | 2 | PASS | 1.266 | 0.002871 | 25.49 | 0.01153 | 0.2717 | 0.0007851 | PASS |
| ssys.test_models4.rosenfeld2002 | 2 | PASS | 1.397 | 0.004788 | 20.97 | 0.01842 | 0.2463 | 0.0009982 | PASS |
| ssys.test_models4.samoilov2005 | 6 | PASS | 1.618 | 0.005738 | 23.3 | 0.01855 | 0.2604 | 0.001054 | PASS |
| ssys.test_models4.selkov1968 | 2 | PASS | 1.303 | 0.004859 | 21.72 | 0.01454 | 0.2319 | 0.001171 | PASS |
| ssys.test_models4.weber2018 | 4 | PASS | 1.953 | 0.03189 | 25.89 | 0.07565 | 0.3229 | 0.002814 | PASS |
| ssys.test_models4.xiong2018 | 3 | PASS | 1.477 | 0.003121 | 20.45 | 0.01411 | 0.2568 | 0.0006496 | PASS |

