## rr-antimony: BNGsim vs libRoadRunner: ODE on the Antimony models of lanl/ssys

117 of 117 models have a correctness result: EXCEPTION 8, PASS 109.
Timed where both agreed: 109 models.
- other/bngsim warm solve, geometric mean 1.1 (95% CI 1.08-1.11; 109 models)
- other/bngsim pre-simulation, geometric mean 0.119 (95% CI 0.108-0.132; 109 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | timing |
|---|---:|---|---:|---:|---:|---:|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 0.355 | 0.001278 | 0.03812 | 0.001441 | PASS |
| ssys.test_models1.m02_logistic | 1 | PASS | 0.2891 | 0.001222 | 0.03812 | 0.001365 | PASS |
| ssys.test_models1.m03_lotka_volterra | 2 | PASS | 0.3769 | 0.002245 | 0.04311 | 0.002511 | PASS |
| ssys.test_models1.m04_mass_action_branch | 4 | PASS | 0.3312 | 0.001399 | 0.05583 | 0.001687 | PASS |
| ssys.test_models1.m05_three_term_sum | 1 | PASS | 0.2598 | 0.001316 | 0.041 | 0.001376 | PASS |
| ssys.test_models1.m06_feedback | 2 | PASS | 0.3015 | 0.001364 | 0.04789 | 0.001657 | PASS |
| ssys.test_models1.m07_sir | 3 | PASS | 0.2529 | 0.002362 | 0.04803 | 0.002612 | PASS |
| ssys.test_models1.m08_bertalanffy | 1 | PASS | 0.3466 | 0.001363 | 0.04429 | 0.00147 | PASS |
| ssys.test_models1.m09_a_plus_b_to_c | 3 | PASS | 0.3658 | 0.001219 | 0.04405 | 0.001439 | PASS |
| ssys.test_models1.m10_van_der_pol | 2 | PASS | 0.2841 | 0.004491 | 0.04469 | 0.004816 | PASS |
| ssys.test_models1.m11_monod_chemostat | 2 | PASS | 0.3308 | 0.001633 | 0.04271 | 0.001903 | PASS |
| ssys.test_models1.m12_toy_mass_action | 2 | PASS | 0.3156 | 0.001351 | 0.04357 | 0.001572 | PASS |
| ssys.test_models1.m13_composite_func_decomp | 1 | PASS | 0.2738 | 0.001326 | 0.037 | 0.001461 | PASS |
| ssys.test_models1.m14_michaelis_menten_prod_deg | 1 | PASS | 0.2785 | 0.001347 | 0.03611 | 0.001476 | PASS |
| ssys.test_models1.m15_tryptophan_operon | 3 | PASS | 0.3443 | 0.001508 | 0.05496 | 0.001708 | PASS |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m17_central_t | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m18_goodwin | 3 | PASS | 0.3223 | 0.002026 | 0.03546 | 0.002213 | PASS |
| ssys.test_models1.m19_rm_predator_prey | 2 | PASS | 0.3168 | 0.001799 | 0.0462 | 0.002041 | PASS |
| ssys.test_models1.m20_briggs_haldane | 3 | PASS | 0.2948 | 0.001531 | 0.04615 | 0.001787 | PASS |
| ssys.test_models1.m21_haldane_chemostat | 2 | PASS | 0.3653 | 0.00168 | 0.04749 | 0.001973 | PASS |
| ssys.test_models1.m22_brusselator | 2 | PASS | 0.3007 | 0.003023 | 0.04285 | 0.00336 | PASS |
| ssys.test_models1.m23_mwc | 11 | PASS | 0.5381 | 0.00212 | 0.1657 | 0.002618 | PASS |
| ssys.test_models1.m24_scalarexplog | 1 | PASS | 1.572 | 0.001291 | 0.04231 | 0.001335 | PASS |
| ssys.test_models1.m25_cstr | 2 | PASS | 0.3885 | 0.001584 | 0.04702 | 0.001586 | PASS |
| ssys.test_models1.m26_cos_growth | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m27_spiral | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m28_torus | 3 | PASS | 0.4206 | 0.003527 | 0.04556 | 0.003718 | PASS |
| ssys.test_models1.m29_time_varying_beta | 4 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models2.s1987_4c_exp_composition | 1 | PASS | 1.341 | 0.001032 | 0.03668 | 0.001055 | PASS |
| ssys.test_models2.s1987_4d_sum_reduction | 1 | PASS | 0.2719 | 0.001718 | 0.03725 | 0.001769 | PASS |
| ssys.test_models2.s1987_5_cstr | 2 | PASS | 0.3219 | 0.001761 | 0.03962 | 0.00204 | PASS |
| ssys.test_models2.s1987_a1_exponential | 1 | PASS | 0.3012 | 0.001513 | 0.03594 | 0.00173 | PASS |
| ssys.test_models2.s1987_a2_riccati | 1 | PASS | 0.2893 | 0.001622 | 0.03636 | 0.001735 | PASS |
| ssys.test_models2.s1987_a3_cos_growth | 1 | PASS | 1.338 | 0.002162 | 0.03987 | 0.002626 | PASS |
| ssys.test_models2.s1987_a4_logistic | 1 | PASS | 0.299 | 0.001162 | 0.03626 | 0.001303 | PASS |
| ssys.test_models2.s1987_a5_spiral | 1 | PASS | 0.2822 | 0.001254 | 0.03554 | 0.001372 | PASS |
| ssys.test_models2.s1987_b1_lotka_volterra | 2 | PASS | 0.2731 | 0.003324 | 0.03839 | 0.003751 | PASS |
| ssys.test_models2.s1987_b2_linear_chain | 3 | PASS | 0.2952 | 0.001407 | 0.04117 | 0.001602 | PASS |
| ssys.test_models2.s1987_b3_nonlinear_chain | 3 | PASS | 0.3024 | 0.001776 | 0.04105 | 0.00199 | PASS |
| ssys.test_models2.s1987_b4_torus | 3 | PASS | 0.3899 | 0.00152 | 0.04618 | 0.00152 | PASS |
| ssys.test_models2.s1987_b5_rigid_body | 3 | PASS | 0.2642 | 0.002619 | 0.03983 | 0.002877 | PASS |
| ssys.test_models2.s1987_b_binary | 3 | PASS | 0.3128 | 0.001369 | 0.04284 | 0.001384 | PASS |
| ssys.test_models2.s1987_c1_decay_chain | 10 | PASS | 0.3683 | 0.002311 | 0.04991 | 0.002657 | PASS |
| ssys.test_models2.s1987_c2_decay_chain2 | 10 | PASS | 0.3187 | 0.001873 | 0.0392 | 0.002144 | PASS |
| ssys.test_models2.s1987_c3_parabolic_pde | 10 | PASS | 0.3051 | 0.001938 | 0.05066 | 0.002206 | PASS |
| ssys.test_models2.s1987_c_implicit_de | 2 | PASS | 0.2764 | 0.0009437 | 0.03929 | 0.001015 | PASS |
| ssys.test_models2.s1987_d1_orbit_e0.1 | 4 | PASS | 0.3284 | 0.00306 | 0.04962 | 0.00329 | PASS |
| ssys.test_models2.s1987_d2_orbit_e0.3 | 4 | PASS | 0.3134 | 0.003594 | 0.04962 | 0.004107 | PASS |
| ssys.test_models2.s1987_d3_orbit_e0.5 | 4 | PASS | 0.2997 | 0.004195 | 0.0498 | 0.004588 | PASS |
| ssys.test_models2.s1987_d4_orbit_e0.7 | 4 | PASS | 0.3037 | 0.003156 | 0.04782 | 0.00349 | PASS |
| ssys.test_models2.s1987_d5_orbit_e0.9 | 4 | PASS | 0.3196 | 0.003923 | 0.04995 | 0.004324 | PASS |
| ssys.test_models2.s1987_e1_bessel | 2 | PASS | 0.2579 | 0.002087 | 0.03802 | 0.002621 | PASS |
| ssys.test_models2.s1987_e2_van_der_pol | 2 | PASS | 0.3012 | 0.003857 | 0.034 | 0.004369 | PASS |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS | 1.562 | 0.002154 | 0.04466 | 0.002647 | PASS |
| ssys.test_models2.s1987_e4_falling_body | 2 | PASS | 0.2901 | 0.00123 | 0.03908 | 0.001378 | PASS |
| ssys.test_models2.s1987_e5_implicit | 2 | PASS | 0.3022 | 0.001203 | 0.03901 | 0.00127 | PASS |
| ssys.test_models3.a2013_power_system_2machine | 4 | PASS | 1.785 | 0.00314 | 0.0576 | 0.003496 | PASS |
| ssys.test_models3.a2013_power_system_3machine | 4 | PASS | 1.362 | 0.003796 | 0.05268 | 0.004198 | PASS |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS | 1.426 | 0.001492 | 0.04269 | 0.001676 | PASS |
| ssys.test_models3.dn2015_planetary_motion | 2 | PASS | 0.3068 | 0.001355 | 0.04185 | 0.00155 | PASS |
| ssys.test_models3.dn2015b_michaelis_menten | 1 | PASS | 0.2779 | 0.001634 | 0.03867 | 0.001762 | PASS |
| ssys.test_models3.dn2015b_sinx_recasting | 1 | PASS | 1.146 | 0.001481 | 0.0344 | 0.001635 | PASS |
| ssys.test_models3.hbf1998_brusselator | 2 | PASS | 0.303 | 0.002152 | 0.04339 | 0.002506 | PASS |
| ssys.test_models3.hbf1998_morse_oscillator | 2 | PASS | 0.2904 | 0.003062 | 0.04096 | 0.003343 | PASS |
| ssys.test_models3.hbf1998_semiconductor_exciton | 2 | PASS | 0.3678 | 0.001526 | 0.04001 | 0.001709 | PASS |
| ssys.test_models3.hbf1998_three_wave | 3 | PASS | 0.3838 | 0.001435 | 0.05721 | 0.001416 | PASS |
| ssys.test_models3.i1988_metabolic_pathway | 9 | PASS | 0.4071 | 0.002339 | 0.07563 | 0.002572 | PASS |
| ssys.test_models3.kpw2024_exponential_lifting | 1 | PASS | 0.2971 | 0.001321 | 0.03795 | 0.001486 | PASS |
| ssys.test_models3.ms2007_fermentation_yeast | 5 | PASS | 0.4119 | 0.00272 | 0.06581 | 0.002512 | PASS |
| ssys.test_models3.ms2007_mm_to_gma | 1 | PASS | 0.2914 | 0.001252 | 0.04062 | 0.001332 | PASS |
| ssys.test_models3.ms2007_tryptophan_operon | 3 | PASS | 0.3492 | 0.001423 | 0.05089 | 0.002016 | PASS |
| ssys.test_models3.p2011_branched_sc | 4 | PASS | 0.3483 | 0.001276 | 0.05669 | 0.001022 | PASS |
| ssys.test_models3.p2011_linear_pathway_mm | 2 | PASS | 0.3603 | 0.0008935 | 0.04932 | 0.0009526 | PASS |
| ssys.test_models3.pp2005_cstr_arrhenius | 2 | PASS | 0.312 | 0.001267 | 0.05087 | 0.001302 | PASS |
| ssys.test_models3.pp2005_exponential_exact | 1 | PASS | 0.2717 | 0.00141 | 0.03878 | 0.001516 | PASS |
| ssys.test_models3.rv1990_central_chisquared | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_f | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_t_density | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.s1988_monod_chemostat | 2 | PASS | 0.2784 | 0.001541 | 0.04245 | 0.001653 | PASS |
| ssys.test_models3.s1993_mixed_terms | 2 | PASS | 0.2791 | 0.001705 | 0.04808 | 0.001708 | PASS |
| ssys.test_models3.s1993_sum_radical | 1 | PASS | 0.2893 | 0.001361 | 0.03661 | 0.001466 | PASS |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 0.3163 | 0.001246 | 0.04889 | 0.00146 | PASS |
| ssys.test_models3.v1988a_sin_exp_system | 2 | PASS | 2.081 | 0.001372 | 0.04443 | 0.001463 | PASS |
| ssys.test_models3.v1988a_weibull_growth | 1 | PASS | 0.2967 | 0.001467 | 0.04401 | 0.001572 | PASS |
| ssys.test_models3.v1988b_exponential_ode | 1 | PASS | 0.2752 | 0.001593 | 0.03587 | 0.00164 | PASS |
| ssys.test_models3.v1988b_gma_to_ssystem | 3 | PASS | 0.297 | 0.001278 | 0.03913 | 0.001351 | PASS |
| ssys.test_models3.v1990_cooke_endemic | 3 | PASS | 0.2999 | 0.001277 | 0.04852 | 0.001435 | PASS |
| ssys.test_models3.v1990_endemic_exp_infection | 2 | PASS | 0.3374 | 0.001729 | 0.04565 | 0.001693 | PASS |
| ssys.test_models3.v1990_kemper_endemic | 3 | PASS | 0.3603 | 0.001198 | 0.04963 | 0.001387 | PASS |
| ssys.test_models3.v1992_blasius_equation | 3 | PASS | 0.2743 | 0.001641 | 0.04186 | 0.001944 | PASS |
| ssys.test_models3.v1992_log_ode | 3 | PASS | 1.267 | 0.002019 | 0.0484 | 0.002296 | PASS |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 1.225 | 0.002049 | 0.04668 | 0.002254 | PASS |
| ssys.test_models3.v1993_forced_oscillator | 2 | PASS | 1.264 | 0.002461 | 0.0465 | 0.002849 | PASS |
| ssys.test_models3.v1993_rossler_band | 3 | PASS | 0.3276 | 0.001714 | 0.04427 | 0.001752 | PASS |
| ssys.test_models3.v2005_bistable_gene | 4 | PASS | 0.3971 | 0.002126 | 0.05383 | 0.001916 | PASS |
| ssys.test_models3.z2022_pll_converter | 2 | PASS | 1.348 | 0.001781 | 0.0482 | 0.002071 | PASS |
| ssys.test_models4.bergman1989 | 3 | PASS | 0.2765 | 0.001295 | 0.04625 | 0.001503 | PASS |
| ssys.test_models4.de_young1992 | 4 | PASS | 0.4003 | 0.001285 | 0.06907 | 0.00145 | PASS |
| ssys.test_models4.dreisigmeyer2008 | 3 | PASS | 0.3849 | 0.001592 | 0.05824 | 0.001388 | PASS |
| ssys.test_models4.fink2000 | 3 | PASS | 0.3702 | 0.001695 | 0.07543 | 0.001841 | PASS |
| ssys.test_models4.gardner2000 | 2 | PASS | 0.32 | 0.002022 | 0.04531 | 0.002204 | PASS |
| ssys.test_models4.goldbeter1996 | 3 | PASS | 0.4056 | 0.003801 | 0.05508 | 0.004782 | PASS |
| ssys.test_models4.kholodenko2000 | 8 | PASS | 0.4708 | 0.001787 | 0.0708 | 0.001988 | PASS |
| ssys.test_models4.krishna2006 | 3 | PASS | 0.2929 | 0.007922 | 0.0483 | 0.00771 | PASS |
| ssys.test_models4.lander2009 | 3 | PASS | 0.3413 | 0.001666 | 0.04944 | 0.00184 | PASS |
| ssys.test_models4.lev_bar-or2000 | 5 | PASS | 0.3657 | 0.004155 | 0.06113 | 0.00448 | PASS |
| ssys.test_models4.lipniacki2006 | 2 | PASS | 0.2772 | 0.001452 | 0.04357 | 0.001596 | PASS |
| ssys.test_models4.mangan2003 | 2 | PASS | 0.3129 | 0.001715 | 0.05164 | 0.001759 | PASS |
| ssys.test_models4.mcmillen2002 | 4 | PASS | 0.3137 | 0.001973 | 0.05617 | 0.002388 | PASS |
| ssys.test_models4.mueller2006 | 6 | PASS | 0.4508 | 0.001188 | 0.08026 | 0.001206 | PASS |
| ssys.test_models4.ozbudak2004 | 2 | PASS | 0.2662 | 0.0008384 | 0.04501 | 0.0009286 | PASS |
| ssys.test_models4.rosenfeld2002 | 2 | PASS | 0.2986 | 0.00165 | 0.04448 | 0.001828 | PASS |
| ssys.test_models4.samoilov2005 | 6 | PASS | 0.3194 | 0.001807 | 0.05431 | 0.001698 | PASS |
| ssys.test_models4.selkov1968 | 2 | PASS | 0.2628 | 0.002041 | 0.04267 | 0.002338 | PASS |
| ssys.test_models4.weber2018 | 4 | PASS | 1.348 | 0.004444 | 0.06345 | 0.004346 | PASS |
| ssys.test_models4.xiong2018 | 3 | PASS | 0.4228 | 0.001576 | 0.04824 | 0.001852 | PASS |

