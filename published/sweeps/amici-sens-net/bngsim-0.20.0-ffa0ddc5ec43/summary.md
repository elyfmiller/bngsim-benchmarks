## amici-sens-net: BNGsim vs AMICI: ODE and forward sensitivities on SBML exported from BNG .net

585 of 585 models have a correctness result: BAD_TEST 19, DIFF 7, PASS 460, REFERENCE_FAILED 80, TIMEOUT 1, UNSUPPORTED 18.
DIFF attributions by the sweep's checks: attributed: amici 4, attributed: bngsim 1, unattributed 2.
amici refuted by other engines (REFERENCE_FAILED): 2.
Timed where both agreed: 456 models.
- other/bngsim warm solve, geometric mean 3.63 (95% CI 3.42-3.85; 456 models)
- other/bngsim pre-simulation, geometric mean 19.3 (95% CI 17.9-20.8; 451 models; 5 left out, whose compile came from a stored build, measured where it was built)
- other_ode/bngsim_ode warm solve, geometric mean 3.98 (95% CI 3.74-4.24; 456 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| bngl_models.my_models.nf.bug_states_break_rb_plotting | 6 | PASS | 1.463 | 0.003707 | 29 | 0.007238 | 0.2374 | 0.0007041 | PASS |
| bngl_models.my_models.ode.4var_model | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -12) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.4var_model_with_fdc | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.a_plus_b_2 | 9 | PASS | 1.461 | 0.002916 | 26.9 | 0.01313 | 0.2373 | 0.0005646 | PASS |
| bngl_models.my_models.ode.actcells_v11b | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -3) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.after_bunching | 97 | PASS | 14.41 | 0.1144 | 54.13 | 0.6393 | 8.092 | 0.01436 | PASS |
| bngl_models.my_models.ode.after_decoupling | 6 | PASS | 1.611 | 0.002434 | 25.82 | 0.00922 | 0.3048 | 0.0004677 | PASS |
| bngl_models.my_models.ode.after_scaling_test | 21 | PASS | 2.009 | 0.01919 | 31.23 | 0.08485 | 0.6328 | 0.00169 | PASS |
| bngl_models.my_models.ode.air_travel_model | 6 | PASS | 0.3884 | 0.007479 | 24.03 | 0.01706 | 0.2377 | 0.001135 | PASS |
| bngl_models.my_models.ode.all_data_v3_scatter_search | 9 | PASS | 3.936 | 0.05809 | 50.05 | 0.2205 | 0.4745 | 0.00408 | PASS |
| bngl_models.my_models.ode.ampk_assembly_v1 | 47 | PASS | 3.494 | 0.02764 | 31.24 | 0.1108 | 1.093 | 0.00205 | PASS |
| bngl_models.my_models.ode.asymp | 3 | PASS | 1.8 | 0.0121 | 224 | 0.006419 | 0.3436 | 0.00404 | PASS |
| bngl_models.my_models.ode.atg_activation_v1 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.atg_activation_v2 | 14 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.atg_model_v12 | 9 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v14 | 9 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v16 | 4 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v2 | 185 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.atg_model_v7 | 4 | PASS | 4.176 | 0.06066 | 426.9 | 0.03535 | 0.5031 | 0.003825 | PASS |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_more_complete_scheme | 10 | PASS | 1.51 | 0.01381 | 28.98 | 0.04118 | 0.3108 | 0.001561 | PASS |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_v1 | 14 | PASS | 2.082 | 0.0117 | 25.99 | 0.0844 | 0.3828 | 0.001669 | PASS |
| bngl_models.my_models.ode.avdyn | 4 | PASS | 1.409 | 0.009663 | 26.88 | 0.03496 | 0.274 | 0.001607 | PASS |
| bngl_models.my_models.ode.avdyn2_ok | 5 | PASS | 1.789 | 0.01012 | 26.67 | 0.03907 | 0.3009 | 0.0007686 | PASS |
| bngl_models.my_models.ode.avdyn4 | 3 | PASS | 1.819 | 0.008183 | 27.93 | 0.02551 | 0.2776 | 0.0006103 | PASS |
| bngl_models.my_models.ode.avdyn6 | 3 | PASS | 2.122 | 0.00725 | 29.59 | 0.02256 | 0.2945 | 0.001136 | PASS |
| bngl_models.my_models.ode.basal_egfr_signaling_hela_s3 | 355 | PASS | 57.54 | 1.777 | 709.6 | 6.616 | 19.12 | 0.1863 | PASS |
| bngl_models.my_models.ode.basal_receptor_signaling | 355 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.before_bunching | 593 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.before_decoupling | 8 | PASS | 0.4336 | 0.005584 | 27.31 | 0.01794 | 0.2709 | 0.0009365 | PASS |
| bngl_models.my_models.ode.before_scaling | 31 | PASS | 2.72 | 0.02999 | 27.24 | 0.1546 | 0.4105 | 0.002402 | PASS |
| bngl_models.my_models.ode.bergpurcell_v2 | 3 | PASS | 1.885 | 0.003611 | 29.35 | 0.01375 | 0.3445 | 0.0005025 | PASS |
| bngl_models.my_models.ode.bergpurcell_v3 | 4 | PASS | 2.003 | 0.004757 | 26.6 | 0.01554 | 0.3282 | 0.0006399 | PASS |
| bngl_models.my_models.ode.bergpurcell_v4 | 4 | PASS | 2.409 | 0.005587 | 28 | 0.01676 | 0.378 | 0.0006881 | PASS |
| bngl_models.my_models.ode.bertalanffy | 2 | PASS | 1.88 | 0.001996 | 26.27 | 0.005897 | 0.2238 | 0.0004529 | PASS |
| bngl_models.my_models.ode.binding_dnp_bsa | 17 | PASS | 0.9665 | 0.005696 | 26.2 | 0.02846 | 0.4784 | 0.001542 | PASS |
| bngl_models.my_models.ode.bngl_book_testing | 3 | PASS | 0.3722 | 0.002942 | 27.15 | 0.007389 | 0.2794 | 0.001265 | PASS |
| bngl_models.my_models.ode.bogdan_1 | 1 | PASS | 0.7841 | 0.003044 | 28.46 | 0.008703 | 0.2916 | 0.0004048 | PASS |
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | PASS | 1.838 | 0.001632 | 24.31 | 0.01905 | 0.2517 | 0.0003783 | PASS |
| bngl_models.my_models.ode.boris_model3_check_v1 | 2 | PASS |  |  |  |  | 0.4137 | 0.0003821 | PASS |
| bngl_models.my_models.ode.bp | 8 | PASS | 2.378 | 0.008654 | 27.61 | 0.04094 | 0.4182 | 0.0009309 | PASS |
| bngl_models.my_models.ode.bp_dct | 6 | PASS | 1.993 | 0.003054 | 25.58 | 0.01522 | 0.3109 | 0.0004443 | PASS |
| bngl_models.my_models.ode.bp_theory_dct | 10 | PASS | 2.553 | 0.007528 | 30.55 | 0.03556 | 0.3815 | 0.0007227 | PASS |
| bngl_models.my_models.ode.calcium2 | 3 | PASS | 1.823 | 0.01331 | 30.95 | 0.04218 | 0.3354 | 0.001185 | PASS |
| bngl_models.my_models.ode.cam_ca_interaction_v1_1 | 3 | PASS | 1.86 | 0.01491 | 32.22 | 0.04399 | 0.2637 | 0.001913 | PASS |
| bngl_models.my_models.ode.cam_kras4b_pi3k_v1 | 10 | PASS | 1.565 | 0.01306 | 25.67 | 0.03983 | 0.2646 | 0.001162 | PASS |
| bngl_models.my_models.ode.cam_kras4b_pi3k_v5 | 45 | PASS | 7.358 | 0.5592 | 35.54 | 1.911 | 0.8912 | 0.01414 | PASS |
| bngl_models.my_models.ode.caoscillate_sat_2 | 4 | PASS | 1.896 | 0.02729 | 30.05 | 0.06673 | 0.301 | 0.002744 | PASS |
| bngl_models.my_models.ode.catalysis | 10 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.check_scaling | 10 | PASS | 1.656 | 0.01226 | 29.24 | 0.0514 | 0.3775 | 0.001195 | PASS |
| bngl_models.my_models.ode.compressed_model_hela | 577 | PASS | 61.62 | 0.5118 | 741 | 1.337 | 12.19 | 0.04676 | PASS |
| bngl_models.my_models.ode.compression_v1 | 8 | PASS | 0.4642 | 0.007826 | 26.98 | 0.02396 | 0.2546 | 0.0009939 | PASS |
| bngl_models.my_models.ode.continue | 5 | PASS | 0.3544 | 0.001256 | 30.03 | 0.005957 | 0.263 | 0.0005385 | PASS |
| bngl_models.my_models.ode.corrected_mapk | 34 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | PASS | 2.751 | 0.01771 | 27.99 | 0.05684 | 0.327 | 0.0008526 | PASS |
| bngl_models.my_models.ode.decay | 3 | PASS | 1.354 | 0.001565 | 29.84 | 0.005265 | 0.2769 | 0.0006553 | PASS |
| bngl_models.my_models.ode.degradation_test_2 | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.detailed_balance | 5 | PASS | 1.937 | 0.01371 | 29.32 | 0.09728 | 0.3013 | 0.0008937 | PASS |
| bngl_models.my_models.ode.df3_assembly_surface | 13 | PASS | 1.886 | 0.07635 | 28.44 | 0.5921 | 0.3674 | 0.004436 | PASS |
| bngl_models.my_models.ode.df3_dissociation | 4 | PASS | 0.3904 | 0.0109 | 24.59 | 0.1496 | 0.2372 | 0.001109 | PASS |
| bngl_models.my_models.ode.dimer_phos2 | 16 | PASS | 1.77 | 0.01792 | 32.53 | 0.03735 | 0.3737 | 0.001524 | PASS |
| bngl_models.my_models.ode.diversity | 8 | PASS | 1.623 | 0.03078 | 31.47 | 0.125 | 0.3381 | 0.00279 | PASS |
| bngl_models.my_models.ode.double_exp | 4 | PASS | 1.552 | 0.002079 | 26 | 0.00728 | 0.233 | 0.0005042 | PASS |
| bngl_models.my_models.ode.eff_val | 10 | PASS | 1.259 | 0.01011 | 25.92 | 0.04326 | 0.3538 | 0.001339 | PASS |
| bngl_models.my_models.ode.eff_val_v4 | 15 | PASS | 2.891 | 0.01875 | 26.48 | 0.06561 | 0.2297 | 0.001174 | PASS |
| bngl_models.my_models.ode.egfr_net_6 | 356 | PASS | 37.81 | 3.967 | 339.6 | 8.904 | 19.36 | 0.1772 | PASS |
| bngl_models.my_models.ode.egfr_net_red_1 | 40 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.egfr_path | 18 | PASS | 0.68 | 0.01654 | 26.06 | 0.02623 | 0.3489 | 0.000546 | PASS |
| bngl_models.my_models.ode.egfr_path_1 | 18 | PASS | 0.6786 | 0.02493 | 27.33 | 0.03871 | 0.3477 | 0.0008202 | PASS |
| bngl_models.my_models.ode.eid_v2_current_code_params | 26 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.eid_vs_rbm_18feb2022 | 53 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.elephant_9 | 1 | PASS | 3.02 | 0.005198 | 24.77 | 0.02076 | 0.3123 | 0.0008189 | PASS |
| bngl_models.my_models.ode.erlang | 13 | PASS | 0.4474 | 0.003493 | 26.7 | 0.0104 | 0.2454 | 0.001391 | PASS |
| bngl_models.my_models.ode.errnofrees | 7 | PASS | 1.789 | 0.005211 | 27.27 | 0.02534 | 0.2328 | 0.0006818 | PASS |
| bngl_models.my_models.ode.error_with_too-much-nesting_5 | 2 | PASS | 1.53 | 0.0009908 | 27.02 | 0.01059 | 0.2789 | 0.0003097 | PASS |
| bngl_models.my_models.ode.example | 19 | PASS | 1.946 | 0.01616 | 31.07 | 0.1169 | 0.4918 | 0.001669 | PASS |
| bngl_models.my_models.ode.examplemodel3 | 156 | PASS | 11.56 | 0.3818 | 66.95 | 1.589 | 8.934 | 0.02958 | PASS |
| bngl_models.my_models.ode.examplemodel4_v6 | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.exclude_test | 3 | PASS | 0.3909 | 0.001742 | 28.26 | 0.01413 | 0.2811 | 0.0005748 | PASS |
| bngl_models.my_models.ode.fceri_ji | 354 | PASS | 34.64 | 2.165 | 312.3 | 6.485 | 17.33 | 0.2933 | PASS |
| bngl_models.my_models.ode.fceri_ji_4 | 354 | PASS | 34.6 | 2.174 | 312.4 | 6.464 | 17.16 | 0.2928 | PASS |
| bngl_models.my_models.ode.fceri_ji_red_3 | 172 | PASS | 9.643 | 0.5188 | 86.17 | 1.938 | 11.26 | 0.05712 | PASS |
| bngl_models.my_models.ode.fdc_acd21_v1 | 19 | PASS | 2.62 | 0.03543 | 34.98 | 0.1675 | 0.244 | 0.003517 | PASS |
| bngl_models.my_models.ode.filamentation_blue_v1 | 24 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.file | 8 | PASS | 0.4937 | 0.004872 | 25.49 | 0.0154 | 0.2375 | 0.0006723 | PASS |
| bngl_models.my_models.ode.fixedabundance | 15 | PASS | 1.571 | 0.006837 | 31.5 | 0.05656 | 0.2345 | 0.0007734 | PASS |
| bngl_models.my_models.ode.flu_dynamics_v1 | 14 | PASS | 1.759 | 0.01983 | 28.99 | 0.1468 | 0.273 | 0.0014 | PASS |
| bngl_models.my_models.ode.forward_sens_anal | 4 | PASS | 1.575 | 0.003579 | 28.73 | 0.01565 | 0.2563 | 0.0007391 | PASS |
| bngl_models.my_models.ode.fqual_v1 | 1 | PASS | 0.8236 | 0.002362 | 28.42 | 0.006198 | 0.3187 | 0.0009167 | PASS |
| bngl_models.my_models.ode.full_model_v1 | 19 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.harmonicoscillator | 26 | PASS | 2.188 | 0.01166 | 29.37 | 0.03958 | 0.706 | 0.001891 | PASS |
| bngl_models.my_models.ode.harmonicoscillator_redo_v1__patched | 27 | PASS | 2.657 | 0.01134 | 26.08 | 0.03426 | 0.4007 | 0.001444 | PASS |
| bngl_models.my_models.ode.haugh2b | 12 | PASS | 1.749 | 0.008309 | 26.59 | 0.01372 | 0.3358 | 0.0008446 | PASS |
| bngl_models.my_models.ode.haugh2b_1 | 12 | PASS | 1.562 | 0.01298 | 27.83 | 0.02379 | 0.3409 | 0.001321 | PASS |
| bngl_models.my_models.ode.heise | 5 | PASS | 0.4412 | 0.003792 | 25.33 | 0.007299 | 0.2508 | 0.0009615 | PASS |
| bngl_models.my_models.ode.hiv_v1 | 11 | PASS | 1.703 | 0.005245 | 26.45 | 0.0123 | 0.2749 | 0.001265 | PASS |
| bngl_models.my_models.ode.hiv_v1_1 | 130 | PASS | 16.11 | 0.1414 | 68.16 | 0.7104 | 5.993 | 0.02991 | PASS |
| bngl_models.my_models.ode.hiv_v2 | 22 | PASS | 2.246 | 0.00871 | 27.6 | 0.04785 | 0.3719 | 0.001673 | PASS |
| bngl_models.my_models.ode.homodimerization | 3 | PASS | 1.948 | 0.001721 | 27.01 | 0.006294 | 0.2374 | 0.0004368 | PASS |
| bngl_models.my_models.ode.ige | 9 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_it_works | 63 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_naturalonly | 36 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_restructonly | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.igf1r_model_v1 | 589 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.immob_compart_v1 | 58 | PASS | 6.697 | 0.1107 | 59.86 | 0.6 | 0.6914 | 0.007243 | PASS |
| bngl_models.my_models.ode.immob_unavailr_v2 | 32 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.immob_unavailr_v4 | 62 | PASS | 4.197 | 0.1189 | 57.17 | 0.7697 | 0.4771 | 0.007974 | PASS |
| bngl_models.my_models.ode.immob_unavailr_v6 | 30 | PASS | 2.986 | 0.06917 | 43.31 | 0.3526 | 0.3053 | 0.005048 | PASS |
| bngl_models.my_models.ode.inhibitors | 2 | PASS | 1.487 | 0.001827 | 26.48 | 0.005883 | 0.2925 | 0.0005722 | PASS |
| bngl_models.my_models.ode.inhibitors_1 | 13 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.inhibitors_v2 | 8 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.issue_198_short | 4 | PASS |  |  |  |  | 0.3689 | 0.00138 | PASS |
| bngl_models.my_models.ode.italymodel_v7 | 29 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.junk | 30 | PASS | 4.313 | 0.04463 | 33 | 0.5538 | 0.4128 | 0.002822 | PASS |
| bngl_models.my_models.ode.junk_2 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.kholodenko_2000 | 8 | PASS | 2.368 | 0.2213 | 28.31 | 0.3481 | 0.3443 | 0.003812 | PASS |
| bngl_models.my_models.ode.kholodenko_2000_wsh | 8 | PASS | 2.056 | 0.04379 | 29.9 | 0.4168 | 0.3819 | 0.001257 | PASS |
| bngl_models.my_models.ode.kinetics_mb1n | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -12) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.kp | 38 | PASS | 3.089 | 0.02656 | 31.05 | 0.2245 | 0.6094 | 0.002037 | PASS |
| bngl_models.my_models.ode.l_plus_r_v2 | 6 | PASS | 1.668 | 0.0063 | 25.41 | 0.09955 | 0.2996 | 0.0007313 | PASS |
| bngl_models.my_models.ode.l_plus_r_v3b | 96 | PASS | 8.551 | 0.06769 | 39.34 | 0.4702 | 1.972 | 0.0061 | PASS |
| bngl_models.my_models.ode.length | 8 | PASS | 1.603 | 0.001644 | 26.69 | 0.0071 | 0.3074 | 0.0007645 | PASS |
| bngl_models.my_models.ode.lifetime | 5 | PASS | 1.378 | 0.004239 | 27.31 | 0.01554 | 0.2995 | 0.0007757 | PASS |
| bngl_models.my_models.ode.line_continuation | 3 | PASS | 1.414 | 0.002103 | 27.1 | 0.006837 | 0.2952 | 0.0004697 | PASS |
| bngl_models.my_models.ode.linear | 1 | PASS | 0.3342 | 0.001119 | 28.47 | 0.001187 | 0.2694 | 0.0005429 | PASS |
| bngl_models.my_models.ode.localfunc_2 | 3 | PASS | 1.39 | 0.001797 | 28.65 | 0.005686 | 0.2942 | 0.0006735 | PASS |
| bngl_models.my_models.ode.localfunc_3 | 6 | PASS | 1.675 | 0.002425 | 26.57 | 0.005833 | 0.341 | 0.0005845 | PASS |
| bngl_models.my_models.ode.lr_binding | 10 | PASS | 2.182 | 0.01742 | 25.18 | 0.1975 | 0.3554 | 0.00117 | PASS |
| bngl_models.my_models.ode.lv_1 | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.m15 | 31 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| bngl_models.my_models.ode.m_vs_p_v1 | 18 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.macdonaldpike_29sep2010 | 6 | PASS | 2.18 | 0.004193 | 26.05 | 0.02582 | 0.3845 | 0.0004109 | PASS |
| bngl_models.my_models.ode.mapk_v1 | 298 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.mapk_v3 | 298 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.mcmillen_2002 | 4 | PASS | 1.775 | 0.06552 | 27.68 | 0.159 | 0.2809 | 0.003353 | PASS |
| bngl_models.my_models.ode.meyer | 39 | PASS | 2.667 | 0.06282 | 30.26 | 0.6109 | 0.4944 | 0.00254 | PASS |
| bngl_models.my_models.ode.mi_2nd_demo_v1 | 19 | PASS | 2.279 | 0.02475 | 38.03 | 0.04958 | 0.5275 | 0.001632 | PASS |
| bngl_models.my_models.ode.mi_2nd_demo_v2b | 21 | PASS | 2.276 | 0.07082 | 56.67 | 0.255 | 0.7349 | 0.002389 | PASS |
| bngl_models.my_models.ode.mi_demo_v2 | 4 | PASS | 1.549 | 0.007162 | 28.57 | 0.01562 | 0.2924 | 0.0006574 | PASS |
| bngl_models.my_models.ode.michment | 5 | PASS | 1.631 | 0.00381 | 30.68 | 0.01041 | 0.2492 | 0.0007409 | PASS |
| bngl_models.my_models.ode.model | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model1 | 9 | PASS | 1.744 | 0.006656 | 28.63 | 0.05825 | 0.372 | 0.0006497 | PASS |
| bngl_models.my_models.ode.model_1 | 29 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model_for_phase2_v12 | 32 | PASS | 2.941 | 0.1101 | 45.88 | 0.6811 | 0.2846 | 0.005634 | PASS |
| bngl_models.my_models.ode.model_for_phase2_v2 | 58 | PASS | 4.411 | 0.1085 | 53.46 | 0.6901 | 0.4441 | 0.007481 | PASS |
| bngl_models.my_models.ode.model_nac_phase1_v6 | 8 | PASS | 4.132 | 0.05949 | 40.79 | 0.3183 | 0.2606 | 0.003773 | PASS |
| bngl_models.my_models.ode.model_phase1_svd_v1 | 7 | PASS | 2.232 | 0.03481 | 40.36 | 0.1595 | 0.302 | 0.003555 | PASS |
| bngl_models.my_models.ode.model_step1_v1 | 10 | PASS | 2.195 | 0.07021 | 36.11 | 0.373 | 0.2083 | 0.003636 | PASS |
| bngl_models.my_models.ode.model_step2_v1 | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model_v600e_braf_v4 | 29 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.model_v600e_braf_v5 | 55 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.model_with_activatedcells_pybnf_v8 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.models_b | 94 | PASS | 9.541 | 0.03513 | 41.51 | 0.173 | 2.542 | 0.003302 | PASS |
| bngl_models.my_models.ode.models_c | 543 | PASS | 83.54 | 0.909 | 1155 | 3.133 | 17.87 | 0.2071 | PASS |
| bngl_models.my_models.ode.models_c_smallest | 16 | PASS | 2.082 | 0.0101 | 27.78 | 0.04612 | 0.4839 | 0.001414 | PASS |
| bngl_models.my_models.ode.models_f | 148 | PASS | 11.06 | 0.07005 | 51.88 | 0.3458 | 4.568 | 0.007085 | PASS |
| bngl_models.my_models.ode.models_n | 624 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.models_n_smallest | 10 | PASS | 1.774 | 0.007328 | 28.85 | 0.02904 | 0.29 | 0.001058 | PASS |
| bngl_models.my_models.ode.modified_them_v1_1 | 25 | PASS | 3.32 | 0.02164 | 29.61 | 0.1523 | 0.3018 | 0.001429 | PASS |
| bngl_models.my_models.ode.monobe_plusinh | 8 | PASS | 1.694 | 0.004391 | 30.47 | 0.01611 | 0.2519 | 0.0005374 | PASS |
| bngl_models.my_models.ode.motivating_example_2 | 78 | PASS | 5.813 | 0.4083 | 38.45 | 0.8326 | 1.843 | 0.008438 | PASS |
| bngl_models.my_models.ode.motivating_example_cbngl_2 | 78 | PASS | 3.483 | 0.3272 | 38.09 | 0.6996 | 1.916 | 0.008281 | PASS |
| bngl_models.my_models.ode.motor_1 | 4 | PASS | 1.994 | 0.003525 | 27.38 | 0.006398 | 0.2937 | 0.000488 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v1 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.mtorc1_assembly_v2 | 9 | PASS | 2.03 | 0.01151 | 29.82 | 0.05463 | 0.2956 | 0.001022 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3 | 330 | PASS | 51.54 | 1.353 | 650.5 | 10.06 | 10.94 | 0.1274 | PASS |
| bngl_models.my_models.ode.multi_bonds | 5 | PASS | 1.464 | 0.003969 | 27.64 | 0.01473 | 0.2726 | 0.0007442 | PASS |
| bngl_models.my_models.ode.multiple_bonds_per_site | 5 | PASS | 1.475 | 0.002222 | 26.49 | 0.007411 | 0.3034 | 0.0005638 | PASS |
| bngl_models.my_models.ode.mwc | 22 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.mwc_v1 | 11 | PASS | 2.824 | 0.01829 | 29.5 | 0.09231 | 0.2157 | 0.001571 | PASS |
| bngl_models.my_models.ode.normal | 2 | PASS | 1.833 | 0.002927 | 28.76 | 0.01281 | 0.3107 | 0.0006606 | PASS |
| bngl_models.my_models.ode.nsrr_no | 21 | PASS | 2.239 | 0.01042 | 25.89 | 0.07393 | 0.4399 | 0.003032 | PASS |
| bngl_models.my_models.ode.ode_model | 6 | PASS | 2.274 | 0.01024 | 27.85 | 0.03669 | 0.3514 | 0.0009265 | PASS |
| bngl_models.my_models.ode.oscillator_1 | 2 | PASS | 1.445 | 0.01778 | 28.78 | 0.04583 | 0.2973 | 0.003355 | PASS |
| bngl_models.my_models.ode.pattern_counting | 58 | PASS | 4.3 | 0.01113 | 29.87 | 0.07813 | 1.682 | 0.002413 | PASS |
| bngl_models.my_models.ode.pattern_test | 7 | PASS | 1.396 | 0.001176 | 31.84 | 0.0009312 | 0.3039 | 0.0005932 | PASS |
| bngl_models.my_models.ode.pbpk_v1 | 4 | PASS | 1.962 | 0.004721 | 30.65 | 0.02925 | 0.2444 | 0.0005934 | PASS |
| bngl_models.my_models.ode.pbpk_v2 | 7 | PASS | 2.051 | 0.03528 | 30.62 | 0.1228 | 0.2821 | 0.001991 | PASS |
| bngl_models.my_models.ode.person_v1 | 30 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| bngl_models.my_models.ode.poly | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -9) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.poly_net_truncated | 10 | PASS | 1.717 | 0.008609 | 26.99 | 0.03554 | 0.3855 | 0.001436 | PASS |
| bngl_models.my_models.ode.post | 8 | PASS | 1.718 | 0.008166 | 26.24 | 0.08616 | 0.2425 | 0.00105 | PASS |
| bngl_models.my_models.ode.primary_infection_v4 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.primary_infection_withfdcs | 6 | PASS | 1.146 | 0.01883 | 34.21 | 0.1107 | 0.3684 | 0.002537 | PASS |
| bngl_models.my_models.ode.proliferation | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.pt20485 | 46 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.pulses_demo_fixed | 2 | PASS | 1.511 | 0.002784 | 24.52 | 0.02976 | 0.2148 | 0.0003942 | PASS |
| bngl_models.my_models.ode.rab_endosome_dynamics | 15 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.rab_v3 | 11 | PASS | 3.053 | 0.07439 | 30.37 | 0.1967 | 0.2244 | 0.003869 | PASS |
| bngl_models.my_models.ode.rab_v5_4 | 36 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.race | 49 | PASS | 1.717 | 0.01262 | 25.88 | 0.05973 | 0.3861 | 0.001646 | PASS |
| bngl_models.my_models.ode.raf_dimerization_only_v1 | 12 | PASS | 1.461 | 0.007602 | 30.26 | 0.02488 | 0.2561 | 0.0008013 | PASS |
| bngl_models.my_models.ode.raf_v1 | 7 | PASS | 1.673 | 0.003873 | 27.64 | 0.01496 | 0.3015 | 0.0006707 | PASS |
| bngl_models.my_models.ode.raf_v2 | 16 | PASS | 1.686 | 0.007472 | 26.34 | 0.02962 | 0.329 | 0.00062 | PASS |
| bngl_models.my_models.ode.rafi_ground_1 | 6 | PASS | 2.173 | 0.01207 | 31.25 | 0.2179 | 0.2602 | 0.0008627 | PASS |
| bngl_models.my_models.ode.rag_ragulator_assembly_v2 | 15 | PASS | 1.962 | 0.01819 | 28.35 | 0.06954 | 0.3884 | 0.001133 | PASS |
| bngl_models.my_models.ode.rag_ragulator_assembly_v4 | 15 | PASS | 1.925 | 0.02782 | 31.31 | 0.05648 | 0.3685 | 0.001533 | PASS |
| bngl_models.my_models.ode.random_synthesis | 16 | PASS | 0.4718 | 0.004035 | 24.08 | 0.06414 | 0.2626 | 0.0008142 | PASS |
| bngl_models.my_models.ode.rapamycin_v1 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.ras_bistability_v2 | 31 | PASS | 3.101 | 0.0478 | 31.06 | 0.1347 | 0.5074 | 0.002309 | PASS |
| bngl_models.my_models.ode.ras_effectors_v1b | 21 | PASS | 1.868 | 0.01042 | 29.3 | 0.05385 | 0.3766 | 0.0007227 | PASS |
| bngl_models.my_models.ode.ras_effectors_v2 | 181 | PASS | 17.43 | 0.2838 | 57.39 | 1.029 | 4.199 | 0.01284 | PASS |
| bngl_models.my_models.ode.ras_module | 12 | PASS | 2.661 | 0.01965 | 29.24 | 0.05765 | 0.2119 | 0.0009969 | PASS |
| bngl_models.my_models.ode.ras_wt_in_vitro | 13 | PASS | 1.593 | 0.01004 | 26.91 | 0.03091 | 0.2831 | 0.0008705 | PASS |
| bngl_models.my_models.ode.rasraf_cbngl_ebngl_v3 | 12 | PASS | 3.983 | 0.01554 | 29.99 | 0.03995 | 0.1906 | 0.0007955 | PASS |
| bngl_models.my_models.ode.rasraf_stdbngl_v3 | 6 | PASS | 2.147 | 0.006029 | 27.11 | 0.02413 | 0.2646 | 0.0005842 | PASS |
| bngl_models.my_models.ode.rassosgdp_v2 | 27 | PASS | 3.822 | 0.03368 | 26.68 | 0.4803 | 0.3847 | 0.002619 | PASS |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.rbm_covid_v2 | 114 | PASS | 4.239 | 0.14 | 28.24 | 0.5735 | 1.908 | 0.01351 | PASS |
| bngl_models.my_models.ode.rbm_covid_v3 | 182 | PASS | 8.177 | 0.2863 | 47.72 | 1.107 | 4.547 | 0.01976 | PASS |
| bngl_models.my_models.ode.reduced_igf1r_hela_cell_specific_model | 577 | PASS | 63.28 | 0.4574 | 823.6 | 1.366 | 12.51 | 0.03715 | PASS |
| bngl_models.my_models.ode.repressilator_3 | 15 | PASS | 2.122 | 0.1065 | 29.23 | 0.2698 | 0.2692 | 0.008496 | PASS |
| bngl_models.my_models.ode.residence_time | 10 | PASS | 1.504 | 0.008976 | 25.76 | 0.03634 | 0.2496 | 0.001066 | PASS |
| bngl_models.my_models.ode.save_human_ige_fceri_binding | 4 | PASS | 2.446 | 0.002241 | 26.65 | 0.009802 | 0.3138 | 0.0004579 | PASS |
| bngl_models.my_models.ode.sayak | 2 | PASS | 1.496 | 0.001648 | 28.81 | 0.01309 | 0.2771 | 0.000464 | PASS |
| bngl_models.my_models.ode.scaff_22_ground_1 | 85 | PASS | 4.452 | 0.1002 | 34.5 | 0.3155 | 2.338 | 0.01593 | PASS |
| bngl_models.my_models.ode.secant | 3 | PASS | 1.375 | 0.002203 | 26.09 | 0.007081 | 0.2569 | 0.0005746 | PASS |
| bngl_models.my_models.ode.secant2 | 3 | PASS | 1.976 | 0.005506 | 25.19 | 0.02693 | 0.2921 | 0.0008805 | PASS |
| bngl_models.my_models.ode.seiar_model_22jun2022 | 5 | PASS | 1.471 | 0.007456 | 28.58 | 0.04793 | 0.2357 | 0.001429 | PASS |
| bngl_models.my_models.ode.seir_ex_v21jun2022 | 4 | PASS | 1.684 | 0.006832 | 28.72 | 0.03313 | 0.3077 | 0.001815 | PASS |
| bngl_models.my_models.ode.sensitivity | 74 | PASS | 2.702 | 0.03844 | 28.82 | 0.2712 | 0.5702 | 0.002694 | PASS |
| bngl_models.my_models.ode.sensitivity_1 | 19 | PASS | 2.285 | 0.0165 | 29.82 | 0.1119 | 0.4106 | 0.001449 | PASS |
| bngl_models.my_models.ode.sensitivity_2ndtry_v0 | 9 | PASS | 1.705 | 0.007676 | 28.03 | 0.04479 | 0.253 | 0.001021 | PASS |
| bngl_models.my_models.ode.shp2_base_model_2 | 149 | PASS | 11.85 | 0.2274 | 57.55 | 0.6531 | 5.708 | 0.01441 | PASS |
| bngl_models.my_models.ode.simple1 | 14 | PASS | 3.727 | 0.01579 | 30.87 | 0.02727 | 0.1859 | 0.001316 | PASS |
| bngl_models.my_models.ode.simple_1 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.simple_cbngl | 25 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.simple_muliligand_model_ss_1 | 62 | PASS | 3.062 | 0.1386 | 33.02 | 1.142 | 2.012 | 0.007759 | PASS |
| bngl_models.my_models.ode.simple_syk_tuning_phos | 228 | PASS | 16.99 | 0.6456 | 66.14 | 6.56 | 6.332 | 0.01564 | PASS |
| bngl_models.my_models.ode.simplifications_v1 | 31 | PASS | 2.239 | 0.08159 | 30.53 | 0.3767 | 0.3921 | 0.003459 | PASS |
| bngl_models.my_models.ode.sir_2 | 3 | PASS | 1.449 | 0.002879 | 25.94 | 0.01177 | 0.2168 | 0.0008227 | PASS |
| bngl_models.my_models.ode.sir_v4 | 7 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.sir_v5 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.sos_with_4_prs_sites | 90 | PASS | 8.963 | 0.1137 | 48.05 | 0.6178 | 4.625 | 0.01431 | PASS |
| bngl_models.my_models.ode.specialconstants | 3 | PASS | 1.379 | 0.001925 | 30.02 | 0.02135 | 0.2775 | 0.0005678 | PASS |
| bngl_models.my_models.ode.state_change | 3 | PASS | 0.4197 | 0.001774 | 29.69 | 0.005561 | 0.2796 | 0.0006596 | PASS |
| bngl_models.my_models.ode.steric_v1 | 7 | PASS | 1.724 | 0.006395 | 28.5 | 0.02715 | 0.344 | 0.0008629 | PASS |
| bngl_models.my_models.ode.study | 46 | PASS | 2.66 | 0.02775 | 27.7 | 0.1163 | 0.6694 | 0.001843 | PASS |
| bngl_models.my_models.ode.susan | 195 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.synthesis | 3 | PASS | 1.586 | 0.002773 | 28.37 | 0.006038 | 0.3282 | 0.0004838 | PASS |
| bngl_models.my_models.ode.synthesis_v3 | 5 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.tace_module | 14 | PASS | 1.918 | 0.004363 | 27.2 | 0.02373 | 0.3616 | 0.0004836 | PASS |
| bngl_models.my_models.ode.tc | 1 | PASS | 1.896 | 0.002464 | 26.64 | 0.00501 | 0.3251 | 0.0008862 | PASS |
| bngl_models.my_models.ode.temp | 4 | PASS | 1.496 | 0.006642 | 26.88 | 0.03089 | 0.315 | 0.0009118 | PASS |
| bngl_models.my_models.ode.test | 42 | PASS | 3.886 | 0.04306 | 26.88 | 0.2185 | 0.7543 | 0.003611 | PASS |
| bngl_models.my_models.ode.test2 | 18 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_07feb2018 | 3 | PASS | 1.499 | 0.001238 | 25.26 | 0.004807 | 0.2795 | 0.0003708 | PASS |
| bngl_models.my_models.ode.test_2 | 4 | PASS | 1.369 | 0.004799 | 29.23 | 0.01346 | 0.2888 | 0.0007889 | PASS |
| bngl_models.my_models.ode.test_5 | 51 | PASS | 2.473 | 0.01265 | 29 | 0.06179 | 0.4293 | 0.001411 | PASS |
| bngl_models.my_models.ode.test_6 | 12 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_7 | 1 | PASS | 0.3236 | 0.001196 | 26.86 | 0.002684 | 0.2887 | 0.0004571 | PASS |
| bngl_models.my_models.ode.test_ang_synthesis_simple | 5 | PASS | 0.3491 | 0.0007623 | 31.34 | 0.003588 | 0.2802 | 0.0003447 | PASS |
| bngl_models.my_models.ode.test_bw_reset | 3 | PASS | 1.526 | 0.001661 | 26.93 | 0.004972 | 0.2305 | 0.0004301 | PASS |
| bngl_models.my_models.ode.test_fixed | 3 | PASS | 0.4104 | 0.002342 | 27.49 | 0.00408 | 0.2787 | 0.001049 | PASS |
| bngl_models.my_models.ode.test_fixed_1 | 12 | PASS | 1.81 | 0.01103 | 29.13 | 0.04286 | 0.242 | 0.00113 | PASS |
| bngl_models.my_models.ode.test_func | 3 | PASS | 1.541 | 0.05131 | 29.01 | 0.08131 | 0.2768 | 0.007285 | PASS |
| bngl_models.my_models.ode.test_mm | 3 | REFERENCE_FAILED (amici: SBMLException: AMICI can not parse piecewise/event trigger functions with argument ITE(-E + Km + S <= 0, E/2 + Km/2 - S/) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_network_gen | 354 | PASS | 34.77 | 2.18 | 316.9 | 6.473 | 17.36 | 0.2944 | PASS |
| bngl_models.my_models.ode.test_paramname | 3 | PASS | 1.357 | 0.002018 | 23.81 | 0.00327 | 0.2726 | 0.0005591 | PASS |
| bngl_models.my_models.ode.test_synthesis_complex | 5 | PASS | 0.3847 | 0.0007615 | 29.59 | 0.003247 | 0.2821 | 0.0003697 | PASS |
| bngl_models.my_models.ode.test_synthesis_complex_0_cbngl | 6 | PASS | 0.2971 | 0.001242 | 25.65 | 0.005372 | 0.2611 | 0.000587 | PASS |
| bngl_models.my_models.ode.test_whitespace | 3 | PASS | 1.736 | 0.001795 | 26.13 | 0.00587 | 0.2354 | 0.0003975 | PASS |
| bngl_models.my_models.ode.them | 9 | PASS | 1.531 | 0.008768 | 27.68 | 0.03924 | 0.3548 | 0.001102 | PASS |
| bngl_models.my_models.ode.them_v1 | 9 | PASS | 1.617 | 0.01077 | 27.24 | 0.04766 | 0.4197 | 0.001076 | PASS |
| bngl_models.my_models.ode.tlmr | 5 | PASS | 0.4452 | 0.003146 | 21.19 | 0.00529 | 0.2896 | 0.0005154 | PASS |
| bngl_models.my_models.ode.toy-jim | 25 | PASS | 1.295 | 0.01983 | 32.73 | 0.03328 | 0.4586 | 0.001574 | PASS |
| bngl_models.my_models.ode.toy-jim_1 | 25 | PASS | 1.362 | 0.01877 | 30.73 | 0.0332 | 0.7238 | 0.001429 | PASS |
| bngl_models.my_models.ode.toy-jim_2 | 25 | PASS | 1.378 | 0.01267 | 31.02 | 0.02181 | 0.706 | 0.001019 | PASS |
| bngl_models.my_models.ode.trafficking_v2 | 4 | PASS | 1.524 | 0.005516 | 27.19 | 0.02545 | 0.2727 | 0.0006679 | PASS |
| bngl_models.my_models.ode.transport_v2 | 2 | PASS | 1.456 | 0.002321 | 29.94 | 0.01312 | 0.2814 | 0.0004404 | PASS |
| bngl_models.my_models.ode.transport_v3 | 3 | PASS | 1.84 | 0.004541 | 29.6 | 0.0108 | 0.2556 | 0.001133 | PASS |
| bngl_models.my_models.ode.triad_with_drugs | 12 | PASS | 1.601 | 0.01234 | 30.34 | 0.04807 | 0.2422 | 0.0008806 | PASS |
| bngl_models.my_models.ode.v600e_braf_v1 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.vaccine_v01 | 30 | PASS | 2.545 | 0.07003 | 32.45 | 0.2167 | 0.4712 | 0.003687 | PASS |
| bngl_models.my_models.ode.vdyn | 2 | PASS | 0.42 | 0.002298 | 28.09 | 0.005432 | 0.2781 | 0.000653 | PASS |
| bngl_models.my_models.ode.waiting_time | 4 | PASS | 1.642 | 0.003389 | 23.97 | 0.03025 | 0.2195 | 0.0006307 | PASS |
| bngl_models.my_models.ode.wofsy_goldstein | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'celldens', read once at load for 'vol_EC', which ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.x3_2 | 31 | PASS | 3.006 | 0.002533 | 32.66 | 0.03558 | 0.7729 | 0.0002959 | PASS |
| rulehub.examples.biology.aktsignaling.akt-signaling | 20 | PASS | 0.576 | 0.04919 | 30.43 | 0.1464 | 0.3224 | 0.00256 | PASS |
| rulehub.examples.biology.allostericactivation.allosteric-activation | 19 | PASS | 2.013 | 0.01758 | 26.4 | 0.07967 | 0.3744 | 0.001929 | PASS |
| rulehub.examples.biology.ampksignaling.ampk-signaling | 11 | PASS | 1.588 | 0.02766 | 29.98 | 0.09939 | 0.2766 | 0.001626 | PASS |
| rulehub.examples.biology.apoptosiscascade.apoptosis-cascade | 20 | PASS | 2.411 | 0.09256 | 30.14 | 0.1747 | 0.3377 | 0.002758 | PASS |
| rulehub.examples.biology.autoactivationloop.auto-activation-loop | 6 | PASS | 1.403 | 0.006171 | 31.67 | 0.02243 | 0.2402 | 0.000595 | PASS |
| rulehub.examples.biology.autophagyregulation.autophagy-regulation | 11 | PASS | 1.622 | 0.03229 | 29.48 | 0.08003 | 0.2842 | 0.002353 | PASS |
| rulehub.examples.biology.bcrsignaling.bcr-signaling | 14 | PASS | 2.044 | 0.06204 | 27.04 | 0.1137 | 0.3256 | 0.002428 | PASS |
| rulehub.examples.biology.betaadrenergicresponse.beta-adrenergic-response | 19 | PASS | 2.271 | 0.003705 | 28.17 | 0.07038 | 0.4099 | 0.0002991 | PASS |
| rulehub.examples.biology.bistabletoggleswitch.bistable-toggle-switch | 12 | PASS | 1.636 | 0.01317 | 24.52 | 0.03182 | 0.2704 | 0.001372 | PASS |
| rulehub.examples.biology.bloodcoagulationthrombin.blood-coagulation-thrombin | 15 | PASS | 1.969 | 0.06009 | 31.09 | 0.1283 | 0.3054 | 0.002787 | PASS |
| rulehub.examples.biology.bmpsignaling.bmp-signaling | 19 | PASS | 1.898 | 0.1092 | 26.24 | 0.2938 | 0.3346 | 0.004347 | PASS |
| rulehub.examples.biology.brusselatoroscillator.brusselator-oscillator | 4 | PASS | 1.444 | 0.01518 | 25.98 | 0.04158 | 0.2345 | 0.001162 | PASS |
| rulehub.examples.biology.calcineurinnfatpathway.calcineurin-nfat-pathway | 11 | PASS | 1.513 | 0.03904 | 31.74 | 0.0875 | 0.3027 | 0.001623 | PASS |
| rulehub.examples.biology.caspaseactivationloop.caspase-activation-loop | 11 | PASS | 1.984 | 0.06893 | 28.34 | 0.09265 | 0.341 | 0.002369 | PASS |
| rulehub.examples.biology.cd40signaling.cd40-signaling | 14 | PASS | 1.719 | 0.06441 | 28.53 | 0.1651 | 0.2932 | 0.003538 | PASS |
| rulehub.examples.biology.cellcyclecheckpoint.cell-cycle-checkpoint | 20 | PASS | 2.834 | 0.261 | 26.48 | 0.333 | 0.3604 | 0.003526 | PASS |
| rulehub.examples.biology.checkpointkinasesignaling.checkpoint-kinase-signaling | 15 | PASS | 2.55 | 0.06005 | 28.74 | 0.1309 | 0.3235 | 0.002075 | PASS |
| rulehub.examples.biology.chemotaxissignaltransduction.chemotaxis-signal-transduction | 13 | PASS | 1.804 | 0.02285 | 27.54 | 0.08976 | 0.331 | 0.001331 | PASS |
| rulehub.examples.biology.circadianoscillator.circadian-oscillator | 9 | PASS | 0.5102 | 0.05899 | 27.29 | 0.1839 | 0.3083 | 0.003269 | PASS |
| rulehub.examples.biology.clockbmal1genecircuit.clock-bmal1-gene-circuit | 9 | PASS | 1.688 | 0.02637 | 28.47 | 0.0942 | 0.3133 | 0.001466 | PASS |
| rulehub.examples.biology.competitiveenzymeinhibition.competitive-enzyme-inhibition | 8 | PASS | 0.4594 | 0.006932 | 26.22 | 0.03701 | 0.2557 | 0.000681 | PASS |
| rulehub.examples.biology.complementactivationcascade.complement-activation-cascade | 14 | PASS | 1.921 | 0.1248 | 25.95 | 0.2028 | 0.2657 | 0.005289 | PASS |
| rulehub.examples.biology.contactinhibitionhippoyap.contact-inhibition-hippo-yap | 13 | PASS | 1.673 | 0.03116 | 26.05 | 0.1115 | 0.271 | 0.00205 | PASS |
| rulehub.examples.biology.cooperativebinding.cooperative-binding | 11 | PASS | 1.808 | 0.007242 | 29.12 | 0.03754 | 0.352 | 0.000783 | PASS |
| rulehub.examples.biology.dnadamagerepair.dna-damage-repair | 18 | PASS | 0.506 | 0.0661 | 27.59 | 0.177 | 0.3123 | 0.003421 | PASS |
| rulehub.examples.biology.dnamethylationdynamics.dna-methylation-dynamics | 7 | PASS | 1.587 | 0.02299 | 26.56 | 0.06311 | 0.2592 | 0.001689 | PASS |
| rulehub.examples.biology.dr5apoptosissignaling.dr5-apoptosis-signaling | 25 | PASS | 2.705 | 0.05741 | 27.1 | 0.2811 | 0.5715 | 0.002316 | PASS |
| rulehub.examples.biology.dualsitephosphorylation.dual-site-phosphorylation | 10 | PASS | 1.867 | 0.00835 | 30.67 | 0.03947 | 0.3239 | 0.0008918 | PASS |
| rulehub.examples.biology.e2frbcellcycleswitch.e2f-rb-cell-cycle-switch | 9 | PASS | 1.747 | 0.07735 | 33.27 | 0.1295 | 0.2735 | 0.003758 | PASS |
| rulehub.examples.biology.egfrsignalingpathway.egfr-signaling-pathway | 66 | PASS | 3.341 | 0.1414 | 31.73 | 0.3906 | 1.712 | 0.01098 | PASS |
| rulehub.examples.biology.eif2astressresponse.eif2a-stress-response | 9 | PASS | 0.4242 | 0.03179 | 25.6 | 0.07146 | 0.2829 | 0.001882 | PASS |
| rulehub.examples.biology.endosomalsortingrab.endosomal-sorting-rab | 10 | PASS | 1.438 | 0.01944 | 26.71 | 0.06888 | 0.2863 | 0.001524 | PASS |
| rulehub.examples.biology.erknucleartranslocation.erk-nuclear-translocation | 13 | PASS | 2.23 | 0.03631 | 31.29 | 0.1056 | 0.3328 | 0.002174 | PASS |
| rulehub.examples.biology.erstressresponse.er-stress-response | 8 | PASS | 0.4525 | 0.006139 | 23.38 | 0.02145 | 0.2126 | 0.000907 | PASS |
| rulehub.examples.biology.fgfsignalingpathway.fgf-signaling-pathway | 86 | PASS | 4.599 | 0.1225 | 34.91 | 0.6822 | 2.51 | 0.00923 | PASS |
| rulehub.examples.biology.gas6axlsignaling.gas6-axl-signaling | 50 | PASS | 7.36 | 0.411 | 28.77 | 1.223 | 3.203 | 0.01553 | PASS |
| rulehub.examples.biology.geneexpressiontoggle.gene-expression-toggle | 4 | PASS | 0.4767 | 0.00247 | 28.94 | 0.01215 | 0.2985 | 0.0004875 | PASS |
| rulehub.examples.biology.glioblastomaegfrviiisignaling.glioblastoma-egfrviii-signaling | 10 | PASS | 2.05 | 0.07544 | 27.74 | 0.1397 | 0.2933 | 0.003089 | PASS |
| rulehub.examples.biology.glycolysisbranchpoint.glycolysis-branch-point | 3 | PASS | 0.3329 | 0.005285 | 26.65 | 0.01391 | 0.2613 | 0.001207 | PASS |
| rulehub.examples.biology.gpcrdesensitizationarrestin.gpcr-desensitization-arrestin | 14 | PASS | 1.829 | 0.04762 | 26.09 | 0.1497 | 0.3306 | 0.002564 | PASS |
| rulehub.examples.biology.hedgehogsignalingpathway.hedgehog-signaling-pathway | 14 | PASS | 1.52 | 0.03958 | 25.75 | 0.156 | 0.2951 | 0.002252 | PASS |
| rulehub.examples.biology.hematopoieticgrowthfactor.hematopoietic-growth-factor | 9 | PASS | 0.4918 | 0.001292 | 28.44 | 0.01973 | 0.3107 | 0.0003696 | PASS |
| rulehub.examples.biology.hif1adegradationloop.hif1a_degradation_loop | 7 | PASS | 1.601 | 0.02644 | 26.97 | 0.05184 | 0.2628 | 0.001626 | PASS |
| rulehub.examples.biology.hypoxiaresponsesignaling.hypoxia-response-signaling | 5 | PASS | 0.3575 | 0.006404 | 23.09 | 0.02971 | 0.2693 | 0.0009151 | PASS |
| rulehub.examples.biology.il1bsignaling.il1b-signaling | 12 | PASS | 1.707 | 0.02416 | 28.18 | 0.09671 | 0.3052 | 0.001464 | PASS |
| rulehub.examples.biology.il6jakstatpathway.il6-jak-stat-pathway | 28 | PASS | 2.504 | 0.1982 | 28.22 | 0.4411 | 0.508 | 0.008068 | PASS |
| rulehub.examples.biology.immunesynapseformation.immune-synapse-formation | 8 | PASS | 0.4471 | 0.007067 | 25.24 | 0.01963 | 0.2326 | 0.001178 | PASS |
| rulehub.examples.biology.inflammasomeactivation.inflammasome-activation | 9 | PASS | 0.4559 | 0.0103 | 26.29 | 0.03005 | 0.2414 | 0.001583 | PASS |
| rulehub.examples.biology.inositolphosphatemetabolism.inositol-phosphate-metabolism | 6 | PASS | 1.591 | 0.01764 | 25.95 | 0.05548 | 0.2822 | 0.001332 | PASS |
| rulehub.examples.biology.insulinglucosehomeostasis.insulin-glucose-homeostasis | 9 | PASS | 0.469 | 0.01525 | 28.54 | 0.06719 | 0.2548 | 0.0007792 | PASS |
| rulehub.examples.biology.interferonsignaling.interferon-signaling | 9 | PASS | 0.4631 | 0.001204 | 26.41 | 0.01686 | 0.2992 | 0.000362 | PASS |
| rulehub.examples.biology.ire1axbp1erstress.ire1a-xbp1-er-stress | 10 | PASS | 2.407 | 0.06098 | 26.16 | 0.1104 | 0.4909 | 0.002632 | PASS |
| rulehub.examples.biology.jakstatcytokinesignaling.jak-stat-cytokine-signaling | 7 | PASS | 0.3759 | 0.01081 | 25.69 | 0.05754 | 0.2361 | 0.001118 | PASS |
| rulehub.examples.biology.jnkmapksignaling.jnk-mapk-signaling | 21 | PASS | 3.006 | 0.0652 | 26.91 | 0.1565 | 0.6182 | 0.003345 | PASS |
| rulehub.examples.biology.kirchannelregulation.kir-channel-regulation | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.biology.lacoperonregulation.lac-operon-regulation | 9 | PASS | 1.648 | 0.003719 | 25.28 | 0.02211 | 0.2685 | 0.0005318 | PASS |
| rulehub.examples.biology.lipidmediatedpip3signaling.lipid-mediated-pip3-signaling | 9 | PASS | 0.4407 | 0.006374 | 30.64 | 0.01867 | 0.2411 | 0.001034 | PASS |
| rulehub.examples.biology.ltypecalciumchanneldynamics.l-type-calcium-channel-dynamics | 10 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.biology.mapksignalingcascade.mapk-signaling-cascade | 10 | PASS | 0.3846 | 0.0009857 | 24 | 0.01737 | 0.249 | 0.0002482 | PASS |
| rulehub.examples.biology.michaelismentenkinetics.michaelis-menten-kinetics | 4 | PASS | 0.4383 | 0.002791 | 24.62 | 0.005878 | 0.2922 | 0.0005892 | PASS |
| rulehub.examples.biology.mtorc2signaling.mtorc2-signaling | 15 | PASS | 2.333 | 0.05473 | 27.09 | 0.1513 | 0.3732 | 0.002496 | PASS |
| rulehub.examples.biology.mtorsignaling.mtor-signaling | 8 | PASS | 0.4246 | 0.008275 | 23.57 | 0.02874 | 0.2154 | 0.001285 | PASS |
| rulehub.examples.biology.myogenicdifferentiation.myogenic-differentiation | 6 | PASS | 0.4448 | 0.004511 | 23.07 | 0.01498 | 0.2106 | 0.0006497 | PASS |
| rulehub.examples.biology.negativefeedbackloop.negative-feedback-loop | 4 | PASS | 0.3331 | 0.006533 | 25.08 | 0.02369 | 0.2413 | 0.001013 | PASS |
| rulehub.examples.biology.neurotransmitterrelease.neurotransmitter-release | 8 | PASS | 0.4707 | 0.01 | 27.56 | 0.03213 | 0.254 | 0.001377 | PASS |
| rulehub.examples.biology.nfkbfeedback.nfkb-feedback | 7 | PASS | 1.607 | 0.07587 | 24.87 | 0.1817 | 0.2426 | 0.004798 | PASS |
| rulehub.examples.biology.nocgmpsignaling.no-cgmp-signaling | 6 | PASS | 1.578 | 0.01009 | 27.86 | 0.03854 | 0.291 | 0.0007415 | PASS |
| rulehub.examples.biology.notchdeltalateralinhibition.notch-delta-lateral-inhibition | 4 | PASS | 0.4413 | 0.002662 | 26.31 | 0.01271 | 0.2426 | 0.000526 | PASS |
| rulehub.examples.biology.oxidativestressresponse.oxidative-stress-response | 8 | PASS | 0.4819 | 0.009477 | 28.67 | 0.03024 | 0.2543 | 0.001354 | PASS |
| rulehub.examples.biology.p38mapksignaling.p38-mapk-signaling | 8 | PASS | 1.617 | 0.009727 | 27.32 | 0.05479 | 0.2585 | 0.0006807 | PASS |
| rulehub.examples.biology.p53mdm2oscillator.p53-mdm2-oscillator | 2 | PASS | 0.3496 | 0.002851 | 23 | 0.01077 | 0.2669 | 0.0005547 | PASS |
| rulehub.examples.biology.parp1mediateddnarepair.parp1-mediated-dna-repair | 7 | PASS | 1.92 | 0.02838 | 28.27 | 0.08408 | 0.2664 | 0.002343 | PASS |
| rulehub.examples.biology.phosphorelaychain.phosphorelay-chain | 6 | PASS | 0.3603 | 0.004991 | 24.73 | 0.0147 | 0.2578 | 0.001004 | PASS |
| rulehub.examples.biology.plateletactivation.platelet-activation | 10 | PASS | 1.4 | 0.007221 | 27.58 | 0.02321 | 0.2302 | 0.0009948 | PASS |
| rulehub.examples.biology.predatorpreydynamics.predator-prey-dynamics | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.examples.biology.quorumsensingcircuit.quorum-sensing-circuit | 5 | PASS | 0.4508 | 0.009864 | 27.13 | 0.03309 | 0.305 | 0.001355 | PASS |
| rulehub.examples.biology.rabgtpasecycle.rab-gtpase-cycle | 8 | PASS | 0.4924 | 0.005994 | 29.83 | 0.02106 | 0.3114 | 0.00116 | PASS |
| rulehub.examples.biology.ranklranksignaling.rankl-rank-signaling | 10 | PASS | 2.039 | 0.02149 | 27.58 | 0.07295 | 0.2953 | 0.001053 | PASS |
| rulehub.examples.biology.rasgefgapcycle.ras-gef-gap-cycle | 7 | PASS | 1.877 | 0.013 | 27.74 | 0.0388 | 0.258 | 0.001231 | PASS |
| rulehub.examples.biology.repressilatoroscillator.repressilator-oscillator | 12 | PASS | 0.4172 | 0.008355 | 25.54 | 0.04219 | 0.2945 | 0.001043 | PASS |
| rulehub.examples.biology.retinoicacidsignaling.retinoic-acid-signaling | 8 | PASS | 0.4804 | 0.009861 | 27.21 | 0.02842 | 0.3061 | 0.001666 | PASS |
| rulehub.examples.biology.rhogtpaseactincytoskeleton.rho-gtpase-actin-cytoskeleton | 10 | PASS | 1.331 | 0.0269 | 27.3 | 0.0805 | 0.2811 | 0.001459 | PASS |
| rulehub.examples.biology.shp2phosphataseregulation.shp2-phosphatase-regulation | 7 | PASS | 1.405 | 0.01585 | 28.86 | 0.04807 | 0.265 | 0.001834 | PASS |
| rulehub.examples.biology.signalamplificationcascade.signal-amplification-cascade | 6 | PASS | 0.429 | 0.006722 | 29.38 | 0.0285 | 0.226 | 0.001068 | PASS |
| rulehub.examples.biology.simpledimerization.simple-dimerization | 3 | PASS | 0.3265 | 0.002468 | 26.08 | 0.008546 | 0.2565 | 0.0007889 | PASS |
| rulehub.examples.biology.sirepidemicmodel.sir-epidemic-model | 3 | PASS | 0.4295 | 0.004477 | 25.22 | 0.01823 | 0.2223 | 0.0007839 | PASS |
| rulehub.examples.biology.smadtgfbetasignaling.smad-tgf-beta-signaling | 8 | PASS | 0.4813 | 0.009825 | 27.16 | 0.03532 | 0.3068 | 0.001432 | PASS |
| rulehub.examples.biology.sonichedgehoggradient.sonic-hedgehog-gradient | 4 | PASS | 1.7 | 0.002973 | 24.93 | 0.00884 | 0.2453 | 0.0004986 | PASS |
| rulehub.examples.biology.stat3mediatedtranscription.stat3-mediated-transcription | 43 | PASS | 2.329 | 0.06701 | 30.16 | 0.2422 | 0.421 | 0.003772 | PASS |
| rulehub.examples.biology.stressresponseadaptation.stress-response-adaptation | 4 | PASS | 0.3234 | 0.002158 | 24.24 | 0.009551 | 0.2564 | 0.0005242 | PASS |
| rulehub.examples.biology.synapticplasticityltp.synaptic-plasticity-ltp | 10 | PASS | 0.4995 | 0.01893 | 29.48 | 0.06385 | 0.2507 | 0.001334 | PASS |
| rulehub.examples.biology.tcellactivation.t-cell-activation | 4 | PASS | 0.4033 | 0.002335 | 30.25 | 0.01069 | 0.2875 | 0.0005062 | PASS |
| rulehub.examples.biology.tlr3dsrnasensing.tlr3-dsrna-sensing | 33 | PASS | 3.491 | 0.1485 | 31.39 | 0.5796 | 0.9393 | 0.005233 | PASS |
| rulehub.examples.biology.tnfinducedapoptosis.tnf-induced-apoptosis | 10 | PASS | 0.5166 | 0.009546 | 25.39 | 0.02925 | 0.3211 | 0.00134 | PASS |
| rulehub.examples.biology.twocomponentsystem.two-component-system | 5 | PASS | 0.3582 | 0.006497 | 27.2 | 0.02637 | 0.2717 | 0.001139 | PASS |
| rulehub.examples.biology.vegfangiogenesis.vegf-angiogenesis | 21 | PASS | 2.366 | 0.07463 | 27.21 | 0.1845 | 0.2882 | 0.003894 | PASS |
| rulehub.examples.biology.viralsensinginnateimmunity.viral-sensing-innate-immunity | 10 | PASS | 0.4793 | 0.006847 | 25.02 | 0.02383 | 0.2998 | 0.0011 | PASS |
| rulehub.examples.biology.wntbetacateninsignaling.wnt-beta-catenin-signaling | 32 | PASS | 1.012 | 0.1664 | 27.07 | 0.2647 | 0.3983 | 0.005565 | PASS |
| rulehub.examples.biology.woundhealingpdgfsignaling.wound-healing-pdgf-signaling | 8 | PASS | 0.4753 | 0.009662 | 25.71 | 0.03289 | 0.2373 | 0.001536 | PASS |
| rulehub.examples.compartments.compartmentendocytosis.compartment_endocytosis | 5 | PASS | 0.4395 | 0.006781 | 25.68 | 0.02391 | 0.2978 | 0.00094 | PASS |
| rulehub.examples.compartments.compartmentmembranebound.compartment_membrane_bound | 3 | PASS | 0.3516 | 0.002752 | 27.58 | 0.01083 | 0.281 | 0.0006518 | PASS |
| rulehub.examples.compartments.compartmentnestedtransport.compartment_nested_transport | 3 | PASS | 0.4353 | 0.002996 | 24.97 | 0.0102 | 0.2878 | 0.0005712 | PASS |
| rulehub.examples.compartments.compartmentnucleartransport.compartment_nuclear_transport | 2 | PASS | 0.336 | 0.001375 | 26.1 | 0.003926 | 0.2712 | 0.0004364 | PASS |
| rulehub.examples.compartments.compartmentorganelleexchange.compartment_organelle_exchange | 3 | PASS | 0.3997 | 0.00322 | 23.16 | 0.01349 | 0.2766 | 0.0006982 | PASS |
| rulehub.examples.cs.csdiffiehellman.cs_diffie_hellman | 6 | PASS | 1.564 | 0.003622 | 30.15 | 0.007668 | 0.3021 | 0.0007466 | PASS |
| rulehub.examples.cs.cshashfunction.cs_hash_function | 9 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.cs.cshuffman.cs_huffman | 7 | PASS | 0.3734 | 0.004814 | 25.17 | 0.029 | 0.2924 | 0.0008182 | PASS |
| rulehub.examples.cs.csmontecarlopi.cs_monte_carlo_pi | 2 | PASS | 1.396 | 0.0009579 | 28.09 | 0.00509 | 0.2295 | 0.000404 | PASS |
| rulehub.examples.cs.cspagerank.cs_pagerank | 4 | PASS | 1.606 | 0.002339 | 24.29 | 0.008148 | 0.2935 | 0.0003979 | PASS |
| rulehub.examples.cs.cspidcontroller.cs_pid_controller | 5 | PASS | 1.813 | 9.297 | 30.69 | 0.04836 | 0.2376 | 0.001422 | PASS |
| rulehub.examples.ecology.ecocoevolutionhostparasite.eco_coevolution_host_parasite | 6 | DIFF: bngsim wrong (third engine run_network_fd (sensitivities), tight tolerance (trajectories), tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.ecology.ecolotkavolterragrid.eco_lotka_volterra_grid | 4 | PASS | 0.4572 | 0.01168 | 24.92 | 0.02798 | 0.3009 | 0.001898 | PASS |
| rulehub.examples.ecology.ecorockpaperscissorsspatial.eco_rock_paper_scissors_spatial | 3 | PASS | 0.3944 | 0.001304 | 26.7 | 0.007261 | 0.2878 | 0.0005505 | PASS |
| rulehub.examples.energy.energyallosterymwc.energy_allostery_mwc | 7 | PASS | 1.918 | 0.01269 | 29.12 | 0.04705 | 0.315 | 0.001405 | PASS |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | PASS | 1.755 | 0.01086 | 27.04 | 0.0343 | 0.2327 | 0.001398 | PASS |
| rulehub.examples.energy.energycooperativityadh.energy_cooperativity_adh | 4 | PASS | 1.698 | 0.007076 | 30.25 | 0.01763 | 0.2412 | 0.001101 | PASS |
| rulehub.examples.energy.energylinearchain.energy_linear_chain | 3 | PASS | 1.541 | 0.001842 | 25.31 | 0.008117 | 0.2329 | 0.0003926 | PASS |
| rulehub.examples.energy.energytransportpump.energy_transport_pump | 6 | PASS | 1.613 | 0.006011 | 30.06 | 0.02403 | 0.2518 | 0.0005263 | PASS |
| rulehub.examples.feature-demos.featurefunctionalratesvolume.feature_functional_rates_volume | 3 | PASS | 0.3582 | 0.002017 | 25.19 | 0.007831 | 0.2059 | 0.0006796 | PASS |
| rulehub.examples.feature-demos.featureglobalfunctionsscan.feature_global_functions_scan | 2 | PASS | 1.398 | 0.003861 | 28.03 | 0.02172 | 0.2905 | 0.0007535 | PASS |
| rulehub.examples.feature-demos.featuresymmetryfactorscyclic.feature_symmetry_factors_cyclic | 3 | PASS | 0.4021 | 0.001593 | 24.89 | 0.004484 | 0.2927 | 0.000446 | PASS |
| rulehub.examples.feature-demos.featuresynthesisdegradationss.feature_synthesis_degradation_ss | 1 | PASS | 0.3949 | 0.001112 | 23.85 | 0.003679 | 0.2716 | 0.0004356 | PASS |
| rulehub.examples.generative.gmraymarcher.gm_ray_marcher | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.genetics.geneticbistabilityenergy.genetic_bistability_energy | 12 | PASS | 2.62 | 0.01562 | 29.16 | 0.05678 | 0.3368 | 0.001482 | PASS |
| rulehub.examples.genetics.geneticdnareplicationstochastic.genetic_dna_replication_stochastic | 3 | PASS | 0.3048 | 0.003259 | 23.71 | 0.01104 | 0.2303 | 0.0008581 | PASS |
| rulehub.examples.genetics.geneticgoodwinoscillator.genetic_goodwin_oscillator | 5 | PASS | 0.4386 | 0.01434 | 26.9 | 0.05353 | 0.3014 | 0.001735 | PASS |
| rulehub.examples.genetics.genetictranslationkinetics.genetic_translation_kinetics | 6 | PASS | 0.4299 | 0.00976 | 25.13 | 0.03136 | 0.2135 | 0.001232 | PASS |
| rulehub.examples.genetics.geneticturingpattern1d.genetic_turing_pattern_1d | 8 | PASS | 1.762 | 0.02659 | 26.74 | 0.07253 | 0.3233 | 0.00157 | PASS |
| rulehub.examples.meta.metaformalgametheory.meta_formal_game_theory | 2 | PASS | 1.566 | 0.001556 | 27.8 | 0.006068 | 0.2502 | 0.0003949 | PASS |
| rulehub.examples.meta.metaformalmolecularclock.meta_formal_molecular_clock | 4 | PASS | 0.3972 | 0.003577 | 24.11 | 0.02618 | 0.2827 | 0.0007739 | PASS |
| rulehub.examples.meta.metaformalpetrinet.meta_formal_petri_net | 4 | PASS | 0.3181 | 0.004331 | 26.28 | 0.0151 | 0.2097 | 0.001341 | PASS |
| rulehub.examples.meta.mtarithmeticcompiler.mt_arithmetic_compiler | 5 | PASS | 1.545 | 0.003547 | 27.8 | 0.005327 | 0.3886 | 0.0008239 | PASS |
| rulehub.examples.meta.mtbnglinterpreter.mt_bngl_interpreter | 3 | PASS | 1.687 | 0.001975 | 33.17 | 0.006183 | 0.3052 | 0.0008351 | PASS |
| rulehub.examples.meta.mtmusicsequencer.mt_music_sequencer | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.meta.mtpascaltriangle.mt_pascal_triangle | 15 | PASS | 0.4497 | 0.003795 | 31.56 | 0.01073 | 0.246 | 0.001423 | PASS |
| rulehub.examples.meta.mtquine.mt_quine | 4 | PASS | 1.478 | 0.00244 | 30.13 | 0.00901 | 0.2801 | 0.0005944 | PASS |
| rulehub.examples.ml.mlgradientdescent.ml_gradient_descent | 5 | TIMEOUT (bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulehub.examples.ml.mlhopfield.ml_hopfield | 3 | PASS | 3.01 | 0.01118 | 33.57 | 0.01337 | 0.555 | 0.001081 | PASS |
| rulehub.examples.ml.mlkmeans.ml_kmeans | 4 | PASS | 15.91 | 0.01619 | 26.91 | 0.002707 | 11.99 | 0.0009449 | PASS |
| rulehub.examples.ml.mlqlearning.ml_q_learning | 5 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.ml.mlsvm.ml_svm | 3 | PASS | 3.911 | 0.00562 | 34.66 | 0.001454 | 1.87 | 0.0006684 | PASS |
| rulehub.examples.ml.nnxor.nn_xor | 15 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.physics.phlorenzattractor.ph_lorenz_attractor | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.examples.physics.phnbodygravity.ph_nbody_gravity | 6 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.physics.phschrodinger.ph_schrodinger | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.physics.phwaveequation.ph_wave_equation__patched | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.processes.processautophagyflux.process_autophagy_flux | 5 | PASS | 1.605 | 0.005556 | 27.01 | 0.02628 | 0.3048 | 0.0009232 | PASS |
| rulehub.examples.processes.processcelladhesionstrength.process_cell_adhesion_strength | 6 | PASS | 0.4779 | 0.004799 | 25.1 | 0.01143 | 0.2399 | 0.0009052 | PASS |
| rulehub.examples.processes.processkineticproofreadingtcr.process_kinetic_proofreading_tcr | 9 | PASS | 0.4124 | 0.01136 | 26.17 | 0.0396 | 0.2633 | 0.001636 | PASS |
| rulehub.examples.processes.processquorumsensingswitch.process_quorum_sensing_switch | 7 | PASS | 0.5128 | 0.00911 | 26.56 | 0.03065 | 0.3161 | 0.0008982 | PASS |
| rulehub.examples.signal-processing.spfouriersynthesizer.sp_fourier_synthesizer | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.signal-processing.spimageconvolution.sp_image_convolution | 35 | PASS | 1.438 | 0.004282 | 29.95 | 0.00906 | 0.3144 | 0.001113 | PASS |
| rulehub.examples.signal-processing.spkalmanfilter.sp_kalman_filter | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.synbio.synbiobandpassfilter.synbio_band_pass_filter | 4 | PASS | 0.3473 | 0.007382 | 30.47 | 0.02585 | 0.2686 | 0.0009105 | PASS |
| rulehub.examples.synbio.synbiocountermolecular.synbio_counter_molecular | 5 | PASS | 0.4543 | 0.001023 | 26.64 | 0.006907 | 0.3013 | 0.000503 | PASS |
| rulehub.examples.synbio.synbioedgedetector.synbio_edge_detector | 3 | PASS | 0.3927 | 0.0005218 | 28.38 | 0.002856 | 0.2874 | 0.0002205 | PASS |
| rulehub.examples.synbio.synbiologicgatesenzymatic.synbio_logic_gates_enzymatic | 7 | PASS | 0.4389 | 0.00131 | 32.49 | 0.01868 | 0.3018 | 0.0003617 | PASS |
| rulehub.examples.synbio.synbiooscillatorsynchronization.synbio_oscillator_synchronization | 5 | PASS | 0.4502 | 0.005816 | 24.27 | 0.03765 | 0.2193 | 0.0008416 | PASS |
| rulehub.examples.wacky.wackyalchemystone.wacky_alchemy_stone | 3 | PASS | 0.3197 | 0.002029 | 25.63 | 0.00815 | 0.2733 | 0.0005117 | PASS |
| rulehub.examples.wacky.wackyblackhole.wacky_black_hole | 2 | PASS | 1.257 | 0.00598 | 26.04 | 0.01643 | 0.2632 | 0.001251 | PASS |
| rulehub.examples.wacky.wackybouncingball.wacky_bouncing_ball | 4 | PASS | 0.3477 | 0.004461 | 28.29 | 0.01841 | 0.2627 | 0.0008041 | PASS |
| rulehub.examples.wacky.wackytrafficjamasep.wacky_traffic_jam_asep | 32 | PASS | 0.6517 | 0.01031 | 29.23 | 0.04284 | 0.3772 | 0.002344 | PASS |
| rulehub.examples.wacky.wackyzombieinfection.wacky_zombie_infection | 3 | PASS | 0.3884 | 0.004767 | 25.93 | 0.01729 | 0.2969 | 0.0007287 | PASS |
| rulehub.published.an2009.an_2009 | 76 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.barua2007.barua_2007 | 149 | PASS | 12.25 | 0.2069 | 55.84 | 0.3552 | 5.592 | 0.01324 | PASS |
| rulehub.published.barua2009.barua_2009__patched | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.barua2013.barua_2013__patched | 409 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.baruabcr2012.baruabcr_2012 | 1122 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.blinov2006.blinov_2006 | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.cheemalavagujakstat.cheemalavagu_jak_stat | 53 | PASS | 1.571 | 0.1333 | 32.14 | 0.3426 | 0.5627 | 0.002394 | PASS |
| rulehub.published.dreisigmeyer2008.lac_operon_dreisigmeyer2008 | 3 | PASS | 2.242 | 0.01888 | 27.02 | 0.04617 | 0.3251 | 0.001001 | PASS |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.gardner2000.genetic_switch_gardner2000 | 2 | PASS | 1.618 | 0.005071 | 24.52 | 0.01367 | 0.2352 | 0.0006812 | PASS |
| rulehub.published.harmon2017.antigen_pulses_harmon2017 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.hat2016.hat_2016 | 53 | PASS | 4.411 | 0.1779 | 35.01 | 0.4062 | 0.5697 | 0.006976 | PASS |
| rulehub.published.hlavacek1999.steric_effects_hlavacek1999 | 20 | PASS | 5.15 | 0.082 | 26.03 | 0.3586 | 1.072 | 0.001405 | PASS |
| rulehub.published.hlavacek2001.kinetic_proofreading_hlavacek2001 | 9 | PASS | 2.166 | 0.00936 | 30.23 | 0.0365 | 0.3816 | 0.001299 | PASS |
| rulehub.published.hlavacek2018egg.egg | 1 | PASS | 1.793 | 0.0006418 | 25 | 0.002504 | 0.2213 | 0.000242 | PASS |
| rulehub.published.hlavacek2018elephant.elephant_efa | 1 | PASS | 3.099 | 0.004937 | 26.4 | 0.01917 | 0.2117 | 0.0008148 | PASS |
| rulehub.published.hlavacek2018elephant.elephant_fit | 1 | PASS | 2.683 | 0.005213 | 28.36 | 0.02078 | 0.1977 | 0.0008158 | PASS |
| rulehub.published.hlavacek2018restructuration.after_scaling | 21 | PASS | 2.406 | 0.01806 | 30.3 | 0.0804 | 0.6429 | 0.001696 | PASS |
| rulehub.published.jaruszewiczblonska2023.jaruszewicz-blonska_2023 | 6 | PASS | 1.691 | 0.00137 | 25.6 | 0.01821 | 0.257 | 0.0002521 | PASS |
| rulehub.published.kocieniewski2012.kocieniewski_2012 | 85 | PASS | 4.635 | 0.09221 | 35.59 | 0.2362 | 2.37 | 0.01223 | PASS |
| rulehub.published.korwek2023.korwek_2023 | 53 | PASS | 2.829 | 0.4799 | 34.65 | 3.293 | 0.4473 | 0.005514 | PASS |
| rulehub.published.lang2024.lang_2024 | 73 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.linerk2019.lin_erk_2019 | 34 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.lintcr2019.lin_tcr_2019 | 37 | PASS | 2.493 | 0.09188 | 28.11 | 0.621 | 0.4371 | 0.004296 | PASS |
| rulehub.published.mitra2019.02-egfr.egfr_ground | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.05-threestep.fit_ade.m1_gen95ind15 | 4 | PASS | 1.389 | 0.002211 | 27.13 | 0.006166 | 0.2901 | 0.000724 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_de.m1_gen97ind4 | 4 | PASS | 1.397 | 0.002041 | 28.63 | 0.005359 | 0.2945 | 0.0006362 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_pso.m1_iter95p18 | 4 | PASS | 1.631 | 0.001372 | 27.11 | 0.003396 | 0.2947 | 0.0004377 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_ss.m1_iter74p0h2 | 4 | PASS | 1.724 | 0.001342 | 26.97 | 0.003396 | 0.2946 | 0.0004174 | PASS |
| rulehub.published.mitra2019.05-threestep.m1_ground | 4 | PASS | 0.4201 | 0.001377 | 23.11 | 0.003192 | 0.2763 | 0.00044 | PASS |
| rulehub.published.mitra2019.06-degranulation.fit_ade.model_tofit_gen157ind72 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.fit_de.model_tofit_gen212ind104 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.fit_ss.model_tofit_iter137p1h5 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.output_mcmc.model_tofit_iter120596run2 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.output_pt.model_tofit_iter176262run23 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.07-egg.fit_ade.egg_gen99ind23 | 1 | PASS | 1.679 | 0.001663 | 25.62 | 0.00659 | 0.2331 | 0.0006174 | PASS |
| rulehub.published.mitra2019.07-egg.fit_de.egg_gen99ind7 | 1 | PASS | 1.473 | 0.001659 | 27.51 | 0.006497 | 0.2641 | 0.0006231 | PASS |
| rulehub.published.mitra2019.07-egg.fit_pso.egg_iter94p25 | 1 | PASS | 1.508 | 0.0009623 | 28.41 | 0.003827 | 0.2237 | 0.0003716 | PASS |
| rulehub.published.mitra2019.07-egg.fit_ss.egg_iter99p7h0 | 1 | PASS | 1.783 | 0.0007342 | 26.83 | 0.002809 | 0.2403 | 0.0003192 | PASS |
| rulehub.published.mitra2019.13-receptor.example5_starting_point | 15 | PASS | 2.245 | 0.008867 | 27.12 | 0.01926 | 0.5232 | 0.0008937 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_ade.igf1r_fit_all_gen20ind12 | 27 | PASS | 3.825 | 0.01502 | 26.25 | 0.04832 | 0.3956 | 0.00162 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_de.igf1r_fit_all_gen19ind47 | 27 | PASS | 3.692 | 0.01534 | 27.23 | 0.04541 | 0.3982 | 0.00159 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_pso.igf1r_fit_all_iter16p0 | 27 | PASS | 4.055 | 0.0165 | 28.17 | 0.05662 | 0.4043 | 0.001387 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_ss.igf1r_fit_all_iter6p1h4 | 27 | PASS | 3.908 | 0.0151 | 26.61 | 0.04915 | 0.3989 | 0.001359 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_ade.scaff-22_tofit_gen25ind40 | 85 | PASS | 6.075 | 0.09959 | 34.34 | 0.3111 | 2.357 | 0.01508 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_de.scaff-22_tofit_gen11ind20 | 85 | PASS | 5.994 | 0.09937 | 35.52 | 0.3116 | 2.369 | 0.01505 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_pso.scaff-22_tofit_iter17p14 | 85 | PASS | 6.364 | 0.098 | 36.01 | 0.3216 | 2.432 | 0.01561 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_ss.scaff-22_tofit_iter28p2h5 | 85 | PASS | 6.417 | 0.1034 | 34.34 | 0.3277 | 2.35 | 0.01515 | PASS |
| rulehub.published.mitra2019.18-mapk.scaff-22_ground | 85 | PASS | 4.539 | 0.09833 | 34.84 | 0.316 | 2.324 | 0.01527 | PASS |
| rulehub.published.mitra2019.19-raf-constraint.fit_ade.rafi_gen1ind9 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.19-raf-constraint.fit_de.rafi_gen3ind25 | 6 | PASS | 1.917 | 0.01221 | 30.4 | 0.1854 | 0.239 | 0.0008936 | PASS |
| rulehub.published.mitra2019.19-raf-constraint.fit_pso.rafi_iter1p15 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.19-raf-constraint.fit_ss.rafi_iter2p5h1 | 6 | PASS | 2.205 | 0.01191 | 33.06 | 0.19 | 0.2538 | 0.000922 | PASS |
| rulehub.published.mitra2019.20-raf-constraint4.fit_ade.rafi_gen7ind22 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.20-raf-constraint4.fit_de.rafi_gen0ind36 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.20-raf-constraint4.fit_pso.rafi_iter4p27 | 6 | PASS | 2.056 | 0.01668 | 30.28 | 0.09847 | 0.2502 | 0.001408 | PASS |
| rulehub.published.mitra2019.20-raf-constraint4.fit_ss.rafi_iter2p0h1 | 6 | PASS | 2.349 | 0.0162 | 30.03 | 0.1489 | 0.3211 | 0.001235 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_ade.jnkmodel_180724_bnf_gen22ind34 | 66 | PASS | 15.19 | 1.884 | 33.17 | 1.91 | 66.04 | 0.01473 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_de.jnkmodel_180724_bnf_gen43ind6 | 66 | PASS | 15.33 | 1.432 | 33.31 | 1.581 | 65.88 | 0.01207 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_pso.jnkmodel_180724_bnf_iter127p71 | 66 | PASS | 15.62 | 1.557 | 32.39 | 1.806 | 65.78 | 0.01421 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | PASS | 15.13 | 1.301 | 34.2 | 1.445 | 65.65 | 0.01138 | PASS |
| rulehub.published.mitra2019.31-elephant.fit_ade.elephant_simplex_iter29_pt43-2 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_de.elephant_simplex_iter2_pt53-2 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_pso.elephant_simplex_init0 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_ss.elephant_simplex_init0 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019likelihood.model_ground | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_mon1ccz1_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_rab5_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_rab7_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_wt | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mukhopadhyay2013.mukhopadhyay_2013 | 53 | PASS | 1.524 | 0.0189 | 29.13 | 0.1035 | 0.5913 | 0.00118 | PASS |
| rulehub.published.ordyan2020.mcamkiicaspike.mcamkii_ca_spike | 375 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.pekalski2013.pekalski_2013 | 30 | PASS | 1.979 | 0.2218 | 31.61 | 2.239 | 0.4218 | 0.002546 | PASS |
| rulehub.published.pybionetgen.core.model.model | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.pybionetgen.core.parabolaground.parabola_ground | 1 | PASS | 1.665 | 0.001482 | 27.96 | 0.01488 | 0.3328 | 0.0004467 | PASS |
| rulehub.published.pybionetgen.core.polynomialground.polynomial_ground | 1 | PASS | 1.512 | 0.001082 | 30.47 | 0.01216 | 0.2526 | 0.0003013 | PASS |
| rulehub.published.pybionetgen.core.rafiground.rafi_ground | 6 | PASS | 2.237 | 0.01194 | 30.09 | 0.2178 | 0.2577 | 0.0008635 | PASS |
| rulehub.published.pybionetgen.tests.errnofrees.errnofrees | 7 | PASS | 1.836 | 0.008074 | 28.49 | 0.03943 | 0.2696 | 0.001079 | PASS |
| rulehub.published.pybionetgen.tests.nofrees.no_frees | 1 | PASS | 1.597 | 0.001043 | 26.27 | 0.001364 | 0.28 | 0.0005222 | PASS |
| rulehub.published.pybionetgen.tests.parabola_bngl_files_special_cases_model_check.parabola | 1 | PASS | 1.427 | 0.001082 | 25.89 | 0.001385 | 0.2888 | 0.0005198 | PASS |
| rulehub.published.pybionetgen.tests.simpleaddactions.simple_addactions | 7 | PASS | 1.551 | 0.01199 | 28.21 | 0.0397 | 0.3228 | 0.00127 | PASS |
| rulehub.published.pybionetgen.tests.simpleanswer.simple_answer | 7 | PASS | 1.76 | 0.007446 | 26.86 | 0.03491 | 0.3073 | 0.000727 | PASS |
| rulehub.published.pybionetgen.tests.simplegenonly.simple_genonly | 7 | PASS | 1.556 | 0.01302 | 28.8 | 0.06619 | 0.3335 | 0.001241 | PASS |
| rulehub.published.rulebasedegfrtutorial.rule_based_egfr_tutorial | 106 | PASS | 6.579 | 0.1865 | 44.64 | 0.5542 | 3.993 | 0.01883 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_best-fit | 75 | PASS | 13.29 | 0.2436 | 47.99 | 1.878 | 5.279 | 0.009409 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_epigen | 75 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_sensitivity | 75 | PASS | 16.18 | 0.3769 | 47.41 | 2.495 | 5.218 | 0.009693 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_ha_egfr_l858r | 75 | PASS | 13.12 | 0.3137 | 47.5 | 3.181 | 5.202 | 0.01009 | PASS |
| rulehub.published.salazar-cavazos2019.190127_hela | 75 | PASS | 13.42 | 0.2368 | 46.4 | 1.455 | 5.297 | 0.009706 | PASS |
| rulehub.published.salazar-cavazos2019.190127_hmec | 75 | PASS | 13.21 | 0.2623 | 47.26 | 1.41 | 5.2 | 0.009911 | PASS |
| rulehub.published.salazar-cavazos2019.190127_mcf10a | 75 | PASS | 13.22 | 0.252 | 46.7 | 1.422 | 5.806 | 0.009416 | PASS |
| rulehub.published.vilar2002b.vilar_2002b | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.vilar2002c.vilar_2002c | 12 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.zhang2021.zhang_2021 | 150 | PASS | 7.288 | 0.8183 | 47.16 | 2.258 | 3.14 | 0.006043 | PASS |
| rulehub.tutorials.caoscillatefunc.caoscillate_func | 4 | PASS | 1.556 | 0.0284 | 31 | 0.06381 | 0.3092 | 0.002757 | PASS |
| rulehub.tutorials.caoscillatesat.caoscillate_sat | 4 | PASS | 1.845 | 0.02775 | 31.09 | 0.06555 | 0.3075 | 0.002762 | PASS |
| rulehub.tutorials.egfrnet.egfr_net | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.egfrnetred.egfr_net_red | 40 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.energyexample1.energy_example1 | 11 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'PI', read once at load for 'vol_CP', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.example1.example1 | 14 | PASS | 0.5977 | 0.01395 | 27.73 | 0.02423 | 0.3833 | 0.001387 | PASS |
| rulehub.tutorials.general.quasiequilibrium.quasi_equilibrium | 3 | PASS | 0.4326 | 0.002071 | 26.57 | 0.01385 | 0.291 | 0.000454 | PASS |
| rulehub.tutorials.localfunc.localfunc | 7 | PASS | 1.628 | 0.002632 | 32.81 | 0.005932 | 0.287 | 0.0006079 | PASS |
| rulehub.tutorials.motivatingexample.motivating_example | 78 | PASS | 5.989 | 0.4075 | 37.74 | 0.8444 | 1.841 | 0.008299 | PASS |
| rulehub.tutorials.motivatingexamplecbngl.motivating_example_cbngl | 78 | PASS | 3.462 | 0.3399 | 38.28 | 0.6942 | 1.963 | 0.008345 | PASS |
| rulehub.tutorials.mwc.mwc | 22 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.ab.ab | 3 | PASS | 0.3713 | 0.001855 | 26.28 | 0.007471 | 0.2846 | 0.0004551 | PASS |
| rulehub.tutorials.nativetutorials.abc.abc | 3 | PASS | 0.4283 | 0.001973 | 28.95 | 0.008292 | 0.2863 | 0.0006516 | PASS |
| rulehub.tutorials.nativetutorials.abcscan.abc_scan | 3 | PASS | 0.3453 | 0.002573 | 26.87 | 0.005177 | 0.2635 | 0.0006641 | PASS |
| rulehub.tutorials.nativetutorials.abp.abp | 4 | PASS | 1.611 | 0.004785 | 26.66 | 0.03105 | 0.2956 | 0.0009623 | PASS |
| rulehub.tutorials.nativetutorials.abpapprox.abp_approx | 3 | PASS | 1.546 | 0.00413 | 33.22 | 0.04051 | 0.2944 | 0.0008112 | PASS |
| rulehub.tutorials.nativetutorials.bab.bab | 4 | PASS | 0.4647 | 0.003711 | 27.84 | 0.01511 | 0.308 | 0.0007762 | PASS |
| rulehub.tutorials.nativetutorials.babcoop.bab_coop | 4 | PASS | 1.274 | 0.004288 | 27.89 | 0.01793 | 0.2274 | 0.000774 | PASS |
| rulehub.tutorials.nativetutorials.babscan.bab_scan | 4 | PASS | 0.432 | 0.002432 | 27.07 | 0.00447 | 0.2464 | 0.0005367 | PASS |
| rulehub.tutorials.nativetutorials.birthdeath.birth-death | 1 | PASS | 0.434 | 0.001856 | 28.28 | 0.009986 | 0.3152 | 0.0006039 | PASS |
| rulehub.tutorials.nativetutorials.complexdegradation.complexdegradation | 6 | PASS | 0.4507 | 0.004603 | 21.16 | 0.01166 | 0.2795 | 0.0009333 | PASS |
| rulehub.tutorials.nativetutorials.egfrsimple.egfr_simple | 22 | PASS | 2.991 | 0.007734 | 28 | 0.0157 | 0.6824 | 0.0009571 | PASS |
| rulehub.tutorials.nativetutorials.fceriji.fceri_ji | 354 | PASS | 34.54 | 1.001 | 297.2 | 9.15 | 16.87 | 0.1289 | PASS |
| rulehub.tutorials.nativetutorials.fceriviz.fceri_viz | 257 | PASS | 27.49 | 0.9354 | 224.7 | 5.188 | 12.18 | 0.07104 | PASS |
| rulehub.tutorials.nativetutorials.gk.gk | 2 | PASS | 1.507 | 0.004119 | 27.9 | 0.01328 | 0.316 | 0.0008209 | PASS |
| rulehub.tutorials.nativetutorials.lisman.lisman | 4 | PASS | 1.87 | 0.004348 | 25.55 | 0.01738 | 0.314 | 0.0008518 | PASS |
| rulehub.tutorials.nativetutorials.lismanbifurcate.lisman_bifurcate | 4 | PASS | 0.4254 | 0.004013 | 27.53 | 0.006296 | 0.3002 | 0.0008644 | PASS |
| rulehub.tutorials.nativetutorials.lr.lr | 3 | PASS | 1.625 | 0.003273 | 26.22 | 0.02393 | 0.2882 | 0.0006048 | PASS |
| rulehub.tutorials.nativetutorials.lrcomp.lr_comp | 3 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Vcell', read once at load for 'Vec', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.lrr.lrr | 4 | PASS | 1.505 | 0.007148 | 29 | 0.03912 | 0.3062 | 0.0008838 | PASS |
| rulehub.tutorials.nativetutorials.lrrcomp.lrr_comp | 4 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Vcell', read once at load for 'Vec', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.lv.lv | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.lvcomp.lv_comp | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.organelletransport.organelle_transport | 11 | PASS | 1.982 | 0.01008 | 26.19 | 0.08915 | 0.2725 | 0.001024 | PASS |
| rulehub.tutorials.nativetutorials.organelletransportstruct.organelle_transport_struct | 11 | PASS | 1.515 | 0.009864 | 28.04 | 0.09023 | 0.282 | 0.001049 | PASS |
| rulehub.tutorials.nativetutorials.sir.sir | 3 | PASS | 1.339 | 0.004295 | 24.27 | 0.01222 | 0.2768 | 0.0009368 | PASS |
| rulehub.tutorials.nativetutorials.toggle.toggle | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.visualize.visualize | 15 | PASS | 0.525 | 0.01378 | 20.86 | 0.03008 | 0.3038 | 0.001529 | PASS |
| rulehub.tutorials.nfkb.nfkb | 22 | PASS |  |  |  |  | 0.5728 | 0.003975 | PASS |
| rulehub.tutorials.nfkbillustratingprotocols.nfkb_illustrating_protocols | 22 | PASS |  |  |  |  | 0.5338 | 0.007024 | PASS |
| rulehub.tutorials.simplesystem.simple_system | 4 | PASS | 0.3334 | 0.00309 | 24.3 | 0.006944 | 0.2404 | 0.0007369 | PASS |
| rulehub.tutorials.testangsynthesissimple.test_ang_synthesis_simple | 5 | PASS | 0.3739 | 0.0004746 | 29.62 | 0.002011 | 0.2963 | 0.0002331 | PASS |
| rulehub.tutorials.testmratio.test_mratio | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.tutorials.testsat.test_sat | 3 | PASS | 1.298 | 0.001882 | 28.13 | 0.003582 | 0.2911 | 0.0005771 | PASS |
| rulehub.tutorials.testsynthesiscbnglsimple.test_synthesis_cbngl_simple | 6 | PASS | 0.3922 | 0.0009195 | 29.47 | 0.003394 | 0.2756 | 0.0004868 | PASS |
| rulehub.tutorials.testsynthesiscomplexsourcecbngl.test_synthesis_complex_source_cbngl | 8 | PASS | 0.4298 | 0.001315 | 32.74 | 0.006464 | 0.2903 | 0.0006127 | PASS |
| rulehub.tutorials.univsynth.univ_synth | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'volEC', read once at load for the volume factor B) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulemonkey.tests.cpp.negative_rate_clamp_model | 2 | PASS | 1.553 | 0.001534 | 25.66 | 0.004105 | 0.2792 | 0.000563 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v29 | 1 | PASS | 0.3651 | 0.001573 | 26.44 | 0.003715 | 0.2743 | 0.0006085 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v30 | 2 | PASS | 0.3175 | 0.001817 | 28.84 | 0.004661 | 0.2399 | 0.0006917 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v32 | 3 | PASS | 0.3783 | 0.001315 | 27.4 | 0.003853 | 0.2688 | 0.0005644 | PASS |

Structure not shown on 22 of 585 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

