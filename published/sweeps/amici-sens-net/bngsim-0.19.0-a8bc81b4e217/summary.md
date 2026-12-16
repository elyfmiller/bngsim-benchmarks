## amici-sens-net: BNGsim vs AMICI: ODE and forward sensitivities on SBML exported from BNG .net

585 of 585 models have a correctness result: BAD_TEST 20, DIFF 7, PASS 460, REFERENCE_FAILED 79, TIMEOUT 1, UNSUPPORTED 18.
DIFF attributions by the sweep's checks: attributed: amici 4, attributed: bngsim 1, unattributed 2.
amici refuted by other engines (REFERENCE_FAILED): 2.
Timed where both agreed: 456 models.
- other/bngsim warm solve, geometric mean 2.62 (95% CI 2.42-2.82; 456 models)
- other/bngsim pre-simulation, geometric mean 21.1 (95% CI 19.3-23; 452 models; 4 left out, whose compile came from a stored build, measured where it was built)
- other_ode/bngsim_ode warm solve, geometric mean 2.93 (95% CI 2.73-3.14; 456 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| bngl_models.my_models.nf.bug_states_break_rb_plotting | 6 | PASS | 2.233 | 0.004053 | 30.32 | 0.007305 | 0.001795 | 0.0007978 | PASS |
| bngl_models.my_models.ode.4var_model | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -12) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.4var_model_with_fdc | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.a_plus_b_2 | 9 | PASS | 1.666 | 0.003044 | 28.49 | 0.01277 | 0.001827 | 0.0005874 | PASS |
| bngl_models.my_models.ode.actcells_v11b | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -3) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.after_bunching | 97 | PASS | 15.28 | 0.1184 | 55.09 | 0.6296 | 0.007548 | 0.0314 | PASS |
| bngl_models.my_models.ode.after_decoupling | 6 | PASS | 1.775 | 0.002486 | 26.47 | 0.008982 | 0.001787 | 0.000541 | PASS |
| bngl_models.my_models.ode.after_scaling_test | 21 | PASS | 2.6 | 0.02312 | 29.31 | 0.08438 | 0.003292 | 0.002852 | PASS |
| bngl_models.my_models.ode.air_travel_model | 6 | PASS | 0.2985 | 0.01199 | 28.21 | 0.02673 | 0.0008931 | 0.002047 | PASS |
| bngl_models.my_models.ode.all_data_v3_scatter_search | 9 | PASS | 4.102 | 0.1164 | 47.57 | 0.2204 | 0.004973 | 0.007461 | PASS |
| bngl_models.my_models.ode.ampk_assembly_v1 | 47 | PASS | 4.206 | 0.08709 | 33.61 | 0.1123 | 0.005465 | 0.004017 | PASS |
| bngl_models.my_models.ode.asymp | 3 | PASS | 1.656 | 0.02295 | 214.4 | 0.004314 | 0.001265 | 0.002644 | PASS |
| bngl_models.my_models.ode.atg_activation_v1 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.atg_activation_v2 | 14 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.atg_model_v12 | 9 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v14 | 9 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v16 | 4 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.atg_model_v2 | 185 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.atg_model_v7 | 4 | PASS | 4.387 | 0.1216 | 421.9 | 0.0342 | 0.0122 | 0.004896 | PASS |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_more_complete_scheme | 10 | PASS | 1.905 | 0.01318 | 29.05 | 0.04091 | 0.001506 | 0.001856 | PASS |
| bngl_models.my_models.ode.atg_update_mtorc1_assembly_v1 | 14 | PASS | 2.193 | 0.01147 | 26.75 | 0.08305 | 0.00158 | 0.002416 | PASS |
| bngl_models.my_models.ode.avdyn | 4 | PASS | 1.388 | 0.009944 | 29.61 | 0.03566 | 0.006798 | 0.001859 | PASS |
| bngl_models.my_models.ode.avdyn2_ok | 5 | PASS | 2.383 | 0.01035 | 30.86 | 0.03927 | 0.0107 | 0.001107 | PASS |
| bngl_models.my_models.ode.avdyn4 | 3 | PASS | 2.231 | 0.01309 | 28.96 | 0.03884 | 0.007807 | 0.001203 | PASS |
| bngl_models.my_models.ode.avdyn6 | 3 | PASS | 1.908 | 0.01981 | 31.88 | 0.03525 | 0.009222 | 0.002161 | PASS |
| bngl_models.my_models.ode.basal_egfr_signaling_hela_s3 | 355 | PASS | 63.82 | 2.412 | 718.2 | 6.545 | 19.07 | 0.3446 | PASS |
| bngl_models.my_models.ode.basal_receptor_signaling | 355 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.before_bunching | 593 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.before_decoupling | 8 | PASS | 0.3684 | 0.005577 | 27.64 | 0.01804 | 0.0007599 | 0.001117 | PASS |
| bngl_models.my_models.ode.before_scaling | 31 | PASS | 2.574 | 0.03335 | 31.16 | 0.1538 | 0.001516 | 0.004119 | PASS |
| bngl_models.my_models.ode.bergpurcell_v2 | 3 | PASS | 2.018 | 0.01328 | 30.86 | 0.0133 | 0.003867 | 0.0005651 | PASS |
| bngl_models.my_models.ode.bergpurcell_v3 | 4 | PASS | 1.991 | 0.01454 | 27.87 | 0.01499 | 0.004174 | 0.0007502 | PASS |
| bngl_models.my_models.ode.bergpurcell_v4 | 4 | PASS | 1.96 | 0.009607 | 25.63 | 0.01091 | 0.004011 | 0.0005556 | PASS |
| bngl_models.my_models.ode.bertalanffy | 2 | PASS | 1.802 | 0.002959 | 31 | 0.009116 | 0.001667 | 0.0007513 | PASS |
| bngl_models.my_models.ode.binding_dnp_bsa | 17 | PASS | 0.7723 | 0.007219 | 26.81 | 0.03974 | 0.001134 | 0.003006 | PASS |
| bngl_models.my_models.ode.bngl_book_testing | 3 | PASS | 0.2631 | 0.001991 | 25.86 | 0.004743 | 0.0008219 | 0.000887 | PASS |
| bngl_models.my_models.ode.bogdan_1 | 1 | PASS | 0.7368 | 0.00221 | 26.63 | 0.005832 | 0.002007 | 0.0003363 | PASS |
| bngl_models.my_models.ode.boris_model2_check_v1 | 1 | PASS | 2.01 | 0.00268 | 25.64 | 0.02705 | 0.001727 | 0.001175 | PASS |
| bngl_models.my_models.ode.boris_model3_check_v1 | 2 | PASS |  |  |  |  | 0.002162 | 0.00128 | PASS |
| bngl_models.my_models.ode.bp | 8 | PASS | 2.274 | 0.03261 | 30.13 | 0.03116 | 0.004985 | 0.0009785 | PASS |
| bngl_models.my_models.ode.bp_dct | 6 | PASS | 1.996 | 0.03517 | 27.38 | 0.02275 | 0.003821 | 0.0007692 | PASS |
| bngl_models.my_models.ode.bp_theory_dct | 10 | PASS | 2.192 | 0.04363 | 31.35 | 0.03734 | 0.004783 | 0.0009255 | PASS |
| bngl_models.my_models.ode.calcium2 | 3 | PASS | 1.911 | 0.03153 | 32.36 | 0.0403 | 0.003603 | 0.001312 | PASS |
| bngl_models.my_models.ode.cam_ca_interaction_v1_1 | 3 | PASS | 2.513 | 0.05438 | 31.31 | 0.05163 | 0.007553 | 0.002174 | PASS |
| bngl_models.my_models.ode.cam_kras4b_pi3k_v1 | 10 | PASS | 1.795 | 0.01287 | 28.59 | 0.03918 | 0.001371 | 0.001374 | PASS |
| bngl_models.my_models.ode.cam_kras4b_pi3k_v5 | 45 | PASS | 7.214 | 0.5918 | 35.21 | 1.926 | 0.009742 | 0.02644 | PASS |
| bngl_models.my_models.ode.caoscillate_sat_2 | 4 | PASS | 1.467 | 0.03726 | 33.07 | 0.063 | 0.003314 | 0.003658 | PASS |
| bngl_models.my_models.ode.catalysis | 10 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.check_scaling | 10 | PASS | 1.632 | 0.0187 | 29.21 | 0.05879 | 0.002587 | 0.002101 | PASS |
| bngl_models.my_models.ode.compressed_model_hela | 577 | PASS | 98.01 | 1.309 | 747.5 | 1.3 | 12.31 | 0.2261 | PASS |
| bngl_models.my_models.ode.compression_v1 | 8 | PASS | 0.3157 | 0.007921 | 27.92 | 0.02474 | 0.000951 | 0.001137 | PASS |
| bngl_models.my_models.ode.continue | 5 | PASS | 0.304 | 0.0005439 | 30.61 | 0.002348 | 0.001012 | 0.0002301 | PASS |
| bngl_models.my_models.ode.corrected_mapk | 34 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.db_3rd_order_energybngl_v1 | 10 | PASS | 2.23 | 0.02984 | 28.68 | 0.05532 | 0.003681 | 0.000958 | PASS |
| bngl_models.my_models.ode.decay | 3 | PASS | 1.671 | 0.001578 | 26.83 | 0.004753 | 0.001664 | 0.0006466 | PASS |
| bngl_models.my_models.ode.degradation_test_2 | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.detailed_balance | 5 | PASS | 2.216 | 0.04681 | 30.99 | 0.1014 | 0.003297 | 0.001598 | PASS |
| bngl_models.my_models.ode.df3_assembly_surface | 13 | PASS | 2.06 | 0.0893 | 30.67 | 0.59 | 0.00176 | 0.006201 | PASS |
| bngl_models.my_models.ode.df3_dissociation | 4 | PASS | 0.2859 | 0.01143 | 27.37 | 0.1526 | 0.0007499 | 0.001393 | PASS |
| bngl_models.my_models.ode.dimer_phos2 | 16 | PASS | 2.292 | 0.01787 | 33.75 | 0.03704 | 0.001842 | 0.002543 | PASS |
| bngl_models.my_models.ode.diversity | 8 | PASS | 1.773 | 0.04057 | 32.87 | 0.1243 | 0.007271 | 0.003702 | PASS |
| bngl_models.my_models.ode.double_exp | 4 | PASS | 1.827 | 0.003297 | 26.64 | 0.01089 | 0.001555 | 0.0009986 | PASS |
| bngl_models.my_models.ode.eff_val | 10 | PASS | 1.599 | 0.02755 | 29.45 | 0.04297 | 0.002615 | 0.001522 | PASS |
| bngl_models.my_models.ode.eff_val_v4 | 15 | PASS | 2.781 | 0.0367 | 28.21 | 0.0673 | 0.004202 | 0.001684 | PASS |
| bngl_models.my_models.ode.egfr_net_6 | 356 | PASS | 37.25 | 5.498 | 342.4 | 8.907 | 19.48 | 0.4108 | PASS |
| bngl_models.my_models.ode.egfr_net_red_1 | 40 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.egfr_path | 18 | PASS | 0.621 | 0.02148 | 27.9 | 0.03857 | 0.001819 | 0.0006979 | PASS |
| bngl_models.my_models.ode.egfr_path_1 | 18 | PASS | 0.6129 | 0.01648 | 26.06 | 0.02585 | 0.001674 | 0.0005587 | PASS |
| bngl_models.my_models.ode.eid_v2_current_code_params | 26 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.eid_vs_rbm_18feb2022 | 53 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.elephant_9 | 1 | PASS | 3.383 | 0.005479 | 29.66 | 0.0209 | 0.005276 | 0.003233 | PASS |
| bngl_models.my_models.ode.erlang | 13 | PASS | 0.3017 | 0.002716 | 25.45 | 0.006898 | 0.00126 | 0.001199 | PASS |
| bngl_models.my_models.ode.errnofrees | 7 | PASS | 1.801 | 0.01638 | 25.32 | 0.02639 | 0.002253 | 0.0007494 | PASS |
| bngl_models.my_models.ode.error_with_too-much-nesting_5 | 2 | PASS | 1.313 | 0.001559 | 27.93 | 0.01648 | 0.001901 | 0.00054 | PASS |
| bngl_models.my_models.ode.example | 19 | PASS | 1.957 | 0.07247 | 27.99 | 0.1141 | 0.002728 | 0.002199 | PASS |
| bngl_models.my_models.ode.examplemodel3 | 156 | PASS | 11.55 | 0.4969 | 70.07 | 1.58 | 0.00611 | 0.07243 | PASS |
| bngl_models.my_models.ode.examplemodel4_v6 | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.exclude_test | 3 | PASS | 0.2508 | 0.002728 | 32.47 | 0.02118 | 0.0007484 | 0.0009873 | PASS |
| bngl_models.my_models.ode.fceri_ji | 354 | PASS | 37.06 | 3.718 | 313.7 | 6.452 | 17.38 | 0.7644 | PASS |
| bngl_models.my_models.ode.fceri_ji_4 | 354 | PASS | 37.32 | 3.824 | 316 | 6.497 | 17.09 | 0.763 | PASS |
| bngl_models.my_models.ode.fceri_ji_red_3 | 172 | PASS | 9.239 | 0.5138 | 86.6 | 1.921 | 0.007117 | 0.06965 | PASS |
| bngl_models.my_models.ode.fdc_acd21_v1 | 19 | PASS | 2.769 | 0.07589 | 37.1 | 0.1665 | 0.001769 | 0.00552 | PASS |
| bngl_models.my_models.ode.filamentation_blue_v1 | 24 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.file | 8 | PASS | 0.3503 | 0.007702 | 26.19 | 0.02491 | 0.0009565 | 0.001291 | PASS |
| bngl_models.my_models.ode.fixedabundance | 15 | PASS | 1.918 | 0.03695 | 31.43 | 0.04257 | 0.002165 | 0.0008345 | PASS |
| bngl_models.my_models.ode.flu_dynamics_v1 | 14 | PASS | 1.849 | 0.01966 | 29.97 | 0.1461 | 0.001533 | 0.001682 | PASS |
| bngl_models.my_models.ode.forward_sens_anal | 4 | PASS | 1.575 | 0.003779 | 28.71 | 0.01581 | 0.002229 | 0.001019 | PASS |
| bngl_models.my_models.ode.fqual_v1 | 1 | PASS | 0.7439 | 0.001552 | 29.66 | 0.003677 | 0.002013 | 0.0008274 | PASS |
| bngl_models.my_models.ode.full_model_v1 | 19 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.harmonicoscillator | 26 | PASS | 2.35 | 0.03658 | 29.82 | 0.03979 | 0.003305 | 0.002625 | PASS |
| bngl_models.my_models.ode.harmonicoscillator_redo_v1__patched | 27 | PASS | 2.646 | 0.03043 | 29.57 | 0.0346 | 0.003368 | 0.001809 | PASS |
| bngl_models.my_models.ode.haugh2b | 12 | PASS | 2.834 | 0.008574 | 26.87 | 0.01568 | 0.001673 | 0.001157 | PASS |
| bngl_models.my_models.ode.haugh2b_1 | 12 | PASS | 1.601 | 0.01327 | 27.95 | 0.02175 | 0.001511 | 0.001768 | PASS |
| bngl_models.my_models.ode.heise | 5 | PASS | 0.3185 | 0.004879 | 25.06 | 0.007395 | 0.0009182 | 0.001058 | PASS |
| bngl_models.my_models.ode.hiv_v1 | 11 | PASS | 1.944 | 0.00551 | 26.89 | 0.01243 | 0.001466 | 0.001528 | PASS |
| bngl_models.my_models.ode.hiv_v1_1 | 130 | PASS | 16.31 | 0.2054 | 66.45 | 0.7176 | 0.005451 | 0.09662 | PASS |
| bngl_models.my_models.ode.hiv_v2 | 22 | PASS | 2.586 | 0.006322 | 27.12 | 0.0309 | 0.001974 | 0.001778 | PASS |
| bngl_models.my_models.ode.homodimerization | 3 | PASS | 2.107 | 0.002679 | 29.11 | 0.009233 | 0.001433 | 0.0007153 | PASS |
| bngl_models.my_models.ode.ige | 9 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_it_works | 63 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_naturalonly | 36 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.ige_v3_restructonly | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.igf1r_model_v1 | 589 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.immob_compart_v1 | 58 | PASS | 4.566 | 0.1787 | 55.46 | 0.6012 | 0.00356 | 0.01259 | PASS |
| bngl_models.my_models.ode.immob_unavailr_v2 | 32 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.immob_unavailr_v4 | 62 | PASS | 4.492 | 0.2198 | 58.86 | 0.7321 | 0.003404 | 0.0162 | PASS |
| bngl_models.my_models.ode.immob_unavailr_v6 | 30 | PASS | 2.929 | 0.1333 | 47.11 | 0.3524 | 0.003326 | 0.009732 | PASS |
| bngl_models.my_models.ode.inhibitors | 2 | PASS | 1.814 | 0.02586 | 27.98 | 0.003528 | 0.001895 | 0.0003479 | PASS |
| bngl_models.my_models.ode.inhibitors_1 | 13 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.inhibitors_v2 | 8 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.issue_198_short | 4 | PASS |  |  |  |  | 0.0009241 | 0.001372 | PASS |
| bngl_models.my_models.ode.italymodel_v7 | 29 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.junk | 30 | PASS | 4.413 | 0.0785 | 36.24 | 0.5576 | 0.004516 | 0.004237 | PASS |
| bngl_models.my_models.ode.junk_2 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.kholodenko_2000 | 8 | PASS | 2.039 | 0.2154 | 26.18 | 0.3462 | 0.003493 | 0.005614 | PASS |
| bngl_models.my_models.ode.kholodenko_2000_wsh | 8 | PASS | 2.184 | 0.04486 | 26.61 | 0.4179 | 0.003799 | 0.002028 | PASS |
| bngl_models.my_models.ode.kinetics_mb1n | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -12) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.kp | 38 | PASS | 3.381 | 0.02593 | 29.39 | 0.2221 | 0.001713 | 0.003353 | PASS |
| bngl_models.my_models.ode.l_plus_r_v2 | 6 | PASS | 1.878 | 0.03381 | 28.55 | 0.1012 | 0.002423 | 0.0008671 | PASS |
| bngl_models.my_models.ode.l_plus_r_v3b | 96 | PASS | 8.892 | 0.1324 | 34.89 | 0.4757 | 0.003342 | 0.02074 | PASS |
| bngl_models.my_models.ode.length | 8 | PASS | 1.405 | 0.001242 | 27.88 | 0.004518 | 0.001833 | 0.0006625 | PASS |
| bngl_models.my_models.ode.lifetime | 5 | PASS | 1.358 | 0.004464 | 28.48 | 0.01597 | 0.00126 | 0.0008599 | PASS |
| bngl_models.my_models.ode.line_continuation | 3 | PASS | 1.619 | 0.003169 | 27.67 | 0.009802 | 0.00174 | 0.0006989 | PASS |
| bngl_models.my_models.ode.linear | 1 | PASS | 0.2299 | 0.001189 | 25.81 | 0.001186 | 0.0007332 | 0.0005224 | PASS |
| bngl_models.my_models.ode.localfunc_2 | 3 | PASS | 1.636 | 0.001752 | 29.23 | 0.005076 | 0.001829 | 0.0005182 | PASS |
| bngl_models.my_models.ode.localfunc_3 | 6 | PASS | 1.511 | 0.002679 | 29.02 | 0.006134 | 0.00146 | 0.0007281 | PASS |
| bngl_models.my_models.ode.lr_binding | 10 | PASS | 2.519 | 0.03049 | 26.95 | 0.1983 | 0.002543 | 0.001697 | PASS |
| bngl_models.my_models.ode.lv_1 | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.m15 | 31 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| bngl_models.my_models.ode.m_vs_p_v1 | 18 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.macdonaldpike_29sep2010 | 6 | PASS | 1.794 | 0.0495 | 28.72 | 0.02804 | 0.00286 | 0.0004922 | PASS |
| bngl_models.my_models.ode.mapk_v1 | 298 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.mapk_v3 | 298 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.mcmillen_2002 | 4 | PASS | 1.701 | 0.08213 | 28.06 | 0.1553 | 0.003059 | 0.005181 | PASS |
| bngl_models.my_models.ode.meyer | 39 | PASS | 2.793 | 0.07536 | 32.51 | 0.6036 | 0.001471 | 0.004924 | PASS |
| bngl_models.my_models.ode.mi_2nd_demo_v1 | 19 | PASS | 2.589 | 0.03761 | 42.19 | 0.05059 | 0.003912 | 0.003329 | PASS |
| bngl_models.my_models.ode.mi_2nd_demo_v2b | 21 | PASS | 2.289 | 0.08153 | 53.9 | 0.2526 | 0.003527 | 0.006558 | PASS |
| bngl_models.my_models.ode.mi_demo_v2 | 4 | PASS | 1.795 | 0.01143 | 33.1 | 0.02413 | 0.001635 | 0.001515 | PASS |
| bngl_models.my_models.ode.michment | 5 | PASS | 1.811 | 0.003893 | 35.37 | 0.01021 | 0.001725 | 0.0008534 | PASS |
| bngl_models.my_models.ode.model | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model1 | 9 | PASS | 1.773 | 0.006934 | 28.26 | 0.05879 | 0.001547 | 0.0009091 | PASS |
| bngl_models.my_models.ode.model_1 | 29 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model_for_phase2_v12 | 32 | PASS | 2.945 | 0.1961 | 49.87 | 0.6893 | 0.003523 | 0.01207 | PASS |
| bngl_models.my_models.ode.model_for_phase2_v2 | 58 | PASS | 4.541 | 0.1865 | 56.87 | 0.6904 | 0.003547 | 0.01362 | PASS |
| bngl_models.my_models.ode.model_nac_phase1_v6 | 8 | PASS | 3.885 | 0.1216 | 43.17 | 0.3157 | 0.002458 | 0.007434 | PASS |
| bngl_models.my_models.ode.model_phase1_svd_v1 | 7 | PASS | 2.168 | 0.08775 | 41.21 | 0.1576 | 0.002456 | 0.005818 | PASS |
| bngl_models.my_models.ode.model_step1_v1 | 10 | PASS | 2.103 | 0.1079 | 39.8 | 0.3735 | 0.001831 | 0.005507 | PASS |
| bngl_models.my_models.ode.model_step2_v1 | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.model_v600e_braf_v4 | 29 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.model_v600e_braf_v5 | 55 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.model_with_activatedcells_pybnf_v8 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.models_b | 94 | PASS | 8.734 | 0.07665 | 35.55 | 0.1714 | 0.003562 | 0.01091 | PASS |
| bngl_models.my_models.ode.models_c | 543 | PASS | 125.2 | 1.775 | 1167 | 3.141 | 17.67 | 0.6278 | PASS |
| bngl_models.my_models.ode.models_c_smallest | 16 | PASS | 2.643 | 0.02326 | 33.06 | 0.04075 | 0.00308 | 0.00169 | PASS |
| bngl_models.my_models.ode.models_f | 148 | PASS | 10.12 | 0.1472 | 53.09 | 0.346 | 0.005049 | 0.03079 | PASS |
| bngl_models.my_models.ode.models_n | 624 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.models_n_smallest | 10 | PASS | 1.829 | 0.025 | 27.77 | 0.02872 | 0.002383 | 0.001323 | PASS |
| bngl_models.my_models.ode.modified_them_v1_1 | 25 | PASS | 3.286 | 0.1282 | 29.79 | 0.1521 | 0.00384 | 0.003242 | PASS |
| bngl_models.my_models.ode.monobe_plusinh | 8 | PASS | 1.563 | 0.004524 | 30.75 | 0.01592 | 0.001649 | 0.0005756 | PASS |
| bngl_models.my_models.ode.motivating_example_2 | 78 | PASS | 6.065 | 0.4015 | 40.91 | 0.8334 | 0.003268 | 0.01589 | PASS |
| bngl_models.my_models.ode.motivating_example_cbngl_2 | 78 | PASS | 3.473 | 0.331 | 38.69 | 0.7002 | 0.003361 | 0.01435 | PASS |
| bngl_models.my_models.ode.motor_1 | 4 | PASS | 1.918 | 0.005563 | 29.13 | 0.01015 | 0.002889 | 0.0008999 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v1 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.mtorc1_assembly_v2 | 9 | PASS | 1.851 | 0.0278 | 27.59 | 0.05776 | 0.003107 | 0.001668 | PASS |
| bngl_models.my_models.ode.mtorc1_assembly_v3 | 330 | PASS | 69.56 | 1.618 | 477.5 | 10.05 | 10.84 | 0.167 | PASS |
| bngl_models.my_models.ode.multi_bonds | 5 | PASS | 1.821 | 0.004061 | 26.66 | 0.01397 | 0.001354 | 0.0009289 | PASS |
| bngl_models.my_models.ode.multiple_bonds_per_site | 5 | PASS | 1.547 | 0.008885 | 26.46 | 0.01047 | 0.001908 | 0.0008658 | PASS |
| bngl_models.my_models.ode.mwc | 22 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.mwc_v1 | 11 | PASS | 3.124 | 0.02874 | 31.25 | 0.09129 | 0.002206 | 0.002577 | PASS |
| bngl_models.my_models.ode.normal | 2 | PASS | 1.937 | 0.03076 | 25.09 | 0.007974 | 0.002232 | 0.0005275 | PASS |
| bngl_models.my_models.ode.nsrr_no | 21 | PASS | 2.176 | 0.01427 | 30.63 | 0.0476 | 0.002575 | 0.002871 | PASS |
| bngl_models.my_models.ode.ode_model | 6 | PASS | 2.782 | 0.02643 | 34.11 | 0.03219 | 0.003724 | 0.001062 | PASS |
| bngl_models.my_models.ode.oscillator_1 | 2 | PASS | 1.493 | 0.01728 | 27.53 | 0.04647 | 0.002434 | 0.003989 | PASS |
| bngl_models.my_models.ode.pattern_counting | 58 | PASS | 5.638 | 0.01114 | 31.4 | 0.0824 | 0.002475 | 0.004097 | PASS |
| bngl_models.my_models.ode.pattern_test | 7 | PASS | 1.464 | 0.001137 | 30.5 | 0.0008552 | 0.001745 | 0.0005412 | PASS |
| bngl_models.my_models.ode.pbpk_v1 | 4 | PASS | 2.317 | 0.005028 | 31.95 | 0.0294 | 0.001602 | 0.0007207 | PASS |
| bngl_models.my_models.ode.pbpk_v2 | 7 | PASS | 2.089 | 0.04174 | 32.98 | 0.122 | 0.003313 | 0.003307 | PASS |
| bngl_models.my_models.ode.person_v1 | 30 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| bngl_models.my_models.ode.poly | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -9) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.poly_net_truncated | 10 | PASS | 1.951 | 0.008967 | 28.28 | 0.03559 | 0.001524 | 0.002144 | PASS |
| bngl_models.my_models.ode.post | 8 | PASS | 1.591 | 0.008542 | 26.96 | 0.08813 | 0.001222 | 0.00125 | PASS |
| bngl_models.my_models.ode.primary_infection_v4 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.primary_infection_withfdcs | 6 | PASS | 1.175 | 0.03698 | 32.1 | 0.1103 | 0.002823 | 0.003526 | PASS |
| bngl_models.my_models.ode.proliferation | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.pt20485 | 46 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.pulses_demo_fixed | 2 | PASS | 1.799 | 0.004516 | 30.47 | 0.04448 | 0.001824 | 0.0006305 | PASS |
| bngl_models.my_models.ode.rab_endosome_dynamics | 15 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.rab_v3 | 11 | PASS | 2.94 | 0.07105 | 33.39 | 0.1941 | 0.003032 | 0.005686 | PASS |
| bngl_models.my_models.ode.rab_v5_4 | 36 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.race | 49 | PASS | 2.006 | 0.02218 | 28.03 | 0.05968 | 0.001971 | 0.003573 | PASS |
| bngl_models.my_models.ode.raf_dimerization_only_v1 | 12 | PASS | 1.64 | 0.05307 | 35.26 | 0.02659 | 0.003103 | 0.0009532 | PASS |
| bngl_models.my_models.ode.raf_v1 | 7 | PASS | 1.589 | 0.02905 | 28.98 | 0.01486 | 0.002613 | 0.0007178 | PASS |
| bngl_models.my_models.ode.raf_v2 | 16 | PASS | 2.162 | 0.04002 | 25.89 | 0.02984 | 0.002407 | 0.0008895 | PASS |
| bngl_models.my_models.ode.rafi_ground_1 | 6 | PASS | 2.42 | 0.2775 | 32.12 | 0.2152 | 0.002445 | 0.001143 | PASS |
| bngl_models.my_models.ode.rag_ragulator_assembly_v2 | 15 | PASS | 1.775 | 0.07088 | 28.86 | 0.06905 | 0.002487 | 0.001342 | PASS |
| bngl_models.my_models.ode.rag_ragulator_assembly_v4 | 15 | PASS | 2.137 | 0.07884 | 28.54 | 0.05615 | 0.002601 | 0.001919 | PASS |
| bngl_models.my_models.ode.random_synthesis | 16 | PASS | 0.3877 | 0.005047 | 28.34 | 0.06745 | 0.001056 | 0.001247 | PASS |
| bngl_models.my_models.ode.rapamycin_v1 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.ras_bistability_v2 | 31 | PASS | 3.072 | 0.2126 | 34.58 | 0.1361 | 0.00188 | 0.003558 | PASS |
| bngl_models.my_models.ode.ras_effectors_v1b | 21 | PASS | 2.076 | 0.06751 | 29.52 | 0.03565 | 0.003936 | 0.0008107 | PASS |
| bngl_models.my_models.ode.ras_effectors_v2 | 181 | PASS | 17.87 | 0.5349 | 49.76 | 1.052 | 0.009904 | 0.05328 | PASS |
| bngl_models.my_models.ode.ras_module | 12 | PASS | 2.857 | 0.05111 | 33.49 | 0.05742 | 0.004717 | 0.001427 | PASS |
| bngl_models.my_models.ode.ras_wt_in_vitro | 13 | PASS | 2.031 | 0.1924 | 27.59 | 0.03105 | 0.001872 | 0.001085 | PASS |
| bngl_models.my_models.ode.rasraf_cbngl_ebngl_v3 | 12 | PASS | 4.815 | 0.01705 | 31.95 | 0.03829 | 0.00207 | 0.001042 | PASS |
| bngl_models.my_models.ode.rasraf_stdbngl_v3 | 6 | PASS | 2.072 | 0.009504 | 26.36 | 0.03726 | 0.001831 | 0.001025 | PASS |
| bngl_models.my_models.ode.rassosgdp_v2 | 27 | PASS | 4.103 | 0.06347 | 28.78 | 0.4815 | 0.004226 | 0.003874 | PASS |
| bngl_models.my_models.ode.rassosgdp_v3_copy_fit11 | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.rbm_covid_v2 | 114 | PASS | 4.717 | 0.1366 | 32.47 | 0.5622 | 0.009711 | 0.01963 | PASS |
| bngl_models.my_models.ode.rbm_covid_v3 | 182 | PASS | 8.169 | 0.4236 | 47.56 | 1.104 | 0.03711 | 0.05674 | PASS |
| bngl_models.my_models.ode.reduced_igf1r_hela_cell_specific_model | 577 | PASS | 102.5 | 1.228 | 843.4 | 1.337 | 12.2 | 0.1882 | PASS |
| bngl_models.my_models.ode.repressilator_3 | 15 | PASS | 1.859 | 0.1037 | 25.6 | 0.3025 | 0.001812 | 0.01086 | PASS |
| bngl_models.my_models.ode.residence_time | 10 | PASS | 1.625 | 0.01071 | 30.63 | 0.04688 | 0.001291 | 0.00159 | PASS |
| bngl_models.my_models.ode.save_human_ige_fceri_binding | 4 | PASS | 3.004 | 0.0276 | 28.46 | 0.009541 | 0.002661 | 0.0004983 | PASS |
| bngl_models.my_models.ode.sayak | 2 | PASS | 1.703 | 0.002699 | 31.74 | 0.01944 | 0.001804 | 0.0008232 | PASS |
| bngl_models.my_models.ode.scaff_22_ground_1 | 85 | PASS | 4.602 | 0.09831 | 34.36 | 0.3144 | 0.002582 | 0.02375 | PASS |
| bngl_models.my_models.ode.secant | 3 | PASS | 1.636 | 0.003661 | 26.21 | 0.01057 | 0.001667 | 0.00106 | PASS |
| bngl_models.my_models.ode.secant2 | 3 | PASS | 2.058 | 0.005488 | 29.18 | 0.0271 | 0.0016 | 0.001348 | PASS |
| bngl_models.my_models.ode.seiar_model_22jun2022 | 5 | PASS | 1.516 | 0.00763 | 27.22 | 0.04784 | 0.001435 | 0.001762 | PASS |
| bngl_models.my_models.ode.seir_ex_v21jun2022 | 4 | PASS | 1.632 | 0.004385 | 28.71 | 0.02225 | 0.001464 | 0.0014 | PASS |
| bngl_models.my_models.ode.sensitivity | 74 | PASS | 3.015 | 0.0402 | 30.12 | 0.2744 | 0.002175 | 0.00393 | PASS |
| bngl_models.my_models.ode.sensitivity_1 | 19 | PASS | 2.164 | 0.02422 | 26.43 | 0.1146 | 0.003502 | 0.002099 | PASS |
| bngl_models.my_models.ode.sensitivity_2ndtry_v0 | 9 | PASS | 1.952 | 0.007477 | 26.08 | 0.03906 | 0.001386 | 0.0009495 | PASS |
| bngl_models.my_models.ode.shp2_base_model_2 | 149 | PASS | 11.51 | 0.2737 | 57.14 | 0.6609 | 0.005596 | 0.03657 | PASS |
| bngl_models.my_models.ode.simple1 | 14 | PASS | 4.172 | 0.01804 | 31.2 | 0.01784 | 0.003943 | 0.001087 | PASS |
| bngl_models.my_models.ode.simple_1 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.simple_cbngl | 25 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.simple_muliligand_model_ss_1 | 62 | PASS | 3.09 | 0.1404 | 38.06 | 1.141 | 0.002173 | 0.01312 | PASS |
| bngl_models.my_models.ode.simple_syk_tuning_phos | 228 | PASS | 17.13 | 0.9601 | 67.1 | 6.413 | 0.006935 | 0.06445 | PASS |
| bngl_models.my_models.ode.simplifications_v1 | 31 | PASS | 2.134 | 0.1479 | 30.96 | 0.3731 | 0.002289 | 0.004767 | PASS |
| bngl_models.my_models.ode.sir_2 | 3 | PASS | 1.384 | 0.00436 | 29.27 | 0.01822 | 0.00135 | 0.00147 | PASS |
| bngl_models.my_models.ode.sir_v4 | 7 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.sir_v5 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.sos_with_4_prs_sites | 90 | PASS | 9.197 | 0.1148 | 48.28 | 0.6244 | 0.004596 | 0.03273 | PASS |
| bngl_models.my_models.ode.specialconstants | 3 | PASS | 1.49 | 0.001313 | 33.75 | 0.01335 | 0.001894 | 0.0004588 | PASS |
| bngl_models.my_models.ode.state_change | 3 | PASS | 0.2673 | 0.001193 | 24.86 | 0.003685 | 0.0008003 | 0.0004896 | PASS |
| bngl_models.my_models.ode.steric_v1 | 7 | PASS | 1.983 | 0.01157 | 25.27 | 0.01812 | 0.00159 | 0.0006484 | PASS |
| bngl_models.my_models.ode.study | 46 | PASS | 2.972 | 0.04062 | 30.51 | 0.1205 | 0.001575 | 0.004015 | PASS |
| bngl_models.my_models.ode.susan | 195 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.synthesis | 3 | PASS | 1.276 | 0.02701 | 29.88 | 0.005904 | 0.005759 | 0.0005208 | PASS |
| bngl_models.my_models.ode.synthesis_v3 | 5 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.tace_module | 14 | PASS | 2.204 | 0.01725 | 31.23 | 0.03394 | 0.002514 | 0.000854 | PASS |
| bngl_models.my_models.ode.tc | 1 | PASS | 1.64 | 0.003554 | 26.04 | 0.002182 | 0.00163 | 0.0006882 | PASS |
| bngl_models.my_models.ode.temp | 4 | PASS | 1.545 | 0.009333 | 29.38 | 0.02942 | 0.002956 | 0.001137 | PASS |
| bngl_models.my_models.ode.test | 42 | PASS | 3.754 | 0.06119 | 32.27 | 0.2176 | 0.003699 | 0.006339 | PASS |
| bngl_models.my_models.ode.test2 | 18 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_07feb2018 | 3 | PASS | 1.678 | 0.001114 | 25.09 | 0.004518 | 0.001169 | 0.0003416 | PASS |
| bngl_models.my_models.ode.test_2 | 4 | PASS | 1.399 | 0.004929 | 28.56 | 0.01363 | 0.001154 | 0.0008302 | PASS |
| bngl_models.my_models.ode.test_5 | 51 | PASS | 2.927 | 0.02082 | 29.75 | 0.06201 | 0.007996 | 0.002702 | PASS |
| bngl_models.my_models.ode.test_6 | 12 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_7 | 1 | PASS | 0.2441 | 0.001753 | 26.02 | 0.004203 | 0.0007173 | 0.0006676 | PASS |
| bngl_models.my_models.ode.test_ang_synthesis_simple | 5 | PASS | 0.2552 | 0.001268 | 30.61 | 0.005058 | 0.000704 | 0.0005964 | PASS |
| bngl_models.my_models.ode.test_bw_reset | 3 | PASS | 1.531 | 0.005188 | 27.84 | 0.006723 | 0.001605 | 0.0006756 | PASS |
| bngl_models.my_models.ode.test_fixed | 3 | PASS | 0.2548 | 0.001895 | 28.54 | 0.002521 | 0.0007453 | 0.000925 | PASS |
| bngl_models.my_models.ode.test_fixed_1 | 12 | PASS | 1.497 | 0.01132 | 32.5 | 0.04234 | 0.001934 | 0.001718 | PASS |
| bngl_models.my_models.ode.test_func | 3 | PASS | 1.633 | 0.05042 | 29.9 | 0.08229 | 0.001897 | 0.009248 | PASS |
| bngl_models.my_models.ode.test_mm | 3 | REFERENCE_FAILED (amici: SBMLException: AMICI can not parse piecewise/event trigger functions with argument ITE(-E + Km + S <= 0, E/2 + Km/2 - S/) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| bngl_models.my_models.ode.test_network_gen | 354 | PASS | 37.02 | 3.795 | 313 | 6.506 | 17.12 | 0.771 | PASS |
| bngl_models.my_models.ode.test_paramname | 3 | PASS | 1.347 | 0.002125 | 25.63 | 0.003272 | 0.001631 | 0.0005639 | PASS |
| bngl_models.my_models.ode.test_synthesis_complex | 5 | PASS | 0.2469 | 0.0008177 | 31.84 | 0.003067 | 0.0008036 | 0.0003765 | PASS |
| bngl_models.my_models.ode.test_synthesis_complex_0_cbngl | 6 | PASS | 0.233 | 0.001087 | 27.07 | 0.004415 | 0.000925 | 0.0005186 | PASS |
| bngl_models.my_models.ode.test_whitespace | 3 | PASS | 1.692 | 0.002618 | 27.66 | 0.008563 | 0.002077 | 0.0006118 | PASS |
| bngl_models.my_models.ode.them | 9 | PASS | 1.975 | 0.05961 | 30.61 | 0.02545 | 0.002011 | 0.000836 | PASS |
| bngl_models.my_models.ode.them_v1 | 9 | PASS | 1.876 | 0.06761 | 28.28 | 0.03343 | 0.001896 | 0.000897 | PASS |
| bngl_models.my_models.ode.tlmr | 5 | PASS | 0.3171 | 0.003259 | 22.42 | 0.005621 | 0.000836 | 0.0005941 | PASS |
| bngl_models.my_models.ode.toy-jim | 25 | PASS | 1.276 | 0.02069 | 30.48 | 0.03354 | 0.001542 | 0.002094 | PASS |
| bngl_models.my_models.ode.toy-jim_1 | 25 | PASS | 1.281 | 0.02057 | 32.03 | 0.03347 | 0.001104 | 0.002075 | PASS |
| bngl_models.my_models.ode.toy-jim_2 | 25 | PASS | 1.265 | 0.01927 | 31.12 | 0.0337 | 0.001052 | 0.00207 | PASS |
| bngl_models.my_models.ode.trafficking_v2 | 4 | PASS | 1.935 | 0.01864 | 26.38 | 0.01632 | 0.002523 | 0.0005568 | PASS |
| bngl_models.my_models.ode.transport_v2 | 2 | PASS | 1.64 | 0.01927 | 29.66 | 0.01372 | 0.002776 | 0.0005421 | PASS |
| bngl_models.my_models.ode.transport_v3 | 3 | PASS | 2.053 | 0.04268 | 32.85 | 0.01394 | 0.001785 | 0.001583 | PASS |
| bngl_models.my_models.ode.triad_with_drugs | 12 | PASS | 1.612 | 0.01329 | 30.5 | 0.03824 | 0.002058 | 0.0009049 | PASS |
| bngl_models.my_models.ode.v600e_braf_v1 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| bngl_models.my_models.ode.vaccine_v01 | 30 | PASS | 2.969 | 0.06842 | 32.52 | 0.2173 | 0.01724 | 0.005341 | PASS |
| bngl_models.my_models.ode.vdyn | 2 | PASS | 0.2393 | 0.001772 | 25.2 | 0.003238 | 0.0007124 | 0.0004825 | PASS |
| bngl_models.my_models.ode.waiting_time | 4 | PASS | 2.09 | 0.004988 | 28.86 | 0.04425 | 0.001944 | 0.001117 | PASS |
| bngl_models.my_models.ode.wofsy_goldstein | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'celldens', read once at load for 'vol_EC', which ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| bngl_models.my_models.ode.x3_2 | 31 | PASS | 2.756 | 0.004706 | 31.91 | 0.03568 | 0.00324 | 0.000321 | PASS |
| rulehub.examples.biology.aktsignaling.akt-signaling | 20 | PASS | 0.5343 | 0.0489 | 32.55 | 0.146 | 0.001183 | 0.003171 | PASS |
| rulehub.examples.biology.allostericactivation.allosteric-activation | 19 | PASS | 1.626 | 0.01768 | 27.96 | 0.07575 | 0.001551 | 0.002443 | PASS |
| rulehub.examples.biology.ampksignaling.ampk-signaling | 11 | PASS | 1.537 | 0.02724 | 33.34 | 0.09792 | 0.00185 | 0.002202 | PASS |
| rulehub.examples.biology.apoptosiscascade.apoptosis-cascade | 20 | PASS | 2.084 | 0.1075 | 31.58 | 0.1734 | 0.002658 | 0.004503 | PASS |
| rulehub.examples.biology.autoactivationloop.auto-activation-loop | 6 | PASS | 1.49 | 0.006235 | 33.19 | 0.02251 | 0.002239 | 0.0007774 | PASS |
| rulehub.examples.biology.autophagyregulation.autophagy-regulation | 11 | PASS | 1.793 | 0.03164 | 26.77 | 0.0811 | 0.001963 | 0.002564 | PASS |
| rulehub.examples.biology.bcrsignaling.bcr-signaling | 14 | PASS | 1.884 | 0.06055 | 27.27 | 0.1135 | 0.002298 | 0.002833 | PASS |
| rulehub.examples.biology.betaadrenergicresponse.beta-adrenergic-response | 19 | PASS | 1.923 | 0.003812 | 27.65 | 0.0676 | 0.002876 | 0.0003388 | PASS |
| rulehub.examples.biology.bistabletoggleswitch.bistable-toggle-switch | 12 | PASS | 1.76 | 0.01925 | 29.68 | 0.04899 | 0.00154 | 0.002812 | PASS |
| rulehub.examples.biology.bloodcoagulationthrombin.blood-coagulation-thrombin | 15 | PASS | 1.848 | 0.06037 | 32.96 | 0.1266 | 0.002024 | 0.003774 | PASS |
| rulehub.examples.biology.bmpsignaling.bmp-signaling | 19 | PASS | 1.834 | 0.1086 | 25.83 | 0.2871 | 0.00223 | 0.006668 | PASS |
| rulehub.examples.biology.brusselatoroscillator.brusselator-oscillator | 4 | PASS | 1.476 | 0.01525 | 28.19 | 0.04132 | 0.001992 | 0.001458 | PASS |
| rulehub.examples.biology.calcineurinnfatpathway.calcineurin-nfat-pathway | 11 | PASS | 1.573 | 0.03891 | 30.16 | 0.08615 | 0.002409 | 0.001985 | PASS |
| rulehub.examples.biology.caspaseactivationloop.caspase-activation-loop | 11 | PASS | 2.02 | 0.06796 | 29.61 | 0.09259 | 0.002456 | 0.003159 | PASS |
| rulehub.examples.biology.cd40signaling.cd40-signaling | 14 | PASS | 1.386 | 0.0629 | 28.04 | 0.1634 | 0.001733 | 0.003865 | PASS |
| rulehub.examples.biology.cellcyclecheckpoint.cell-cycle-checkpoint | 20 | PASS | 2.737 | 0.254 | 28.89 | 0.3183 | 0.002939 | 0.005323 | PASS |
| rulehub.examples.biology.checkpointkinasesignaling.checkpoint-kinase-signaling | 15 | PASS | 1.963 | 0.06542 | 28.46 | 0.1351 | 0.002753 | 0.003129 | PASS |
| rulehub.examples.biology.chemotaxissignaltransduction.chemotaxis-signal-transduction | 13 | PASS | 1.759 | 0.02323 | 26.6 | 0.08985 | 0.002115 | 0.001658 | PASS |
| rulehub.examples.biology.circadianoscillator.circadian-oscillator | 9 | PASS | 0.3372 | 0.05891 | 26.52 | 0.1825 | 0.001075 | 0.004333 | PASS |
| rulehub.examples.biology.clockbmal1genecircuit.clock-bmal1-gene-circuit | 9 | PASS | 1.846 | 0.02603 | 28.46 | 0.09255 | 0.002208 | 0.002261 | PASS |
| rulehub.examples.biology.competitiveenzymeinhibition.competitive-enzyme-inhibition | 8 | PASS | 0.3082 | 0.008734 | 28.03 | 0.03906 | 0.001001 | 0.0009705 | PASS |
| rulehub.examples.biology.complementactivationcascade.complement-activation-cascade | 14 | PASS | 1.682 | 0.1256 | 24.7 | 0.209 | 0.002194 | 0.00719 | PASS |
| rulehub.examples.biology.contactinhibitionhippoyap.contact-inhibition-hippo-yap | 13 | PASS | 1.707 | 0.03565 | 27.44 | 0.1131 | 0.001908 | 0.003201 | PASS |
| rulehub.examples.biology.cooperativebinding.cooperative-binding | 11 | PASS | 1.858 | 0.007106 | 29.16 | 0.03446 | 0.001342 | 0.0009218 | PASS |
| rulehub.examples.biology.dnadamagerepair.dna-damage-repair | 18 | PASS | 0.4685 | 0.06616 | 28.08 | 0.1775 | 0.00118 | 0.004103 | PASS |
| rulehub.examples.biology.dnamethylationdynamics.dna-methylation-dynamics | 7 | PASS | 1.645 | 0.02315 | 29.95 | 0.0634 | 0.002023 | 0.002154 | PASS |
| rulehub.examples.biology.dr5apoptosissignaling.dr5-apoptosis-signaling | 25 | PASS | 2.224 | 0.05764 | 30.16 | 0.2831 | 0.003151 | 0.003871 | PASS |
| rulehub.examples.biology.dualsitephosphorylation.dual-site-phosphorylation | 10 | PASS | 1.906 | 0.008522 | 31.91 | 0.04177 | 0.001379 | 0.00117 | PASS |
| rulehub.examples.biology.e2frbcellcycleswitch.e2f-rb-cell-cycle-switch | 9 | PASS | 1.809 | 0.07613 | 31.37 | 0.1306 | 0.001949 | 0.004934 | PASS |
| rulehub.examples.biology.egfrsignalingpathway.egfr-signaling-pathway | 66 | PASS | 3.285 | 0.1422 | 32.5 | 0.3952 | 0.00227 | 0.0196 | PASS |
| rulehub.examples.biology.eif2astressresponse.eif2a-stress-response | 9 | PASS | 0.341 | 0.03225 | 26.62 | 0.07152 | 0.0007996 | 0.002592 | PASS |
| rulehub.examples.biology.endosomalsortingrab.endosomal-sorting-rab | 10 | PASS | 1.838 | 0.01955 | 28.83 | 0.06927 | 0.001965 | 0.002087 | PASS |
| rulehub.examples.biology.erknucleartranslocation.erk-nuclear-translocation | 13 | PASS | 1.494 | 0.03593 | 32.03 | 0.1095 | 0.002193 | 0.002589 | PASS |
| rulehub.examples.biology.erstressresponse.er-stress-response | 8 | PASS | 0.2935 | 0.009563 | 26.64 | 0.03423 | 0.001261 | 0.001597 | PASS |
| rulehub.examples.biology.fgfsignalingpathway.fgf-signaling-pathway | 86 | PASS | 4.649 | 0.1235 | 37.93 | 0.6865 | 0.00267 | 0.01432 | PASS |
| rulehub.examples.biology.gas6axlsignaling.gas6-axl-signaling | 50 | PASS | 6.153 | 0.398 | 32.52 | 1.222 | 0.007167 | 0.02796 | PASS |
| rulehub.examples.biology.geneexpressiontoggle.gene-expression-toggle | 4 | PASS | 0.3004 | 0.003912 | 27.98 | 0.01881 | 0.0008427 | 0.0008293 | PASS |
| rulehub.examples.biology.glioblastomaegfrviiisignaling.glioblastoma-egfrviii-signaling | 10 | PASS | 2.085 | 0.07468 | 27.19 | 0.1403 | 0.002426 | 0.004292 | PASS |
| rulehub.examples.biology.glycolysisbranchpoint.glycolysis-branch-point | 3 | PASS | 0.2552 | 0.005223 | 25.22 | 0.01377 | 0.000756 | 0.001295 | PASS |
| rulehub.examples.biology.gpcrdesensitizationarrestin.gpcr-desensitization-arrestin | 14 | PASS | 1.483 | 0.04597 | 27.17 | 0.1498 | 0.002132 | 0.003629 | PASS |
| rulehub.examples.biology.hedgehogsignalingpathway.hedgehog-signaling-pathway | 14 | PASS | 1.817 | 0.03919 | 27.01 | 0.1588 | 0.001832 | 0.003263 | PASS |
| rulehub.examples.biology.hematopoieticgrowthfactor.hematopoietic-growth-factor | 9 | PASS | 0.3237 | 0.001335 | 27.34 | 0.01936 | 0.0009096 | 0.0003765 | PASS |
| rulehub.examples.biology.hif1adegradationloop.hif1a_degradation_loop | 7 | PASS | 1.475 | 0.02632 | 28.11 | 0.05581 | 0.00183 | 0.002506 | PASS |
| rulehub.examples.biology.hypoxiaresponsesignaling.hypoxia-response-signaling | 5 | PASS | 0.29 | 0.006467 | 25.99 | 0.02965 | 0.0007153 | 0.001067 | PASS |
| rulehub.examples.biology.il1bsignaling.il1b-signaling | 12 | PASS | 1.555 | 0.02448 | 28.44 | 0.09736 | 0.002171 | 0.001955 | PASS |
| rulehub.examples.biology.il6jakstatpathway.il6-jak-stat-pathway | 28 | PASS | 2.855 | 0.1981 | 28.45 | 0.4422 | 0.003257 | 0.01445 | PASS |
| rulehub.examples.biology.immunesynapseformation.immune-synapse-formation | 8 | PASS | 0.3178 | 0.007123 | 25.5 | 0.01866 | 0.0009172 | 0.001355 | PASS |
| rulehub.examples.biology.inflammasomeactivation.inflammasome-activation | 9 | PASS | 0.2804 | 0.01035 | 23.74 | 0.03042 | 0.0009374 | 0.001813 | PASS |
| rulehub.examples.biology.inositolphosphatemetabolism.inositol-phosphate-metabolism | 6 | PASS | 1.916 | 0.01762 | 26.35 | 0.05556 | 0.002266 | 0.001809 | PASS |
| rulehub.examples.biology.insulinglucosehomeostasis.insulin-glucose-homeostasis | 9 | PASS | 0.3365 | 0.01566 | 27.51 | 0.06603 | 0.001304 | 0.0009205 | PASS |
| rulehub.examples.biology.interferonsignaling.interferon-signaling | 9 | PASS | 0.3142 | 0.001247 | 25.86 | 0.01677 | 0.0007308 | 0.0003777 | PASS |
| rulehub.examples.biology.ire1axbp1erstress.ire1a-xbp1-er-stress | 10 | PASS | 1.967 | 0.06096 | 27.47 | 0.1106 | 0.002455 | 0.003695 | PASS |
| rulehub.examples.biology.jakstatcytokinesignaling.jak-stat-cytokine-signaling | 7 | PASS | 0.2958 | 0.01261 | 25.72 | 0.04898 | 0.0009095 | 0.001293 | PASS |
| rulehub.examples.biology.jnkmapksignaling.jnk-mapk-signaling | 21 | PASS | 3.024 | 0.06495 | 27.88 | 0.158 | 0.003474 | 0.006177 | PASS |
| rulehub.examples.biology.kirchannelregulation.kir-channel-regulation | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.biology.lacoperonregulation.lac-operon-regulation | 9 | PASS | 1.684 | 0.005668 | 29.95 | 0.03396 | 0.001951 | 0.0009138 | PASS |
| rulehub.examples.biology.lipidmediatedpip3signaling.lipid-mediated-pip3-signaling | 9 | PASS | 0.3222 | 0.009765 | 32.33 | 0.02853 | 0.0008601 | 0.001745 | PASS |
| rulehub.examples.biology.ltypecalciumchanneldynamics.l-type-calcium-channel-dynamics | 10 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.biology.mapksignalingcascade.mapk-signaling-cascade | 10 | PASS | 0.3351 | 0.001536 | 27.54 | 0.02637 | 0.0009817 | 0.0003799 | PASS |
| rulehub.examples.biology.michaelismentenkinetics.michaelis-menten-kinetics | 4 | PASS | 0.2752 | 0.004053 | 27.69 | 0.008563 | 0.0008342 | 0.0008913 | PASS |
| rulehub.examples.biology.mtorc2signaling.mtorc2-signaling | 15 | PASS | 2.325 | 0.0552 | 30.22 | 0.1523 | 0.002421 | 0.003368 | PASS |
| rulehub.examples.biology.mtorsignaling.mtor-signaling | 8 | PASS | 0.3064 | 0.008388 | 25.69 | 0.02796 | 0.0009481 | 0.00148 | PASS |
| rulehub.examples.biology.myogenicdifferentiation.myogenic-differentiation | 6 | PASS | 0.2833 | 0.007106 | 26.99 | 0.02353 | 0.0007755 | 0.001127 | PASS |
| rulehub.examples.biology.negativefeedbackloop.negative-feedback-loop | 4 | PASS | 0.2773 | 0.006575 | 25.96 | 0.02395 | 0.000917 | 0.001149 | PASS |
| rulehub.examples.biology.neurotransmitterrelease.neurotransmitter-release | 8 | PASS | 0.3328 | 0.009851 | 26.74 | 0.03233 | 0.0007711 | 0.001555 | PASS |
| rulehub.examples.biology.nfkbfeedback.nfkb-feedback | 7 | PASS | 1.298 | 0.0742 | 25.85 | 0.18 | 0.001434 | 0.006242 | PASS |
| rulehub.examples.biology.nocgmpsignaling.no-cgmp-signaling | 6 | PASS | 1.802 | 0.01033 | 28.2 | 0.04236 | 0.002035 | 0.001023 | PASS |
| rulehub.examples.biology.notchdeltalateralinhibition.notch-delta-lateral-inhibition | 4 | PASS | 0.2894 | 0.004242 | 26.06 | 0.01932 | 0.0007879 | 0.0008864 | PASS |
| rulehub.examples.biology.oxidativestressresponse.oxidative-stress-response | 8 | PASS | 0.3121 | 0.00979 | 29.08 | 0.02961 | 0.001015 | 0.001555 | PASS |
| rulehub.examples.biology.p38mapksignaling.p38-mapk-signaling | 8 | PASS | 1.695 | 0.01028 | 29.73 | 0.05601 | 0.002309 | 0.0009558 | PASS |
| rulehub.examples.biology.p53mdm2oscillator.p53-mdm2-oscillator | 2 | PASS | 0.2608 | 0.004436 | 25.58 | 0.0167 | 0.0007211 | 0.0009029 | PASS |
| rulehub.examples.biology.parp1mediateddnarepair.parp1-mediated-dna-repair | 7 | PASS | 1.593 | 0.02814 | 27.46 | 0.08362 | 0.00177 | 0.003183 | PASS |
| rulehub.examples.biology.phosphorelaychain.phosphorelay-chain | 6 | PASS | 0.2942 | 0.007951 | 28.12 | 0.02324 | 0.0008398 | 0.001697 | PASS |
| rulehub.examples.biology.plateletactivation.platelet-activation | 10 | PASS | 1.471 | 0.01136 | 26.45 | 0.03527 | 0.001243 | 0.001683 | PASS |
| rulehub.examples.biology.predatorpreydynamics.predator-prey-dynamics | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.examples.biology.quorumsensingcircuit.quorum-sensing-circuit | 5 | PASS | 0.3109 | 0.009889 | 24.88 | 0.03339 | 0.0008854 | 0.001455 | PASS |
| rulehub.examples.biology.rabgtpasecycle.rab-gtpase-cycle | 8 | PASS | 0.3135 | 0.006096 | 25.43 | 0.02175 | 0.0009406 | 0.0013 | PASS |
| rulehub.examples.biology.ranklranksignaling.rankl-rank-signaling | 10 | PASS | 1.996 | 0.02175 | 28.23 | 0.07358 | 0.0022 | 0.001317 | PASS |
| rulehub.examples.biology.rasgefgapcycle.ras-gef-gap-cycle | 7 | PASS | 1.716 | 0.008503 | 26.49 | 0.02521 | 0.001394 | 0.001037 | PASS |
| rulehub.examples.biology.repressilatoroscillator.repressilator-oscillator | 12 | PASS | 0.3352 | 0.008421 | 23.84 | 0.04649 | 0.0007692 | 0.001301 | PASS |
| rulehub.examples.biology.retinoicacidsignaling.retinoic-acid-signaling | 8 | PASS | 0.3005 | 0.01015 | 27.82 | 0.02792 | 0.0008173 | 0.001992 | PASS |
| rulehub.examples.biology.rhogtpaseactincytoskeleton.rho-gtpase-actin-cytoskeleton | 10 | PASS | 1.538 | 0.02707 | 26.61 | 0.08228 | 0.001481 | 0.001902 | PASS |
| rulehub.examples.biology.shp2phosphataseregulation.shp2-phosphatase-regulation | 7 | PASS | 1.335 | 0.01011 | 25.55 | 0.03045 | 0.001657 | 0.001491 | PASS |
| rulehub.examples.biology.signalamplificationcascade.signal-amplification-cascade | 6 | PASS | 0.2804 | 0.004385 | 29.77 | 0.0183 | 0.0007846 | 0.0007472 | PASS |
| rulehub.examples.biology.simpledimerization.simple-dimerization | 3 | PASS | 0.2551 | 0.002385 | 28 | 0.008708 | 0.0007525 | 0.00081 | PASS |
| rulehub.examples.biology.sirepidemicmodel.sir-epidemic-model | 3 | PASS | 0.2552 | 0.004532 | 25.32 | 0.01784 | 0.0007163 | 0.0008588 | PASS |
| rulehub.examples.biology.smadtgfbetasignaling.smad-tgf-beta-signaling | 8 | PASS | 0.2838 | 0.009776 | 28.16 | 0.03442 | 0.0008086 | 0.001534 | PASS |
| rulehub.examples.biology.sonichedgehoggradient.sonic-hedgehog-gradient | 4 | PASS | 1.667 | 0.004481 | 27.19 | 0.01299 | 0.001396 | 0.0008834 | PASS |
| rulehub.examples.biology.stat3mediatedtranscription.stat3-mediated-transcription | 43 | PASS | 2.419 | 0.08982 | 29.07 | 0.2404 | 0.002601 | 0.008371 | PASS |
| rulehub.examples.biology.stressresponseadaptation.stress-response-adaptation | 4 | PASS | 0.2937 | 0.003357 | 26.07 | 0.01501 | 0.0009163 | 0.000847 | PASS |
| rulehub.examples.biology.synapticplasticityltp.synaptic-plasticity-ltp | 10 | PASS | 0.331 | 0.01911 | 32.08 | 0.06557 | 0.0008017 | 0.001482 | PASS |
| rulehub.examples.biology.tcellactivation.t-cell-activation | 4 | PASS | 0.2876 | 0.003596 | 31.79 | 0.01638 | 0.0006955 | 0.000816 | PASS |
| rulehub.examples.biology.tlr3dsrnasensing.tlr3-dsrna-sensing | 33 | PASS | 3.782 | 0.1555 | 30.33 | 0.6 | 0.004836 | 0.0106 | PASS |
| rulehub.examples.biology.tnfinducedapoptosis.tnf-induced-apoptosis | 10 | PASS | 0.3428 | 0.01495 | 28.35 | 0.04579 | 0.001123 | 0.002352 | PASS |
| rulehub.examples.biology.twocomponentsystem.two-component-system | 5 | PASS | 0.2777 | 0.006617 | 26.83 | 0.02686 | 0.0008753 | 0.001288 | PASS |
| rulehub.examples.biology.vegfangiogenesis.vegf-angiogenesis | 21 | PASS | 2.387 | 0.07449 | 27.45 | 0.1825 | 0.003338 | 0.005404 | PASS |
| rulehub.examples.biology.viralsensinginnateimmunity.viral-sensing-innate-immunity | 10 | PASS | 0.3084 | 0.0106 | 27.94 | 0.03671 | 0.0008066 | 0.001801 | PASS |
| rulehub.examples.biology.wntbetacateninsignaling.wnt-beta-catenin-signaling | 32 | PASS | 0.8053 | 0.1614 | 26.19 | 0.2606 | 0.001361 | 0.008851 | PASS |
| rulehub.examples.biology.woundhealingpdgfsignaling.wound-healing-pdgf-signaling | 8 | PASS | 0.2893 | 0.00628 | 23.91 | 0.02166 | 0.0007818 | 0.001137 | PASS |
| rulehub.examples.compartments.compartmentendocytosis.compartment_endocytosis | 5 | PASS | 0.2846 | 0.006911 | 25.61 | 0.02509 | 0.001091 | 0.00104 | PASS |
| rulehub.examples.compartments.compartmentmembranebound.compartment_membrane_bound | 3 | PASS | 0.252 | 0.002827 | 27.65 | 0.01105 | 0.0009073 | 0.0006831 | PASS |
| rulehub.examples.compartments.compartmentnestedtransport.compartment_nested_transport | 3 | PASS | 0.2736 | 0.004764 | 29.26 | 0.01643 | 0.000802 | 0.0009608 | PASS |
| rulehub.examples.compartments.compartmentnucleartransport.compartment_nuclear_transport | 2 | PASS | 0.2909 | 0.003737 | 28.08 | 0.009767 | 0.0009531 | 0.001105 | PASS |
| rulehub.examples.compartments.compartmentorganelleexchange.compartment_organelle_exchange | 3 | PASS | 0.2549 | 0.002228 | 25.44 | 0.008726 | 0.0009219 | 0.000531 | PASS |
| rulehub.examples.cs.csdiffiehellman.cs_diffie_hellman | 6 | PASS | 1.485 | 0.00472 | 30.16 | 0.007275 | 0.01911 | 0.0007853 | PASS |
| rulehub.examples.cs.cshashfunction.cs_hash_function | 9 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.cs.cshuffman.cs_huffman | 7 | PASS | 0.2773 | 0.007724 | 27.89 | 0.04347 | 0.0007962 | 0.001332 | PASS |
| rulehub.examples.cs.csmontecarlopi.cs_monte_carlo_pi | 2 | PASS | 1.473 | 0.001083 | 26.82 | 0.004861 | 0.00175 | 0.0004336 | PASS |
| rulehub.examples.cs.cspagerank.cs_pagerank | 4 | PASS | 1.496 | 0.003663 | 26.07 | 0.0123 | 0.001315 | 0.0006749 | PASS |
| rulehub.examples.cs.cspidcontroller.cs_pid_controller | 5 | PASS | 1.586 | 9.536 | 32.7 | 0.04906 | 0.0193 | 0.001763 | PASS |
| rulehub.examples.ecology.ecocoevolutionhostparasite.eco_coevolution_host_parasite | 6 | DIFF: bngsim wrong (third engine run_network_fd (sensitivities), tight tolerance (trajectories), tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.ecology.ecolotkavolterragrid.eco_lotka_volterra_grid | 4 | PASS | 0.2977 | 0.01505 | 27.6 | 0.03056 | 0.0007733 | 0.002224 | PASS |
| rulehub.examples.ecology.ecorockpaperscissorsspatial.eco_rock_paper_scissors_spatial | 3 | PASS | 0.247 | 0.0008625 | 27.96 | 0.004553 | 0.0006934 | 0.000375 | PASS |
| rulehub.examples.energy.energyallosterymwc.energy_allostery_mwc | 7 | PASS | 2.262 | 0.01389 | 28.29 | 0.04542 | 0.0019 | 0.001693 | PASS |
| rulehub.examples.energy.energycatalysismm.energy_catalysis_mm | 4 | PASS | 1.391 | 0.01085 | 26.21 | 0.02875 | 0.001375 | 0.00126 | PASS |
| rulehub.examples.energy.energycooperativityadh.energy_cooperativity_adh | 4 | PASS | 1.863 | 0.00745 | 27.63 | 0.0178 | 0.001341 | 0.001257 | PASS |
| rulehub.examples.energy.energylinearchain.energy_linear_chain | 3 | PASS | 1.77 | 0.002826 | 27.85 | 0.01142 | 0.001421 | 0.0005676 | PASS |
| rulehub.examples.energy.energytransportpump.energy_transport_pump | 6 | PASS | 1.826 | 0.009353 | 33.07 | 0.03629 | 0.001447 | 0.0008711 | PASS |
| rulehub.examples.feature-demos.featurefunctionalratesvolume.feature_functional_rates_volume | 3 | PASS | 0.2638 | 0.002054 | 28.16 | 0.007976 | 0.0007092 | 0.0006971 | PASS |
| rulehub.examples.feature-demos.featureglobalfunctionsscan.feature_global_functions_scan | 2 | PASS | 1.563 | 0.002426 | 26.59 | 0.01423 | 0.002861 | 0.0005787 | PASS |
| rulehub.examples.feature-demos.featuresymmetryfactorscyclic.feature_symmetry_factors_cyclic | 3 | PASS | 0.302 | 0.002483 | 25.28 | 0.006778 | 0.0009576 | 0.0006799 | PASS |
| rulehub.examples.feature-demos.featuresynthesisdegradationss.feature_synthesis_degradation_ss | 1 | PASS | 0.2378 | 0.001598 | 27.57 | 0.005295 | 0.0008324 | 0.0005763 | PASS |
| rulehub.examples.generative.gmraymarcher.gm_ray_marcher | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.genetics.geneticbistabilityenergy.genetic_bistability_energy | 12 | PASS | 2.463 | 0.01586 | 30.33 | 0.05665 | 0.002228 | 0.002335 | PASS |
| rulehub.examples.genetics.geneticdnareplicationstochastic.genetic_dna_replication_stochastic | 3 | PASS | 0.2585 | 0.003368 | 28.36 | 0.01098 | 0.0008335 | 0.0008996 | PASS |
| rulehub.examples.genetics.geneticgoodwinoscillator.genetic_goodwin_oscillator | 5 | PASS | 0.3208 | 0.01221 | 25.58 | 0.04429 | 0.001003 | 0.001789 | PASS |
| rulehub.examples.genetics.genetictranslationkinetics.genetic_translation_kinetics | 6 | PASS | 0.3044 | 0.006356 | 26.14 | 0.02015 | 0.0008793 | 0.0009077 | PASS |
| rulehub.examples.genetics.geneticturingpattern1d.genetic_turing_pattern_1d | 8 | PASS | 1.852 | 0.02645 | 27.78 | 0.07326 | 0.002523 | 0.002838 | PASS |
| rulehub.examples.meta.metaformalgametheory.meta_formal_game_theory | 2 | PASS | 1.532 | 0.00182 | 26.63 | 0.006609 | 0.002914 | 0.0005739 | PASS |
| rulehub.examples.meta.metaformalmolecularclock.meta_formal_molecular_clock | 4 | PASS | 0.2599 | 0.00525 | 25.23 | 0.03895 | 0.000827 | 0.001251 | PASS |
| rulehub.examples.meta.metaformalpetrinet.meta_formal_petri_net | 4 | PASS | 0.2616 | 0.004363 | 26.94 | 0.01509 | 0.0007087 | 0.001404 | PASS |
| rulehub.examples.meta.mtarithmeticcompiler.mt_arithmetic_compiler | 5 | PASS | 2.21 | 0.005985 | 29.55 | 0.007765 | 0.05177 | 0.001363 | PASS |
| rulehub.examples.meta.mtbnglinterpreter.mt_bngl_interpreter | 3 | PASS | 1.607 | 0.00209 | 32.24 | 0.006208 | 0.002318 | 0.0009911 | PASS |
| rulehub.examples.meta.mtmusicsequencer.mt_music_sequencer | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.meta.mtpascaltriangle.mt_pascal_triangle | 15 | PASS | 0.3384 | 0.004235 | 31.15 | 0.01062 | 0.0008289 | 0.002094 | PASS |
| rulehub.examples.meta.mtquine.mt_quine | 4 | PASS | 1.925 | 0.002411 | 29.57 | 0.008693 | 0.001837 | 0.0005962 | PASS |
| rulehub.examples.ml.mlgradientdescent.ml_gradient_descent | 5 | TIMEOUT (bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| rulehub.examples.ml.mlhopfield.ml_hopfield | 3 | PASS | 2.681 | 0.01704 | 35.02 | 0.013 | 0.08746 | 0.001368 | PASS |
| rulehub.examples.ml.mlkmeans.ml_kmeans | 4 | PASS | 13.54 | 0.1374 | 28.96 | 0.002434 | 3.406 | 0.001281 | PASS |
| rulehub.examples.ml.mlqlearning.ml_q_learning | 5 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.ml.mlsvm.ml_svm | 3 | PASS | 3.634 | 0.0249 | 35.6 | 0.001258 | 0.5952 | 0.0005839 | PASS |
| rulehub.examples.ml.nnxor.nn_xor | 15 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.physics.phlorenzattractor.ph_lorenz_attractor | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.examples.physics.phnbodygravity.ph_nbody_gravity | 6 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.physics.phschrodinger.ph_schrodinger | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.physics.phwaveequation.ph_wave_equation__patched | 10 | DIFF: amici wrong (third engine run_network (trajectories), third engine run_network_fd (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| rulehub.examples.processes.processautophagyflux.process_autophagy_flux | 5 | PASS | 1.438 | 0.003554 | 26.2 | 0.01678 | 0.001776 | 0.0006516 | PASS |
| rulehub.examples.processes.processcelladhesionstrength.process_cell_adhesion_strength | 6 | PASS | 0.3586 | 0.0075 | 28.54 | 0.01712 | 0.001032 | 0.001677 | PASS |
| rulehub.examples.processes.processkineticproofreadingtcr.process_kinetic_proofreading_tcr | 9 | PASS | 0.3379 | 0.01153 | 26.61 | 0.04056 | 0.000742 | 0.002047 | PASS |
| rulehub.examples.processes.processquorumsensingswitch.process_quorum_sensing_switch | 7 | PASS | 0.3179 | 0.01399 | 27.59 | 0.04661 | 0.0007452 | 0.001542 | PASS |
| rulehub.examples.signal-processing.spfouriersynthesizer.sp_fourier_synthesizer | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.examples.signal-processing.spimageconvolution.sp_image_convolution | 35 | PASS | 1.809 | 0.008061 | 33.35 | 0.01355 | 0.02255 | 0.002393 | PASS |
| rulehub.examples.signal-processing.spkalmanfilter.sp_kalman_filter | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.examples.synbio.synbiobandpassfilter.synbio_band_pass_filter | 4 | PASS | 0.2727 | 0.007359 | 31.11 | 0.02534 | 0.0008849 | 0.001015 | PASS |
| rulehub.examples.synbio.synbiocountermolecular.synbio_counter_molecular | 5 | PASS | 0.3107 | 0.0006508 | 25.08 | 0.004805 | 0.0009223 | 0.0002736 | PASS |
| rulehub.examples.synbio.synbioedgedetector.synbio_edge_detector | 3 | PASS | 0.2777 | 0.001417 | 32.33 | 0.006687 | 0.0009562 | 0.0005547 | PASS |
| rulehub.examples.synbio.synbiologicgatesenzymatic.synbio_logic_gates_enzymatic | 7 | PASS | 0.3667 | 0.001342 | 32.4 | 0.01849 | 0.0013 | 0.0003741 | PASS |
| rulehub.examples.synbio.synbiooscillatorsynchronization.synbio_oscillator_synchronization | 5 | PASS | 0.3153 | 0.005911 | 25.02 | 0.03931 | 0.0009105 | 0.0009601 | PASS |
| rulehub.examples.wacky.wackyalchemystone.wacky_alchemy_stone | 3 | PASS | 0.2536 | 0.003086 | 28.07 | 0.01229 | 0.0007843 | 0.0007833 | PASS |
| rulehub.examples.wacky.wackyblackhole.wacky_black_hole | 2 | PASS | 1.414 | 0.003641 | 25.67 | 0.01071 | 0.002507 | 0.0009848 | PASS |
| rulehub.examples.wacky.wackybouncingball.wacky_bouncing_ball | 4 | PASS | 0.2817 | 0.004464 | 26.68 | 0.018 | 0.0008163 | 0.0009048 | PASS |
| rulehub.examples.wacky.wackytrafficjamasep.wacky_traffic_jam_asep | 32 | PASS | 0.5943 | 0.009109 | 28 | 0.03992 | 0.001327 | 0.002251 | PASS |
| rulehub.examples.wacky.wackyzombieinfection.wacky_zombie_infection | 3 | PASS | 0.2581 | 0.007442 | 25.5 | 0.02652 | 0.0007426 | 0.001263 | PASS |
| rulehub.published.an2009.an_2009 | 76 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.barua2007.barua_2007 | 149 | PASS | 12.26 | 0.2539 | 56.72 | 0.3567 | 0.005892 | 0.03413 | PASS |
| rulehub.published.barua2009.barua_2009__patched | 11 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -99 (too much work: it used up its step budget for the whole run, AMIC) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.barua2013.barua_2013__patched | 409 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.baruabcr2012.baruabcr_2012 | 1122 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.blinov2006.blinov_2006 | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.cheemalavagujakstat.cheemalavagu_jak_stat | 53 | PASS | 1.506 | 0.1709 | 34.05 | 0.3417 | 0.001387 | 0.004978 | PASS |
| rulehub.published.dreisigmeyer2008.lac_operon_dreisigmeyer2008 | 3 | PASS | 2.085 | 0.0132 | 27.21 | 0.032 | 0.004237 | 0.0009825 | PASS |
| rulehub.published.fcerifyn.fceri_fyn | 1281 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.gardner2000.genetic_switch_gardner2000 | 2 | PASS | 1.406 | 0.007777 | 26.75 | 0.02108 | 0.00164 | 0.001231 | PASS |
| rulehub.published.harmon2017.antigen_pulses_harmon2017 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.hat2016.hat_2016 | 53 | PASS | 4.073 | 0.1895 | 37.04 | 0.4095 | 0.01162 | 0.0166 | PASS |
| rulehub.published.hlavacek1999.steric_effects_hlavacek1999 | 20 | PASS | 5.285 | 0.08227 | 30.09 | 0.3471 | 0.02416 | 0.002871 | PASS |
| rulehub.published.hlavacek2001.kinetic_proofreading_hlavacek2001 | 9 | PASS | 1.494 | 0.006003 | 25.7 | 0.02353 | 0.00145 | 0.001117 | PASS |
| rulehub.published.hlavacek2018egg.egg | 1 | PASS | 1.882 | 0.001141 | 28.8 | 0.003933 | 0.001527 | 0.0004899 | PASS |
| rulehub.published.hlavacek2018elephant.elephant_efa | 1 | PASS | 3.173 | 0.005076 | 29.33 | 0.01989 | 0.002166 | 0.003339 | PASS |
| rulehub.published.hlavacek2018elephant.elephant_fit | 1 | PASS | 2.956 | 0.003483 | 26.67 | 0.01357 | 0.004198 | 0.00204 | PASS |
| rulehub.published.hlavacek2018restructuration.after_scaling | 21 | PASS | 2.597 | 0.02181 | 29.99 | 0.0805 | 0.003109 | 0.003052 | PASS |
| rulehub.published.jaruszewiczblonska2023.jaruszewicz-blonska_2023 | 6 | PASS | 1.637 | 0.002327 | 29.48 | 0.02809 | 0.002211 | 0.0004335 | PASS |
| rulehub.published.kocieniewski2012.kocieniewski_2012 | 85 | PASS | 4.445 | 0.09138 | 35.84 | 0.2372 | 0.002731 | 0.02056 | PASS |
| rulehub.published.korwek2023.korwek_2023 | 53 | PASS | 2.946 | 0.4444 | 35.16 | 3.265 | 0.009496 | 0.01059 | PASS |
| rulehub.published.lang2024.lang_2024 | 73 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.linerk2019.lin_erk_2019 | 34 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.lintcr2019.lin_tcr_2019 | 37 | PASS | 2.654 | 0.1006 | 27.85 | 0.6521 | 0.001519 | 0.006461 | PASS |
| rulehub.published.mitra2019.02-egfr.egfr_ground | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.05-threestep.fit_ade.m1_gen95ind15 | 4 | PASS | 1.555 | 0.002146 | 27.22 | 0.005888 | 0.00174 | 0.0007053 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_de.m1_gen97ind4 | 4 | PASS | 1.594 | 0.002361 | 29.09 | 0.006804 | 0.001706 | 0.0009075 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_pso.m1_iter95p18 | 4 | PASS | 1.735 | 0.002059 | 28.4 | 0.005131 | 0.001726 | 0.0006436 | PASS |
| rulehub.published.mitra2019.05-threestep.fit_ss.m1_iter74p0h2 | 4 | PASS | 1.322 | 0.001394 | 25.8 | 0.003416 | 0.001817 | 0.0004347 | PASS |
| rulehub.published.mitra2019.05-threestep.m1_ground | 4 | PASS | 0.2617 | 0.002118 | 26.21 | 0.00469 | 0.0007397 | 0.0006791 | PASS |
| rulehub.published.mitra2019.06-degranulation.fit_ade.model_tofit_gen157ind72 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.fit_de.model_tofit_gen212ind104 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.fit_ss.model_tofit_iter137p1h5 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.output_mcmc.model_tofit_iter120596run2 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.06-degranulation.output_pt.model_tofit_iter176262run23 | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.07-egg.fit_ade.egg_gen99ind23 | 1 | PASS | 1.813 | 0.0007008 | 26.38 | 0.002386 | 0.001767 | 0.0003081 | PASS |
| rulehub.published.mitra2019.07-egg.fit_de.egg_gen99ind7 | 1 | PASS | 1.966 | 0.001186 | 27.89 | 0.003873 | 0.001669 | 0.0004964 | PASS |
| rulehub.published.mitra2019.07-egg.fit_pso.egg_iter94p25 | 1 | PASS | 1.436 | 0.00177 | 24.86 | 0.006284 | 0.001549 | 0.0005575 | PASS |
| rulehub.published.mitra2019.07-egg.fit_ss.egg_iter99p7h0 | 1 | PASS | 1.835 | 0.001218 | 28 | 0.004219 | 0.00206 | 0.0005106 | PASS |
| rulehub.published.mitra2019.13-receptor.example5_starting_point | 15 | PASS | 2.1 | 0.02928 | 30.35 | 0.02955 | 0.00415 | 0.001938 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_ade.igf1r_fit_all_gen20ind12 | 27 | PASS | 4.236 | 0.03316 | 28.05 | 0.04938 | 0.002792 | 0.002076 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_de.igf1r_fit_all_gen19ind47 | 27 | PASS | 3.851 | 0.0332 | 29.34 | 0.04714 | 0.001547 | 0.002034 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_pso.igf1r_fit_all_iter16p0 | 27 | PASS | 4.14 | 0.03335 | 28.13 | 0.0569 | 0.001541 | 0.00195 | PASS |
| rulehub.published.mitra2019.15-igf1r.fit_ss.igf1r_fit_all_iter6p1h4 | 27 | PASS | 3.876 | 0.03281 | 29.89 | 0.04995 | 0.003145 | 0.002118 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_ade.scaff-22_tofit_gen25ind40 | 85 | PASS | 6.086 | 0.09737 | 36.25 | 0.315 | 0.00336 | 0.02714 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_de.scaff-22_tofit_gen11ind20 | 85 | PASS | 6.229 | 0.09824 | 36.57 | 0.3076 | 0.003356 | 0.02741 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_pso.scaff-22_tofit_iter17p14 | 85 | PASS | 6.595 | 0.09653 | 34.27 | 0.319 | 0.003336 | 0.02767 | PASS |
| rulehub.published.mitra2019.18-mapk.fit_ss.scaff-22_tofit_iter28p2h5 | 85 | PASS | 6.14 | 0.1013 | 35.54 | 0.3133 | 0.003334 | 0.02732 | PASS |
| rulehub.published.mitra2019.18-mapk.scaff-22_ground | 85 | PASS | 4.414 | 0.0997 | 35.31 | 0.3143 | 0.002755 | 0.02421 | PASS |
| rulehub.published.mitra2019.19-raf-constraint.fit_ade.rafi_gen1ind9 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.19-raf-constraint.fit_de.rafi_gen3ind25 | 6 | PASS | 2.096 | 0.2832 | 33.15 | 0.1839 | 0.002497 | 0.001201 | PASS |
| rulehub.published.mitra2019.19-raf-constraint.fit_pso.rafi_iter1p15 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.19-raf-constraint.fit_ss.rafi_iter2p5h1 | 6 | PASS | 2.415 | 0.2865 | 31.51 | 0.1889 | 0.00171 | 0.001281 | PASS |
| rulehub.published.mitra2019.20-raf-constraint4.fit_ade.rafi_gen7ind22 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.20-raf-constraint4.fit_de.rafi_gen0ind36 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019.20-raf-constraint4.fit_pso.rafi_iter4p27 | 6 | PASS | 2.475 | 0.2952 | 32.86 | 0.09891 | 0.00252 | 0.00202 | PASS |
| rulehub.published.mitra2019.20-raf-constraint4.fit_ss.rafi_iter2p0h1 | 6 | PASS | 1.993 | 0.2943 | 30.89 | 0.1482 | 0.002544 | 0.001768 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_ade.jnkmodel_180724_bnf_gen22ind34 | 66 | PASS | 16.85 | 1.841 | 34.64 | 1.903 | 0.02258 | 0.03249 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_de.jnkmodel_180724_bnf_gen43ind6 | 66 | PASS | 16.44 | 1.315 | 33.67 | 1.581 | 0.02242 | 0.02553 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_pso.jnkmodel_180724_bnf_iter127p71 | 66 | PASS | 16.4 | 1.488 | 33.53 | 1.803 | 0.02271 | 0.02959 | PASS |
| rulehub.published.mitra2019.24-jnk.fit_ss.jnkmodel_180724_bnf_iter29p0h4 | 66 | PASS | 16.55 | 1.11 | 34.89 | 1.442 | 0.02211 | 0.0238 | PASS |
| rulehub.published.mitra2019.31-elephant.fit_ade.elephant_simplex_iter29_pt43-2 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_de.elephant_simplex_iter2_pt53-2 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_pso.elephant_simplex_init0 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019.31-elephant.fit_ss.elephant_simplex_init0 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.mitra2019likelihood.model_ground | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_mon1ccz1_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_rab5_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_rab7_ox | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mitra2019rab.rab_wt | 38 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.mukhopadhyay2013.mukhopadhyay_2013 | 53 | PASS | 1.384 | 0.02742 | 29.24 | 0.1027 | 0.00114 | 0.002683 | PASS |
| rulehub.published.ordyan2020.mcamkiicaspike.mcamkii_ca_spike | 375 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.published.pekalski2013.pekalski_2013 | 30 | PASS | 2.039 | 0.2451 | 33.94 | 2.13 | 0.004057 | 0.004765 | PASS |
| rulehub.published.pybionetgen.core.model.model | 23 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.pybionetgen.core.parabolaground.parabola_ground | 1 | PASS | 1.463 | 0.0009714 | 26.17 | 0.009745 | 0.001782 | 0.0003616 | PASS |
| rulehub.published.pybionetgen.core.polynomialground.polynomial_ground | 1 | PASS | 1.747 | 0.001923 | 27.97 | 0.01856 | 0.001292 | 0.0006294 | PASS |
| rulehub.published.pybionetgen.core.rafiground.rafi_ground | 6 | PASS | 2.295 | 0.2795 | 30.67 | 0.2195 | 0.002491 | 0.001134 | PASS |
| rulehub.published.pybionetgen.tests.errnofrees.errnofrees | 7 | PASS | 1.892 | 0.02506 | 27.17 | 0.03974 | 0.002132 | 0.001133 | PASS |
| rulehub.published.pybionetgen.tests.nofrees.no_frees | 1 | PASS | 1.724 | 0.001133 | 28.07 | 0.001376 | 0.001859 | 0.0005747 | PASS |
| rulehub.published.pybionetgen.tests.parabola_bngl_files_special_cases_model_check.parabola | 1 | PASS | 1.253 | 0.0004484 | 25.18 | 0.0005357 | 0.001827 | 0.0002271 | PASS |
| rulehub.published.pybionetgen.tests.simpleaddactions.simple_addactions | 7 | PASS | 2.061 | 0.02368 | 28.39 | 0.04085 | 0.001727 | 0.001531 | PASS |
| rulehub.published.pybionetgen.tests.simpleanswer.simple_answer | 7 | PASS | 1.681 | 0.01913 | 29.59 | 0.04537 | 0.002302 | 0.001034 | PASS |
| rulehub.published.pybionetgen.tests.simplegenonly.simple_genonly | 7 | PASS | 2.015 | 0.02431 | 27.84 | 0.06533 | 0.002816 | 0.001471 | PASS |
| rulehub.published.rulebasedegfrtutorial.rule_based_egfr_tutorial | 106 | PASS | 6.965 | 0.188 | 45.91 | 0.5552 | 0.004816 | 0.03002 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_best-fit | 75 | PASS | 13.55 | 0.255 | 47.67 | 1.89 | 0.005181 | 0.02639 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_epigen | 75 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.salazar-cavazos2019.190127_cho_egfr_sensitivity | 75 | PASS | 16.39 | 0.4039 | 47.57 | 2.513 | 0.005422 | 0.02552 | PASS |
| rulehub.published.salazar-cavazos2019.190127_cho_ha_egfr_l858r | 75 | PASS | 13.44 | 0.331 | 46.83 | 3.109 | 0.005213 | 0.02725 | PASS |
| rulehub.published.salazar-cavazos2019.190127_hela | 75 | PASS | 13.22 | 0.2531 | 46.46 | 1.461 | 0.005176 | 0.02461 | PASS |
| rulehub.published.salazar-cavazos2019.190127_hmec | 75 | PASS | 13.94 | 0.2761 | 46.33 | 1.42 | 0.00531 | 0.02491 | PASS |
| rulehub.published.salazar-cavazos2019.190127_mcf10a | 75 | PASS | 13.3 | 0.2665 | 47.63 | 1.431 | 0.005132 | 0.02532 | PASS |
| rulehub.published.vilar2002b.vilar_2002b | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.vilar2002c.vilar_2002c | 12 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.published.zhang2021.zhang_2021 | 150 | PASS | 6.955 | 1.222 | 47.25 | 2.262 | 0.04676 | 0.02704 | PASS |
| rulehub.tutorials.caoscillatefunc.caoscillate_func | 4 | PASS | 1.76 | 0.03741 | 33.45 | 0.06399 | 0.003413 | 0.003764 | PASS |
| rulehub.tutorials.caoscillatesat.caoscillate_sat | 4 | PASS | 1.728 | 0.03754 | 30.68 | 0.06816 | 0.003204 | 0.003847 | PASS |
| rulehub.tutorials.egfrnet.egfr_net | 356 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.egfrnetred.egfr_net_red | 40 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.energyexample1.energy_example1 | 11 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'PI', read once at load for 'vol_CP', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.example1.example1 | 14 | PASS | 0.5177 | 0.008856 | 28.29 | 0.01581 | 0.001065 | 0.001235 | PASS |
| rulehub.tutorials.general.quasiequilibrium.quasi_equilibrium | 3 | PASS | 0.2548 | 0.003378 | 27.44 | 0.02142 | 0.001122 | 0.0007554 | PASS |
| rulehub.tutorials.localfunc.localfunc | 7 | PASS | 1.528 | 0.002696 | 29.72 | 0.006214 | 0.001462 | 0.0007288 | PASS |
| rulehub.tutorials.motivatingexample.motivating_example | 78 | PASS | 6.427 | 0.4008 | 40.09 | 0.8211 | 0.003409 | 0.01633 | PASS |
| rulehub.tutorials.motivatingexamplecbngl.motivating_example_cbngl | 78 | PASS | 3.514 | 0.3314 | 39.13 | 0.7086 | 0.0034 | 0.01442 | PASS |
| rulehub.tutorials.mwc.mwc | 22 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.ab.ab | 3 | PASS | 0.2652 | 0.002744 | 25.18 | 0.01115 | 0.0008809 | 0.0006752 | PASS |
| rulehub.tutorials.nativetutorials.abc.abc | 3 | PASS | 0.2326 | 0.001991 | 26.44 | 0.008156 | 0.0006633 | 0.0006664 | PASS |
| rulehub.tutorials.nativetutorials.abcscan.abc_scan | 3 | PASS | 0.2518 | 0.003485 | 27.32 | 0.006952 | 0.0007488 | 0.0009085 | PASS |
| rulehub.tutorials.nativetutorials.abp.abp | 4 | PASS | 1.489 | 0.01196 | 27 | 0.03626 | 0.001734 | 0.001316 | PASS |
| rulehub.tutorials.nativetutorials.abpapprox.abp_approx | 3 | PASS | 1.717 | 0.01007 | 31.02 | 0.0292 | 0.002448 | 0.0005988 | PASS |
| rulehub.tutorials.nativetutorials.bab.bab | 4 | PASS | 0.2666 | 0.003746 | 25.24 | 0.01431 | 0.0007439 | 0.0008051 | PASS |
| rulehub.tutorials.nativetutorials.babcoop.bab_coop | 4 | PASS | 1.576 | 0.004349 | 29 | 0.01743 | 0.001727 | 0.0008326 | PASS |
| rulehub.tutorials.nativetutorials.babscan.bab_scan | 4 | PASS | 0.271 | 0.003774 | 25.07 | 0.006554 | 0.0007501 | 0.0008053 | PASS |
| rulehub.tutorials.nativetutorials.birthdeath.birth-death | 1 | PASS | 0.2429 | 0.001821 | 27.21 | 0.009472 | 0.0008199 | 0.0006128 | PASS |
| rulehub.tutorials.nativetutorials.complexdegradation.complexdegradation | 6 | PASS | 0.2818 | 0.004686 | 21.02 | 0.01246 | 0.001011 | 0.001073 | PASS |
| rulehub.tutorials.nativetutorials.egfrsimple.egfr_simple | 22 | PASS | 3.02 | 0.02028 | 28.12 | 0.0243 | 0.002131 | 0.001881 | PASS |
| rulehub.tutorials.nativetutorials.fceriji.fceri_ji | 354 | PASS | 36.71 | 1.373 | 296.5 | 9.051 | 16.87 | 0.2914 | PASS |
| rulehub.tutorials.nativetutorials.fceriviz.fceri_viz | 257 | PASS | 28.15 | 1.406 | 230.3 | 5.146 | 12.23 | 0.1937 | PASS |
| rulehub.tutorials.nativetutorials.gk.gk | 2 | PASS | 1.583 | 0.004118 | 28.62 | 0.01326 | 0.002319 | 0.0009066 | PASS |
| rulehub.tutorials.nativetutorials.lisman.lisman | 4 | PASS | 1.395 | 0.004339 | 26.11 | 0.01707 | 0.001112 | 0.0009674 | PASS |
| rulehub.tutorials.nativetutorials.lismanbifurcate.lisman_bifurcate | 4 | PASS | 0.2564 | 0.003858 | 26.8 | 0.005948 | 0.0007198 | 0.0008959 | PASS |
| rulehub.tutorials.nativetutorials.lr.lr | 3 | PASS | 1.546 | 0.01279 | 26.63 | 0.02395 | 0.001845 | 0.0006234 | PASS |
| rulehub.tutorials.nativetutorials.lrcomp.lr_comp | 3 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Vcell', read once at load for 'Vec', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.lrr.lrr | 4 | PASS | 1.583 | 0.01282 | 26.97 | 0.02595 | 0.002012 | 0.0006582 | PASS |
| rulehub.tutorials.nativetutorials.lrrcomp.lrr_comp | 4 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Vcell', read once at load for 'Vec', which is rea) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulehub.tutorials.nativetutorials.lv.lv | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.lvcomp.lv_comp | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.organelletransport.organelle_transport | 11 | PASS | 1.479 | 0.01002 | 26.32 | 0.08838 | 0.001515 | 0.001225 | PASS |
| rulehub.tutorials.nativetutorials.organelletransportstruct.organelle_transport_struct | 11 | PASS | 1.723 | 0.01018 | 27.32 | 0.08788 | 0.001511 | 0.001235 | PASS |
| rulehub.tutorials.nativetutorials.sir.sir | 3 | PASS | 1.629 | 0.008104 | 29.99 | 0.01236 | 0.001661 | 0.001003 | PASS |
| rulehub.tutorials.nativetutorials.toggle.toggle | 2 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| rulehub.tutorials.nativetutorials.visualize.visualize | 15 | PASS | 0.4806 | 0.0205 | 22.52 | 0.04164 | 0.0009529 | 0.002559 | PASS |
| rulehub.tutorials.nfkb.nfkb | 22 | PASS |  |  |  |  | 0.01614 | 0.005782 | PASS |
| rulehub.tutorials.nfkbillustratingprotocols.nfkb_illustrating_protocols | 22 | PASS |  |  |  |  | 0.01164 | 0.005868 | PASS |
| rulehub.tutorials.simplesystem.simple_system | 4 | PASS | 0.2829 | 0.003346 | 25.35 | 0.007137 | 0.0007938 | 0.0008105 | PASS |
| rulehub.tutorials.testangsynthesissimple.test_ang_synthesis_simple | 5 | PASS | 0.2884 | 0.001069 | 32.96 | 0.004578 | 0.0008798 | 0.0005154 | PASS |
| rulehub.tutorials.testmratio.test_mratio | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| rulehub.tutorials.testsat.test_sat | 3 | PASS | 1.439 | 0.002862 | 32.73 | 0.006213 | 0.002287 | 0.0009793 | PASS |
| rulehub.tutorials.testsynthesiscbnglsimple.test_synthesis_cbngl_simple | 6 | PASS | 0.2424 | 0.001273 | 30.09 | 0.005549 | 0.0006843 | 0.000611 | PASS |
| rulehub.tutorials.testsynthesiscomplexsourcecbngl.test_synthesis_complex_source_cbngl | 8 | PASS | 0.2659 | 0.0009178 | 29.61 | 0.004402 | 0.0007635 | 0.0004205 | PASS |
| rulehub.tutorials.univsynth.univ_synth | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'volEC', read once at load for the volume factor B) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| rulemonkey.tests.cpp.negative_rate_clamp_model | 2 | PASS | 1.497 | 0.002373 | 28.73 | 0.006508 | 0.001886 | 0.0009221 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v29 | 1 | PASS | 0.2267 | 0.002677 | 27.47 | 0.006384 | 0.0007416 | 0.000992 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v30 | 2 | PASS | 0.236 | 0.002634 | 31.55 | 0.006874 | 0.0007789 | 0.001026 | PASS |
| rulemonkey.tests.models.nfsim_basicmodels.v32 | 3 | PASS | 0.2512 | 0.002236 | 30.29 | 0.006127 | 0.0006943 | 0.0008948 | PASS |

Structure not shown on 22 of 585 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

