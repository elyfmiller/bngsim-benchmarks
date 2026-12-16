## amici-sens-sbml: BNGsim vs AMICI: ODE and forward sensitivities on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 125, DIFF 31, EXCEPTION 11, PASS 718, REFERENCE_FAILED 65, TIMEOUT 1, UNSUPPORTED 41.
DIFF attributions by the sweep's checks: attributed: amici 14, attributed: bngsim 13, attributed: both 1, unattributed 3.
Timed where both agreed: 713 models.
- other/bngsim warm solve, geometric mean 4.2 (95% CI 3.95-4.46; 713 models)
- other/bngsim pre-simulation, geometric mean 10.1 (95% CI 9.66-10.5; 712 models; 1 left out, whose compile came from a stored build, measured where it was built)
- other_ode/bngsim_ode warm solve, geometric mean 11.9 (95% CI 11.2-12.8; 713 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| biomd0000000001 | 12 | PASS | 2.043 | 0.03969 | 28.97 | 0.492 | 0.3881 | 0.002248 | PASS |
| biomd0000000002 | 13 | PASS | 0.618 | 0.03163 | 21.76 | 0.4019 | 0.4005 | 0.00109 | PASS |
| biomd0000000003 | 3 | PASS | 1.677 | 0.01229 | 24.36 | 0.05742 | 0.2982 | 0.001004 | PASS |
| biomd0000000004 | 5 | PASS | 1.587 | 0.01305 | 22.87 | 0.08273 | 0.2951 | 0.00107 | PASS |
| biomd0000000005 | 9 | PASS | 1.561 | 0.03489 | 26.97 | 0.1136 | 0.2853 | 0.003002 | PASS |
| biomd0000000006 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000007 | 22 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000008 | 5 | PASS | 1.838 | 0.01796 | 21.57 | 0.1168 | 0.3199 | 0.0009539 | PASS |
| biomd0000000009 | 26 | PASS | 1.508 | 0.05725 | 23.4 | 0.5681 | 0.377 | 0.001627 | PASS |
| biomd0000000010 | 8 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000011 | 22 | PASS | 2.511 | 0.04329 | 21.32 | 0.5495 | 0.4209 | 0.001314 | PASS |
| biomd0000000012 | 6 | PASS | 2.866 | 0.01717 | 23.69 | 0.06207 | 0.353 | 0.001217 | PASS |
| biomd0000000013 | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000014 | 86 | PASS | 11.28 | 2.189 | 29.04 | 15.75 | 2.237 | 0.005579 | PASS |
| biomd0000000015 | 18 | PASS | 6.193 | 1.814 | 26.99 | 1.858 | 0.6283 | 0.004712 | PASS |
| biomd0000000016 | 7 | PASS | 2.289 | 0.02448 | 25.14 | 0.117 | 0.3272 | 0.001153 | PASS |
| biomd0000000017 | 19 | PASS | 6.137 | 0.4114 | 31.69 | 1.287 | 0.5969 | 0.002886 | PASS |
| biomd0000000018 | 33 | PASS | 5.293 | 0.56 | 32.87 | 3.165 | 0.7339 | 0.002449 | PASS |
| biomd0000000019 | 100 | PASS | 9.339 | 2.971 | 46.49 | 11.09 | 1.675 | 0.02214 | PASS |
| biomd0000000020 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000021 | 10 | PASS | 2.853 | 0.1051 | 21.89 | 0.4456 | 0.2795 | 0.001841 | PASS |
| biomd0000000022 | 13 | PASS | 3.974 | 0.2517 | 27.97 | 0.7186 | 0.3682 | 0.002091 | PASS |
| biomd0000000023 | 13 | PASS | 4.262 | 0.09487 | 33.36 | 0.6128 | 0.4189 | 0.001518 | PASS |
| biomd0000000026 | 11 | PASS | 1.55 | 0.01846 | 23.99 | 0.1823 | 0.2808 | 0.001146 | PASS |
| biomd0000000027 | 5 | PASS | 2.656 | 0.007278 | 26.48 | 0.05588 | 0.4401 | 0.0007512 | PASS |
| biomd0000000028 | 16 | PASS | 0.6651 | 0.04945 | 22.13 | 0.4044 | 0.3971 | 0.001596 | PASS |
| biomd0000000029 | 6 | PASS | 2.846 | 0.01682 | 26.52 | 0.09949 | 0.2804 | 0.0007873 | PASS |
| biomd0000000030 | 18 | PASS | 0.7351 | 0.05981 | 21.43 | 0.5285 | 0.4711 | 0.001698 | PASS |
| biomd0000000031 | 6 | PASS | 1.923 | 0.007537 | 28.22 | 0.06279 | 0.3289 | 0.0007775 | PASS |
| biomd0000000032 | 37 | PASS | 1.879 | 0.5322 | 25.71 | 2.138 | 0.3775 | 0.008361 | PASS |
| biomd0000000033 | 32 | PASS | 3.281 | 0.283 | 27.37 | 1.637 | 0.3793 | 0.004748 | PASS |
| biomd0000000035 | 10 | PASS | 2.03 | 0.05143 | 25.92 | 0.2193 | 0.3196 | 0.002519 | PASS |
| biomd0000000036 | 3 | PASS | 1.838 | 0.01745 | 26.62 | 0.05267 | 0.3447 | 0.001171 | PASS |
| biomd0000000037 | 12 | PASS | 1.741 | 0.01562 | 26.42 | 0.1444 | 0.312 | 0.001182 | PASS |
| biomd0000000038 | 17 | PASS | 1.352 | 0.04953 | 24.71 | 0.3191 | 0.3224 | 0.002126 | PASS |
| biomd0000000039 | 5 | PASS | 1.918 | 0.03207 | 21.51 | 0.1185 | 0.3329 | 0.001746 | PASS |
| biomd0000000040 | 5 | REFERENCE_FAILED (amici: SBMLException: StoichiometryMath is currently not supported for species references.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000041 | 10 | PASS | 2.786 | 0.06726 | 22.7 | 0.2732 | 0.2938 | 0.001913 | PASS |
| biomd0000000042 | 15 | PASS | 2.299 | 1.118 | 20.13 | 1.466 | 0.2754 | 0.0154 | PASS |
| biomd0000000043 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000044 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000045 | 4 | PASS | 1.736 | 0.01404 | 21.47 | 0.08327 | 0.319 | 0.001084 | PASS |
| biomd0000000046 | 16 | PASS | 1.497 | 0.0147 | 28.03 | 0.2212 | 0.3449 | 0.0008959 | PASS |
| biomd0000000047 | 2 | PASS | 2.089 | 0.01249 | 27.05 | 0.0606 | 0.4038 | 0.0009826 | PASS |
| biomd0000000048 | 23 | PASS | 1.946 | 0.1206 | 22.11 | 1.043 | 0.4486 | 0.002133 | PASS |
| biomd0000000049 | 99 | PASS | 5.32 | 2.459 | 27.61 | 19.03 | 1.519 | 0.00444 | PASS |
| biomd0000000050 | 14 | PASS | 1.895 | 0.01383 | 21.87 | 0.1934 | 0.2664 | 0.000905 | PASS |
| biomd0000000051 | 18 | PASS | 8.931 | 3.426 | 29.9 | 2.505 | 1.1 | 0.005451 | PASS |
| biomd0000000052 | 11 | PASS | 1.822 | 0.008244 | 21.65 | 0.1186 | 0.2799 | 0.000827 | PASS |
| biomd0000000053 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000054 | 3 | PASS | 2.428 | 0.0184 | 24.41 | 0.04152 | 0.4246 | 0.001161 | PASS |
| biomd0000000055 | 13 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000056 | 54 | PASS | 14.68 | 1.958 | 44.99 | 4.692 | 1.735 | 0.009764 | PASS |
| biomd0000000057 | 6 | PASS | 2.256 | 0.03028 | 22.59 | 0.1773 | 0.3534 | 0.001283 | PASS |
| biomd0000000058 | 4 | PASS | 2.946 | 0.03802 | 23 | 0.1581 | 0.2714 | 0.001409 | PASS |
| biomd0000000059 | 6 | PASS | 9.593 | 0.2119 | 25.17 | 0.432 | 0.93 | 0.001814 | PASS |
| biomd0000000060 | 4 | PASS | 1.681 | 0.01311 | 23.54 | 0.05584 | 0.2921 | 0.001224 | PASS |
| biomd0000000061 | 25 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000062 | 4 | PASS | 2.09 | 0.01528 | 23.56 | 0.04996 | 0.3353 | 0.001006 | PASS |
| biomd0000000063 | 9 | PASS | 11.29 | 0.907 | 52.79 | 0.5274 | 0.9857 | 0.003233 | PASS |
| biomd0000000064 | 26 | PASS | 12.33 | 1.243 | 34.84 | 2.323 | 1.672 | 0.007052 | PASS |
| biomd0000000065 | 9 | PASS | 2.593 | 0.03407 | 26.08 | 0.2038 | 0.4091 | 0.001223 | PASS |
| biomd0000000066 | 11 | PASS | 5.099 | 0.2708 | 23.86 | 0.507 | 0.448 | 0.001687 | PASS |
| biomd0000000067 | 8 | PASS | 2.314 | 0.04956 | 26.66 | 0.1883 | 0.3596 | 0.001692 | PASS |
| biomd0000000068 | 9 | PASS | 2.1 | 0.007809 | 30.24 | 0.06016 | 0.3316 | 0.0008244 | PASS |
| biomd0000000069 | 10 | PASS | 2.014 | 0.01411 | 22.36 | 0.1485 | 0.3389 | 0.0008934 | PASS |
| biomd0000000070 | 45 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000071 | 27 | PASS | 14.68 | 0.7059 | 35.32 | 1.214 | 2.833 | 0.002802 | PASS |
| biomd0000000072 | 7 | PASS | 0.3486 | 0.01452 | 19.7 | 0.08471 | 0.2242 | 0.001845 | PASS |
| biomd0000000073 | 16 | PASS | 3.519 | 0.3409 | 22.26 | 1.163 | 0.4081 | 0.002584 | PASS |
| biomd0000000074 | 19 | PASS | 4.434 | 0.3671 | 24.17 | 1.568 | 0.4562 | 0.002344 | PASS |
| biomd0000000075 | 13 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000076 | 3 | PASS | 2.3 | 0.00963 | 27.52 | 0.06903 | 0.3113 | 0.0008112 | PASS |
| biomd0000000077 | 8 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000078 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000079 | 3 | PASS | 1.956 | 0.01406 | 22.08 | 0.05875 | 0.2807 | 0.001043 | PASS |
| biomd0000000080 | 10 | PASS | 0.4218 | 0.005368 | 24.08 | 0.09659 | 0.3878 | 0.0006473 | PASS |
| biomd0000000081 | 23 | PASS | 3.136 | 0.1254 | 29.37 | 0.5924 | 0.3827 | 0.005653 | PASS |
| biomd0000000082 | 10 | PASS | 0.3892 | 0.005851 | 23.69 | 0.098 | 0.3138 | 0.0006035 | PASS |
| biomd0000000083 | 19 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000084 | 8 | PASS | 2.078 | 0.02002 | 22.94 | 0.1439 | 0.329 | 0.001115 | PASS |
| biomd0000000085 | 17 | PASS | 1.953 | 0.02788 | 21.83 | 0.5085 | 0.4061 | 0.001016 | PASS |
| biomd0000000086 | 17 | PASS | 2.281 | 0.04191 | 22.41 | 0.7161 | 0.4918 | 0.001154 | PASS |
| biomd0000000087 | 55 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'G2MRecoveryCompleted) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000088 | 105 | PASS | 5.479 | 3.235 | 38.33 | 18.29 | 1.264 | 0.01185 | PASS |
| biomd0000000089 | 16 | PASS | 4.778 | 0.5724 | 23.48 | 1.154 | 0.4224 | 0.00363 | PASS |
| biomd0000000090 | 26 | PASS | 2.785 | 0.1854 | 27.41 | 0.5339 | 0.334 | 0.002322 | PASS |
| biomd0000000091 | 16 | PASS | 2.665 | 0.05069 | 27.7 | 0.3642 | 0.3648 | 0.00198 | PASS |
| biomd0000000092 | 4 | PASS | 0.3339 | 0.002013 | 22.76 | 0.02626 | 0.3124 | 0.00057 | PASS |
| biomd0000000093 | 34 | PASS | 3.097 | 0.2058 | 27.56 | 2.05 | 0.4905 | 0.002314 | PASS |
| biomd0000000094 | 34 | PASS | 3.548 | 0.2101 | 27.38 | 1.986 | 0.4742 | 0.002368 | PASS |
| biomd0000000095 | 19 | PASS | 4.326 | 0.8126 | 28.12 | 1.614 | 0.4795 | 0.00473 | PASS |
| biomd0000000096 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000002' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000097 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000002' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000098 | 2 | PASS | 2.564 | 0.2335 | 21.8 | 0.1533 | 0.2971 | 0.003613 | PASS |
| biomd0000000099 | 7 | PASS | 0.401 | 0.01619 | 21.19 | 0.1055 | 0.279 | 0.001031 | PASS |
| biomd0000000100 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000101 | 6 | PASS | 1.567 | 0.006379 | 25.36 | 0.05735 | 0.3332 | 0.00151 | PASS |
| biomd0000000102 | 13 | PASS | 1.826 | 0.04245 | 23.98 | 0.4854 | 0.3694 | 0.001124 | PASS |
| biomd0000000103 | 17 | PASS | 2.288 | 0.06181 | 19.8 | 0.7619 | 0.3293 | 0.00133 | PASS |
| biomd0000000104 | 6 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000105 | 39 | PASS | 5.082 | 0.04571 | 27.42 | 0.5438 | 0.7303 | 0.001707 | PASS |
| biomd0000000106 | 25 | PASS | 3.727 | 0.2923 | 30.88 | 1.34 | 0.5201 | 0.003769 | PASS |
| biomd0000000107 | 14 | PASS | 2.811 | 0.0692 | 23.43 | 0.2821 | 0.2972 | 0.001865 | PASS |
| biomd0000000108 | 9 | PASS | 2.157 | 0.009854 | 28.73 | 0.1467 | 0.4741 | 0.0007363 | PASS |
| biomd0000000109 | 57 | PASS | 3.772 | 0.2807 | 29.38 | 2.345 | 0.8121 | 0.004749 | PASS |
| biomd0000000110 | 15 | PASS | 1.889 | 0.09909 | 25.09 | 0.3995 | 0.4132 | 0.002103 | PASS |
| biomd0000000111 | 10 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000112 | 10 | PASS | 1.762 | 0.01839 | 22.04 | 0.1409 | 0.3472 | 0.001262 | PASS |
| biomd0000000113 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000114 | 2 | PASS | 1.953 | 0.01828 | 22.98 | 0.04811 | 0.2772 | 0.001385 | PASS |
| biomd0000000115 | 2 | PASS | 2.023 | 0.0209 | 22.09 | 0.03933 | 0.314 | 0.001327 | PASS |
| biomd0000000116 | 6 | PASS | 2.043 | 0.01942 | 20.77 | 0.1242 | 0.3255 | 0.0007238 | PASS |
| biomd0000000117 | 2 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000118 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000119 | 1 | PASS | 3.547 | 0.124 | 26.23 | 0.418 | 0.3339 | 0.001622 | PASS |
| biomd0000000120 | 5 | PASS | 1.671 | 0.006819 | 24.54 | 0.0549 | 0.2562 | 0.001771 | PASS |
| biomd0000000121 | 6 | PASS | 2.189 | 0.01187 | 25.39 | 0.03228 | 0.3787 | 0.002187 | PASS |
| biomd0000000122 | 14 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000123 | 14 | PASS | 2.489 | 0.02866 | 23.74 | 0.2789 | 0.4379 | 0.001116 | PASS |
| biomd0000000124 | 2 | PASS | 2.989 | 0.04341 | 28.59 | 0.2134 | 0.3285 | 0.001916 | PASS |
| biomd0000000125 | 5 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000126 | 9 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['IF'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000127 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000128 | 3 | PASS | 2.544 | 0.02915 | 30.86 | 0.2563 | 0.427 | 0.001932 | PASS |
| biomd0000000129 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000130 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000131 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000132 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000133 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000134 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000135 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000136 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000137 | 21 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000138 | 1 | PASS | 2.359 | 0.01958 | 24.72 | 0.1086 | 0.348 | 0.0008325 | PASS |
| biomd0000000139 | 24 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000140 | 24 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000141 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000142 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000143 | 20 | PASS | 2.306 | 0.07767 | 21.99 | 0.4724 | 0.4231 | 0.002532 | PASS |
| biomd0000000144 | 18 | PASS | 4.044 | 0.1746 | 32.37 | 0.6331 | 0.4777 | 0.004626 | PASS |
| biomd0000000145 | 7 | PASS | 2.59 | 0.07816 | 21 | 0.1458 | 0.2633 | 0.001631 | PASS |
| biomd0000000146 | 36 | PASS | 3.826 | 0.4058 | 28.84 | 2.182 | 0.5161 | 0.004247 | PASS |
| biomd0000000147 | 24 | PASS | 2.116 | 0.1101 | 21.43 | 1.419 | 0.5162 | 0.001561 | PASS |
| biomd0000000148 | 7 | PASS | 2.741 | 0.02167 | 34.56 | 0.07377 | 0.2153 | 0.003301 | PASS |
| biomd0000000149 | 28 | PASS | 3.119 | 0.1829 | 26.69 | 1.448 | 0.3629 | 0.003407 | PASS |
| biomd0000000150 | 4 | PASS | 1.543 | 0.002466 | 21.99 | 0.02706 | 0.2712 | 0.0006492 | PASS |
| biomd0000000151 | 68 | PASS | 2.773 | 0.555 | 26.15 | 5.564 | 0.653 | 0.002464 | PASS |
| biomd0000000152 | 64 | PASS | 3.147 | 0.5037 | 122.4 | 6.015 | 0.6895 | 0.006964 | PASS |
| biomd0000000153 | 75 | PASS | 3.465 | 0.749 | 164 | 8.947 | 0.8826 | 0.007275 | PASS |
| biomd0000000154 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000155 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000156 | 3 | PASS | 1.359 | 0.005441 | 21.72 | 0.03345 | 0.3163 | 0.0008817 | PASS |
| biomd0000000157 | 3 | PASS | 1.381 | 0.01219 | 21.69 | 0.04817 | 0.275 | 0.001631 | PASS |
| biomd0000000158 | 3 | PASS | 1.651 | 0.0137 | 25.56 | 0.06673 | 0.2746 | 0.002367 | PASS |
| biomd0000000159 | 3 | PASS | 1.656 | 0.004105 | 22.28 | 0.03174 | 0.3163 | 0.0007623 | PASS |
| biomd0000000160 | 25 | PASS | 2.553 | 0.2308 | 29.03 | 1.098 | 0.3246 | 0.002628 | PASS |
| biomd0000000161 | 46 | UNSUPPORTED (bngsim: SensitivityRefusedForParametersError: Forward sensitivity: at t=0.000181789 the state is held within a few ulp of the su) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000162 | 32 | PASS | 8.863 | 2.134 | 124.3 | 6.476 | 1.219 | 0.009974 | PASS |
| biomd0000000163 | 16 | PASS | 1.969 | 0.03234 | 19.88 | 0.2597 | 0.3861 | 0.001531 | PASS |
| biomd0000000164 | 26 | PASS | 3.593 | 0.1674 | 28.88 | 1.016 | 0.4813 | 0.004264 | PASS |
| biomd0000000165 | 37 | PASS | 3.297 | 0.1883 | 40.61 | 1.666 | 0.4644 | 0.004301 | PASS |
| biomd0000000166 | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000167 | 9 | PASS | 1.96 | 0.01234 | 26.67 | 0.1118 | 0.4202 | 0.001477 | PASS |
| biomd0000000168 | 7 | PASS | 1.762 | 0.01706 | 21 | 0.1071 | 0.3185 | 0.0009226 | PASS |
| biomd0000000169 | 11 | PASS | 2.639 | 0.04382 | 21.08 | 0.3196 | 0.2763 | 0.001416 | PASS |
| biomd0000000170 | 7 | PASS | 2.236 | 0.05286 | 21.63 | 0.1734 | 0.3313 | 0.001282 | PASS |
| biomd0000000171 | 12 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000172 | 25 | PASS | 6.683 | 0.9296 | 36.34 | 2.461 | 0.666 | 0.004806 | PASS |
| biomd0000000173 | 26 | PASS | 2.648 | 0.02108 | 26.62 | 0.2799 | 0.5339 | 0.001971 | PASS |
| biomd0000000174 | 4 | PASS | 2.513 | 0.02002 | 23.72 | 0.08477 | 0.3547 | 0.0009496 | PASS |
| biomd0000000175 | 120 | PASS | 10.56 | 4.321 | 26.05 | 22.97 | 3.114 | 0.01225 | PASS |
| biomd0000000176 | 25 | PASS | 6.764 | 0.5331 | 35.01 | 2.479 | 0.6793 | 0.002285 | PASS |
| biomd0000000177 | 28 | PASS | 6.935 | 0.7023 | 35 | 2.664 | 0.7256 | 0.004569 | PASS |
| biomd0000000178 | 6 | PASS | 1.311 | 0.002752 | 21.82 | 0.03025 | 0.3302 | 0.0007244 | PASS |
| biomd0000000179 | 7 | PASS | 2.544 | 0.03072 | 25.4 | 0.1189 | 0.3401 | 0.001871 | PASS |
| biomd0000000180 | 8 | PASS | 2.844 | 0.04748 | 26.4 | 0.1487 | 0.4572 | 0.002288 | PASS |
| biomd0000000181 | 6 | PASS | 3.06 | 0.06062 | 23.36 | 0.1644 | 0.2677 | 0.00118 | PASS |
| biomd0000000182 | 37 | PASS | 4.756 | 0.2467 | 27.73 | 1.669 | 0.6299 | 0.003246 | PASS |
| biomd0000000183 | 67 | PASS | 11.62 | 0.2598 | 31.49 | 1.154 | 3.391 | 0.007568 | PASS |
| biomd0000000184 | 3 | PASS | 2.991 | 0.09188 | 21.74 | 0.07515 | 0.2298 | 0.001588 | PASS |
| biomd0000000185 | 8 | PASS | 2.682 | 0.04304 | 22.72 | 0.1499 | 0.3809 | 0.001684 | PASS |
| biomd0000000186 | 11 | PASS | 1.959 | 0.01402 | 28.95 | 0.1588 | 0.3525 | 0.001593 | PASS |
| biomd0000000187 | 11 | PASS | 1.743 | 0.01406 | 26.69 | 0.1573 | 0.3443 | 0.00162 | PASS |
| biomd0000000188 | 20 | PASS | 2.185 | 0.02228 | 27.17 | 0.326 | 0.3377 | 0.001905 | PASS |
| biomd0000000189 | 18 | PASS | 1.75 | 0.0159 | 24.12 | 0.2235 | 0.3132 | 0.001832 | PASS |
| biomd0000000190 | 11 | PASS | 3.17 | 0.1201 | 32.44 | 0.6723 | 0.4028 | 0.001841 | PASS |
| biomd0000000191 | 3 | PASS | 2.598 | 0.01362 | 29.3 | 0.07374 | 0.3475 | 0.000864 | PASS |
| biomd0000000192 | 13 | PASS | 1.95 | 0.02759 | 26.63 | 0.1952 | 0.3488 | 0.001485 | PASS |
| biomd0000000193 | 8 | PASS | 1.422 | 0.007518 | 22.27 | 0.08419 | 0.2963 | 0.001401 | PASS |
| biomd0000000194 | 5 | PASS | 1.465 | 0.003768 | 23.37 | 0.03392 | 0.2559 | 0.001201 | PASS |
| biomd0000000195 | 11 | PASS | 6.523 | 0.1975 | 38.75 | 0.363 | 0.7754 | 0.003509 | PASS |
| biomd0000000197 | 7 | PASS | 1.719 | 0.00987 | 21.33 | 0.07125 | 0.3332 | 0.0009391 | PASS |
| biomd0000000198 | 12 | PASS | 1.553 | 0.01839 | 27.3 | 0.1301 | 0.3131 | 0.001473 | PASS |
| biomd0000000199 | 15 | PASS | 1.799 | 0.0166 | 26.26 | 0.1415 | 0.2986 | 0.001357 | PASS |
| biomd0000000200 | 22 | PASS | 2.242 | 0.09179 | 26.76 | 0.8786 | 0.5089 | 0.001542 | PASS |
| biomd0000000201 | 26 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 2 state species (e.g. ['Nan', 'MAx'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000202 | 9 | PASS | 3.269 | 0.134 | 25.08 | 0.3538 | 0.3363 | 0.001834 | PASS |
| biomd0000000203 | 12 | PASS | 2.541 | 0.03354 | 27.59 | 0.3416 | 0.4021 | 0.001111 | PASS |
| biomd0000000204 | 12 | PASS | 2.234 | 0.03344 | 27.78 | 0.3366 | 0.2258 | 0.001114 | PASS |
| biomd0000000205 | 194 | PASS | 3.705 | 8.319 | 27.77 | 49.76 | 2.128 | 0.01187 | PASS |
| biomd0000000206 | 9 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000207 | 6 | PASS | 2.524 | 0.02459 | 26.27 | 0.1732 | 0.4096 | 0.0009945 | PASS |
| biomd0000000208 | 6 | PASS | 2.046 | 0.01355 | 26.01 | 0.1072 | 0.2855 | 0.001551 | PASS |
| biomd0000000209 | 20 | PASS | 2.921 | 0.07153 | 28.69 | 0.8218 | 0.3076 | 0.001349 | PASS |
| biomd0000000210 | 18 | PASS | 3.23 | 0.04183 | 28.94 | 0.488 | 0.4909 | 0.001207 | PASS |
| biomd0000000211 | 27 | PASS | 4.838 | 1.053 | 32.14 | 2.572 | 0.601 | 0.006052 | PASS |
| biomd0000000212 | 31 | PASS | 4.364 | 0.2651 | 30.1 | 1.499 | 0.549 | 0.002351 | PASS |
| biomd0000000213 | 14 | PASS | 2.811 | 0.07617 | 25.54 | 0.4707 | 0.2737 | 0.001361 | PASS |
| biomd0000000214 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000215 | 7 | PASS | 2.19 | 0.01816 | 23.68 | 0.1306 | 0.3802 | 0.001017 | PASS |
| biomd0000000216 | 6 | PASS | 2.896 | 0.01842 | 21.8 | 0.084 | 0.4736 | 0.001019 | PASS |
| biomd0000000217 | 22 | PASS | 13.9 | 1.876 | 64.12 | 2.414 | 1.367 | 0.003568 | PASS |
| biomd0000000218 | 13 | PASS | 4.263 | 0.2175 | 32.33 | 0.9199 | 0.433 | 0.002265 | PASS |
| biomd0000000219 | 13 | PASS | 4.277 | 0.2804 | 28.77 | 0.9043 | 0.4783 | 0.002507 | PASS |
| biomd0000000220 | 58 | PASS | 2.854 | 0.2136 | 24.34 | 3.29 | 0.4909 | 0.001911 | PASS |
| biomd0000000221 | 12 | PASS | 3.578 | 0.1576 | 28.27 | 0.6255 | 0.3629 | 0.002192 | PASS |
| biomd0000000222 | 12 | PASS | 3.45 | 0.1589 | 28.26 | 0.623 | 0.3535 | 0.002136 | PASS |
| biomd0000000223 | 86 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['Null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000224 | 4 | PASS | 1.81 | 0.01262 | 21.79 | 0.06652 | 0.3435 | 0.001043 | PASS |
| biomd0000000225 | 5 | PASS | 3.5 | 0.0692 | 30.05 | 0.08621 | 0.314 | 0.001236 | PASS |
| biomd0000000226 | 24 | PASS | 2.24 | 0.02749 | 26.75 | 0.4969 | 0.392 | 0.001027 | PASS |
| biomd0000000227 | 60 | PASS | 3.933 | 0.3268 | 28.57 | 3.969 | 0.5267 | 0.003434 | PASS |
| biomd0000000228 | 9 | PASS | 2.656 | 0.03662 | 23.18 | 0.3453 | 0.423 | 0.001035 | PASS |
| biomd0000000229 | 7 | PASS | 1.515 | 0.01458 | 21.63 | 0.1039 | 0.2775 | 0.0008541 | PASS |
| biomd0000000230 | 26 | PASS | 3.293 | 0.09134 | 29.82 | 1.402 | 0.3911 | 0.001436 | PASS |
| biomd0000000231 | 6 | PASS | 1.914 | 0.0063 | 27.26 | 0.06292 | 0.3314 | 0.0007933 | PASS |
| biomd0000000232 | 14 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000233 | 4 | PASS | 1.402 | 0.004287 | 26.52 | 0.0284 | 0.276 | 0.0009297 | PASS |
| biomd0000000234 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000235 | 622 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000236 | 7 | PASS | 3.558 | 0.09978 | 29.68 | 0.12 | 0.3346 | 0.001178 | PASS |
| biomd0000000237 | 26 | PASS | 2.885 | 0.1283 | 31.62 | 0.9379 | 0.5596 | 0.004001 | PASS |
| biomd0000000238 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000239 | 59 | PASS | 16.15 | 4.068 | 36.77 | 17.41 | 2.462 | 0.0047 | PASS |
| biomd0000000240 | 6 | PASS | 2.093 | 0.01155 | 24.84 | 0.1144 | 0.3318 | 0.0007891 | PASS |
| biomd0000000241 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000242 | 6 | PASS | 2.244 | 0.02191 | 22.81 | 0.1533 | 0.3561 | 0.0009686 | PASS |
| biomd0000000243 | 23 | PASS | 0.6147 | 0.04121 | 20.74 | 0.3686 | 0.3866 | 0.002018 | PASS |
| biomd0000000244 | 47 | PASS | 21.98 | 6.425 | 52.37 | 7.84 | 2.319 | 0.00916 | PASS |
| biomd0000000245 | 11 | PASS | 3.643 | 0.07611 | 31.17 | 0.4018 | 0.4159 | 0.001555 | PASS |
| biomd0000000246 | 29 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000247 | 31 | PASS | 19.4 | 3.216 | 84.99 | 4.399 | 1.968 | 0.01059 | PASS |
| biomd0000000248 | 9 | PASS | 5.176 | 0.2305 | 33.52 | 0.4357 | 0.5094 | 0.003314 | PASS |
| biomd0000000249 | 9 | PASS | 2.246 | 0.03937 | 25.71 | 0.141 | 0.4158 | 0.002915 | PASS |
| biomd0000000250 | 49 | PASS | 5.088 | 1.459 | 30.56 | 5.832 | 0.7956 | 0.003276 | PASS |
| biomd0000000251 | 10 | PASS | 2.448 | 0.04049 | 21.44 | 0.1821 | 0.3416 | 0.001415 | PASS |
| biomd0000000252 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000253 | 6 | PASS | 2.942 | 0.03115 | 27 | 0.1112 | 0.392 | 0.00121 | PASS |
| biomd0000000254 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000255 | 504 | PASS | 30.16 | 4.881 | 806.8 | 54.41 | 28.07 | 0.02646 | PASS |
| biomd0000000256 | 27 | PASS | 3.277 | 0.2089 | 33.14 | 1.988 | 0.5605 | 0.004319 | PASS |
| biomd0000000257 | 11 | PASS | 1.589 | 0.02449 | 24.66 | 0.1857 | 0.337 | 0.001317 | PASS |
| biomd0000000258 | 3 | PASS | 1.693 | 0.00718 | 20.52 | 0.03888 | 0.2586 | 0.0007848 | PASS |
| biomd0000000259 | 17 | PASS | 2.153 | 0.0477 | 20.46 | 0.4528 | 0.3012 | 0.001327 | PASS |
| biomd0000000260 | 17 | PASS | 1.84 | 0.0448 | 20.01 | 0.4469 | 0.3072 | 0.001357 | PASS |
| biomd0000000261 | 17 | PASS | 1.858 | 0.04347 | 23.74 | 0.4406 | 0.3166 | 0.001419 | PASS |
| biomd0000000262 | 11 | PASS | 1.928 | 0.01595 | 27.36 | 0.1769 | 0.3675 | 0.001543 | PASS |
| biomd0000000263 | 11 | PASS | 1.981 | 0.01298 | 26.42 | 0.1532 | 0.3182 | 0.001427 | PASS |
| biomd0000000264 | 14 | PASS | 2.224 | 0.02417 | 25.9 | 0.2159 | 0.4048 | 0.001776 | PASS |
| biomd0000000265 | 23 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000266 | 8 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000267 | 4 | PASS | 1.302 | 0.002316 | 21.94 | 0.0224 | 0.3171 | 0.0006792 | PASS |
| biomd0000000268 | 44 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000269 | 18 | PASS | 2.432 | 0.06121 | 24.71 | 0.4311 | 0.3923 | 0.001704 | PASS |
| biomd0000000270 | 33 | PASS | 1.672 | 0.1063 | 26.12 | 0.8219 | 0.4525 | 0.00338 | PASS |
| biomd0000000271 | 6 | PASS | 1.66 | 0.005182 | 19.43 | 0.06359 | 0.2401 | 0.000776 | PASS |
| biomd0000000272 | 6 | PASS | 1.381 | 0.003979 | 20.62 | 0.05205 | 0.2475 | 0.0006987 | PASS |
| biomd0000000273 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000274 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000275 | 5 | PASS | 2.391 | 0.02514 | 23.42 | 0.09183 | 0.3933 | 0.001123 | PASS |
| biomd0000000276 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000277 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000278 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000279 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000280 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000281 | 32 | PASS | 1.054 | 0.04537 | 25.4 | 0.5826 | 0.3005 | 0.003024 | PASS |
| biomd0000000282 | 6 | PASS | 1.588 | 0.004158 | 27.82 | 0.03167 | 0.3046 | 0.001029 | PASS |
| biomd0000000283 | 4 | PASS | 1.541 | 0.002295 | 21.66 | 0.01483 | 0.2649 | 0.0008517 | PASS |
| biomd0000000284 | 9 | PASS |  |  |  |  | 0.412 | 0.001541 | PASS |
| biomd0000000285 | 27 | UNSUPPORTED (bngsim: SensitivityRefusedDuringRunError: Forward sensitivity: event 'PIcellDeath' fires at t=2.74613e-27 where its trigger, whi) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000286 | 59 | PASS | 4.966 | 0.2354 | 32.22 | 2.669 | 0.6796 | 0.004454 | PASS |
| biomd0000000287 | 23 | PASS | 2.376 | 0.03994 | 24.67 | 0.7014 | 0.3587 | 0.002227 | PASS |
| biomd0000000288 | 19 | PASS | 3.488 | 0.2018 |  |  | 0.3956 | 0.002739 | PASS (amici not timed: RuntimeError: AMICI simulation failed with status -10) |
| biomd0000000289 | 5 | PASS | 1.681 | 0.009465 | 26.22 | 0.07748 | 0.2918 | 0.0009334 | PASS |
| biomd0000000290 | 5 | PASS | 1.711 | 0.01018 | 27.9 | 0.08043 | 0.2978 | 0.0009497 | PASS |
| biomd0000000291 | 10 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000292 | 6 | PASS | 1.708 | 0.007971 | 26.43 | 0.05469 | 0.2768 | 0.001173 | PASS |
| biomd0000000293 | 136 | PASS | 15.58 | 1.292 | 34.84 | 9.653 | 3.42 | 0.00736 | PASS |
| biomd0000000294 | 11 | PASS | 2.665 | 0.05726 | 28.06 | 0.1944 | 0.3098 | 0.002919 | PASS |
| biomd0000000295 | 5 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000296 | 7 | PASS | 1.828 | 0.01017 | 24.41 | 0.0774 | 0.3221 | 0.0008947 | PASS |
| biomd0000000297 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000004' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000298 | 10 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000299 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000300 | 16 | PASS | 3.637 | 0.01415 | 29.47 | 0.07192 | 0.4566 | 0.001378 | PASS |
| biomd0000000301 | 8 | PASS | 2.607 | 0.05364 | 31.53 | 0.2248 | 0.3637 | 0.004 | PASS |
| biomd0000000302 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000303 | 42 | PASS | 2.821 | 0.2307 | 25.75 | 2.949 | 0.5086 | 0.00227 | PASS |
| biomd0000000304 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000305 | 9 | PASS | 3.022 | 0.01494 | 26.44 | 0.0957 | 0.2398 | 0.001121 | PASS |
| biomd0000000306 | 5 | PASS | 2.003 | 0.005148 | 26.4 | 0.0448 | 0.3237 | 0.0007193 | PASS |
| biomd0000000307 | 5 | PASS | 2.24 | 0.004827 | 25.01 | 0.03841 | 0.3263 | 0.0007137 | PASS |
| biomd0000000308 | 6 | PASS | 1.908 | 0.008915 | 28.46 | 0.0934 | 0.3917 | 0.0009602 | PASS |
| biomd0000000309 | 4 | PASS | 2.028 | 0.008149 | 26.8 | 0.03381 | 0.3087 | 0.001094 | PASS |
| biomd0000000310 | 4 | PASS | 1.947 | 0.004328 | 26.66 | 0.03454 | 0.3146 | 0.000852 | PASS |
| biomd0000000311 | 4 | PASS | 1.809 | 0.006192 | 27.44 | 0.0445 | 0.2856 | 0.001012 | PASS |
| biomd0000000312 | 3 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000313 | 16 | PASS | 1.711 | 0.02771 | 29.03 | 0.2823 | 0.3288 | 0.001378 | PASS |
| biomd0000000314 | 12 | PASS | 1.711 | 0.01412 | 28.18 | 0.1299 | 0.3074 | 0.001108 | PASS |
| biomd0000000315 | 20 | PASS | 1.789 | 0.1053 | 24.24 | 0.7926 | 0.4526 | 0.001985 | PASS |
| biomd0000000316 | 3 | PASS | 1.633 | 0.009786 | 26.21 | 0.03205 | 0.2744 | 0.004627 | PASS |
| biomd0000000317 | 4 | PASS | 1.417 | 0.01219 | 29.4 | 0.04313 | 0.2981 | 0.002949 | PASS |
| biomd0000000318 | 7 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000319 | 3 | PASS | 1.771 | 0.00804 | 22.11 | 0.05503 | 0.3144 | 0.001018 | PASS |
| biomd0000000320 | 9 | PASS | 2.388 | 0.03586 | 24.02 | 0.21 | 0.4045 | 0.001491 | PASS |
| biomd0000000321 | 3 | PASS | 1.659 | 0.009299 | 23.55 | 0.04714 | 0.3759 | 0.001087 | PASS |
| biomd0000000322 | 4 | PASS | 1.867 | 0.01848 | 21.1 | 0.06655 | 0.2976 | 0.001107 | PASS |
| biomd0000000323 | 3 | PASS | 2.356 | 0.01953 | 21.39 | 0.03598 | 0.294 | 0.001427 | PASS |
| biomd0000000324 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000325 | 6 | PASS | 1.856 | 0.008084 | 28.22 | 0.1005 | 0.291 | 0.0007226 | PASS |
| biomd0000000326 | 71 | PASS | 5.786 | 0.3809 | 41.97 | 3.05 | 0.8348 | 0.006556 | PASS |
| biomd0000000327 | 8 | UNSUPPORTED (amici, bngsim: CalledProcessError: Command '['/vast/projects/antigenaut/users/wish/bngsim-release/run-bngsim-0.20.0/.pixi/envs/default/) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000328 | 18 | PASS | 3.168 | 0.07043 | 21.75 | 0.5004 | 0.3206 | 0.00175 | PASS |
| biomd0000000329 | 3 | PASS | 1.816 | 0.03158 | 21.52 | 0.09078 | 0.2846 | 0.002024 | PASS |
| biomd0000000330 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000331 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000332 | 78 | PASS | 5.999 | 1.164 | 26.74 | 7.513 | 0.93 | 0.004188 | PASS |
| biomd0000000333 | 54 | PASS | 3.956 | 0.4878 | 21.69 | 3.44 | 0.5859 | 0.003203 | PASS |
| biomd0000000334 | 74 | PASS | 5.547 | 1.126 | 26.23 | 7.036 | 0.8983 | 0.004441 | PASS |
| biomd0000000335 | 34 | PASS | 1.638 | 0.05998 | 22.23 | 1.239 | 0.4576 | 0.001169 | PASS |
| biomd0000000336 | 18 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000337 | 3 | PASS | 1.8 | 0.003905 | 24.87 | 0.01648 | 0.3475 | 0.001101 | PASS |
| biomd0000000338 | 54 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000339 | 54 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000340 | 54 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000341 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000342 | 21 | PASS | 2.39 | 0.06902 | 29.78 | 0.4602 | 0.5245 | 0.003819 | PASS |
| biomd0000000343 | 26 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000344 | 54 | PASS | 8.179 | 0.4113 | 27.24 | 2.75 | 0.9818 | 0.006655 | PASS |
| biomd0000000345 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000346 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000347 | 26 | PASS | 3.099 | 0.1048 | 28.7 | 0.6507 | 0.3866 | 0.00212 | PASS |
| biomd0000000348 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000349 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000350 | 14 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000351 | 6 | PASS | 2.334 | 0.02302 | 27.35 | 0.1287 | 0.3819 | 0.001578 | PASS |
| biomd0000000352 | 6 | PASS | 2.225 | 0.02204 | 24.33 | 0.115 | 0.3462 | 0.0009515 | PASS |
| biomd0000000353 | 28 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/projects/antigenaut/users/wish/bngsim-release/run-bngsim-0.20.0/.pixi/envs/default/) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000354 | 6 | PASS | 2.307 | 0.03029 | 29.54 | 0.1562 | 0.4258 | 0.001205 | PASS |
| biomd0000000355 | 9 | PASS | 2.518 | 0.04488 | 24.45 | 0.2283 | 0.29 | 0.001418 | PASS |
| biomd0000000356 | 32 | PASS | 4.519 | 0.4736 | 29.41 | 2.777 | 0.6702 | 0.002766 | PASS |
| biomd0000000357 | 9 | PASS | 0.4058 | 0.008708 | 20.67 | 0.11 | 0.283 | 0.0008481 | PASS |
| biomd0000000358 | 12 | PASS | 1.893 | 0.04379 | 26.9 | 0.2079 | 0.3092 | 0.002826 | PASS |
| biomd0000000359 | 9 | PASS | 0.4441 | 0.01598 | 21.58 | 0.1327 | 0.3771 | 0.001339 | PASS |
| biomd0000000360 | 9 | PASS | 0.4382 | 0.01385 | 22.42 | 0.1081 | 0.3019 | 0.001369 | PASS |
| biomd0000000361 | 8 | PASS | 0.3702 | 0.01188 | 19.12 | 0.09082 | 0.2983 | 0.001318 | PASS |
| biomd0000000362 | 34 | DIFF: bngsim wrong (third engine roadrunner (trajectories), tight tolerance (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000363 | 4 | PASS | 0.2972 | 0.00219 | 22.19 | 0.02605 | 0.2908 | 0.0006095 | PASS |
| biomd0000000364 | 14 | PASS | 0.4988 | 0.02196 | 27.6 | 0.2818 | 0.3315 | 0.001026 | PASS |
| biomd0000000365 | 30 | PASS | 0.9295 | 0.01506 | 21.16 | 0.2655 | 0.538 | 0.001052 | PASS |
| biomd0000000366 | 12 | PASS | 1.637 | 0.01494 | 26.88 | 0.1524 | 0.2924 | 0.0011 | PASS |
| biomd0000000367 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000368 | 8 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000369 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000370 | 32 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/projects/antigenaut/users/wish/bngsim-release/run-bngsim-0.20.0/.pixi/envs/default/) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000371 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000372 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000373 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000374 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000375 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000376 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000377 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000378 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000379 | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000380 | 16 | PASS | 4.402 | 0.1351 | 30.91 | 0.6524 | 0.3771 | 0.001441 | PASS |
| biomd0000000381 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000382 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000383 | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000384 | 6 | PASS | 1.851 | 0.07925 | 26.06 | 0.0604 | 0.405 | 0.001785 | PASS |
| biomd0000000385 | 6 | PASS | 19.47 | 1.197 | 280.4 | 0.08924 | 0.5713 | 0.0358 | PASS |
| biomd0000000386 | 6 | PASS | 8.091 | 0.2602 | 35.13 | 0.06093 | 3.388 | 0.01101 | PASS |
| biomd0000000387 | 7 | PASS | 2.935 | 2.132 | 27.1 | 0.07227 | 0.6242 | 0.003822 | PASS |
| biomd0000000388 | 8 | PASS | 1.736 | 0.02216 | 27.56 | 0.1241 | 0.3198 | 0.001305 | PASS |
| biomd0000000389 | 22 | PASS | 1.793 | 0.03385 | 26.44 | 0.3428 | 0.3927 | 0.001493 | PASS |
| biomd0000000390 | 11 | PASS | 2.921 | 0.0358 | 29.42 | 0.1952 | 0.3341 | 0.001312 | PASS |
| biomd0000000391 | 22 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000392 | 53 | PASS | 11.51 | 1.9 | 37.13 | 4.466 | 2.766 | 0.00787 | PASS |
| biomd0000000393 | 58 | TIMEOUT (bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| biomd0000000394 | 23 | PASS | 3.344 | 0.09731 | 27.91 | 0.7644 | 0.3236 | 0.001897 | PASS |
| biomd0000000395 | 23 | PASS | 2.343 | 0.05528 | 28.31 | 0.5202 | 0.4058 | 0.001675 | PASS |
| biomd0000000396 | 36 | PASS | 3.96 | 0.1835 | 28.44 | 1.694 | 0.4783 | 0.00237 | PASS |
| biomd0000000397 | 50 | PASS | 2.961 | 0.2027 | 27.85 | 2.42 | 0.4389 | 0.002706 | PASS |
| biomd0000000398 | 27 | PASS | 3.219 | 0.09773 | 30.69 | 0.8475 | 0.3573 | 0.002024 | PASS |
| biomd0000000399 | 100 | PASS | 9.273 | 2.794 | 46.08 | 11.62 | 1.677 | 0.02431 | PASS |
| biomd0000000400 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000401 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000402 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000403 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000404 | 29 | PASS | 2.898 | 0.1243 | 28.02 | 1.789 | 0.47 | 0.003661 | PASS |
| biomd0000000405 | 6 | PASS | 1.558 | 0.01289 | 24.98 | 0.05198 | 0.3319 | 0.001903 | PASS |
| biomd0000000406 | 49 | PASS | 10.28 | 0.8054 | 26.46 | 4.27 | 1.275 | 0.004101 | PASS |
| biomd0000000407 | 47 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000408 | 10 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000409 | 24 | PASS | 3.982 | 0.1605 | 27.52 | 0.7572 | 0.3986 | 0.00221 | PASS |
| biomd0000000410 | 53 | PASS | 3.973 | 0.8377 | 23.64 | 6.122 | 0.7547 | 0.002397 | PASS |
| biomd0000000411 | 10 | PASS | 4.102 | 0.2515 | 28.58 | 0.4516 | 0.4173 | 0.003632 | PASS |
| biomd0000000412 | 79 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000413 | 5 | PASS | 1.517 | 0.006324 | 22.47 | 0.0568 | 0.2964 | 0.000776 | PASS |
| biomd0000000414 | 1 | PASS | 1.168 | 0.003105 | 21.83 | 0.02287 | 0.2543 | 0.0008507 | PASS |
| biomd0000000415 | 10 | PASS | 1.689 | 0.006145 | 22.34 | 0.08312 | 0.3738 | 0.0008193 | PASS |
| biomd0000000416 | 32 | PASS | 4.356 | 0.4769 | 22.08 | 1.187 | 0.4864 | 0.00554 | PASS |
| biomd0000000417 | 1 | PASS | 3.199 | 0.01918 | 23.48 | 0.0244 | 0.1801 | 0.0007832 | PASS |
| biomd0000000418 | 1 | PASS | 3.893 | 0.02186 | 21.11 | 0.02318 | 0.2907 | 0.0007701 | PASS |
| biomd0000000419 | 3 | PASS | 7.555 | 0.08907 | 26.71 | 0.04527 | 0.9132 | 0.0008672 | PASS |
| biomd0000000420 | 2 | PASS | 4.974 | 0.04517 | 22.67 | 0.03556 | 0.3991 | 0.0008122 | PASS |
| biomd0000000421 | 2 | PASS | 4.926 | 0.04987 | 20.35 | 0.03623 | 0.4136 | 0.0008159 | PASS |
| biomd0000000422 | 37 | PASS | 2.906 | 0.1581 | 29.23 | 1.453 | 0.3004 | 0.00454 | PASS |
| biomd0000000423 | 9 | PASS | 1.806 | 0.02811 | 21.03 | 0.1658 | 0.3086 | 0.001417 | PASS |
| biomd0000000424 | 55 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000425 | 1 | PASS | 1.606 | 0.00504 | 22.38 | 0.02886 | 0.2752 | 0.001033 | PASS |
| biomd0000000426 | 34 | PASS | 13.46 | 3.285 | 48.09 | 5.687 | 1.513 | 0.005163 | PASS |
| biomd0000000427 | 21 | PASS | 4.839 | 0.5021 | 29.53 | 1.226 | 0.4442 | 0.003896 | PASS |
| biomd0000000428 | 31 | PASS | 5.933 | 1.2 | 30.12 | 2.995 | 0.6978 | 0.006603 | PASS |
| biomd0000000429 | 15 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000430 | 27 | PASS | 0.8484 | 0.07405 | 23.13 | 0.8468 | 0.4243 | 0.00176 | PASS |
| biomd0000000431 | 27 | PASS | 0.8174 | 0.105 | 19.71 | 1.05 | 0.4146 | 0.002 | PASS |
| biomd0000000432 | 11 | PASS | 3.872 | 0.05514 | 28.89 | 0.28 | 0.4411 | 0.001212 | PASS |
| biomd0000000433 | 11 | PASS | 3.828 | 0.05376 | 28.02 | 0.3007 | 0.4311 | 0.001165 | PASS |
| biomd0000000434 | 34 | PASS | 3.124 | 0.2286 | 26.78 | 1.289 | 0.3533 | 0.002629 | PASS |
| biomd0000000435 | 4 | PASS | 2.541 | 0.1241 | 20.91 | 0.1099 | 0.2366 | 0.001537 | PASS |
| biomd0000000436 | 13 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000437 | 61 | BAD_TEST (amici, bngsim: SBMLException: AMICI tried to add a local symbol time with value time, but time was already instantiated with time. This) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000438 | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000439 | 20 | PASS | 0.4948 | 0.07268 | 25.93 | 0.3961 | 0.314 | 0.005251 | PASS |
| biomd0000000440 | 11 | PASS | 2.798 | 0.03359 | 29.3 | 0.2558 | 0.3226 | 0.001085 | PASS |
| biomd0000000441 | 11 | PASS | 3.125 | 0.03295 | 27.98 | 0.2425 | 0.4318 | 0.001136 | PASS |
| biomd0000000442 | 13 | PASS | 2.709 | 0.04604 | 25.6 | 0.3555 | 0.314 | 0.001315 | PASS |
| biomd0000000443 | 19 | PASS | 3.573 | 0.1401 | 27.03 | 0.82 | 0.3962 | 0.001946 | PASS |
| biomd0000000444 | 18 | PASS | 3.846 | 0.1333 | 26.8 | 0.733 | 0.3775 | 0.002003 | PASS |
| biomd0000000445 | 32 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000446 | 27 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000447 | 13 | PASS | 1.926 | 0.0205 | 23.39 | 0.2681 | 0.3874 | 0.0009045 | PASS |
| biomd0000000448 | 27 | PASS | 3.333 | 0.3213 | 24.02 | 1.162 | 0.4066 | 0.003815 | PASS |
| biomd0000000449 | 27 | PASS | 3.245 | 0.3171 | 21.7 | 1.277 | 0.3046 | 0.004049 | PASS |
| biomd0000000450 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000451 | 94 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000452 | 109 | PASS | 6.175 | 2.027 | 26.63 | 16.36 | 1.124 | 0.004224 | PASS |
| biomd0000000453 | 109 | PASS | 6.785 | 2.069 | 24.85 | 16.11 | 1.156 | 0.004145 | PASS |
| biomd0000000454 | 8 | PASS | 1.665 | 0.009543 | 28.54 | 0.07046 | 0.3421 | 0.0006172 | PASS |
| biomd0000000455 | 9 | PASS | 2.137 | 0.01121 | 28.31 | 0.08492 | 0.346 | 0.0006281 | PASS |
| biomd0000000456 | 11 | PASS | 2.175 | 0.01235 | 26.41 | 0.1238 | 0.3753 | 0.000684 | PASS |
| biomd0000000457 | 166 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000458 | 7 | PASS | 1.8 | 0.01263 | 26.76 | 0.08275 | 0.3238 | 0.001069 | PASS |
| biomd0000000459 | 4 | PASS | 1.443 | 0.007205 | 28.57 | 0.04573 | 0.2989 | 0.001017 | PASS |
| biomd0000000460 | 4 | PASS | 1.522 | 0.01027 | 26.86 | 0.06494 | 0.2498 | 0.001314 | PASS |
| biomd0000000461 | 4 | PASS | 1.732 | 0.008278 | 26.65 | 0.05236 | 0.2684 | 0.001118 | PASS |
| biomd0000000462 | 6 | PASS | 1.918 | 0.004535 | 26.82 | 0.0623 | 0.3174 | 0.0006175 | PASS |
| biomd0000000463 | 39 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000464 | 14 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000465 | 16 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000466 | 34 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000467 | 20 | PASS | 3.418 | 0.04333 | 29.73 | 0.3451 | 0.5244 | 0.001272 | PASS |
| biomd0000000468 | 79 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000469 | 786 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000470 | 786 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000471 | 657 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000472 | 657 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000473 | 713 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000474 | 133 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000475 | 23 | PASS | 1.691 | 0.06485 | 21.9 | 0.5829 | 0.4113 | 0.002704 | PASS |
| biomd0000000476 | 16 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000477 | 43 | PASS | 4.626 | 0.413 | 22.64 | 1.658 | 0.4266 | 0.003034 | PASS |
| biomd0000000478 | 33 | PASS | 2.469 | 0.2154 | 25.88 | 1.371 | 0.3085 | 0.003948 | PASS |
| biomd0000000479 | 28 | PASS | 0.8796 | 0.2509 | 28.47 | 1.154 | 0.5316 | 0.00735 | PASS |
| biomd0000000480 | 41 | PASS | 10.76 | 3.057 | 34.79 | 3.15 | 1.494 | 0.01242 | PASS |
| biomd0000000481 | 42 | PASS | 5.354 | 0.3748 | 32.93 | 2.374 | 0.5987 | 0.005542 | PASS |
| biomd0000000482 | 23 | PASS | 3.23 | 0.1967 | 22.52 | 1.242 | 0.3389 | 0.002834 | PASS |
| biomd0000000483 | 8 | PASS | 1.734 | 0.004007 | 20.92 | 0.06612 | 0.2843 | 0.0005921 | PASS |
| biomd0000000484 | 2 | PASS | 1.644 | 0.001738 | 22.97 | 0.01292 | 0.3112 | 0.0006097 | PASS |
| biomd0000000485 | 2 | PASS | 1.436 | 0.004605 | 22.6 | 0.02812 | 0.28 | 0.0007967 | PASS |
| biomd0000000486 | 2 | PASS | 1.398 | 0.00126 | 21.8 | 0.01254 | 0.2857 | 0.0005102 | PASS |
| biomd0000000487 | 6 | PASS | 1.49 | 0.00239 | 20.33 | 0.04286 | 0.2392 | 0.0005416 | PASS |
| biomd0000000488 | 69 | PASS | 5.094 | 0.3826 | 26.77 | 4.033 | 0.7219 | 0.005009 | PASS |
| biomd0000000489 | 53 | PASS | 3.146 | 0.3488 | 28.55 | 4.172 | 0.816 | 0.002014 | PASS |
| biomd0000000490 | 33 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000491 | 57 | PASS | 4.093 | 0.8956 | 21.34 | 8.101 | 0.5935 | 0.002461 | PASS |
| biomd0000000492 | 52 | PASS | 4.398 | 0.7612 | 23.71 | 7.789 | 0.6115 | 0.002237 | PASS |
| biomd0000000493 | 3 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000494 | 80 | PASS | 9.669 | 3.043 | 44.02 | 8.989 | 1.189 | 0.009771 | PASS |
| biomd0000000495 | 11 | PASS | 2.244 | 0.03242 | 27.92 | 0.3736 | 0.3561 | 0.001118 | PASS |
| biomd0000000496 | 295 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000497 | 295 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000499 | 26 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'parameter_2', read once at load for the initial v) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000502 | 21 | PASS | 3.873 | 0.1231 | 31.35 | 0.8752 | 0.5801 | 0.002743 | PASS |
| biomd0000000503 | 76 | PASS | 13.9 | 2.602 | 44.92 | 11.52 | 1.59 | 0.006926 | PASS |
| biomd0000000504 | 75 | PASS | 4.363 | 0.6187 | 28.56 | 8.11 | 0.679 | 0.002117 | PASS |
| biomd0000000505 | 54 | PASS | 70.19 | 21.03 | 93.97 | 14.48 | 17.19 | 0.01909 | PASS |
| biomd0000000506 | 54 | PASS | 70.74 | 20.43 | 95.21 | 13.66 | 17.04 | 0.0172 | PASS |
| biomd0000000507 | 3 | PASS | 1.987 | 0.01105 | 25.97 | 0.03849 | 0.297 | 0.00115 | PASS |
| biomd0000000508 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000509 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000510 | 47 | PASS | 10.11 | 3.739 | 37.55 | 7.821 | 1.237 | 0.009228 | PASS |
| biomd0000000511 | 46 | PASS | 9.956 | 3.95 | 37.33 | 7.671 | 1.225 | 0.01024 | PASS |
| biomd0000000512 | 39 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000513 | 31 | PASS | 6.531 | 1.395 | 33.54 | 2.962 | 0.7685 | 0.00677 | PASS |
| biomd0000000514 | 46 | PASS | 9.667 | 3.906 | 37.97 | 7.877 | 1.176 | 0.01102 | PASS |
| biomd0000000515 | 51 | PASS | 11.92 | 4.587 | 39.21 | 10.14 | 1.512 | 0.01043 | PASS |
| biomd0000000516 | 50 | PASS | 12.22 | 4.703 | 40.85 | 9.831 | 1.547 | 0.0104 | PASS |
| biomd0000000517 | 4 | PASS | 1.737 | 0.01212 | 20.16 | 0.07299 | 0.3335 | 0.0008118 | PASS |
| biomd0000000518 | 4 | PASS | 2.131 | 0.01206 | 22.24 | 0.07133 | 0.3333 | 0.0006244 | PASS |
| biomd0000000519 | 3 | PASS | 1.463 | 0.006456 | 21.75 | 0.03947 | 0.2757 | 0.000589 | PASS |
| biomd0000000520 | 3 | PASS | 1.57 | 0.005713 | 21.62 | 0.04777 | 0.2621 | 0.0005725 | PASS |
| biomd0000000521 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000522 | 16 | PASS | 3.374 | 0.1826 | 28.09 | 0.6037 | 0.2875 | 0.002326 | PASS |
| biomd0000000523 | 18 | PASS | 2.081 | 0.01452 | 26.68 | 0.1873 | 0.3948 | 0.001022 | PASS |
| biomd0000000524 | 18 | PASS | 1.834 | 0.0128 | 28.38 | 0.187 | 0.3718 | 0.0009379 | PASS |
| biomd0000000525 | 18 | PASS | 1.859 | 0.0185 | 29.55 | 0.2396 | 0.4377 | 0.001058 | PASS |
| biomd0000000526 | 18 | PASS | 2.149 | 0.01606 | 27.26 | 0.2308 | 0.4059 | 0.0009483 | PASS |
| biomd0000000527 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000528 | 13 | PASS | 4.643 | 0.09851 | 28.25 | 0.5003 | 0.2895 | 0.001565 | PASS |
| biomd0000000529 | 13 | PASS | 6.409 | 0.3052 | 28.91 | 0.5444 | 0.3359 | 0.002036 | PASS |
| biomd0000000530 | 10 | PASS | 1.449 | 0.01639 | 27.89 | 0.1737 | 0.3091 | 0.0009866 | PASS |
| biomd0000000533 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000534 | 41 | PASS | 4.563 | 0.2712 | 32 | 1.227 | 0.6588 | 0.006435 | PASS |
| biomd0000000535 | 42 | PASS | 4.833 | 0.3066 | 30.97 | 1.263 | 0.7538 | 0.007629 | PASS |
| biomd0000000536 | 39 | PASS | 4.539 | 0.1686 | 39.63 | 1.001 | 0.6274 | 0.004334 | PASS |
| biomd0000000537 | 44 | PASS | 4.397 | 0.4174 | 34.85 | 1.498 | 0.6848 | 0.01231 | PASS |
| biomd0000000538 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000539 | 6 | PASS | 1.578 | 0.1633 | 20.18 | 0.3457 | 0.2585 | 0.01092 | PASS |
| biomd0000000540 | 22 | PASS | 2.561 | 0.03091 | 30.25 | 0.3437 | 0.2571 | 0.00325 | PASS |
| biomd0000000541 | 37 | PASS | 3.199 | 0.1265 | 38.62 | 1.364 | 0.387 | 0.004363 | PASS |
| biomd0000000542 | 45 | PASS | 5.335 | 1.173 | 29.48 | 4.394 | 0.7857 | 0.0062 | PASS |
| biomd0000000543 | 111 | PASS | 4.796 | 2.11 | 29.49 | 18.38 | 1.356 | 0.003975 | PASS |
| biomd0000000544 | 108 | PASS | 4.651 | 1.477 | 29.53 | 16.22 | 1.202 | 0.003847 | PASS |
| biomd0000000545 | 14 | PASS | 2.086 | 0.06028 | 26.96 | 0.3339 | 0.3243 | 0.002257 | PASS |
| biomd0000000546 | 3 | PASS | 1.33 | 0.005176 | 21.06 | 0.01078 | 0.2639 | 0.001046 | PASS |
| biomd0000000547 | 12 | UNSUPPORTED (amici, bngsim: CalledProcessError: Command '['/vast/projects/antigenaut/users/wish/bngsim-release/run-bngsim-0.20.0/.pixi/envs/default/) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000548 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000549 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000550 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000551 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000552 | 3 | PASS | 1.365 | 0.004014 | 21.99 | 0.01906 | 0.2716 | 0.0008876 | PASS |
| biomd0000000553 | 3 | PASS | 2.06 | 0.004019 | 20.79 | 0.01962 | 0.2916 | 0.0008915 | PASS |
| biomd0000000554 | 51 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000556 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000557 | 25 | PASS | 2.963 | 0.1388 | 26.23 | 0.6782 | 0.3572 | 0.004117 | PASS |
| biomd0000000558 | 2 | PASS | 1.533 | 0.01336 | 25.86 | 0.06852 | 0.3163 | 0.002548 | PASS |
| biomd0000000559 | 90 | PASS | 4.187 | 0.18 | 27.96 | 2.001 | 0.905 | 0.005374 | PASS |
| biomd0000000560 | 65 | PASS | 4.916 | 0.5245 | 27.92 | 5.674 | 0.6283 | 0.002716 | PASS |
| biomd0000000563 | 10 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000564 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000565 | 26 | PASS | 7.426 | 3.698 | 30.39 | 4.364 | 0.8914 | 0.007924 | PASS |
| biomd0000000566 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000567 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000568 | 39 | PASS | 12.66 | 5.248 | 32.45 | 1.512 | 1.376 | 0.02041 | PASS |
| biomd0000000569 | 21 | PASS | 4.056 | 0.03612 | 24.46 | 0.2804 | 0.4572 | 0.001449 | PASS |
| biomd0000000570 | 20 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'from_increase_to_sta) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000571 | 76 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000572 | 26 | PASS | 7.901 | 5.512 | 28.8 | 6.33 | 0.9637 | 0.01939 | PASS |
| biomd0000000573 | 2 | PASS | 1.671 | 0.01347 | 21.73 | 0.02435 | 0.2494 | 0.001433 | PASS |
| biomd0000000575 | 76 | PASS | 10.61 | 3.908 | 34.51 | 11.65 | 1.325 | 0.006404 | PASS |
| biomd0000000576 | 42 | PASS | 3.549 | 0.3256 | 26.71 | 2.167 | 0.4915 | 0.00377 | PASS |
| biomd0000000577 | 32 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000578 | 76 | PASS | 7.178 | 0.5961 | 44.17 | 3.591 | 0.9652 | 0.006154 | PASS |
| biomd0000000579 | 240 | PASS | 10.01 | 10.19 | 31.91 | 56.86 | 2.143 | 0.02459 | PASS |
| biomd0000000580 | 39 | PASS | 2.256 | 0.1389 | 27.09 | 0.6317 | 0.487 | 0.004477 | PASS |
| biomd0000000581 | 28 | PASS | 2.11 | 0.0832 | 28.53 | 0.8041 | 0.4055 | 0.00224 | PASS |
| biomd0000000582 | 40 | PASS | 3.23 | 0.2518 | 29.62 | 0.8884 | 0.4082 | 0.006085 | PASS |
| biomd0000000583 | 23 | PASS | 2.787 | 0.29 | 25.35 | 1.339 | 0.3884 | 0.004301 | PASS |
| biomd0000000584 | 35 | PASS | 2.915 | 0.1104 | 27.57 | 0.4967 | 0.2591 | 0.002862 | PASS |
| biomd0000000585 | 23 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000586 | 10 | PASS | 2.339 | 0.01345 | 25.32 | 0.09605 | 0.4491 | 0.001263 | PASS |
| biomd0000000587 | 10 | PASS | 1.961 | 0.01334 | 26.29 | 0.09787 | 0.4524 | 0.001245 | PASS |
| biomd0000000588 | 76 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000589 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000590 | 9 | PASS | 2.701 | 0.05744 | 20.17 | 0.2918 | 0.2729 | 0.001825 | PASS |
| biomd0000000591 | 13 | PASS | 2.587 | 0.0145 | 26.5 | 0.08036 | 0.3884 | 0.001537 | PASS |
| biomd0000000594 | 33 | PASS | 7.208 | 0.071 | 25.7 | 0.2741 | 0.9479 | 0.002193 | PASS |
| biomd0000000595 | 218 | PASS | 59.83 | 1.257 | 92.08 | 3.874 | 18.66 | 0.02638 | PASS |
| biomd0000000596 | 15 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000597 | 28 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000598 | 28 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000599 | 30 | PASS | 3.361 | 0.07232 | 22.45 | 0.2178 | 0.4144 | 0.002047 | PASS |
| biomd0000000600 | 18 | PASS | 2.089 | 0.04268 | 28.36 | 0.3229 | 0.427 | 0.001365 | PASS |
| biomd0000000602 | 56 | PASS | 8.163 | 0.7024 | 31.75 | 4.568 | 1.111 | 0.002116 | PASS |
| biomd0000000603 | 29 | PASS | 10.94 | 6.67 | 45.18 | 3.602 | 1.814 | 0.01613 | PASS |
| biomd0000000604 | 29 | PASS | 10.48 | 5.121 | 41.92 | 3.072 | 1.747 | 0.01497 | PASS |
| biomd0000000605 | 29 | PASS | 10.87 | 5.735 | 41.62 | 2.871 | 1.799 | 0.01517 | PASS |
| biomd0000000606 | 29 | PASS | 10.63 | 4.514 | 46.01 | 2.914 | 1.718 | 0.01157 | PASS |
| biomd0000000607 | 29 | PASS | 10.76 | 4.718 | 42.48 | 3.016 | 1.826 | 0.0132 | PASS |
| biomd0000000608 | 52 | PASS | 12.93 | 1.855 | 28.74 | 5.4 | 3.359 | 0.004663 | PASS |
| biomd0000000609 | 5 | PASS | 1.48 | 0.003914 | 20.97 | 0.07914 | 0.3502 | 0.0005654 | PASS |
| biomd0000000610 | 29 | PASS | 10.1 | 0.9472 | 41.05 | 1.923 | 1.784 | 0.005196 | PASS |
| biomd0000000611 | 66 | PASS | 3.912 | 0.5547 | 27.6 | 5.445 | 0.5477 | 0.002868 | PASS |
| biomd0000000612 | 37 | PASS | 3.633 | 0.1684 | 32.36 | 2.182 | 0.4742 | 0.003908 | PASS |
| biomd0000000613 | 31 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Pic0', read once at load for the initial value of) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000614 | 1 | PASS | 1.576 | 0.001815 | 21.78 | 0.0125 | 0.2527 | 0.0005504 | PASS |
| biomd0000000615 | 4 | PASS | 1.956 | 0.006101 | 23.24 | 0.0451 | 0.3636 | 0.0007464 | PASS |
| biomd0000000616 | 4 | PASS | 1.872 | 0.0101 | 22.97 | 0.04466 | 0.3315 | 0.002017 | PASS |
| biomd0000000617 | 1 | PASS | 4.191 | 0.06617 | 19.66 | 0.04095 | 0.2141 | 0.002099 | PASS |
| biomd0000000618 | 52 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000620 | 35 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000621 | 35 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000622 | 11 | PASS | 2.1 | 0.04509 | 26.65 | 0.2965 | 0.3902 | 0.001539 | PASS |
| biomd0000000623 | 31 | PASS | 3.004 | 0.2932 | 25.7 | 1.118 | 0.3817 | 0.00347 | PASS |
| biomd0000000624 | 7 | PASS | 1.601 | 0.00561 | 24.29 | 0.07993 | 0.261 | 0.0007208 | PASS |
| biomd0000000625 | 19 | PASS | 2.626 | 0.1302 | 27.43 | 0.8498 | 0.4782 | 0.001947 | PASS |
| biomd0000000626 | 6 | PASS | 1.835 | 0.02218 | 21.37 | 0.1314 | 0.3451 | 0.0009631 | PASS |
| biomd0000000627 | 65 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000628 | 135 | EXCEPTION (bngsim: CodegenBuildError: Failed to build the compiled right-hand side forward sensitivity requires (CodegenBuildError: Codegen) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000629 | 5 | PASS | 0.3368 | 0.002439 | 21.44 | 0.0294 | 0.3023 | 0.0006356 | PASS |
| biomd0000000630 | 6 | PASS | 1.614 | 0.006926 | 28.79 | 0.07478 | 0.3536 | 0.0007158 | PASS |
| biomd0000000631 | 12 | PASS | 3.232 | 0.06621 | 22.86 | 0.4892 | 0.2987 | 0.001459 | PASS |
| biomd0000000632 | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'CycECdk2a_0', read once at load for the initial v) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000634 | 69 | PASS | 5.451 | 0.4015 | 26.34 | 4.243 | 0.7567 | 0.005179 | PASS |
| biomd0000000635 | 80 | PASS | 5.096 | 1.29 | 29.52 | 8.508 | 1.128 | 0.002471 | PASS |
| biomd0000000636 | 78 | PASS | 6.4 | 1.299 | 42.29 | 9.204 | 1.297 | 0.004354 | PASS |
| biomd0000000639 | 17 | PASS | 1.673 | 0.01313 | 26.68 | 0.1929 | 0.3339 | 0.0008541 | PASS |
| biomd0000000640 | 45 | PASS | 2.777 | 0.2389 | 26.72 | 1.322 | 0.4174 | 0.004414 | PASS |
| biomd0000000641 | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000642 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000644 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000646 | 18 | PASS | 2.393 | 0.09024 | 21.47 | 0.2984 | 0.4997 | 0.002424 | PASS |
| biomd0000000647 | 11 | PASS | 0.448 | 0.007302 | 21.8 | 0.02335 | 0.2876 | 0.0008178 | PASS |
| biomd0000000648 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000650 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000651 | 29 | PASS | 2.478 | 0.2512 | 22.18 | 1.159 | 0.4417 | 0.005289 | PASS |
| biomd0000000652 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000653 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000654 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000655 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000656 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000657 | 3 | PASS | 3.264 | 1.054 | 21.39 | 0.4962 | 0.2375 | 0.01539 | PASS |
| biomd0000000658 | 16 | PASS | 2.358 | 0.09542 | 28.53 | 0.4803 | 0.4184 | 0.003676 | PASS |
| biomd0000000659 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000660 | 20 | PASS | 2.592 | 0.3129 | 24.16 | 0.6969 | 0.4141 | 0.008304 | PASS |
| biomd0000000661 | 7 | PASS | 1.716 | 0.08502 | 19.07 | 0.2284 | 0.3344 | 0.003951 | PASS |
| biomd0000000662 | 5 | PASS | 1.999 | 0.01099 | 26.87 | 0.05636 | 0.3341 | 0.0009929 | PASS |
| biomd0000000663 | 3 | PASS | 1.639 | 0.005783 | 19.78 | 0.01603 | 0.2537 | 0.0007772 | PASS |
| biomd0000000664 | 8 | PASS | 1.759 | 0.02663 | 24.25 | 0.03748 | 0.3471 | 0.002178 | PASS |
| biomd0000000665 | 8 | PASS | 2.085 | 0.02428 | 26.78 | 0.1327 | 0.4287 | 0.002549 | PASS |
| biomd0000000666 | 48 | PASS | 4.894 | 1.686 | 26.52 | 4.938 | 0.5601 | 0.0155 | PASS |
| biomd0000000667 | 103 | PASS | 4.594 | 4.242 | 29.22 | 8.24 | 1.483 | 0.0276 | PASS |
| biomd0000000668 | 14 | PASS | 2.811 | 0.01799 | 26.4 | 0.1528 | 0.3527 | 0.001295 | PASS |
| biomd0000000669 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000670 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000671 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000672 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000674 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000675 | 21 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000676 | 15 | PASS | 1.962 | 0.02561 | 26.1 | 0.0647 | 0.3852 | 0.001452 | PASS |
| biomd0000000677 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000678 | 4 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000679 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000680 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000681 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000682 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000683 | 4 | PASS | 1.884 | 0.02819 | 26.55 | 0.05882 | 0.3337 | 0.003281 | PASS |
| biomd0000000684 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000685 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000686 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000687 | 15 | PASS | 1.944 | 0.07998 | 21.71 | 0.2987 | 0.3609 | 0.003133 | PASS |
| biomd0000000688 | 16 | PASS | 2.159 | 0.05669 | 21.63 | 0.22 | 0.3963 | 0.002009 | PASS |
| biomd0000000689 | 17 | PASS | 1.728 | 0.01676 | 26.18 | 0.2029 | 0.346 | 0.001081 | PASS |
| biomd0000000690 | 17 | PASS | 1.708 | 0.02133 | 29 | 0.2133 | 0.3574 | 0.001335 | PASS |
| biomd0000000691 | 19 | PASS | 2.614 | 6.139 | 26.86 | 6.261 | 0.2875 | 0.2235 | PASS |
| biomd0000000692 | 8 | PASS | 1.578 | 0.009645 | 22.2 | 0.06657 | 0.3469 | 0.0009754 | PASS |
| biomd0000000693 | 27 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000695 | 12 | UNSUPPORTED (amici, bngsim: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000696 | 9 | PASS | 2.506 | 0.1327 | 20.86 | 0.4269 | 0.3204 | 0.01572 | PASS |
| biomd0000000697 | 16 | PASS | 3.238 | 0.4264 | 27.53 | 0.4042 | 0.4586 | 0.005103 | PASS |
| biomd0000000698 | 7 | PASS | 2.61 | 0.08877 | 27.49 | 0.204 | 0.4204 | 0.003702 | PASS |
| biomd0000000699 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000700 | 30 | PASS | 3.616 | 0.6125 | 25.43 | 0.606 | 0.5396 | 0.008504 | PASS |
| biomd0000000701 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000702 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000703 | 11 | PASS | 6.094 | 0.6171 | 24.96 | 1.018 | 0.5772 | 0.0028 | PASS |
| biomd0000000704 | 17 | PASS | 2.088 | 0.1391 | 22.6 | 0.6227 | 0.4291 | 0.003412 | PASS |
| biomd0000000705 | 43 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, 10000) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000706 | 57 | PASS | 6.506 | 1.42 | 32.42 | 223.5 | 1.351 | 0.007216 | PASS |
| biomd0000000707 | 5 | PASS | 1.526 | 0.06444 | 22.71 | 0.113 | 0.2606 | 0.003587 | PASS |
| biomd0000000708 | 5 | PASS | 1.736 | 0.006543 | 21.21 | 0.06121 | 0.308 | 0.0007565 | PASS |
| biomd0000000709 | 5 | PASS | 1.537 | 0.01337 | 21.79 | 0.09623 | 0.2897 | 0.001146 | PASS |
| biomd0000000710 | 7 | PASS | 1.915 | 0.03197 | 24.34 | 0.06603 | 0.3104 | 0.002073 | PASS |
| biomd0000000711 | 11 | PASS | 2.025 | 0.2496 | 28.42 | 0.4998 | 0.4432 | 0.01417 | PASS |
| biomd0000000712 | 4 | PASS | 1.607 | 0.01137 | 21.52 | 0.01981 | 0.2718 | 0.001252 | PASS |
| biomd0000000713 | 3 | PASS | 1.482 | 0.006402 | 22.23 | 0.01379 | 0.2887 | 0.0008293 | PASS |
| biomd0000000714 | 4 | PASS | 2.134 | 0.01523 | 22.46 | 0.03713 | 0.395 | 0.0009339 | PASS |
| biomd0000000715 | 5 | PASS | 1.781 | 0.007104 | 22.54 | 0.01373 | 0.3094 | 0.0008488 | PASS |
| biomd0000000716 | 4 | PASS |  |  |  |  | 0.3561 | 0.002732 | PASS |
| biomd0000000717 | 4 | PASS | 1.782 | 0.006248 | 27.36 | 0.04404 | 0.3455 | 0.001267 | PASS |
| biomd0000000718 | 16 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'Pelong_threshold' ha) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000719 | 7 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000720 | 9 | PASS | 2.12 | 0.3835 | 27.23 | 0.5306 | 0.2702 | 0.007489 | PASS |
| biomd0000000721 | 5 | PASS | 2.309 | 0.04801 | 22.45 | 0.05419 | 0.3882 | 0.001149 | PASS |
| biomd0000000722 | 5 | PASS | 2.501 | 0.04632 | 28.17 | 0.06646 | 0.4121 | 0.002151 | PASS |
| biomd0000000723 | 25 | PASS | 7.841 | 4.113 | 25.01 | 5.647 | 1.233 | 0.02319 | PASS |
| biomd0000000724 | 39 | PASS | 3.012 | 0.09684 | 26.18 | 0.2413 | 0.4334 | 0.002504 | PASS |
| biomd0000000725 | 51 | PASS | 4.85 | 0.8949 | 27.51 | 4.153 | 0.7011 | 0.005228 | PASS |
| biomd0000000726 | 8 | PASS | 1.97 | 0.02679 | 23.75 | 0.05946 | 0.3598 | 0.001354 | PASS |
| biomd0000000727 | 30 | PASS | 5.155 | 0.3389 | 40.81 | 2.343 | 0.8188 | 0.005093 | PASS |
| biomd0000000728 | 2 | PASS | 1.297 | 0.3609 | 21.69 | 0.6688 | 0.2476 | 0.05392 | PASS |
| biomd0000000729 | 3 | PASS | 1.932 | 0.05846 | 22.67 | 0.1475 | 0.2852 | 0.003496 | PASS |
| biomd0000000730 | 45 | PASS | 6.779 | 2.44 | 29.49 | 7.517 | 1.086 | 0.005688 | PASS |
| biomd0000000731 | 18 | PASS | 4.1 | 0.239 | 31.1 | 0.6544 | 0.5026 | 0.002189 | PASS |
| biomd0000000732 | 5 | PASS | 1.834 | 0.05089 | 25.77 | 0.145 | 0.2714 | 0.002851 | PASS |
| biomd0000000733 | 3 | PASS | 1.809 | 0.01435 | 21.42 | 0.03462 | 0.2971 | 0.001546 | PASS |
| biomd0000000734 | 23 | PASS | 4.085 | 0.06558 | 29.35 | 0.3267 | 0.587 | 0.002561 | PASS |
| biomd0000000735 | 23 | PASS | 4.393 | 0.09749 | 29.2 | 0.5458 | 0.5987 | 0.00368 | PASS |
| biomd0000000736 | 12 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000737 | 12 | PASS | 2.622 | 0.0244 | 28.32 | 0.1368 | 0.3131 | 0.00114 | PASS |
| biomd0000000738 | 12 | PASS | 2.722 | 0.02054 | 26.86 | 0.1242 | 0.3339 | 0.0009282 | PASS |
| biomd0000000739 | 24 | PASS | 2.167 | 0.01437 | 25.74 | 0.07827 | 0.5282 | 0.0007233 | PASS |
| biomd0000000740 | 43 | PASS | 5.887 | 0.1287 | 28.4 | 0.2859 | 0.9093 | 0.002118 | PASS |
| biomd0000000741 | 4 | PASS | 1.489 | 0.00933 | 21.65 | 0.06627 | 0.2904 | 0.0008481 | PASS |
| biomd0000000742 | 2 | PASS | 1.561 | 0.003984 | 21.76 | 0.02456 | 0.2444 | 0.0007043 | PASS |
| biomd0000000743 | 4 | PASS | 2.515 | 0.01908 | 22.26 | 0.07703 | 0.406 | 0.0007134 | PASS |
| biomd0000000744 | 5 | PASS | 2.047 | 0.03334 | 21.74 | 0.137 | 0.3615 | 0.001203 | PASS |
| biomd0000000745 | 5 | PASS | 1.763 | 0.002794 | 19.94 | 0.01073 | 0.3271 | 0.0003745 | PASS |
| biomd0000000746 | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, 20000) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000747 | 33 | PASS | 2.193 | 0.321 | 25.46 | 1.528 | 0.5026 | 0.006213 | PASS |
| biomd0000000748 | 4 | PASS | 1.588 | 0.01291 | 22.64 | 0.02708 | 0.3441 | 0.001159 | PASS |
| biomd0000000749 | 4 | PASS | 2.142 | 0.006193 | 22.17 | 0.009869 | 0.3502 | 0.0006221 | PASS |
| biomd0000000750 | 8 | PASS | 2.418 | 0.06864 | 20.43 | 0.1168 | 0.2909 | 0.001384 | PASS |
| biomd0000000751 | 2 | PASS | 1.589 | 0.04991 | 22.78 | 0.1055 | 0.3642 | 0.004916 | PASS |
| biomd0000000752 | 3 | PASS | 1.912 | 0.05782 | 22.76 | 0.1377 | 0.313 | 0.003853 | PASS |
| biomd0000000753 | 2 | PASS | 1.661 | 0.005103 | 22.04 | 0.01731 | 0.2784 | 0.0007087 | PASS |
| biomd0000000754 | 3 | PASS | 1.59 | 0.02943 | 23.1 | 0.07528 | 0.2793 | 0.001739 | PASS |
| biomd0000000755 | 9 | DIFF: amici wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000756 | 4 | PASS | 1.999 | 0.06372 | 22.84 | 0.1523 | 0.3419 | 0.002442 | PASS |
| biomd0000000757 | 10 | PASS | 2.296 | 0.06552 | 25.56 | 0.2275 | 0.4214 | 0.002054 | PASS |
| biomd0000000758 | 2 | PASS | 1.649 | 0.01277 | 22.23 | 0.02647 | 0.2647 | 0.001916 | PASS |
| biomd0000000759 | 6 | PASS | 2.027 | 0.03267 | 21.77 | 0.06541 | 0.3879 | 0.001217 | PASS |
| biomd0000000760 | 2 | EXCEPTION (bngsim: RuntimeError: bngsim returned sensitivities for ['rt', 'kt', 'b', 'r0', 'r1']..., not the 9 parameters asked for) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000761 | 6 | PASS | 2.201 | 0.02075 | 22.45 | 0.03504 | 0.3489 | 0.001278 | PASS |
| biomd0000000762 | 2 | PASS | 1.443 | 0.004457 | 22.64 | 0.009775 | 0.2672 | 0.0005688 | PASS |
| biomd0000000763 | 3 | PASS | 1.749 | 0.03192 | 21.27 | 0.09208 | 0.2803 | 0.00237 | PASS |
| biomd0000000764 | 4 | PASS | 1.693 | 0.01447 | 19.92 | 0.03189 | 0.327 | 0.001261 | PASS |
| biomd0000000765 | 4 | PASS | 1.63 | 0.008334 | 24.2 | 0.01961 | 0.3032 | 0.001503 | PASS |
| biomd0000000766 | 5 | PASS | 1.898 | 0.03876 | 21.83 | 0.0743 | 0.3841 | 0.00228 | PASS |
| biomd0000000767 | 3 | PASS | 1.617 | 0.006437 | 27.77 | 0.02366 | 0.2789 | 0.0008261 | PASS |
| biomd0000000768 | 5 | PASS | 2.003 | 0.01789 | 23.08 | 0.04004 | 0.3537 | 0.0009384 | PASS |
| biomd0000000769 | 5 | PASS | 2.055 | 0.1865 | 21.87 | 0.6874 | 0.3792 | 0.003462 | PASS |
| biomd0000000770 | 4 | PASS | 1.863 | 3.314 | 22.46 | 22.01 | 0.1996 | 0.002814 | PASS |
| biomd0000000771 | 3 | PASS | 1.854 | 0.005041 | 20.99 | 0.01207 | 0.274 | 0.0006183 | PASS |
| biomd0000000773 | 3 | PASS | 2.832 | 0.03631 | 22.42 | 0.0868 | 0.2682 | 0.001057 | PASS |
| biomd0000000774 | 2 | PASS | 2.217 | 0.01686 | 22.5 | 0.04702 | 0.3149 | 0.001031 | PASS |
| biomd0000000775 | 4 | PASS | 2.128 | 0.01066 | 28.23 | 0.01537 | 0.3434 | 0.001933 | PASS |
| biomd0000000776 | 2 | PASS | 1.95 | 0.004508 | 23.21 | 0.009651 | 0.3395 | 0.0008111 | PASS |
| biomd0000000777 | 3 | PASS | 1.823 | 0.003136 | 21.63 | 0.01011 | 0.3126 | 0.0005395 | PASS |
| biomd0000000778 | 3 | PASS | 1.634 | 0.04722 | 20.93 | 0.09023 | 0.304 | 0.002806 | PASS |
| biomd0000000779 | 6 | PASS | 2.885 | 0.04095 | 23.57 | 0.06711 | 0.321 | 0.001102 | PASS |
| biomd0000000780 | 4 | PASS | 1.794 | 0.01291 | 22.33 | 0.07072 | 0.3206 | 0.0009707 | PASS |
| biomd0000000781 | 3 | PASS | 1.697 | 0.007665 | 19.71 | 0.04018 | 0.2738 | 0.0009363 | PASS |
| biomd0000000782 | 2 | PASS | 1.77 | 0.007135 | 23.03 | 0.03876 | 0.2779 | 0.001175 | PASS |
| biomd0000000783 | 3 | PASS | 1.383 | 0.1561 | 22.74 | 0.2731 | 0.2603 | 0.007334 | PASS |
| biomd0000000784 | 3 | PASS | 2.924 | 0.0267 | 23.34 | 0.01998 | 0.2551 | 0.0009411 | PASS |
| biomd0000000785 | 2 | PASS | 1.408 | 0.02081 | 23.4 | 0.05401 | 0.2331 | 0.002871 | PASS |
| biomd0000000786 | 16 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000787 | 2 | PASS | 1.669 | 0.05012 | 27.43 | 0.0846 | 0.3047 | 0.007615 | PASS |
| biomd0000000788 | 8 | PASS | 1.867 | 0.04624 | 20.33 | 0.08417 | 0.3307 | 0.002287 | PASS |
| biomd0000000789 | 4 | REFERENCE_FAILED (amici: SBMLException: Event virus_treatment_1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000790 | 4 | PASS | 1.813 | 0.12 | 21.1 | 0.2714 | 0.4125 | 0.00327 | PASS |
| biomd0000000791 | 5 | REFERENCE_FAILED (amici: SBMLException: Event vaccine_administration has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000792 | 6 | PASS | 1.774 | 0.0366 | 20.57 | 0.1755 | 0.3058 | 0.001305 | PASS |
| biomd0000000793 | 2 | PASS | 1.678 | 0.00315 | 21.65 | 0.008064 | 0.2665 | 0.0008097 | PASS |
| biomd0000000794 | 17 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000795 | 2 | PASS | 1.602 | 0.003143 | 20.73 | 0.007516 | 0.2654 | 0.0005771 | PASS |
| biomd0000000796 | 5 | PASS | 2.001 | 0.01847 | 21.69 | 0.09052 | 0.3194 | 0.001012 | PASS |
| biomd0000000797 | 4 | PASS | 1.853 | 0.02458 | 20.36 | 0.1047 | 0.3264 | 0.001489 | PASS |
| biomd0000000798 | 5 | PASS | 1.344 | 0.0115 | 19.73 | 0.07291 | 0.2767 | 0.0009646 | PASS |
| biomd0000000799 | 2 | PASS | 1.328 | 0.002534 | 22.33 | 0.006855 | 0.2427 | 0.0006057 | PASS |
| biomd0000000800 | 3 | PASS | 1.857 | 0.009441 | 22.23 | 0.04497 | 0.3441 | 0.0008389 | PASS |
| biomd0000000801 | 4 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it branches on a rate-law condition wh) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000802 | 4 | PASS | 1.743 | 0.008143 | 22.93 | 0.05471 | 0.3009 | 0.001 | PASS |
| biomd0000000804 | 3 | PASS | 2.189 | 0.006303 | 22.83 | 0.01085 | 0.3516 | 0.0006725 | PASS |
| biomd0000000805 | 4 | PASS | 1.553 | 0.01013 | 22.7 | 0.018 | 0.3402 | 0.001398 | PASS |
| biomd0000000806 | 6 | PASS | 2.673 | 0.0838 | 27.04 | 0.1592 | 0.4577 | 0.00409 | PASS |
| biomd0000000807 | 3 | PASS | 1.888 | 0.009244 | 25.58 | 0.07414 | 0.3886 | 0.0006898 | PASS |
| biomd0000000808 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000809 | 4 | PASS | 2.401 | 0.007503 | 24.93 | 0.01707 | 0.3977 | 0.0007325 | PASS |
| biomd0000000810 | 14 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000811 | 6 | PASS | 3.278 | 0.08689 | 21.93 | 0.3318 | 0.3498 | 0.001439 | PASS |
| biomd0000000812 | 6 | PASS | 1.704 | 0.004733 | 23.14 | 0.01025 | 0.3457 | 0.0007092 | PASS |
| biomd0000000813 | 3 | PASS | 1.852 | 0.01097 | 21.38 | 0.07178 | 0.2977 | 0.001052 | PASS |
| biomd0000000814 | 3 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000815 | 2 | PASS |  |  |  |  | 0.3061 | 0.00126 | PASS |
| biomd0000000816 | 8 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000817 | 8 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000818 | 11 | PASS | 1.642 | 0.07918 | 26.58 | 0.1052 | 0.2984 | 0.005678 | PASS |
| biomd0000000819 | 11 | PASS | 3.61 | 0.1814 | 22.36 | 0.3203 | 0.4787 | 0.002832 | PASS |
| biomd0000000820 | 7 | PASS | 1.97 | 0.01839 | 27.84 | 0.07376 | 0.3321 | 0.002762 | PASS |
| biomd0000000821 | 3 | PASS | 1.73 | 0.009933 | 21.71 | 0.03531 | 0.3104 | 0.001131 | PASS |
| biomd0000000822 | 8 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000823 | 16 | PASS | 2.138 | 1.112 | 26.19 | 1.675 | 0.2845 | 0.0131 | PASS |
| biomd0000000824 | 2 | PASS | 1.457 | 0.00374 | 21.44 | 0.007148 | 0.2634 | 0.0006161 | PASS |
| biomd0000000825 | 3 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000826 | 13 | PASS | 4.373 | 1.071 | 23.55 | 1.948 | 0.4446 | 0.01008 | PASS |
| biomd0000000827 | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000828 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000829 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000830 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000831 | 3 | PASS | 1.371 | 0.02037 | 23.79 | 0.02406 | 0.2765 | 0.002338 | PASS |
| biomd0000000832 | 20 | PASS | 3.215 | 0.6385 | 23.76 | 2.389 | 0.4093 | 0.007833 | PASS |
| biomd0000000833 | 61 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000834 | 75 | PASS | 9.341 | 1.853 | 31.3 | 2.41 | 1.723 | 0.0221 | PASS |
| biomd0000000835 | 55 | PASS | 41.62 | 14.91 | 68.67 | 2.74 | 13.97 | 0.0158 | PASS |
| biomd0000000836 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000837 | 8 | PASS | 2.997 | 0.05148 | 27.19 | 0.1586 | 0.3548 | 0.002202 | PASS |
| biomd0000000838 | 3 | PASS | 1.813 | 0.007336 | 22.57 | 0.04023 | 0.3672 | 0.0008863 | PASS |
| biomd0000000839 | 8 | PASS | 2.447 | 0.1308 | 23.52 | 0.3448 | 0.399 | 0.006154 | PASS |
| biomd0000000840 | 5 | PASS | 1.48 | 0.009339 | 21.49 | 0.06714 | 0.3377 | 0.001017 | PASS |
| biomd0000000842 | 21 | PASS | 2.345 | 0.04543 | 22.17 | 0.0999 | 0.3146 | 0.001372 | PASS |
| biomd0000000843 | 10 | PASS | 2.196 | 0.03108 | 19.94 | 0.1747 | 0.3661 | 0.001588 | PASS |
| biomd0000000844 | 9 | PASS | 4.697 | 11.94 | 23.1 | 4.374 | 0.5072 | 0.0461 | PASS |
| biomd0000000845 | 3 | PASS | 1.526 | 0.05883 | 22.17 | 0.1413 | 0.2495 | 0.007921 | PASS |
| biomd0000000846 | 3 | PASS | 1.24 | 0.005378 | 20.8 | 0.01949 | 0.2713 | 0.0008453 | PASS |
| biomd0000000848 | 9 | PASS | 2.323 | 0.0544 | 21.57 | 0.2648 | 0.365 | 0.001556 | PASS |
| biomd0000000849 | 23 | BAD_TEST (amici, bngsim: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000850 | 3 | PASS | 2.034 | 0.007036 | 24.22 | 0.03806 | 0.2869 | 0.001261 | PASS |
| biomd0000000851 | 5 | PASS | 1.545 | 0.002468 | 24.32 | 0.004248 | 0.2815 | 0.0006413 | PASS |
| biomd0000000852 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -3) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000853 | 9 | PASS | 2.024 | 0.03794 | 27 | 0.219 | 0.4145 | 0.002585 | PASS |
| biomd0000000854 | 4 | PASS | 1.478 | 0.004409 | 24.17 | 0.02994 | 0.2914 | 0.0008872 | PASS |
| biomd0000000855 | 4 | PASS | 3.349 | 0.04424 | 22.36 | 0.1836 | 0.2895 | 0.001336 | PASS |
| biomd0000000856 | 26 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000857 | 10 | PASS | 2.317 | 0.3524 | 29.48 | 0.7609 | 0.3117 | 0.007096 | PASS |
| biomd0000000858 | 10 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000859 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000860 | 4 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000861 | 26 | PASS | 3.047 | 0.1242 | 29.03 | 0.992 | 0.3977 | 0.002527 | PASS |
| biomd0000000862 | 9 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000863 | 6 | PASS | 3.589 | 0.02022 | 27.17 | 0.03574 | 0.3486 | 0.0008104 | PASS |
| biomd0000000864 | 7 | PASS | 1.638 | 0.01011 | 22.6 | 0.01819 | 0.3012 | 0.001544 | PASS |
| biomd0000000867 | 10 | PASS | 2.874 | 0.1167 | 22.99 | 0.4757 | 0.2962 | 0.001977 | PASS |
| biomd0000000872 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000873 | 42 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000874 | 4 | PASS | 1.874 | 0.0119 | 23.36 | 0.03584 | 0.3536 | 0.001233 | PASS |
| biomd0000000875 | 4 | PASS | 1.6 | 0.004491 | 24.33 | 0.01283 | 0.2556 | 0.0007268 | PASS |
| biomd0000000876 | 4 | PASS | 1.606 | 0.1656 | 22.18 | 0.3179 | 0.2781 | 0.01242 | PASS |
| biomd0000000877 | 4 | PASS | 1.594 | 0.01177 | 21.64 | 0.0653 | 0.3108 | 0.001134 | PASS |
| biomd0000000878 | 3 | PASS | 1.898 | 1.857 | 21.77 | 2.74 | 0.2327 | 0.09011 | PASS |
| biomd0000000879 | 3 | PASS | 1.844 | 0.0731 | 30.52 | 0.1217 | 0.3538 | 0.01131 | PASS |
| biomd0000000880 | 4 | PASS | 2.434 | 0.01175 | 21.83 | 0.06272 | 0.45 | 0.000935 | PASS |
| biomd0000000882 | 3 | PASS | 1.52 | 0.002246 | 19.65 | 0.005354 | 0.267 | 0.0005177 | PASS |
| biomd0000000883 | 75 | PASS | 5.051 | 3.149 | 38.27 | 10.68 | 0.9123 | 0.01867 | PASS |
| biomd0000000884 | 3 | PASS | 1.687 | 0.01186 | 25.25 | 0.06272 | 0.3252 | 0.001477 | PASS |
| biomd0000000885 | 4 | PASS | 1.613 | 0.01074 | 21.69 | 0.06316 | 0.2979 | 0.001265 | PASS |
| biomd0000000886 | 5 | PASS | 1.906 | 0.03457 | 20.96 | 0.1375 | 0.3261 | 0.001854 | PASS |
| biomd0000000887 | 4 | PASS | 1.292 | 0.007791 | 22.08 | 0.05501 | 0.2757 | 0.0009147 | PASS |
| biomd0000000888 | 4 | PASS | 1.905 | 0.02147 | 22.58 | 0.05759 | 0.3086 | 0.00136 | PASS |
| biomd0000000889 | 12 | PASS | 6.419 | 0.3259 | 22.98 | 0.4318 | 0.3585 | 0.001926 | PASS |
| biomd0000000890 | 3 | PASS | 1.961 | 0.0159 | 24.4 | 0.04777 | 0.2757 | 0.001052 | PASS |
| biomd0000000891 | 3 | PASS | 1.853 | 0.008536 | 20.57 | 0.0171 | 0.3074 | 0.000761 | PASS |
| biomd0000000892 | 4 | PASS | 2.014 | 0.00738 | 21.46 | 0.01525 | 0.3665 | 0.0007377 | PASS |
| biomd0000000893 | 3 | PASS | 1.53 | 0.1815 | 24.01 | 0.33 | 0.2518 | 0.02135 | PASS |
| biomd0000000894 | 3 | PASS | 1.723 | 0.008731 | 23.46 | 0.02008 | 0.3017 | 0.001156 | PASS |
| biomd0000000895 | 9 | PASS | 3.743 | 0.4575 | 24.18 | 0.6505 | 0.3752 | 0.003685 | PASS |
| biomd0000000896 | 9 | PASS | 1.908 | 0.03649 | 27.32 | 0.1856 | 0.3869 | 0.003016 | PASS |
| biomd0000000897 | 2 | PASS | 1.761 | 0.003677 | 22.07 | 0.00889 | 0.2624 | 0.000465 | PASS |
| biomd0000000898 | 5 | PASS | 2.686 | 0.03788 | 24 | 0.1111 | 0.4087 | 0.001504 | PASS |
| biomd0000000899 | 12 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000900 | 3 | PASS | 1.694 | 0.1119 | 22.29 | 0.2201 | 0.2829 | 0.009783 | PASS |
| biomd0000000901 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000903 | 5 | PASS | 2.132 | 0.0346 | 21.66 | 0.157 | 0.3807 | 0.001101 | PASS |
| biomd0000000904 | 4 | PASS | 2.359 | 0.02541 | 22.02 | 0.08047 | 0.3409 | 0.001208 | PASS |
| biomd0000000905 | 5 | PASS | 1.713 | 0.0108 | 21.29 | 0.02209 | 0.3333 | 0.0008679 | PASS |
| biomd0000000906 | 3 | PASS | 1.511 | 0.005489 | 21.83 | 0.01201 | 0.2814 | 0.0005913 | PASS |
| biomd0000000907 | 34 | PASS | 4.034 | 0.06215 | 22.73 | 0.1691 | 0.5722 | 0.001196 | PASS |
| biomd0000000908 | 7 | PASS | 2.66 | 0.05109 | 22.37 | 0.2679 | 0.2742 | 0.001583 | PASS |
| biomd0000000909 | 4 | PASS | 1.835 | 0.01461 | 23.06 | 0.07876 | 0.3351 | 0.001005 | PASS |
| biomd0000000910 | 3 | PASS | 1.449 | 0.01082 | 23.17 | 0.02097 | 0.2887 | 0.0008752 | PASS |
| biomd0000000911 | 3 | PASS | 1.829 | 0.008078 | 23.08 | 0.04687 | 0.2887 | 0.0009173 | PASS |
| biomd0000000912 | 3 | PASS | 1.667 | 0.05776 | 23.49 | 0.1498 | 0.2874 | 0.004752 | PASS |
| biomd0000000913 | 6 | PASS | 2.462 | 0.04118 | 22.61 | 0.1817 | 0.3902 | 0.001243 | PASS |
| biomd0000000914 | 5 | PASS | 2.016 | 0.01547 | 21.35 | 0.05052 | 0.3339 | 0.001254 | PASS |
| biomd0000000915 | 10 | PASS | 1.77 | 0.003028 | 21.52 | 0.03012 | 0.2969 | 0.0007649 | PASS |
| biomd0000000916 | 5 | PASS | 1.714 | 0.005457 | 24.14 | 0.01272 | 0.2687 | 0.001083 | PASS |
| biomd0000000917 | 3 | PASS | 2.001 | 0.08622 | 23.03 | 0.2546 | 0.3005 | 0.004606 | PASS |
| biomd0000000918 | 8 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000920 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000921 | 5 | PASS | 1.877 | 0.03762 | 22.05 | 0.1466 | 0.3565 | 0.001813 | PASS |
| biomd0000000922 | 3 | PASS | 1.771 | 0.00856 | 22.86 | 0.06262 | 0.3782 | 0.001103 | PASS |
| biomd0000000923 | 4 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000924 | 6 | PASS | 2.602 | 0.05394 | 21.52 | 0.1015 | 0.3628 | 0.00168 | PASS |
| biomd0000000925 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000926 | 8 | PASS | 6.939 | 0.4361 | 27.67 | 0.7216 | 0.6141 | 0.002812 | PASS |
| biomd0000000928 | 4 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000929 | 5 | PASS | 2.836 | 0.1103 | 22.39 | 0.2501 | 0.3272 | 0.001593 | PASS |
| biomd0000000930 | 4 | PASS | 1.731 | 0.007402 | 20.78 | 0.02102 | 0.3181 | 0.0006362 | PASS |
| biomd0000000931 | 3 | PASS | 3.047 | 0.08267 | 22.7 | 0.1016 | 0.2356 | 0.001375 | PASS |
| biomd0000000932 | 4 | PASS | 1.753 | 0.02626 | 21.79 | 0.05779 | 0.288 | 0.003192 | PASS |
| biomd0000000933 | 3 | PASS | 1.572 | 0.01214 | 21.72 | 0.03039 | 0.2877 | 0.003603 | PASS |
| biomd0000000934 | 16 | PASS | 1.94 | 0.03477 | 20.95 | 0.073 | 0.399 | 0.001345 | PASS |
| biomd0000000935 | 2 | PASS | 1.884 | 0.02592 | 21.45 | 0.02287 | 0.2586 | 0.001168 | PASS |
| biomd0000000936 | 1 | PASS | 1.581 | 0.005864 | 20.79 | 0.0082 | 0.2487 | 0.0007747 | PASS |
| biomd0000000937 | 3 | PASS | 2.553 | 0.1298 | 20.61 | 0.07969 | 0.3166 | 0.00293 | PASS |
| biomd0000000938 | 5 | PASS | 2.007 | 0.04272 | 28.99 | 0.06677 | 0.3232 | 0.002517 | PASS |
| biomd0000000939 | 60 | PASS | 6.36 | 2.983 | 24.37 | 9.059 | 0.9163 | 0.01122 | PASS |
| biomd0000000940 | 20 | PASS | 2.59 | 0.1745 | 19.89 | 0.8173 | 0.3418 | 0.002962 | PASS |
| biomd0000000941 | 8 | PASS | 2.014 | 0.2391 | 29.42 | 0.4653 | 0.3493 | 0.007577 | PASS |
| biomd0000000942 | 18 | PASS | 2.493 | 0.1693 | 27.18 | 0.1919 | 0.4526 | 0.003313 | PASS |
| biomd0000000943 | 52 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000944 | 3 | PASS | 1.692 | 0.07207 | 22.46 | 0.1214 | 0.2672 | 0.004675 | PASS |
| biomd0000000945 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000946 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000947 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000948 | 6 | PASS | 1.95 | 0.01396 | 25.76 | 0.04415 | 0.3692 | 0.002316 | PASS |
| biomd0000000949 | 7 | PASS |  |  |  |  | 2.308 | 0.00222 | PASS |
| biomd0000000950 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000951 | 34 | DIFF: both wrong (tight tolerance (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000952 | 15 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000953 | 27 | PASS | 3.491 | 0.401 | 27.23 | 1.086 | 0.4478 | 0.005259 | PASS |
| biomd0000000954 | 25 | PASS | 3.893 | 0.5381 | 27 | 0.6092 | 0.6132 | 0.007855 | PASS |
| biomd0000000959 | 41 | PASS | 3.332 | 1.132 | 21.01 | 4.165 | 0.4824 | 0.009252 | PASS |
| biomd0000000965 | 5 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000966 | 7 | PASS | 1.469 | 0.007908 | 21.99 | 0.03572 | 0.2972 | 0.0009874 | PASS |
| biomd0000000967 | 4 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol pi with value pi, but pi is a reserved symbol in AMICI. This can be fix) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000968 | 10 | PASS | 1.423 | 0.01235 | 27.64 | 0.01985 | 0.2811 | 0.001246 | PASS |
| biomd0000000973 | 2 | PASS | 1.738 | 0.002904 | 22.91 | 0.006043 | 0.2461 | 0.0005813 | PASS |
| biomd0000000975 | 19 | PASS | 5.154 | 1.031 | 26.94 | 0.8206 | 0.6844 | 0.007893 | PASS |
| biomd0000000979 | 5 | PASS | 1.361 | 0.008166 | 28.02 | 0.0357 | 0.2556 | 0.001287 | PASS |
| biomd0000000985 | 7 | PASS | 1.745 | 0.009301 | 21.71 | 0.02311 | 0.3644 | 0.001098 | PASS |
| biomd0000000986 | 8 | PASS | 1.661 | 0.005471 | 22.04 | 0.01657 | 0.28 | 0.001484 | PASS |
| biomd0000000987 | 9 | PASS | 1.375 | 0.009405 | 22.37 | 0.0375 | 0.3215 | 0.001109 | PASS |
| biomd0000000989 | 23 | PASS | 4.313 | 0.4698 | 23.73 | 1.379 | 0.4873 | 0.005236 | PASS |
| biomd0000000990 | 23 | PASS | 4.263 | 0.4744 | 23.43 | 1.416 | 0.4921 | 0.005138 | PASS |
| biomd0000000994 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000995 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000996 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000997 | 23 | PASS | 4.386 | 0.2868 | 22.7 | 0.5677 | 0.4775 | 0.003506 | PASS |
| biomd0000000998 | 23 | PASS | 4.381 | 0.4066 | 24.6 | 1.204 | 0.4882 | 0.004774 | PASS |
| biomd0000000999 | 23 | PASS | 4.36 | 0.4299 | 24.92 | 1.289 | 0.5752 | 0.00447 | PASS |
| biomd0000001000 | 23 | PASS | 3.819 | 0.4734 | 23.86 | 1.263 | 0.4904 | 0.00655 | PASS |
| biomd0000001001 | 23 | PASS | 3.93 | 0.4502 | 20.43 | 1.346 | 0.4872 | 0.005684 | PASS |
| biomd0000001002 | 23 | PASS | 4.35 | 0.4234 | 23.53 | 1.224 | 0.4867 | 0.005411 | PASS |
| biomd0000001003 | 23 | PASS | 4.533 | 0.4597 | 22.93 | 1.271 | 0.4874 | 0.00582 | PASS |
| biomd0000001004 | 10 | PASS | 1.686 | 0.0274 | 21.43 | 0.1379 | 0.2803 | 0.001607 | PASS |
| biomd0000001005 | 41 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001006 | 10 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001007 | 4 | PASS | 2.818 | 0.2887 | 26.61 | 0.2799 | 0.2669 | 0.007863 | PASS |
| biomd0000001009 | 6 | PASS | 3.462 | 0.168 | 28.33 | 0.2302 | 0.3598 | 0.005334 | PASS |
| biomd0000001010 | 3 | PASS | 3.182 | 0.08867 | 28.67 | 0.1083 | 0.403 | 0.004004 | PASS |
| biomd0000001011 | 3 | PASS | 1.579 | 0.005022 | 21.39 | 0.02159 | 0.2569 | 0.001016 | PASS |
| biomd0000001012 | 4 | PASS | 1.941 | 0.03088 | 22.99 | 0.1043 | 0.2992 | 0.00349 | PASS |
| biomd0000001013 | 2 | PASS | 1.734 | 0.005158 | 23.09 | 0.02711 | 0.2559 | 0.0008248 | PASS |
| biomd0000001014 | 5 | PASS | 1.695 | 0.02744 | 21.09 | 0.1111 | 0.2941 | 0.00221 | PASS |
| biomd0000001015 | 6 | PASS | 1.892 | 0.02786 | 21.23 | 0.1297 | 0.313 | 0.001383 | PASS |
| biomd0000001016 | 8 | PASS | 1.486 | 0.02134 | 25.33 | 0.1385 | 0.2781 | 0.001499 | PASS |
| biomd0000001017 | 13 | PASS | 1.933 | 0.02787 | 27.88 | 0.2743 | 0.3305 | 0.001229 | PASS |
| biomd0000001018 | 22 | PASS | 2.19 | 0.06941 | 24.56 | 0.5099 | 0.4577 | 0.001937 | PASS |
| biomd0000001019 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001020 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001021 | 7 | PASS | 1.54 | 0.01718 | 21.71 | 0.04962 | 0.297 | 0.001437 | PASS |
| biomd0000001022 | 4 | PASS | 1.625 | 0.01652 | 21.97 | 0.05736 | 0.2638 | 0.001809 | PASS |
| biomd0000001023 | 3 | PASS | 1.769 | 0.01129 | 23.52 | 0.02486 | 0.3077 | 0.0009049 | PASS |
| biomd0000001024 | 2 | PASS | 1.855 | 0.0169 | 21.3 | 0.05339 | 0.2748 | 0.003172 | PASS |
| biomd0000001025 | 4 | PASS | 2.035 | 0.02815 | 27.63 | 0.07271 | 0.3078 | 0.003065 | PASS |
| biomd0000001026 | 1 | PASS | 1.796 | 0.002488 | 28.78 | 0.01582 | 0.3159 | 0.000822 | PASS |
| biomd0000001027 | 20 | PASS | 4.303 | 0.163 | 28.06 | 1.411 | 0.4679 | 0.006294 | PASS |
| biomd0000001028 | 21 | PASS | 4.754 | 0.1171 | 29.58 | 1.119 | 0.4939 | 0.005481 | PASS |
| biomd0000001029 | 21 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000001030 | 3 | PASS | 1.405 | 0.007011 | 27.89 | 0.03704 | 0.3118 | 0.001532 | PASS |
| biomd0000001031 | 3 | PASS | 1.405 | 0.004463 | 22.26 | 0.02226 | 0.2929 | 0.00111 | PASS |
| biomd0000001032 | 4 | PASS | 1.603 | 0.007606 | 23.84 | 0.03588 | 0.2795 | 0.002367 | PASS |
| biomd0000001033 | 6 | PASS | 2.099 | 0.1101 | 22.18 | 0.342 | 0.3834 | 0.002527 | PASS |
| biomd0000001034 | 4 | PASS | 2.099 | 0.008925 | 22.88 | 0.05919 | 0.3286 | 0.0009212 | PASS |
| biomd0000001035 | 4 | PASS | 1.547 | 0.01154 | 21.87 | 0.06594 | 0.2696 | 0.00106 | PASS |
| biomd0000001036 | 3 | PASS | 1.8 | 0.01366 | 22.13 | 0.07848 | 0.2808 | 0.001314 | PASS |
| biomd0000001037 | 2 | PASS | 1.52 | 0.0036 | 21.28 | 0.007882 | 0.3645 | 0.0005986 | PASS |
| biomd0000001038 | 3 | PASS | 1.53 | 0.01133 | 21.44 | 0.0521 | 0.2852 | 0.001065 | PASS |
| biomd0000001039 | 20 | PASS | 3.74 | 0.2193 | 28.77 | 1.524 | 0.469 | 0.006794 | PASS |
| biomd0000001040 | 1 | PASS | 1.434 | 0.003319 | 27.58 | 0.01891 | 0.2825 | 0.001211 | PASS |
| biomd0000001041 | 4 | PASS | 2.065 | 0.01409 | 21.62 | 0.05075 | 0.3194 | 0.001297 | PASS |
| biomd0000001042 | 6 | PASS | 2.691 | 0.2324 | 22.43 | 0.3066 | 0.3019 | 0.002488 | PASS |
| biomd0000001043 | 4 | PASS | 1.815 | 0.01775 | 27.27 | 0.06157 | 0.3392 | 0.004007 | PASS |
| biomd0000001044 | 30 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001047 | 4 | PASS | 2.123 | 0.00968 | 23.23 | 0.04067 | 0.3219 | 0.001464 | PASS |
| biomd0000001048 | 3 | PASS | 1.935 | 0.008659 | 21.74 | 0.05086 | 0.314 | 0.0009224 | PASS |
| biomd0000001052 | 3 | PASS | 1.878 | 0.007387 | 22.46 | 0.01461 | 0.3421 | 0.0006204 | PASS |
| biomd0000001053 | 6 | PASS | 1.49 | 0.03685 | 22.12 | 0.1001 | 0.3101 | 0.002814 | PASS |
| biomd0000001054 | 7 | PASS | 0.4134 | 0.01179 | 22.96 | 0.09742 | 0.3459 | 0.001231 | PASS |
| biomd0000001055 | 19 | PASS | 2.725 | 0.05444 | 22.21 | 0.1467 | 0.3231 | 0.001769 | PASS |
| biomd0000001056 | 3 | PASS | 1.635 | 0.007452 | 22.17 | 0.034 | 0.2743 | 0.001176 | PASS |
| biomd0000001057 | 2 | PASS | 1.864 | 0.007954 | 21.71 | 0.03171 | 0.2712 | 0.001013 | PASS |
| biomd0000001058 | 10 | PASS | 5.424 | 0.4841 | 23.05 | 0.4873 | 0.7106 | 0.007031 | PASS |
| biomd0000001059 | 10 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'cascade__1' has a st) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001060 | 2 | PASS | 2.557 | 0.03941 | 21.37 | 0.03236 | 0.206 | 0.001104 | PASS |
| biomd0000001065 | 148 | PASS | 35.53 | 26.23 | 71.93 | 5.146 | 6.921 | 0.04067 | PASS |
| biomd0000001072 | 6 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001077 | 15 | PASS | 2.797 | 0.05226 | 25.5 | 0.1832 | 0.3206 | 0.001588 | PASS |

Structure not shown on 34 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

