## amici-sens-antimony: BNGsim vs AMICI: ODE and forward sensitivities on the Antimony models of lanl/ssys

117 of 117 models have a correctness result: BAD_TEST 1, EXCEPTION 7, PASS 109.
Timed where both agreed: 72 models.
- other/bngsim warm solve, geometric mean 2.86 (95% CI 2.52-3.24; 72 models)
- other/bngsim pre-simulation, geometric mean 13.6 (95% CI 12.9-14.3; 72 models)
- other_ode/bngsim_ode warm solve, geometric mean 4.65 (95% CI 4.29-5.03; 72 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| ssys.test_models1.m01_exp_decay | 1 | PASS | 1.537 | 0.001752 | 21.48 | 0.005788 | 0.01891 | 0.0007967 | PASS |
| ssys.test_models1.m02_logistic | 1 | PASS | 4.508 | 0.003923 | 30.76 | 0.01263 | 0.02078 | 0.001319 | PASS |
| ssys.test_models1.m03_lotka_volterra | 2 | PASS | 3.36 | 0.00811 | 32.29 | 0.02414 | 0.02419 | 0.001524 | PASS |
| ssys.test_models1.m04_mass_action_branch | 4 | PASS | 1.799 | 0.003386 | 24.23 | 0.0193 | 0.0357 | 0.000884 | PASS |
| ssys.test_models1.m05_three_term_sum | 1 | PASS | 1.787 | 0.002634 | 20.85 | 0.008297 | 0.02242 | 0.0008403 | PASS |
| ssys.test_models1.m06_feedback | 2 | PASS | 1.416 | 0.003222 | 23.05 | 0.01327 | 0.03104 | 0.0009155 | PASS |
| ssys.test_models1.m07_sir | 3 | PASS | 1.336 | 0.004982 | 21.73 | 0.01994 | 0.02803 | 0.001518 | PASS |
| ssys.test_models1.m08_bertalanffy | 1 | PASS | 1.595 | 0.001714 | 21.27 | 0.005681 | 0.01806 | 0.0006101 | PASS |
| ssys.test_models1.m09_a_plus_b_to_c | 3 | PASS | 1.244 | 0.001194 | 20.85 | 0.005304 | 0.02303 | 0.0005702 | PASS |
| ssys.test_models1.m10_van_der_pol | 2 | PASS | 1.353 | 0.004783 | 21.66 | 0.01427 | 0.02225 | 0.002071 | PASS |
| ssys.test_models1.m11_monod_chemostat | 2 | PASS | 1.656 | 0.003328 | 23.78 | 0.01206 | 0.0261 | 0.00106 | PASS |
| ssys.test_models1.m12_toy_mass_action | 2 | PASS | 1.821 | 0.003676 | 21.31 | 0.01568 | 0.02565 | 0.0009024 | PASS |
| ssys.test_models1.m13_composite_func_decomp | 1 | PASS | 1.146 | 0.001679 | 20.14 | 0.006073 | 0.01887 | 0.0008209 | PASS |
| ssys.test_models1.m14_michaelis_menten_prod_deg | 1 | PASS | 1.328 | 0.00189 | 22.6 | 0.007328 | 0.01404 | 0.0005499 | PASS |
| ssys.test_models1.m15_tryptophan_operon | 3 | PASS | 1.658 | 0.005256 | 23.56 | 0.02137 | 0.03241 | 0.001092 | PASS |
| ssys.test_models1.m16_normal_dens | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m17_central_t | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m18_goodwin | 3 | PASS | 1.65 | 0.008011 | 22.43 | 0.02193 | 0.01892 | 0.0009182 | PASS |
| ssys.test_models1.m19_rm_predator_prey | 2 | PASS | 1.643 | 0.004035 | 21.26 | 0.0151 | 0.0203 | 0.0008145 | PASS |
| ssys.test_models1.m20_briggs_haldane | 3 | PASS | 1.527 | 0.002601 | 20.76 | 0.01093 | 0.0285 | 0.0007374 | PASS |
| ssys.test_models1.m21_haldane_chemostat | 2 | PASS | 1.446 | 0.00657 | 25.04 | 0.02422 | 0.0236 | 0.001151 | PASS |
| ssys.test_models1.m22_brusselator | 2 | PASS | 1.457 | 0.007006 | 20.72 | 0.01866 | 0.02419 | 0.001994 | PASS |
| ssys.test_models1.m23_mwc | 11 | PASS | 2.536 | 0.01574 | 24.4 | 0.02853 | 0.1335 | 0.001058 | PASS |
| ssys.test_models1.m24_scalarexplog | 1 | PASS | 1.781 | 0.002088 | 21.2 | 0.00572 | 0.02239 | 0.0008215 | PASS |
| ssys.test_models1.m25_cstr | 2 | PASS | 1.535 | 0.006236 | 21.67 | 0.02208 | 0.0207 | 0.0009972 | PASS |
| ssys.test_models1.m26_cos_growth | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m27_spiral | 2 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models1.m28_torus | 3 | PASS |  |  |  |  | 0.07199 | 0.002589 | PASS |
| ssys.test_models1.m29_time_varying_beta | 4 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| ssys.test_models2.s1987_4c_exp_composition | 1 | PASS | 1.312 | 0.001524 | 22.41 | 0.005391 | 0.01426 | 0.0006511 | PASS |
| ssys.test_models2.s1987_4d_sum_reduction | 1 | PASS |  |  |  |  | 0.03999 | 0.001837 | PASS |
| ssys.test_models2.s1987_5_cstr | 2 | PASS | 1.497 | 0.005705 | 21.26 | 0.01925 | 0.0194 | 0.001237 | PASS |
| ssys.test_models2.s1987_a1_exponential | 1 | PASS |  |  |  |  | 0.03803 | 0.00163 | PASS |
| ssys.test_models2.s1987_a2_riccati | 1 | PASS |  |  |  |  | 0.03815 | 0.001706 | PASS |
| ssys.test_models2.s1987_a3_cos_growth | 1 | PASS |  |  |  |  | 1.159 | 0.002455 | PASS |
| ssys.test_models2.s1987_a4_logistic | 1 | PASS |  |  |  |  | 0.03889 | 0.001189 | PASS |
| ssys.test_models2.s1987_a5_spiral | 1 | PASS |  |  |  |  | 0.0454 | 0.001348 | PASS |
| ssys.test_models2.s1987_b1_lotka_volterra | 2 | PASS |  |  |  |  | 0.04116 | 0.003873 | PASS |
| ssys.test_models2.s1987_b2_linear_chain | 3 | PASS |  |  |  |  | 0.1498 | 0.001614 | PASS |
| ssys.test_models2.s1987_b3_nonlinear_chain | 3 | PASS |  |  |  |  | 0.04057 | 0.002011 | PASS |
| ssys.test_models2.s1987_b4_torus | 3 | PASS |  |  |  |  | 0.04522 | 0.001774 | PASS |
| ssys.test_models2.s1987_b5_rigid_body | 3 | PASS |  |  |  |  | 0.04157 | 0.001963 | PASS |
| ssys.test_models2.s1987_b_binary | 3 | PASS |  |  |  |  | 0.04261 | 0.00156 | PASS |
| ssys.test_models2.s1987_c1_decay_chain | 10 | PASS |  |  |  |  | 0.04922 | 0.002085 | PASS |
| ssys.test_models2.s1987_c2_decay_chain2 | 10 | PASS |  |  |  |  | 0.05129 | 0.001603 | PASS |
| ssys.test_models2.s1987_c3_parabolic_pde | 10 | PASS |  |  |  |  | 0.1584 | 0.002584 | PASS |
| ssys.test_models2.s1987_c_implicit_de | 2 | PASS | 1.1 | 0.001294 | 19.43 | 0.007453 | 0.01973 | 0.0005626 | PASS |
| ssys.test_models2.s1987_d1_orbit_e0.1 | 4 | PASS | 1.926 | 0.01969 | 20.25 | 0.01728 | 0.03303 | 0.002241 | PASS |
| ssys.test_models2.s1987_d2_orbit_e0.3 | 4 | PASS | 1.646 | 0.02085 | 20.05 | 0.01816 | 0.02821 | 0.002603 | PASS |
| ssys.test_models2.s1987_d3_orbit_e0.5 | 4 | PASS | 1.382 | 0.0219 | 23.05 | 0.0193 | 0.02805 | 0.00294 | PASS |
| ssys.test_models2.s1987_d4_orbit_e0.7 | 4 | PASS | 1.672 | 0.01914 | 20.79 | 0.01392 | 0.0321 | 0.002312 | PASS |
| ssys.test_models2.s1987_d5_orbit_e0.9 | 4 | PASS | 1.669 | 0.02067 | 23.5 | 0.01662 | 0.03261 | 0.002962 | PASS |
| ssys.test_models2.s1987_e1_bessel | 2 | PASS |  |  |  |  | 0.04181 | 0.001437 | PASS |
| ssys.test_models2.s1987_e2_van_der_pol | 2 | PASS |  |  |  |  | 0.03924 | 0.004397 | PASS |
| ssys.test_models2.s1987_e3_duffing | 2 | PASS |  |  |  |  | 1.114 | 0.004288 | PASS |
| ssys.test_models2.s1987_e4_falling_body | 2 | PASS |  |  |  |  | 0.04023 | 0.001336 | PASS |
| ssys.test_models2.s1987_e5_implicit | 2 | PASS |  |  |  |  | 0.03974 | 0.001362 | PASS |
| ssys.test_models3.a2013_power_system_2machine | 4 | PASS |  |  |  |  | 1.316 | 0.002649 | PASS |
| ssys.test_models3.a2013_power_system_3machine | 4 | PASS |  |  |  |  | 0.9435 | 0.003033 | PASS |
| ssys.test_models3.a2017_gompertz_recasting | 1 | PASS |  |  |  |  | 1.274 | 0.001662 | PASS |
| ssys.test_models3.dn2015_planetary_motion | 2 | PASS |  |  |  |  | 0.04205 | 0.001475 | PASS |
| ssys.test_models3.dn2015b_michaelis_menten | 1 | PASS |  |  |  |  | 0.04021 | 0.001774 | PASS |
| ssys.test_models3.dn2015b_sinx_recasting | 1 | PASS |  |  |  |  | 1.272 | 0.001528 | PASS |
| ssys.test_models3.hbf1998_brusselator | 2 | PASS | 1.518 | 0.004755 | 20.75 | 0.01481 | 0.01614 | 0.001433 | PASS |
| ssys.test_models3.hbf1998_morse_oscillator | 2 | PASS |  |  |  |  | 0.04175 | 0.002073 | PASS |
| ssys.test_models3.hbf1998_semiconductor_exciton | 2 | PASS | 1.932 | 0.005311 | 21.39 | 0.01629 | 0.01887 | 0.000992 | PASS |
| ssys.test_models3.hbf1998_three_wave | 3 | PASS |  |  |  |  | 0.05916 | 0.001889 | PASS |
| ssys.test_models3.i1988_metabolic_pathway | 9 | PASS | 2.03 | 0.02617 | 22.5 | 0.1101 | 0.04719 | 0.001302 | PASS |
| ssys.test_models3.kpw2024_exponential_lifting | 1 | PASS |  |  |  |  | 0.0401 | 0.001397 | PASS |
| ssys.test_models3.ms2007_fermentation_yeast | 5 | PASS | 1.972 | 0.05799 | 23.47 | 0.02954 | 0.04634 | 0.002709 | PASS |
| ssys.test_models3.ms2007_mm_to_gma | 1 | PASS | 1.686 | 0.00174 | 23.01 | 0.007014 | 0.01713 | 0.000541 | PASS |
| ssys.test_models3.ms2007_tryptophan_operon | 3 | PASS | 1.854 | 0.004853 | 22.77 | 0.02595 | 0.03761 | 0.001318 | PASS |
| ssys.test_models3.p2011_branched_sc | 4 | PASS | 1.466 | 0.006205 | 22.8 | 0.01136 | 0.03779 | 0.0008078 | PASS |
| ssys.test_models3.p2011_linear_pathway_mm | 2 | PASS |  |  |  |  | 0.05197 | 0.001805 | PASS |
| ssys.test_models3.pp2005_cstr_arrhenius | 2 | PASS | 1.45 | 0.005318 | 24.93 | 0.02244 | 0.02443 | 0.0008349 | PASS |
| ssys.test_models3.pp2005_exponential_exact | 1 | PASS |  |  |  |  | 0.04098 | 0.001528 | PASS |
| ssys.test_models3.rv1990_central_chisquared | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_f | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.rv1990_central_t_density | 3 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['t'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| ssys.test_models3.s1988_monod_chemostat | 2 | PASS | 1.445 | 0.002692 | 20.27 | 0.009199 | 0.01731 | 0.0006594 | PASS |
| ssys.test_models3.s1993_mixed_terms | 2 | PASS |  |  |  |  | 0.05182 | 0.002162 | PASS |
| ssys.test_models3.s1993_sum_radical | 1 | PASS |  |  |  |  | 0.03902 | 0.001451 | PASS |
| ssys.test_models3.v1988a_endemic_infection | 3 | PASS | 1.413 | 0.003541 | 23.29 | 0.01633 | 0.03296 | 0.000874 | PASS |
| ssys.test_models3.v1988a_sin_exp_system | 2 | PASS |  |  |  |  | 1.082 | 0.001587 | PASS |
| ssys.test_models3.v1988a_weibull_growth | 1 | PASS | 1.384 | 0.0156 | 19.73 | 0.008222 | 0.02571 | 0.0006278 | PASS |
| ssys.test_models3.v1988b_exponential_ode | 1 | PASS |  |  |  |  | 0.03842 | 0.001708 | PASS |
| ssys.test_models3.v1988b_gma_to_ssystem | 3 | PASS | 1.278 | 0.002353 | 27.6 | 0.008749 | 0.0171 | 0.0008119 | PASS |
| ssys.test_models3.v1990_cooke_endemic | 3 | PASS | 1.309 | 0.002241 | 22.8 | 0.01036 | 0.02262 | 0.000594 | PASS |
| ssys.test_models3.v1990_endemic_exp_infection | 2 | PASS | 1.834 | 0.007294 | 19.98 | 0.01687 | 0.01819 | 0.0007632 | PASS |
| ssys.test_models3.v1990_kemper_endemic | 3 | PASS | 1.501 | 0.00304 | 22.15 | 0.01695 | 0.02233 | 0.000859 | PASS |
| ssys.test_models3.v1992_blasius_equation | 3 | PASS | 1.743 | 0.002691 | 23.89 | 0.009508 | 0.02189 | 0.001142 | PASS |
| ssys.test_models3.v1992_log_ode | 3 | PASS |  |  |  |  | 1.331 | 0.002194 | PASS |
| ssys.test_models3.v1993_blue_sky | 2 | PASS | 1.392 | 0.003465 | 20.92 | 0.009368 | 0.02731 | 0.001577 | PASS |
| ssys.test_models3.v1993_forced_oscillator | 2 | PASS | 1.392 | 0.002825 | 19.81 | 0.008614 | 0.01715 | 0.001148 | PASS |
| ssys.test_models3.v1993_rossler_band | 3 | PASS | 1.365 | 0.003591 | 21.17 | 0.01206 | 0.02576 | 0.001133 | PASS |
| ssys.test_models3.v2005_bistable_gene | 4 | PASS | 1.633 | 0.008187 | 24.12 | 0.01769 | 0.02609 | 0.001515 | PASS |
| ssys.test_models3.z2022_pll_converter | 2 | PASS | 2.225 | 0.004537 | 21.5 | 0.01578 | 0.02969 | 0.001185 | PASS |
| ssys.test_models4.bergman1989 | 3 | PASS | 1.212 | 0.003742 | 29.68 | 0.01804 | 0.01902 | 0.0008866 | PASS |
| ssys.test_models4.de_young1992 | 4 | PASS | 2.215 | 0.01227 | 22.9 | 0.04807 | 0.05205 | 0.001251 | PASS |
| ssys.test_models4.dreisigmeyer2008 | 3 | PASS | 2.492 | 0.01116 | 21.76 | 0.02775 | 0.03435 | 0.001012 | PASS |
| ssys.test_models4.fink2000 | 3 | PASS | 2.267 | 0.01907 | 28.51 | 0.05507 | 0.04576 | 0.001594 | PASS |
| ssys.test_models4.gardner2000 | 2 | PASS | 1.478 | 0.008752 | 18.85 | 0.01994 | 0.01729 | 0.00138 | PASS |
| ssys.test_models4.goldbeter1996 | 3 | PASS | 2.071 | 0.03614 | 24.06 | 0.09877 | 0.02853 | 0.003335 | PASS |
| ssys.test_models4.kholodenko2000 | 8 | PASS | 2.162 | 0.01912 | 24.96 | 0.09083 | 0.05033 | 0.001001 | PASS |
| ssys.test_models4.krishna2006 | 3 | PASS | 1.441 | 0.01937 | 20.25 | 0.03886 | 0.01992 | 0.003693 | PASS |
| ssys.test_models4.lander2009 | 3 | PASS | 1.791 | 0.006234 | 26.08 | 0.02767 | 0.0363 | 0.00117 | PASS |
| ssys.test_models4.lev_bar-or2000 | 5 | PASS | 1.756 | 0.04635 | 25.85 | 0.111 | 0.03247 | 0.002116 | PASS |
| ssys.test_models4.lipniacki2006 | 2 | PASS | 1.725 | 0.002115 | 22.33 | 0.009923 | 0.02455 | 0.0006332 | PASS |
| ssys.test_models4.mangan2003 | 2 | PASS | 2.363 | 0.006464 | 20.68 | 0.0154 | 0.06214 | 0.0007511 | PASS |
| ssys.test_models4.mcmillen2002 | 4 | PASS | 1.483 | 0.01582 | 26.19 | 0.03233 | 0.03238 | 0.001443 | PASS |
| ssys.test_models4.mueller2006 | 6 | PASS | 2.542 | 0.01797 | 26.27 | 0.03669 | 0.03203 | 0.001626 | PASS |
| ssys.test_models4.ozbudak2004 | 2 | PASS | 1.692 | 0.005473 | 24.49 | 0.007649 | 0.03017 | 0.0006067 | PASS |
| ssys.test_models4.rosenfeld2002 | 2 | PASS | 1.761 | 0.004737 | 22.6 | 0.01853 | 0.01583 | 0.001092 | PASS |
| ssys.test_models4.samoilov2005 | 6 | PASS | 1.473 | 0.00387 | 22.57 | 0.0118 | 0.03184 | 0.0007772 | PASS |
| ssys.test_models4.selkov1968 | 2 | PASS | 1.534 | 0.004758 | 22.39 | 0.01466 | 0.02482 | 0.00138 | PASS |
| ssys.test_models4.weber2018 | 4 | PASS | 1.842 | 0.03162 | 25.63 | 0.07533 | 0.05327 | 0.004195 | PASS |
| ssys.test_models4.xiong2018 | 3 | PASS | 1.687 | 0.004838 | 21.34 | 0.02162 | 0.02093 | 0.001094 | PASS |

