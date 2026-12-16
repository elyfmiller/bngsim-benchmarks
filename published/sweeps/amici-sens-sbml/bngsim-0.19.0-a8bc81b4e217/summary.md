## amici-sens-sbml: BNGsim vs AMICI: ODE and forward sensitivities on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 130, DIFF 31, EXCEPTION 11, PASS 718, REFERENCE_FAILED 60, TIMEOUT 1, UNSUPPORTED 41.
DIFF attributions by the sweep's checks: attributed: amici 12, attributed: bngsim 13, attributed: both 1, unattributed 5.
Timed where both agreed: 713 models.
- other/bngsim warm solve, geometric mean 3.71 (95% CI 3.49-3.95; 713 models)
- other/bngsim pre-simulation, geometric mean 10 (95% CI 9.65-10.5; 712 models; 1 left out, whose compile came from a stored build, measured where it was built)
- other_ode/bngsim_ode warm solve, geometric mean 7.23 (95% CI 6.76-7.72; 713 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | bngsim_ode pre-sim s | bngsim_ode solve s | timing |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| biomd0000000001 | 12 | PASS | 1.883 | 0.04784 | 27.08 | 0.4933 | 0.0487 | 0.003258 | PASS |
| biomd0000000002 | 13 | PASS | 0.5674 | 0.03253 | 25.47 | 0.4068 | 0.04671 | 0.001357 | PASS |
| biomd0000000003 | 3 | PASS | 1.791 | 0.01303 | 24.06 | 0.05897 | 0.03048 | 0.001666 | PASS |
| biomd0000000004 | 5 | PASS | 1.987 | 0.01377 | 23.03 | 0.08072 | 0.03218 | 0.001661 | PASS |
| biomd0000000005 | 9 | PASS | 1.83 | 0.03319 | 28.83 | 0.1137 | 0.0319 | 0.003944 | PASS |
| biomd0000000006 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000007 | 22 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000008 | 5 | PASS | 1.903 | 0.01954 | 24.89 | 0.1181 | 0.04029 | 0.001455 | PASS |
| biomd0000000009 | 26 | PASS | 1.924 | 0.06461 | 24.93 | 0.5592 | 0.06071 | 0.002581 | PASS |
| biomd0000000010 | 8 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000011 | 22 | PASS | 2.695 | 0.04698 | 22.74 | 0.5516 | 0.06567 | 0.001615 | PASS |
| biomd0000000012 | 6 | PASS | 2.878 | 0.01767 | 22.93 | 0.06333 | 0.0432 | 0.00221 | PASS |
| biomd0000000013 | 27 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000014 | 86 | PASS | 11.85 | 2.431 | 28.2 | 15.69 | 0.311 | 0.01327 | PASS |
| biomd0000000015 | 18 | PASS | 5.008 | 1.864 | 28.03 | 1.845 | 0.07112 | 0.007445 | PASS |
| biomd0000000016 | 7 | PASS | 2.244 | 0.02584 | 26.47 | 0.1165 | 0.03667 | 0.001751 | PASS |
| biomd0000000017 | 19 | PASS | 5.586 | 0.4224 | 32.65 | 1.252 | 0.06173 | 0.005772 | PASS |
| biomd0000000018 | 33 | PASS | 5.274 | 0.6581 | 36.22 | 2.82 | 0.1062 | 0.005132 | PASS |
| biomd0000000019 | 100 | PASS | 9.927 | 3.043 | 47.62 | 11.13 | 0.2363 | 0.04876 | PASS |
| biomd0000000020 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000021 | 10 | PASS | 3.049 | 0.1086 | 23.68 | 0.4466 | 0.04377 | 0.003149 | PASS |
| biomd0000000022 | 13 | PASS | 3.861 | 0.2644 | 27.22 | 0.7238 | 0.05371 | 0.003858 | PASS |
| biomd0000000023 | 13 | PASS | 4.346 | 0.1217 | 33.38 | 0.6183 | 0.05213 | 0.003124 | PASS |
| biomd0000000026 | 11 | PASS | 1.551 | 0.01864 | 25.55 | 0.1791 | 0.02968 | 0.001359 | PASS |
| biomd0000000027 | 5 | PASS | 1.841 | 0.007764 | 26.73 | 0.05506 | 0.0262 | 0.001119 | PASS |
| biomd0000000028 | 16 | PASS | 0.5855 | 0.04924 | 23.27 | 0.393 | 0.04988 | 0.001964 | PASS |
| biomd0000000029 | 6 | PASS | 2.765 | 0.01633 | 29.24 | 0.09777 | 0.02647 | 0.001475 | PASS |
| biomd0000000030 | 18 | PASS | 0.6269 | 0.05999 | 25.15 | 0.5331 | 0.05461 | 0.002139 | PASS |
| biomd0000000031 | 6 | PASS | 2.095 | 0.007632 | 28.75 | 0.06275 | 0.0246 | 0.001165 | PASS |
| biomd0000000032 | 37 | PASS | 2.248 | 0.7162 | 28.47 | 2.115 | 0.0672 | 0.0184 | PASS |
| biomd0000000033 | 32 | PASS | 3.477 | 0.3589 | 29.15 | 1.613 | 0.05221 | 0.009342 | PASS |
| biomd0000000035 | 10 | PASS | 2.268 | 0.05121 | 26.39 | 0.2283 | 0.03554 | 0.003113 | PASS |
| biomd0000000036 | 3 | PASS | 1.949 | 0.0206 | 28.99 | 0.0535 | 0.02346 | 0.001714 | PASS |
| biomd0000000037 | 12 | PASS | 1.812 | 0.01833 | 26.24 | 0.143 | 0.03166 | 0.001741 | PASS |
| biomd0000000038 | 17 | PASS | 2.256 | 0.04833 | 27.52 | 0.3352 | 0.03526 | 0.002846 | PASS |
| biomd0000000039 | 5 | PASS | 2.472 | 0.07118 | 22.53 | 0.1221 | 0.02489 | 0.002714 | PASS |
| biomd0000000040 | 5 | REFERENCE_FAILED (amici: SBMLException: StoichiometryMath is currently not supported for species references.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000041 | 10 | PASS | 2.913 | 0.06876 | 24.35 | 0.2725 | 0.03209 | 0.003109 | PASS |
| biomd0000000042 | 15 | PASS | 2.061 | 1.061 | 23.59 | 1.427 | 0.03771 | 0.02782 | PASS |
| biomd0000000043 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000044 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000045 | 4 | PASS | 2.274 | 0.01383 | 22.36 | 0.08304 | 0.03144 | 0.001485 | PASS |
| biomd0000000046 | 16 | PASS | 1.516 | 0.0154 | 26.58 | 0.2184 | 0.03861 | 0.001201 | PASS |
| biomd0000000047 | 2 | PASS | 2.172 | 0.01342 | 26.76 | 0.06037 | 0.02316 | 0.001427 | PASS |
| biomd0000000048 | 23 | PASS | 2.009 | 0.1221 | 25.04 | 1.023 | 0.06894 | 0.002961 | PASS |
| biomd0000000049 | 99 | PASS | 5.674 | 2.706 | 30.65 | 18.82 | 0.2396 | 0.01072 | PASS |
| biomd0000000050 | 14 | PASS | 2.049 | 0.01482 | 25.22 | 0.1911 | 0.03127 | 0.001203 | PASS |
| biomd0000000051 | 18 | PASS | 8.215 | 3.61 | 31.46 | 2.536 | 0.1375 | 0.01114 | PASS |
| biomd0000000052 | 11 | PASS | 1.542 | 0.00874 | 22.02 | 0.1187 | 0.02156 | 0.0009974 | PASS |
| biomd0000000053 | 6 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000054 | 3 | PASS | 2.3 | 0.02895 | 24.96 | 0.06335 | 0.0335 | 0.002331 | PASS |
| biomd0000000055 | 13 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000056 | 54 | PASS | 11.5 | 2.154 | 45.96 | 4.703 | 0.2405 | 0.02418 | PASS |
| biomd0000000057 | 6 | PASS | 2.534 | 0.03274 | 23.13 | 0.1763 | 0.04264 | 0.002257 | PASS |
| biomd0000000058 | 4 | PASS | 2.881 | 0.0543 | 24.15 | 0.1558 | 0.03193 | 0.002467 | PASS |
| biomd0000000059 | 6 | PASS | 9.146 | 0.2848 | 26.95 | 0.4338 | 0.1798 | 0.004043 | PASS |
| biomd0000000060 | 4 | PASS | 2.061 | 0.01297 | 25.43 | 0.05637 | 0.01731 | 0.001582 | PASS |
| biomd0000000061 | 25 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000062 | 4 | PASS | 2.011 | 0.01583 | 22.32 | 0.04982 | 0.02913 | 0.001382 | PASS |
| biomd0000000063 | 9 | PASS | 12.75 | 1.336 | 56.16 | 0.5281 | 0.09953 | 0.006204 | PASS |
| biomd0000000064 | 26 | PASS | 12.76 | 1.619 | 35.07 | 2.35 | 0.1347 | 0.01627 | PASS |
| biomd0000000065 | 9 | PASS | 2.729 | 0.03596 | 27.38 | 0.2011 | 0.04187 | 0.002273 | PASS |
| biomd0000000066 | 11 | PASS | 4.784 | 0.2905 | 26.39 | 0.5129 | 0.03841 | 0.002722 | PASS |
| biomd0000000067 | 8 | PASS | 2.129 | 0.04828 | 27.43 | 0.1886 | 0.03435 | 0.002691 | PASS |
| biomd0000000068 | 9 | PASS | 1.905 | 0.009493 | 29.76 | 0.06333 | 0.02478 | 0.001145 | PASS |
| biomd0000000069 | 10 | PASS | 2.331 | 0.01524 | 25.99 | 0.1461 | 0.03239 | 0.001456 | PASS |
| biomd0000000070 | 45 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000071 | 27 | PASS | 15.5 | 1.017 | 32.11 | 1.233 | 0.2482 | 0.006725 | PASS |
| biomd0000000072 | 7 | PASS | 0.3212 | 0.01535 | 22.76 | 0.08408 | 0.0217 | 0.002121 | PASS |
| biomd0000000073 | 16 | PASS | 3.693 | 0.3831 | 22.36 | 1.168 | 0.07537 | 0.00529 | PASS |
| biomd0000000074 | 19 | PASS | 4.702 | 0.4195 | 22.79 | 1.576 | 0.08487 | 0.00512 | PASS |
| biomd0000000075 | 13 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000076 | 3 | PASS | 2.346 | 0.01034 | 27.4 | 0.06886 | 0.02163 | 0.001067 | PASS |
| biomd0000000077 | 8 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000078 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000079 | 3 | PASS | 1.78 | 0.01468 | 22.51 | 0.05968 | 0.02429 | 0.001433 | PASS |
| biomd0000000080 | 10 | PASS | 0.3732 | 0.005723 | 21.48 | 0.09996 | 0.01948 | 0.0007659 | PASS |
| biomd0000000081 | 23 | PASS | 3.067 | 0.1659 | 27.68 | 0.58 | 0.06466 | 0.00937 | PASS |
| biomd0000000082 | 10 | PASS | 0.3644 | 0.005821 | 25.19 | 0.09953 | 0.0236 | 0.0007141 | PASS |
| biomd0000000083 | 19 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000084 | 8 | PASS | 2.45 | 0.02143 | 24.62 | 0.1476 | 0.02904 | 0.00178 | PASS |
| biomd0000000085 | 17 | PASS | 2.331 | 0.0293 | 22.11 | 0.5137 | 0.06049 | 0.00136 | PASS |
| biomd0000000086 | 17 | PASS | 2.034 | 0.04262 | 22.16 | 0.7144 | 0.07236 | 0.00144 | PASS |
| biomd0000000087 | 55 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'G2MRecoveryCompleted) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000088 | 105 | PASS | 5.921 | 3.429 | 40.67 | 18.12 | 0.1977 | 0.02277 | PASS |
| biomd0000000089 | 16 | PASS | 4.708 | 0.5894 | 22.77 | 1.147 | 0.06093 | 0.00614 | PASS |
| biomd0000000090 | 26 | PASS | 2.599 | 0.2082 | 28.97 | 0.5352 | 0.04085 | 0.004184 | PASS |
| biomd0000000091 | 16 | PASS | 2.612 | 0.05159 | 26.33 | 0.3566 | 0.04355 | 0.002858 | PASS |
| biomd0000000092 | 4 | PASS | 0.3131 | 0.002053 | 23 | 0.02569 | 0.01235 | 0.0006073 | PASS |
| biomd0000000093 | 34 | PASS | 3.684 | 0.2618 | 25.99 | 2.116 | 0.07415 | 0.004957 | PASS |
| biomd0000000094 | 34 | PASS | 3.999 | 0.2529 | 26.55 | 2.016 | 0.07213 | 0.00473 | PASS |
| biomd0000000095 | 19 | PASS | 4.431 | 0.8714 | 27.44 | 1.621 | 0.07238 | 0.007426 | PASS |
| biomd0000000096 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000002' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000097 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000002' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000098 | 2 | PASS | 2.532 | 0.2319 | 24.19 | 0.153 | 0.01877 | 0.004393 | PASS |
| biomd0000000099 | 7 | PASS | 0.3723 | 0.01656 | 21.78 | 0.1062 | 0.02381 | 0.001199 | PASS |
| biomd0000000100 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000101 | 6 | PASS | 1.9 | 0.006747 | 25.26 | 0.05855 | 0.02703 | 0.001663 | PASS |
| biomd0000000102 | 13 | PASS | 2.011 | 0.04372 | 23.39 | 0.4795 | 0.06413 | 0.001537 | PASS |
| biomd0000000103 | 17 | PASS | 2.877 | 0.06411 | 24.06 | 0.7155 | 0.05942 | 0.001887 | PASS |
| biomd0000000104 | 6 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000105 | 39 | PASS | 5.331 | 0.05739 | 27.62 | 0.5373 | 0.1051 | 0.003339 | PASS |
| biomd0000000106 | 25 | PASS | 3.565 | 0.3768 | 31.52 | 1.378 | 0.06344 | 0.008108 | PASS |
| biomd0000000107 | 14 | PASS | 2.758 | 0.0716 | 23.55 | 0.2823 | 0.0424 | 0.003459 | PASS |
| biomd0000000108 | 9 | PASS | 2.052 | 0.01062 | 27.03 | 0.1447 | 0.04445 | 0.001052 | PASS |
| biomd0000000109 | 57 | PASS | 3.134 | 0.3323 | 31.92 | 2.544 | 0.1655 | 0.008281 | PASS |
| biomd0000000110 | 15 | PASS | 2.407 | 0.09402 | 25.63 | 0.3973 | 0.05745 | 0.003557 | PASS |
| biomd0000000111 | 10 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000112 | 10 | PASS | 2.203 | 0.01986 | 24.63 | 0.1433 | 0.0351 | 0.00179 | PASS |
| biomd0000000113 | 4 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000114 | 2 | PASS | 2.039 | 0.01821 | 24.11 | 0.04703 | 0.01843 | 0.001576 | PASS |
| biomd0000000115 | 2 | PASS | 2.422 | 0.02089 | 22.83 | 0.03938 | 0.02005 | 0.001595 | PASS |
| biomd0000000116 | 6 | PASS | 2.201 | 0.01923 | 21.98 | 0.121 | 0.03543 | 0.001313 | PASS |
| biomd0000000117 | 2 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000118 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000119 | 1 | PASS | 3.638 | 0.1341 | 25.93 | 0.421 | 0.03486 | 0.003085 | PASS |
| biomd0000000120 | 5 | PASS | 1.758 | 0.007571 | 27.55 | 0.05501 | 0.02629 | 0.00227 | PASS |
| biomd0000000121 | 6 | PASS | 1.981 | 0.01294 | 28.48 | 0.03324 | 0.04089 | 0.003621 | PASS |
| biomd0000000122 | 14 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000123 | 14 | PASS | 1.982 | 0.02884 | 22.73 | 0.2769 | 0.05586 | 0.001652 | PASS |
| biomd0000000124 | 2 | PASS | 2.653 | 0.05556 | 29.67 | 0.2138 | 0.04064 | 0.003049 | PASS |
| biomd0000000125 | 5 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000126 | 9 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no column for 1 compared SBML species (e.g. ['IF'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000127 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000128 | 3 | PASS | 2.495 | 0.03897 | 30.66 | 0.2464 | 0.05094 | 0.002782 | PASS |
| biomd0000000129 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000130 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000131 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000132 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000133 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000134 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000135 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000136 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000137 | 21 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000138 | 1 | PASS | 2.725 | 0.02091 | 27.71 | 0.107 | 0.04031 | 0.001388 | PASS |
| biomd0000000139 | 24 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000140 | 24 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000001' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000141 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000142 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000143 | 20 | PASS | 2.289 | 0.08165 | 22.77 | 0.4734 | 0.04807 | 0.003358 | PASS |
| biomd0000000144 | 18 | PASS | 4.006 | 0.1803 | 31.98 | 0.6347 | 0.09276 | 0.01013 | PASS |
| biomd0000000145 | 7 | PASS | 2.853 | 0.08085 | 23.26 | 0.1437 | 0.03001 | 0.002404 | PASS |
| biomd0000000146 | 36 | PASS | 4.055 | 0.5535 | 29.65 | 2.194 | 0.0818 | 0.01104 | PASS |
| biomd0000000147 | 24 | PASS | 2.203 | 0.1164 | 24.81 | 1.451 | 0.1116 | 0.002202 | PASS |
| biomd0000000148 | 7 | PASS | 3.302 | 0.0226 | 34.92 | 0.07303 | 0.02642 | 0.003956 | PASS |
| biomd0000000149 | 28 | PASS | 2.826 | 0.218 | 27.83 | 1.447 | 0.0576 | 0.005056 | PASS |
| biomd0000000150 | 4 | PASS | 1.597 | 0.002541 | 21.59 | 0.02652 | 0.01415 | 0.0007373 | PASS |
| biomd0000000151 | 68 | PASS | 3.562 | 0.5848 | 28.36 | 5.521 | 0.1069 | 0.004094 | PASS |
| biomd0000000152 | 64 | PASS | 3.004 | 0.6605 | 122.1 | 6.114 | 0.152 | 0.008444 | PASS |
| biomd0000000153 | 75 | PASS | 3.6 | 0.93 | 168.1 | 9.377 | 0.1955 | 0.009357 | PASS |
| biomd0000000154 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000155 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000156 | 3 | PASS | 1.531 | 0.005432 | 22.44 | 0.03325 | 0.0227 | 0.0009332 | PASS |
| biomd0000000157 | 3 | PASS | 2.079 | 0.01169 | 21.54 | 0.04793 | 0.01782 | 0.001953 | PASS |
| biomd0000000158 | 3 | PASS | 1.943 | 0.01359 | 27.8 | 0.06471 | 0.02558 | 0.002725 | PASS |
| biomd0000000159 | 3 | PASS | 1.414 | 0.00636 | 22.16 | 0.04737 | 0.01544 | 0.001187 | PASS |
| biomd0000000160 | 25 | PASS | 2.484 | 0.257 | 28.86 | 1.098 | 0.05279 | 0.004768 | PASS |
| biomd0000000161 | 46 | UNSUPPORTED (bngsim: SensitivityRefusedForParametersError: Forward sensitivity: at t=0.000181789 the state is held within a few ulp of the su) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000162 | 32 | PASS | 9.293 | 2.976 | 127.3 | 6.469 | 0.239 | 0.03433 | PASS |
| biomd0000000163 | 16 | PASS | 2.255 | 0.03331 | 22.8 | 0.2529 | 0.06144 | 0.002452 | PASS |
| biomd0000000164 | 26 | PASS | 4.319 | 0.1982 | 31.42 | 1.036 | 0.07611 | 0.007918 | PASS |
| biomd0000000165 | 37 | PASS | 3.865 | 0.2838 | 42.29 | 1.624 | 0.08911 | 0.007791 | PASS |
| biomd0000000166 | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000167 | 9 | PASS | 2.185 | 0.01881 | 26.01 | 0.1115 | 0.04893 | 0.002018 | PASS |
| biomd0000000168 | 7 | PASS | 2.255 | 0.0188 | 23.4 | 0.1197 | 0.0329 | 0.001456 | PASS |
| biomd0000000169 | 11 | PASS | 2.795 | 0.04776 | 22.14 | 0.318 | 0.05771 | 0.00267 | PASS |
| biomd0000000170 | 7 | PASS | 2.385 | 0.05553 | 25.87 | 0.1737 | 0.04161 | 0.001741 | PASS |
| biomd0000000171 | 12 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000172 | 25 | PASS | 6.359 | 1.057 | 35.49 | 2.467 | 0.08263 | 0.01017 | PASS |
| biomd0000000173 | 26 | PASS | 2.822 | 0.0303 | 29.64 | 0.2754 | 0.09387 | 0.00289 | PASS |
| biomd0000000174 | 4 | PASS | 2.147 | 0.02174 | 24.49 | 0.08618 | 0.04 | 0.001467 | PASS |
| biomd0000000175 | 120 | PASS | 10.37 | 5.025 | 27.36 | 22.98 | 0.2797 | 0.03492 | PASS |
| biomd0000000176 | 25 | PASS | 6.684 | 0.6647 | 35.95 | 2.318 | 0.08952 | 0.004977 | PASS |
| biomd0000000177 | 28 | PASS | 6.837 | 0.852 | 36.8 | 2.685 | 0.09964 | 0.009845 | PASS |
| biomd0000000178 | 6 | PASS | 1.72 | 0.002971 | 22.39 | 0.03034 | 0.02742 | 0.0008121 | PASS |
| biomd0000000179 | 7 | PASS | 2.371 | 0.03615 | 27.85 | 0.1202 | 0.03573 | 0.002328 | PASS |
| biomd0000000180 | 8 | PASS | 2.471 | 0.0571 | 26.61 | 0.1464 | 0.03068 | 0.003108 | PASS |
| biomd0000000181 | 6 | PASS | 2.918 | 0.06266 | 22.41 | 0.1664 | 0.0267 | 0.001698 | PASS |
| biomd0000000182 | 37 | PASS | 4.883 | 0.3041 | 27.69 | 1.646 | 0.1107 | 0.00811 | PASS |
| biomd0000000183 | 67 | PASS | 10.8 | 0.2859 | 33.1 | 1.162 | 0.4582 | 0.01958 | PASS |
| biomd0000000184 | 3 | PASS | 2.487 | 0.09367 | 24.97 | 0.07711 | 0.01658 | 0.001937 | PASS |
| biomd0000000185 | 8 | PASS | 2.632 | 0.04282 | 25.63 | 0.1513 | 0.03992 | 0.00273 | PASS |
| biomd0000000186 | 11 | PASS | 2.035 | 0.01539 | 26.2 | 0.1564 | 0.03948 | 0.002049 | PASS |
| biomd0000000187 | 11 | PASS | 1.774 | 0.01556 | 26.84 | 0.1594 | 0.03947 | 0.00209 | PASS |
| biomd0000000188 | 20 | PASS | 2.14 | 0.02559 | 25.66 | 0.328 | 0.04876 | 0.002286 | PASS |
| biomd0000000189 | 18 | PASS | 1.776 | 0.01884 | 26.34 | 0.222 | 0.03784 | 0.00219 | PASS |
| biomd0000000190 | 11 | PASS | 4.77 | 0.1247 | 31.13 | 0.6774 | 0.05177 | 0.003694 | PASS |
| biomd0000000191 | 3 | PASS | 2.47 | 0.01398 | 27.78 | 0.07382 | 0.03495 | 0.001283 | PASS |
| biomd0000000192 | 13 | PASS | 1.71 | 0.02724 | 26.32 | 0.1995 | 0.03385 | 0.002113 | PASS |
| biomd0000000193 | 8 | PASS | 1.673 | 0.007764 | 25.51 | 0.08692 | 0.02849 | 0.001687 | PASS |
| biomd0000000194 | 5 | PASS | 1.504 | 0.004677 | 25.63 | 0.04543 | 0.01763 | 0.001627 | PASS |
| biomd0000000195 | 11 | PASS | 6.8 | 0.2108 | 42.29 | 0.3689 | 0.06152 | 0.004893 | PASS |
| biomd0000000197 | 7 | PASS | 1.639 | 0.01028 | 23.37 | 0.07064 | 0.02716 | 0.001266 | PASS |
| biomd0000000198 | 12 | PASS | 1.956 | 0.02115 | 28.35 | 0.129 | 0.03614 | 0.002341 | PASS |
| biomd0000000199 | 15 | PASS | 1.6 | 0.01974 | 27.24 | 0.1408 | 0.03288 | 0.002217 | PASS |
| biomd0000000200 | 22 | PASS | 2.313 | 0.09237 | 30.1 | 0.8748 | 0.08281 | 0.00202 | PASS |
| biomd0000000201 | 26 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 2 state species (e.g. ['Nan', 'MAx'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000202 | 9 | PASS | 3.246 | 0.1554 | 26.87 | 0.3487 | 0.03595 | 0.003028 | PASS |
| biomd0000000203 | 12 | PASS | 2.857 | 0.04085 | 26.71 | 0.3404 | 0.03812 | 0.001836 | PASS |
| biomd0000000204 | 12 | PASS | 2.363 | 0.04062 | 24.54 | 0.3406 | 0.03694 | 0.00182 | PASS |
| biomd0000000205 | 194 | PASS | 3.413 | 8.901 | 27.52 | 49.81 | 0.2981 | 0.02856 | PASS |
| biomd0000000206 | 9 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000207 | 6 | PASS | 2.687 | 0.02527 | 24.57 | 0.1752 | 0.03862 | 0.001586 | PASS |
| biomd0000000208 | 6 | PASS | 1.939 | 0.01576 | 25.56 | 0.1057 | 0.03681 | 0.001818 | PASS |
| biomd0000000209 | 20 | PASS | 2.818 | 0.08883 | 26.14 | 0.8152 | 0.03505 | 0.002461 | PASS |
| biomd0000000210 | 18 | PASS | 2.943 | 0.05413 | 29.35 | 0.4804 | 0.03253 | 0.002062 | PASS |
| biomd0000000211 | 27 | PASS | 4.543 | 1.237 | 34.15 | 2.551 | 0.08388 | 0.01272 | PASS |
| biomd0000000212 | 31 | PASS | 4.383 | 0.3115 | 29.87 | 1.546 | 0.05919 | 0.004732 | PASS |
| biomd0000000213 | 14 | PASS | 2.699 | 0.07816 | 29.9 | 0.4769 | 0.03088 | 0.00231 | PASS |
| biomd0000000214 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000215 | 7 | PASS | 1.847 | 0.02545 | 24.16 | 0.1308 | 0.04107 | 0.001679 | PASS |
| biomd0000000216 | 6 | PASS | 2.241 | 0.01858 | 22.49 | 0.08651 | 0.05061 | 0.001559 | PASS |
| biomd0000000217 | 22 | PASS | 10.23 | 2.101 | 65.78 | 2.425 | 0.1847 | 0.01106 | PASS |
| biomd0000000218 | 13 | PASS | 4.107 | 0.2248 | 31.88 | 0.9265 | 0.05534 | 0.004717 | PASS |
| biomd0000000219 | 13 | PASS | 4.317 | 0.2948 | 29.08 | 0.9441 | 0.05662 | 0.005515 | PASS |
| biomd0000000220 | 58 | PASS | 2.836 | 0.2302 | 24.08 | 3.277 | 0.1035 | 0.00324 | PASS |
| biomd0000000221 | 12 | PASS | 3.729 | 0.1599 | 29.96 | 0.637 | 0.04267 | 0.00425 | PASS |
| biomd0000000222 | 12 | PASS | 3.211 | 0.1655 | 32.27 | 0.6145 | 0.04171 | 0.00405 | PASS |
| biomd0000000223 | 86 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['Null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000224 | 4 | PASS | 2.132 | 0.02327 | 21.26 | 0.06681 | 0.02499 | 0.001513 | PASS |
| biomd0000000225 | 5 | PASS | 3.613 | 0.07743 | 30.13 | 0.08579 | 0.04362 | 0.00175 | PASS |
| biomd0000000226 | 24 | PASS | 2.281 | 0.03334 | 28.2 | 0.4974 | 0.06748 | 0.001624 | PASS |
| biomd0000000227 | 60 | PASS | 3.688 | 0.3768 | 30.47 | 3.912 | 0.1039 | 0.005404 | PASS |
| biomd0000000228 | 9 | PASS | 2.662 | 0.03918 | 25.38 | 0.3444 | 0.05383 | 0.001621 | PASS |
| biomd0000000229 | 7 | PASS | 2.027 | 0.01489 | 23.65 | 0.1038 | 0.02868 | 0.0009979 | PASS |
| biomd0000000230 | 26 | PASS | 3.126 | 0.1039 | 29.76 | 1.433 | 0.06815 | 0.00209 | PASS |
| biomd0000000231 | 6 | PASS | 1.96 | 0.006649 | 28.83 | 0.06114 | 0.01895 | 0.001041 | PASS |
| biomd0000000232 | 14 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000233 | 4 | PASS | 1.565 | 0.004522 | 26.45 | 0.02792 | 0.01427 | 0.001067 | PASS |
| biomd0000000234 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000235 | 622 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000236 | 7 | PASS | 3.485 | 0.1089 | 31.77 | 0.1176 | 0.05704 | 0.001835 | PASS |
| biomd0000000237 | 26 | PASS | 3.182 | 0.1996 | 32.83 | 1.003 | 0.1032 | 0.006047 | PASS |
| biomd0000000238 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000239 | 59 | PASS | 15.19 | 4.73 | 38.42 | 17.56 | 0.3689 | 0.0176 | PASS |
| biomd0000000240 | 6 | PASS | 2.749 | 0.01283 | 24.26 | 0.1136 | 0.04722 | 0.001219 | PASS |
| biomd0000000241 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000242 | 6 | PASS | 2.113 | 0.02345 | 22.92 | 0.155 | 0.04264 | 0.001676 | PASS |
| biomd0000000243 | 23 | PASS | 0.5669 | 0.04966 | 25.82 | 0.3681 | 0.05229 | 0.0031 | PASS |
| biomd0000000244 | 47 | PASS | 20.11 | 6.984 | 50.99 | 7.71 | 0.3164 | 0.02039 | PASS |
| biomd0000000245 | 11 | PASS | 3.876 | 0.08408 | 31.98 | 0.4003 | 0.05764 | 0.003056 | PASS |
| biomd0000000246 | 29 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000247 | 31 | PASS | 18.53 | 5.601 | 86.09 | 4.403 | 0.2208 | 0.02311 | PASS |
| biomd0000000248 | 9 | PASS | 5.378 | 0.3038 | 32.03 | 0.428 | 0.1239 | 0.005889 | PASS |
| biomd0000000249 | 9 | PASS | 2.727 | 0.04069 | 29.79 | 0.141 | 0.05754 | 0.006923 | PASS |
| biomd0000000250 | 49 | PASS | 4.842 | 1.321 | 29.18 | 5.67 | 0.1381 | 0.007525 | PASS |
| biomd0000000251 | 10 | PASS | 2.802 | 0.04495 | 23.77 | 0.1761 | 0.04175 | 0.002232 | PASS |
| biomd0000000252 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000253 | 6 | PASS | 2.691 | 0.03132 | 26.24 | 0.1093 | 0.04273 | 0.002067 | PASS |
| biomd0000000254 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000255 | 504 | PASS | 31.75 | 6.498 | 813.3 | 52.73 | 28.13 | 0.0936 | PASS |
| biomd0000000256 | 27 | PASS | 3.648 | 0.2468 | 33.72 | 1.941 | 0.1054 | 0.006708 | PASS |
| biomd0000000257 | 11 | PASS | 2.12 | 0.02604 | 27.24 | 0.1896 | 0.04245 | 0.002013 | PASS |
| biomd0000000258 | 3 | PASS | 2.084 | 0.007565 | 22.86 | 0.04023 | 0.02288 | 0.001237 | PASS |
| biomd0000000259 | 17 | PASS | 1.951 | 0.05309 | 22.94 | 0.4441 | 0.0618 | 0.001988 | PASS |
| biomd0000000260 | 17 | PASS | 1.914 | 0.05005 | 24.11 | 0.4475 | 0.06328 | 0.001992 | PASS |
| biomd0000000261 | 17 | PASS | 2.305 | 0.04796 | 22.84 | 0.4414 | 0.06183 | 0.001995 | PASS |
| biomd0000000262 | 11 | PASS | 1.883 | 0.02226 | 29.01 | 0.1748 | 0.05155 | 0.001977 | PASS |
| biomd0000000263 | 11 | PASS | 2.217 | 0.02015 | 27.2 | 0.1536 | 0.04969 | 0.001785 | PASS |
| biomd0000000264 | 14 | PASS | 2.299 | 0.03971 | 28.17 | 0.2133 | 0.05798 | 0.002397 | PASS |
| biomd0000000265 | 23 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000266 | 8 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000267 | 4 | PASS | 1.488 | 0.003281 | 24.87 | 0.03384 | 0.02181 | 0.00109 | PASS |
| biomd0000000268 | 44 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000269 | 18 | PASS | 2.613 | 0.07437 | 29.19 | 0.4267 | 0.07153 | 0.003176 | PASS |
| biomd0000000270 | 33 | PASS | 1.72 | 0.1526 | 29.3 | 0.7966 | 0.08771 | 0.006541 | PASS |
| biomd0000000271 | 6 | PASS | 1.456 | 0.005482 | 21.96 | 0.05711 | 0.02553 | 0.0009161 | PASS |
| biomd0000000272 | 6 | PASS | 1.86 | 0.004207 | 22.44 | 0.05132 | 0.02825 | 0.0008272 | PASS |
| biomd0000000273 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000274 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000275 | 5 | PASS | 2.365 | 0.02498 | 22.7 | 0.09103 | 0.03617 | 0.001566 | PASS |
| biomd0000000276 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000277 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000278 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000279 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000280 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000281 | 32 | PASS | 2.248 | 0.05325 | 27.53 | 0.5837 | 0.09085 | 0.004007 | PASS |
| biomd0000000282 | 6 | PASS | 1.32 | 0.004242 | 26.41 | 0.03171 | 0.01558 | 0.00122 | PASS |
| biomd0000000283 | 4 | PASS | 1.414 | 0.002398 | 21.9 | 0.01474 | 0.01341 | 0.0009883 | PASS |
| biomd0000000284 | 9 | PASS |  |  |  |  | 0.05756 | 0.002581 | PASS |
| biomd0000000285 | 27 | UNSUPPORTED (bngsim: SensitivityRefusedDuringRunError: Forward sensitivity: event 'PIcellDeath' fires at t=2.74613e-27 where its trigger, whi) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000286 | 59 | PASS | 5.329 | 0.25 | 35.56 | 2.623 | 0.1289 | 0.006891 | PASS |
| biomd0000000287 | 23 | PASS | 2.822 | 0.04642 | 28.46 | 0.7404 | 0.06257 | 0.002576 | PASS |
| biomd0000000288 | 19 | PASS | 3.381 | 0.2346 |  |  | 0.06302 | 0.005148 | PASS (amici not timed: RuntimeError: AMICI simulation failed with status -10) |
| biomd0000000289 | 5 | PASS | 1.965 | 0.01016 | 27.54 | 0.07658 | 0.02882 | 0.001221 | PASS |
| biomd0000000290 | 5 | PASS | 1.813 | 0.01138 | 27.87 | 0.08266 | 0.03312 | 0.001329 | PASS |
| biomd0000000291 | 10 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000292 | 6 | PASS | 1.58 | 0.005911 | 28.94 | 0.03654 | 0.02499 | 0.00141 | PASS |
| biomd0000000293 | 136 | PASS | 16 | 1.517 | 35.52 | 9.531 | 0.4096 | 0.02246 | PASS |
| biomd0000000294 | 11 | PASS | 2.74 | 0.05997 | 29.44 | 0.1932 | 0.0452 | 0.007258 | PASS |
| biomd0000000295 | 5 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000296 | 7 | PASS | 1.931 | 0.01069 | 26.74 | 0.0763 | 0.03675 | 0.00153 | PASS |
| biomd0000000297 | 19 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'event_0000004' has a) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000298 | 10 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000299 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000300 | 16 | PASS | 3.215 | 0.03125 | 27.32 | 0.078 | 0.04502 | 0.002606 | PASS |
| biomd0000000301 | 8 | PASS | 2.841 | 0.09348 | 32.62 | 0.2381 | 0.05346 | 0.004752 | PASS |
| biomd0000000302 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000303 | 42 | PASS | 3.581 | 0.2719 | 30.03 | 2.848 | 0.08351 | 0.004118 | PASS |
| biomd0000000304 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000305 | 9 | PASS | 3.139 | 0.01572 | 29.13 | 0.09501 | 0.02737 | 0.001996 | PASS |
| biomd0000000306 | 5 | PASS | 2.45 | 0.007055 | 28.14 | 0.06285 | 0.03069 | 0.001231 | PASS |
| biomd0000000307 | 5 | PASS | 2.326 | 0.005132 | 28.92 | 0.04414 | 0.02846 | 0.001244 | PASS |
| biomd0000000308 | 6 | PASS | 1.724 | 0.006697 | 26.5 | 0.06132 | 0.02923 | 0.001072 | PASS |
| biomd0000000309 | 4 | PASS | 2.001 | 0.01011 | 29.68 | 0.0495 | 0.02892 | 0.001753 | PASS |
| biomd0000000310 | 4 | PASS | 2.037 | 0.006822 | 28.72 | 0.04409 | 0.03018 | 0.001433 | PASS |
| biomd0000000311 | 4 | PASS | 2.175 | 0.004214 | 26.83 | 0.02816 | 0.02612 | 0.0009397 | PASS |
| biomd0000000312 | 3 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000313 | 16 | PASS | 1.695 | 0.03057 | 26.64 | 0.2641 | 0.04336 | 0.002215 | PASS |
| biomd0000000314 | 12 | PASS | 1.8 | 0.01455 | 29.25 | 0.1311 | 0.03431 | 0.001418 | PASS |
| biomd0000000315 | 20 | PASS | 2.047 | 0.1073 | 26.39 | 0.7649 | 0.08121 | 0.003056 | PASS |
| biomd0000000316 | 3 | PASS | 1.312 | 0.01286 | 27.47 | 0.03859 | 0.02595 | 0.005068 | PASS |
| biomd0000000317 | 4 | PASS | 1.463 | 0.01274 | 27.16 | 0.04326 | 0.03534 | 0.003396 | PASS |
| biomd0000000318 | 7 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000319 | 3 | PASS | 2.211 | 0.007203 | 22.38 | 0.05372 | 0.02068 | 0.001125 | PASS |
| biomd0000000320 | 9 | PASS | 2.396 | 0.0541 | 23.27 | 0.2007 | 0.05352 | 0.002698 | PASS |
| biomd0000000321 | 3 | PASS | 1.74 | 0.01288 | 23.97 | 0.04682 | 0.0472 | 0.001621 | PASS |
| biomd0000000322 | 4 | PASS | 1.946 | 0.01881 | 22.96 | 0.06682 | 0.02841 | 0.001328 | PASS |
| biomd0000000323 | 3 | PASS | 2.57 | 0.02024 | 22.87 | 0.03694 | 0.02479 | 0.002045 | PASS |
| biomd0000000324 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000325 | 6 | PASS | 1.864 | 0.008981 | 28.8 | 0.09821 | 0.02854 | 0.0009638 | PASS |
| biomd0000000326 | 71 | PASS | 6.337 | 0.4475 | 42.5 | 3.03 | 0.1631 | 0.01323 | PASS |
| biomd0000000327 | 8 | UNSUPPORTED (amici, bngsim: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000328 | 18 | PASS | 2.924 | 0.08472 | 23.23 | 0.5012 | 0.06166 | 0.003674 | PASS |
| biomd0000000329 | 3 | PASS | 2.075 | 0.03111 | 24.87 | 0.0894 | 0.0268 | 0.003244 | PASS |
| biomd0000000330 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000331 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000332 | 78 | PASS | 5.492 | 1.541 | 28.99 | 7.411 | 0.1198 | 0.01011 | PASS |
| biomd0000000333 | 54 | PASS | 4.134 | 0.5249 | 25.03 | 3.418 | 0.08042 | 0.00686 | PASS |
| biomd0000000334 | 74 | PASS | 5.721 | 1.461 | 26.78 | 7.109 | 0.1246 | 0.01087 | PASS |
| biomd0000000335 | 34 | PASS | 1.927 | 0.06435 | 23.51 | 1.153 | 0.074 | 0.001613 | PASS |
| biomd0000000336 | 18 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000337 | 3 | PASS | 1.714 | 0.004134 | 24.01 | 0.01617 | 0.01895 | 0.001162 | PASS |
| biomd0000000338 | 54 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000339 | 54 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000340 | 54 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000341 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000342 | 21 | PASS | 2.764 | 0.1123 | 30.31 | 0.4608 | 0.09901 | 0.00651 | PASS |
| biomd0000000343 | 26 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000344 | 54 | PASS | 7.831 | 0.4697 | 29.17 | 2.748 | 0.1241 | 0.01358 | PASS |
| biomd0000000345 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000346 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000347 | 26 | PASS | 3.385 | 0.1104 | 28.5 | 0.6609 | 0.05613 | 0.004104 | PASS |
| biomd0000000348 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000349 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000350 | 14 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000351 | 6 | PASS | 2.665 | 0.03338 | 28.65 | 0.1245 | 0.06668 | 0.002277 | PASS |
| biomd0000000352 | 6 | PASS | 2.287 | 0.02329 | 23.89 | 0.1145 | 0.05598 | 0.001676 | PASS |
| biomd0000000353 | 28 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000354 | 6 | PASS | 2.291 | 0.06242 | 27.58 | 0.1606 | 0.043 | 0.002007 | PASS |
| biomd0000000355 | 9 | PASS | 2.68 | 0.09621 | 25.64 | 0.226 | 0.03624 | 0.00267 | PASS |
| biomd0000000356 | 32 | PASS | 4.839 | 0.6156 | 26.53 | 2.767 | 0.1277 | 0.005833 | PASS |
| biomd0000000357 | 9 | PASS | 0.4435 | 0.009169 | 22.57 | 0.1105 | 0.02686 | 0.0009812 | PASS |
| biomd0000000358 | 12 | PASS | 2.135 | 0.04212 | 26.91 | 0.2003 | 0.03031 | 0.003941 | PASS |
| biomd0000000359 | 9 | PASS | 0.4176 | 0.01576 | 22.69 | 0.1311 | 0.02396 | 0.001632 | PASS |
| biomd0000000360 | 9 | PASS | 0.4184 | 0.0142 | 23.07 | 0.1118 | 0.02257 | 0.001588 | PASS |
| biomd0000000361 | 8 | PASS | 0.3608 | 0.0123 | 22.99 | 0.09074 | 0.01611 | 0.001479 | PASS |
| biomd0000000362 | 34 | DIFF: bngsim wrong (third engine roadrunner (trajectories), tight tolerance (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000363 | 4 | PASS | 0.2919 | 0.002227 | 21.99 | 0.02645 | 0.01374 | 0.0006507 | PASS |
| biomd0000000364 | 14 | PASS | 0.4656 | 0.02213 | 26.17 | 0.2832 | 0.04292 | 0.0013 | PASS |
| biomd0000000365 | 30 | PASS | 0.8951 | 0.01581 | 22.92 | 0.2432 | 0.08539 | 0.001389 | PASS |
| biomd0000000366 | 12 | PASS | 2.018 | 0.01549 | 28.66 | 0.1518 | 0.03101 | 0.001598 | PASS |
| biomd0000000367 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000368 | 8 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000369 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000370 | 32 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000371 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000372 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000373 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000374 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000375 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000376 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000377 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000378 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000379 | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000380 | 16 | PASS | 3.777 | 0.1565 | 30.21 | 0.642 | 0.046 | 0.002827 | PASS |
| biomd0000000381 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000382 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000383 | 6 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000384 | 6 | PASS | 2.104 | 0.08184 | 28.33 | 0.05767 | 0.06915 | 0.002736 | PASS |
| biomd0000000385 | 6 | PASS | 21.89 | 3.628 | 276.6 | 0.08829 | 0.2219 | 0.05969 | PASS |
| biomd0000000386 | 6 | PASS | 8.691 | 0.5295 | 38.81 | 0.06114 | 0.8208 | 0.02667 | PASS |
| biomd0000000387 | 7 | PASS | 3.213 | 2.151 | 29.39 | 0.07051 | 0.1233 | 0.005206 | PASS |
| biomd0000000388 | 8 | PASS | 1.887 | 0.0232 | 26.55 | 0.1252 | 0.03405 | 0.002021 | PASS |
| biomd0000000389 | 22 | PASS | 2.418 | 0.03533 | 27.87 | 0.3291 | 0.05798 | 0.001971 | PASS |
| biomd0000000390 | 11 | PASS | 3.018 | 0.03667 | 29.95 | 0.1887 | 0.03135 | 0.002115 | PASS |
| biomd0000000391 | 22 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000392 | 53 | PASS | 16.67 | 2.405 | 39.48 | 4.545 | 0.2966 | 0.01876 | PASS |
| biomd0000000393 | 58 | TIMEOUT (bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness TIMEOUT |
| biomd0000000394 | 23 | PASS | 3.515 | 0.1122 | 29.4 | 0.7737 | 0.04249 | 0.003275 | PASS |
| biomd0000000395 | 23 | PASS | 2.174 | 0.06298 | 29.74 | 0.512 | 0.0557 | 0.002535 | PASS |
| biomd0000000396 | 36 | PASS | 3.959 | 0.2339 | 29.82 | 1.679 | 0.06592 | 0.004529 | PASS |
| biomd0000000397 | 50 | PASS | 2.942 | 0.2119 | 30.6 | 2.304 | 0.08387 | 0.003904 | PASS |
| biomd0000000398 | 27 | PASS | 3.804 | 0.117 | 28.35 | 0.8482 | 0.04415 | 0.003214 | PASS |
| biomd0000000399 | 100 | PASS | 10.69 | 3.01 | 48.26 | 11.58 | 0.2508 | 0.05512 | PASS |
| biomd0000000400 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000401 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000402 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000403 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000404 | 29 | PASS | 2.996 | 0.1389 | 31.14 | 1.784 | 0.07942 | 0.008157 | PASS |
| biomd0000000405 | 6 | PASS | 1.498 | 0.01302 | 26.6 | 0.05199 | 0.02288 | 0.002481 | PASS |
| biomd0000000406 | 49 | PASS | 10.33 | 1.027 | 29.18 | 4.166 | 0.1409 | 0.01051 | PASS |
| biomd0000000407 | 47 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000408 | 10 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000409 | 24 | PASS | 3.565 | 0.2138 | 27.73 | 0.7302 | 0.06204 | 0.00507 | PASS |
| biomd0000000410 | 53 | PASS | 4.506 | 0.9047 | 24.1 | 6.016 | 0.1532 | 0.005234 | PASS |
| biomd0000000411 | 10 | PASS | 3.901 | 0.2498 | 29.31 | 0.4455 | 0.09331 | 0.008355 | PASS |
| biomd0000000412 | 79 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000413 | 5 | PASS | 1.456 | 0.00648 | 21.61 | 0.05672 | 0.01943 | 0.000855 | PASS |
| biomd0000000414 | 1 | PASS | 1.572 | 0.003255 | 23.06 | 0.02216 | 0.01102 | 0.0009348 | PASS |
| biomd0000000415 | 10 | PASS | 1.64 | 0.00926 | 23.38 | 0.08468 | 0.02607 | 0.001303 | PASS |
| biomd0000000416 | 32 | PASS | 4.641 | 0.6349 | 24.4 | 1.2 | 0.07787 | 0.01405 | PASS |
| biomd0000000417 | 1 | PASS | 3.586 | 0.03126 | 24.05 | 0.03767 | 0.01566 | 0.00147 | PASS |
| biomd0000000418 | 1 | PASS | 3.662 | 0.03447 | 23.89 | 0.03468 | 0.01856 | 0.001439 | PASS |
| biomd0000000419 | 3 | PASS | 6.961 | 0.08919 | 23.05 | 0.04494 | 0.04094 | 0.0013 | PASS |
| biomd0000000420 | 2 | PASS | 4.87 | 0.04637 | 24.89 | 0.03669 | 0.02441 | 0.001144 | PASS |
| biomd0000000421 | 2 | PASS | 5.601 | 0.05042 | 24.61 | 0.03584 | 0.02632 | 0.001165 | PASS |
| biomd0000000422 | 37 | PASS | 3.59 | 0.2154 | 29.72 | 1.464 | 0.0812 | 0.007253 | PASS |
| biomd0000000423 | 9 | PASS | 2.126 | 0.02869 | 22.44 | 0.1683 | 0.03296 | 0.002006 | PASS |
| biomd0000000424 | 55 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000425 | 1 | PASS | 1.67 | 0.004925 | 22.1 | 0.02872 | 0.01431 | 0.001182 | PASS |
| biomd0000000426 | 34 | PASS | 14.22 | 4.81 | 49.3 | 5.732 | 0.2248 | 0.01309 | PASS |
| biomd0000000427 | 21 | PASS | 4.798 | 0.5608 | 30.23 | 1.229 | 0.04971 | 0.007189 | PASS |
| biomd0000000428 | 31 | PASS | 5.685 | 1.466 | 34.19 | 2.974 | 0.08981 | 0.0149 | PASS |
| biomd0000000429 | 15 | UNSUPPORTED (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000430 | 27 | PASS | 0.8572 | 0.08831 | 22.66 | 0.8388 | 0.07774 | 0.0025 | PASS |
| biomd0000000431 | 27 | PASS | 0.8494 | 0.1206 | 21.83 | 1.044 | 0.07317 | 0.002962 | PASS |
| biomd0000000432 | 11 | PASS | 3.652 | 0.05555 | 27.94 | 0.269 | 0.05172 | 0.002388 | PASS |
| biomd0000000433 | 11 | PASS | 3.541 | 0.05216 | 29.82 | 0.3033 | 0.05212 | 0.002408 | PASS |
| biomd0000000434 | 34 | PASS | 2.83 | 0.2707 | 26.48 | 1.262 | 0.06113 | 0.005111 | PASS |
| biomd0000000435 | 4 | PASS | 2.674 | 0.1401 | 25.1 | 0.1059 | 0.02028 | 0.002032 | PASS |
| biomd0000000436 | 13 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000437 | 61 | BAD_TEST (amici, bngsim: SBMLException: AMICI tried to add a local symbol time with value time, but time was already instantiated with time. This) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000438 | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000439 | 20 | PASS | 0.4887 | 0.07274 | 25.29 | 0.3863 | 0.04455 | 0.0058 | PASS |
| biomd0000000440 | 11 | PASS | 2.944 | 0.03486 | 28.15 | 0.2565 | 0.05651 | 0.00201 | PASS |
| biomd0000000441 | 11 | PASS | 3.05 | 0.03458 | 28 | 0.2448 | 0.05736 | 0.002049 | PASS |
| biomd0000000442 | 13 | PASS | 3.236 | 0.04882 | 29.35 | 0.3476 | 0.0421 | 0.00231 | PASS |
| biomd0000000443 | 19 | PASS | 3.418 | 0.1436 | 29.27 | 0.7892 | 0.05975 | 0.003607 | PASS |
| biomd0000000444 | 18 | PASS | 3.391 | 0.1382 | 30.8 | 0.7406 | 0.05954 | 0.003559 | PASS |
| biomd0000000445 | 32 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000446 | 27 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it has no analytic sensitivity right-h) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000447 | 13 | PASS | 1.959 | 0.02164 | 22.69 | 0.2678 | 0.06909 | 0.001288 | PASS |
| biomd0000000448 | 27 | PASS | 3.119 | 0.3645 | 23.96 | 1.225 | 0.05174 | 0.006629 | PASS |
| biomd0000000449 | 27 | PASS | 3.346 | 0.3589 | 25.42 | 1.188 | 0.05135 | 0.006349 | PASS |
| biomd0000000450 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000451 | 94 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000452 | 109 | PASS | 6.565 | 2.228 | 26.3 | 16.27 | 0.1874 | 0.008078 | PASS |
| biomd0000000453 | 109 | PASS | 6.774 | 2.211 | 25.48 | 15.97 | 0.189 | 0.00826 | PASS |
| biomd0000000454 | 8 | PASS | 2.397 | 0.009987 | 27.56 | 0.06951 | 0.03019 | 0.0009809 | PASS |
| biomd0000000455 | 9 | PASS | 2.072 | 0.01129 | 29.84 | 0.08252 | 0.02883 | 0.0009948 | PASS |
| biomd0000000456 | 11 | PASS | 2.143 | 0.01603 | 26.31 | 0.1247 | 0.03575 | 0.001129 | PASS |
| biomd0000000457 | 166 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000458 | 7 | PASS | 2.285 | 0.01313 | 29.15 | 0.08219 | 0.02347 | 0.001475 | PASS |
| biomd0000000459 | 4 | PASS | 1.76 | 0.006604 | 26.84 | 0.04306 | 0.0155 | 0.001035 | PASS |
| biomd0000000460 | 4 | PASS | 1.577 | 0.007071 | 29.89 | 0.04306 | 0.01574 | 0.001118 | PASS |
| biomd0000000461 | 4 | PASS | 2.033 | 0.008368 | 26.35 | 0.05327 | 0.01567 | 0.001391 | PASS |
| biomd0000000462 | 6 | PASS | 1.714 | 0.00487 | 27.39 | 0.06095 | 0.02193 | 0.0008473 | PASS |
| biomd0000000463 | 39 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000464 | 14 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000465 | 16 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000466 | 34 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000467 | 20 | PASS | 2.521 | 0.04475 | 28 | 0.3393 | 0.07429 | 0.00193 | PASS |
| biomd0000000468 | 79 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000469 | 786 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000470 | 786 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000471 | 657 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000472 | 657 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000473 | 713 | BAD_TEST (amici, bngsim: SBMLException: The SBML model contains features that are currently not supported by the AMICI SBML importer.) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000474 | 133 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000475 | 23 | PASS | 2.023 | 0.07017 | 20.44 | 0.6113 | 0.06765 | 0.003664 | PASS |
| biomd0000000476 | 16 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000477 | 43 | PASS | 4.083 | 0.5764 | 22.59 | 1.612 | 0.07414 | 0.006794 | PASS |
| biomd0000000478 | 33 | PASS | 3.025 | 0.2893 | 30.3 | 1.394 | 0.07459 | 0.007773 | PASS |
| biomd0000000479 | 28 | PASS | 0.9308 | 0.2426 | 30.11 | 1.155 | 0.08457 | 0.008628 | PASS |
| biomd0000000480 | 41 | PASS | 9.903 | 3.248 | 36.45 | 3.13 | 0.2309 | 0.03071 | PASS |
| biomd0000000481 | 42 | PASS | 5.312 | 1.244 | 32.88 | 2.317 | 0.1143 | 0.01242 | PASS |
| biomd0000000482 | 23 | PASS | 3.878 | 0.2402 | 22.44 | 1.242 | 0.05086 | 0.005097 | PASS |
| biomd0000000483 | 8 | PASS | 2.008 | 0.004437 | 21.85 | 0.06744 | 0.02718 | 0.0008656 | PASS |
| biomd0000000484 | 2 | PASS | 1.679 | 0.002882 | 22.12 | 0.02039 | 0.00828 | 0.0009862 | PASS |
| biomd0000000485 | 2 | PASS | 1.542 | 0.007547 | 24.14 | 0.04173 | 0.01428 | 0.001537 | PASS |
| biomd0000000486 | 2 | PASS | 1.293 | 0.002115 | 23.42 | 0.01852 | 0.008274 | 0.0007704 | PASS |
| biomd0000000487 | 6 | PASS | 1.449 | 0.002603 | 23.95 | 0.04228 | 0.01511 | 0.0006068 | PASS |
| biomd0000000488 | 69 | PASS | 5.952 | 0.4207 | 30.06 | 4.055 | 0.1301 | 0.007014 | PASS |
| biomd0000000489 | 53 | PASS | 3.14 | 0.3595 | 28.46 | 3.889 | 0.09971 | 0.003423 | PASS |
| biomd0000000490 | 33 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000491 | 57 | PASS | 3.835 | 0.9568 | 26.62 | 7.907 | 0.1275 | 0.003761 | PASS |
| biomd0000000492 | 52 | PASS | 4.309 | 0.7967 | 24.74 | 7.518 | 0.1316 | 0.003728 | PASS |
| biomd0000000493 | 3 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000494 | 80 | PASS | 9.145 | 3.281 | 45.97 | 9.245 | 0.2328 | 0.02002 | PASS |
| biomd0000000495 | 11 | PASS | 2.844 | 0.03792 | 27.48 | 0.3428 | 0.04795 | 0.001912 | PASS |
| biomd0000000496 | 295 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000497 | 295 | BAD_TEST (amici, bngsim: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: SBML import + sensitivity code generation + C++ comp) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000499 | 26 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'parameter_2', read once at load for the initial v) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000502 | 21 | PASS | 3.972 | 0.1703 | 30.37 | 0.8644 | 0.06923 | 0.004439 | PASS |
| biomd0000000503 | 76 | PASS | 13.09 | 2.727 | 45.57 | 11.07 | 0.2062 | 0.01417 | PASS |
| biomd0000000504 | 75 | PASS | 4.927 | 0.6615 | 29.57 | 7.792 | 0.1376 | 0.003435 | PASS |
| biomd0000000505 | 54 | PASS | 162 | 21.11 | 95.22 | 14.33 | 1.063 | 0.07166 | PASS |
| biomd0000000506 | 54 | PASS | 158.4 | 20.67 | 95.25 | 13.46 | 1.032 | 0.07021 | PASS |
| biomd0000000507 | 3 | PASS | 2.315 | 0.01112 | 27.3 | 0.03604 | 0.02489 | 0.001457 | PASS |
| biomd0000000508 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000509 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000510 | 47 | PASS | 9.893 | 4.561 | 38.25 | 7.711 | 0.1469 | 0.02544 | PASS |
| biomd0000000511 | 46 | PASS | 9.627 | 4.628 | 37.59 | 7.565 | 0.146 | 0.0267 | PASS |
| biomd0000000512 | 39 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000513 | 31 | PASS | 6.033 | 1.661 | 33.69 | 2.952 | 0.09281 | 0.01356 | PASS |
| biomd0000000514 | 46 | PASS | 9.211 | 4.7 | 37.03 | 7.722 | 0.1434 | 0.02631 | PASS |
| biomd0000000515 | 51 | PASS | 10.97 | 5.472 | 39.83 | 10.08 | 0.1663 | 0.0296 | PASS |
| biomd0000000516 | 50 | PASS | 10.99 | 5.7 | 40.17 | 9.724 | 0.166 | 0.02923 | PASS |
| biomd0000000517 | 4 | PASS | 1.988 | 0.01419 | 26.65 | 0.07527 | 0.04111 | 0.001501 | PASS |
| biomd0000000518 | 4 | PASS | 2.388 | 0.01307 | 24.68 | 0.07249 | 0.04129 | 0.001138 | PASS |
| biomd0000000519 | 3 | PASS | 1.994 | 0.006744 | 22.15 | 0.03927 | 0.03071 | 0.000889 | PASS |
| biomd0000000520 | 3 | PASS | 1.612 | 0.009191 | 24.86 | 0.07043 | 0.02386 | 0.001027 | PASS |
| biomd0000000521 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000522 | 16 | PASS | 3.385 | 0.2017 | 29.17 | 0.604 | 0.03045 | 0.003785 | PASS |
| biomd0000000523 | 18 | PASS | 2.272 | 0.02122 | 27.67 | 0.1853 | 0.05565 | 0.001762 | PASS |
| biomd0000000524 | 18 | PASS | 2.328 | 0.01948 | 27.39 | 0.1827 | 0.04764 | 0.001592 | PASS |
| biomd0000000525 | 18 | PASS | 2.084 | 0.02747 | 29.45 | 0.234 | 0.05467 | 0.001935 | PASS |
| biomd0000000526 | 18 | PASS | 2.712 | 0.02414 | 27.97 | 0.2272 | 0.06642 | 0.001695 | PASS |
| biomd0000000527 | 1 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000528 | 13 | PASS | 4.208 | 0.1052 | 27.08 | 0.4837 | 0.03767 | 0.0026 | PASS |
| biomd0000000529 | 13 | PASS | 6.759 | 0.312 | 28.21 | 0.5554 | 0.04242 | 0.003472 | PASS |
| biomd0000000530 | 10 | PASS | 1.866 | 0.01699 | 29.88 | 0.1655 | 0.04695 | 0.001376 | PASS |
| biomd0000000533 | 11 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000534 | 41 | PASS | 4.331 | 0.3669 | 35.1 | 1.194 | 0.151 | 0.01763 | PASS |
| biomd0000000535 | 42 | PASS | 4.592 | 0.4302 | 34.96 | 1.24 | 0.1492 | 0.02105 | PASS |
| biomd0000000536 | 39 | PASS | 4.566 | 0.2105 | 42.93 | 1.015 | 0.1485 | 0.008884 | PASS |
| biomd0000000537 | 44 | PASS | 4.868 | 0.5674 | 34.3 | 1.512 | 0.1565 | 0.03258 | PASS |
| biomd0000000538 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000539 | 6 | PASS | 1.769 | 0.1656 | 22.51 | 0.3436 | 0.02802 | 0.0173 | PASS |
| biomd0000000540 | 22 | PASS | 2.516 | 0.03814 | 31.81 | 0.3527 | 0.05706 | 0.005055 | PASS |
| biomd0000000541 | 37 | PASS | 3.51 | 0.1576 | 34.19 | 1.348 | 0.0632 | 0.007107 | PASS |
| biomd0000000542 | 45 | PASS | 5.197 | 1.606 | 30.85 | 4.489 | 0.1487 | 0.02147 | PASS |
| biomd0000000543 | 111 | PASS | 4.986 | 2.205 | 30.88 | 18.15 | 0.234 | 0.007478 | PASS |
| biomd0000000544 | 108 | PASS | 4.778 | 1.604 | 30.52 | 16.38 | 0.2241 | 0.007181 | PASS |
| biomd0000000545 | 14 | PASS | 2.294 | 0.0595 | 29.45 | 0.3307 | 0.03708 | 0.003122 | PASS |
| biomd0000000546 | 3 | PASS | 1.748 | 0.007983 | 22.85 | 0.01676 | 0.05129 | 0.002013 | PASS |
| biomd0000000547 | 12 | UNSUPPORTED (amici, bngsim: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000548 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000549 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000550 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000551 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000552 | 3 | PASS | 1.437 | 0.004226 | 21.16 | 0.01946 | 0.02051 | 0.001145 | PASS |
| biomd0000000553 | 3 | PASS | 1.487 | 0.006462 | 24.34 | 0.03032 | 0.0194 | 0.001803 | PASS |
| biomd0000000554 | 51 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000556 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000557 | 25 | PASS | 3.312 | 0.2006 | 30.33 | 0.7211 | 0.09163 | 0.007571 | PASS |
| biomd0000000558 | 2 | PASS | 2.041 | 0.0239 | 24.86 | 0.0709 | 0.03254 | 0.003216 | PASS |
| biomd0000000559 | 90 | PASS | 4.309 | 0.1975 | 29.59 | 2.017 | 0.187 | 0.01046 | PASS |
| biomd0000000560 | 65 | PASS | 5.066 | 0.5866 | 30.51 | 5.668 | 0.1237 | 0.005143 | PASS |
| biomd0000000563 | 10 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000564 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000565 | 26 | PASS | 7.441 | 3.954 | 30.34 | 4.329 | 0.1265 | 0.01622 | PASS |
| biomd0000000566 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000567 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000568 | 39 | PASS | 13.05 | 6.045 | 31.15 | 1.521 | 0.4178 | 0.06209 | PASS |
| biomd0000000569 | 21 | PASS | 3.729 | 0.04045 | 25.93 | 0.276 | 0.1069 | 0.003351 | PASS |
| biomd0000000570 | 20 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'from_increase_to_sta) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000571 | 76 | DIFF: unattributed (no check decided) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000572 | 26 | PASS | 7.834 | 5.474 | 30.68 | 6.306 | 0.1148 | 0.03475 | PASS |
| biomd0000000573 | 2 | PASS | 1.82 | 0.01313 | 21.62 | 0.0239 | 0.02251 | 0.001842 | PASS |
| biomd0000000575 | 76 | PASS | 8.099 | 3.991 | 34.5 | 11.87 | 0.2185 | 0.01513 | PASS |
| biomd0000000576 | 42 | PASS | 2.89 | 0.4221 | 28.28 | 2.185 | 0.1015 | 0.009049 | PASS |
| biomd0000000577 | 32 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000578 | 76 | PASS | 7.483 | 0.7101 | 46.26 | 3.599 | 0.1694 | 0.01349 | PASS |
| biomd0000000579 | 240 | PASS | 9.82 | 11.6 | 32.48 | 56.5 | 0.4172 | 0.05604 | PASS |
| biomd0000000580 | 39 | PASS | 2.95 | 0.1894 | 27.78 | 0.6278 | 0.1008 | 0.00843 | PASS |
| biomd0000000581 | 28 | PASS | 2.051 | 0.1014 | 29.76 | 0.7989 | 0.07338 | 0.003556 | PASS |
| biomd0000000582 | 40 | PASS | 3.454 | 0.3476 | 30.95 | 0.8727 | 0.09731 | 0.01283 | PASS |
| biomd0000000583 | 23 | PASS | 2.714 | 0.2984 | 29.44 | 1.337 | 0.09425 | 0.007033 | PASS |
| biomd0000000584 | 35 | PASS | 2.742 | 0.1374 | 27.73 | 0.4946 | 0.05284 | 0.005974 | PASS |
| biomd0000000585 | 23 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000586 | 10 | PASS | 2.044 | 0.01505 | 27.09 | 0.095 | 0.09069 | 0.002423 | PASS |
| biomd0000000587 | 10 | PASS | 2.609 | 0.0147 | 26.32 | 0.09866 | 0.1139 | 0.002328 | PASS |
| biomd0000000588 | 76 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000589 | 13 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000590 | 9 | PASS | 2.59 | 0.05974 | 24.64 | 0.2809 | 0.04567 | 0.003717 | PASS |
| biomd0000000591 | 13 | PASS | 2.771 | 0.02149 | 28.63 | 0.08183 | 0.04506 | 0.003118 | PASS |
| biomd0000000594 | 33 | PASS | 6.841 | 0.07873 | 27.86 | 0.2716 | 0.1962 | 0.006922 | PASS |
| biomd0000000595 | 218 | PASS | 60.28 | 1.448 | 92.91 | 3.854 | 2.056 | 0.07301 | PASS |
| biomd0000000596 | 15 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000597 | 28 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000598 | 28 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000599 | 30 | PASS | 3.596 | 0.09264 | 21.99 | 0.2147 | 0.08704 | 0.004668 | PASS |
| biomd0000000600 | 18 | PASS | 2.05 | 0.04392 | 27.4 | 0.3231 | 0.08269 | 0.002093 | PASS |
| biomd0000000602 | 56 | PASS | 7.668 | 0.7623 | 33.3 | 4.491 | 0.1797 | 0.006894 | PASS |
| biomd0000000603 | 29 | PASS | 10.36 | 6.92 | 42.09 | 3.587 | 0.5823 | 0.03299 | PASS |
| biomd0000000604 | 29 | PASS | 10.4 | 5.617 | 43.33 | 3.064 | 0.5787 | 0.03242 | PASS |
| biomd0000000605 | 29 | PASS | 10.53 | 5.905 | 44.23 | 2.852 | 0.5802 | 0.03209 | PASS |
| biomd0000000606 | 29 | PASS | 10.26 | 4.804 | 45.7 | 2.837 | 0.5558 | 0.02473 | PASS |
| biomd0000000607 | 29 | PASS | 10.31 | 5.161 | 43.71 | 2.928 | 0.5661 | 0.02809 | PASS |
| biomd0000000608 | 52 | PASS | 12.33 | 2.098 | 29.93 | 5.317 | 1.005 | 0.01779 | PASS |
| biomd0000000609 | 5 | PASS | 1.769 | 0.01127 | 21.72 | 0.08033 | 0.04296 | 0.0007009 | PASS |
| biomd0000000610 | 29 | PASS | 10.07 | 1.217 | 43.89 | 1.877 | 0.5594 | 0.01009 | PASS |
| biomd0000000611 | 66 | PASS | 4.508 | 0.6549 | 28.17 | 5.423 | 0.1057 | 0.004244 | PASS |
| biomd0000000612 | 37 | PASS | 3.88 | 0.2057 | 33.11 | 2.182 | 0.08929 | 0.00519 | PASS |
| biomd0000000613 | 31 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'Pic0', read once at load for the initial value of) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000614 | 1 | PASS | 1.441 | 0.003029 | 23.77 | 0.01913 | 0.01662 | 0.001063 | PASS |
| biomd0000000615 | 4 | PASS | 2.232 | 0.007047 | 21.82 | 0.04279 | 0.06208 | 0.00151 | PASS |
| biomd0000000616 | 4 | PASS | 2.222 | 0.02478 | 26.84 | 0.04399 | 0.04624 | 0.002926 | PASS |
| biomd0000000617 | 1 | PASS | 4.463 | 0.06943 | 25.4 | 0.04089 | 0.03191 | 0.002714 | PASS |
| biomd0000000618 | 52 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000620 | 35 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000621 | 35 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000622 | 11 | PASS | 1.737 | 0.04704 | 29.14 | 0.3022 | 0.04814 | 0.002565 | PASS |
| biomd0000000623 | 31 | PASS | 3.037 | 0.3514 | 26.78 | 1.107 | 0.0689 | 0.007201 | PASS |
| biomd0000000624 | 7 | PASS | 1.773 | 0.006457 | 28.12 | 0.07875 | 0.01924 | 0.001017 | PASS |
| biomd0000000625 | 19 | PASS | 2.739 | 0.1392 | 26.93 | 0.8563 | 0.09545 | 0.003434 | PASS |
| biomd0000000626 | 6 | PASS | 2.441 | 0.03797 | 22.3 | 0.1336 | 0.03589 | 0.001548 | PASS |
| biomd0000000627 | 65 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000628 | 135 | EXCEPTION (bngsim: CodegenBuildError: Failed to build the compiled right-hand side forward sensitivity requires (CodegenBuildError: Codegen) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000629 | 5 | PASS | 0.3008 | 0.002519 | 23.63 | 0.03019 | 0.01572 | 0.0006895 | PASS |
| biomd0000000630 | 6 | PASS | 2.299 | 0.007496 | 27.48 | 0.07362 | 0.04225 | 0.001083 | PASS |
| biomd0000000631 | 12 | PASS | 2.764 | 0.06834 | 22.45 | 0.4785 | 0.04794 | 0.00239 | PASS |
| biomd0000000632 | 9 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for 'CycECdk2a_0', read once at load for the initial v) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000634 | 69 | PASS | 5.745 | 0.4321 | 30.79 | 4.317 | 0.1316 | 0.007296 | PASS |
| biomd0000000635 | 80 | PASS | 5.703 | 1.329 | 31.13 | 8.474 | 0.2006 | 0.00501 | PASS |
| biomd0000000636 | 78 | PASS | 6.213 | 1.424 | 43.34 | 9.313 | 0.2288 | 0.01065 | PASS |
| biomd0000000639 | 17 | PASS | 2.085 | 0.01648 | 27.97 | 0.1919 | 0.03787 | 0.001469 | PASS |
| biomd0000000640 | 45 | PASS | 3.404 | 0.3017 | 28.96 | 1.324 | 0.09235 | 0.007769 | PASS |
| biomd0000000641 | 12 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000642 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000644 | 6 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000646 | 18 | PASS | 2.149 | 0.091 | 22.7 | 0.2935 | 0.08603 | 0.004529 | PASS |
| biomd0000000647 | 11 | PASS | 0.3733 | 0.0115 | 23.69 | 0.03559 | 0.03037 | 0.00128 | PASS |
| biomd0000000648 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000650 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000651 | 29 | PASS | 2.331 | 0.308 | 25.01 | 1.151 | 0.06767 | 0.01042 | PASS |
| biomd0000000652 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000653 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000654 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000655 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000656 | 54 | EXCEPTION (bngsim: RuntimeError: BNGsim reports no species for 1 state species (e.g. ['null'])) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000657 | 3 | PASS | 2.81 | 1.028 | 22.2 | 0.4941 | 0.02035 | 0.01917 | PASS |
| biomd0000000658 | 16 | PASS | 2.526 | 0.1233 | 30.07 | 0.4747 | 0.06789 | 0.006097 | PASS |
| biomd0000000659 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000660 | 20 | PASS | 2.785 | 0.3139 | 27.21 | 0.6912 | 0.08533 | 0.01429 | PASS |
| biomd0000000661 | 7 | PASS | 2.096 | 0.08845 | 24.61 | 0.2349 | 0.05073 | 0.007884 | PASS |
| biomd0000000662 | 5 | PASS | 1.99 | 0.01149 | 26.3 | 0.05696 | 0.04376 | 0.001483 | PASS |
| biomd0000000663 | 3 | PASS | 1.778 | 0.005877 | 22.39 | 0.0161 | 0.03048 | 0.001206 | PASS |
| biomd0000000664 | 8 | PASS | 1.796 | 0.05624 | 27.24 | 0.03774 | 0.06775 | 0.003069 | PASS |
| biomd0000000665 | 8 | PASS | 2.373 | 0.02651 | 27.68 | 0.139 | 0.09807 | 0.003651 | PASS |
| biomd0000000666 | 48 | PASS | 5.116 | 2.418 | 30.44 | 4.815 | 0.1076 | 0.03382 | PASS |
| biomd0000000667 | 103 | PASS | 4.791 | 5.106 | 30.19 | 8.119 | 0.2327 | 0.07673 | PASS |
| biomd0000000668 | 14 | PASS | 3.008 | 0.02112 | 27.71 | 0.1573 | 0.06028 | 0.001945 | PASS |
| biomd0000000669 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000670 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000671 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000672 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000674 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000675 | 21 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000676 | 15 | PASS | 1.79 | 0.01647 | 27.38 | 0.04219 | 0.05725 | 0.001488 | PASS |
| biomd0000000677 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000678 | 4 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000679 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000680 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000681 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000682 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000683 | 4 | PASS | 2.549 | 0.03255 | 28.23 | 0.05891 | 0.04832 | 0.004683 | PASS |
| biomd0000000684 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000685 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000686 |  | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000687 | 15 | PASS | 1.918 | 0.09306 | 22.42 | 0.2988 | 0.06223 | 0.006379 | PASS |
| biomd0000000688 | 16 | PASS | 2.008 | 0.07222 | 23.87 | 0.2248 | 0.07243 | 0.004076 | PASS |
| biomd0000000689 | 17 | PASS | 2.153 | 0.02109 | 29.68 | 0.1986 | 0.04005 | 0.001905 | PASS |
| biomd0000000690 | 17 | PASS | 1.926 | 0.02554 | 29.36 | 0.2101 | 0.04301 | 0.002378 | PASS |
| biomd0000000691 | 19 | PASS | 2.672 | 8.21 | 27.78 | 6.721 | 0.04125 | 0.4522 | PASS |
| biomd0000000692 | 8 | PASS | 1.657 | 0.01013 | 23.46 | 0.06777 | 0.03706 | 0.001431 | PASS |
| biomd0000000693 | 27 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000695 | 12 | UNSUPPORTED (amici, bngsim: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000696 | 9 | PASS | 2.748 | 0.1622 | 25.87 | 0.4249 | 0.06422 | 0.01989 | PASS |
| biomd0000000697 | 16 | PASS | 2.984 | 0.4257 | 27.77 | 0.4007 | 0.06689 | 0.00791 | PASS |
| biomd0000000698 | 7 | PASS | 2.803 | 0.1072 | 26.16 | 0.207 | 0.06241 | 0.005615 | PASS |
| biomd0000000699 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000700 | 30 | PASS | 3.373 | 0.7144 | 29.19 | 0.6052 | 0.1358 | 0.01815 | PASS |
| biomd0000000701 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000702 | 36 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol avogadro with value avogadro, but avogadro was already instantiated wit) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000703 | 11 | PASS | 5.724 | 0.6439 | 25.62 | 1.005 | 0.09295 | 0.005967 | PASS |
| biomd0000000704 | 17 | PASS | 2.561 | 0.1453 | 22.81 | 0.6076 | 0.08616 | 0.006319 | PASS |
| biomd0000000705 | 43 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, 10000) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000706 | 57 | PASS | 6.543 | 1.448 | 32.23 | 223.3 | 0.3382 | 0.02353 | PASS |
| biomd0000000707 | 5 | PASS | 1.808 | 0.06293 | 22.85 | 0.1108 | 0.03159 | 0.005461 | PASS |
| biomd0000000708 | 5 | PASS | 1.948 | 0.006886 | 22.7 | 0.06007 | 0.0315 | 0.001034 | PASS |
| biomd0000000709 | 5 | PASS | 1.457 | 0.01371 | 23.18 | 0.09674 | 0.03264 | 0.001627 | PASS |
| biomd0000000710 | 7 | PASS | 2.096 | 0.01937 | 22.71 | 0.04191 | 0.05301 | 0.002332 | PASS |
| biomd0000000711 | 11 | PASS | 2.559 | 0.2446 | 26.28 | 0.5022 | 0.07506 | 0.01822 | PASS |
| biomd0000000712 | 4 | PASS | 1.782 | 0.01778 | 24.61 | 0.03171 | 0.02808 | 0.002477 | PASS |
| biomd0000000713 | 3 | PASS | 2.263 | 0.01003 | 22.36 | 0.02145 | 0.03246 | 0.001844 | PASS |
| biomd0000000714 | 4 | PASS | 2.355 | 0.05201 | 22.52 | 0.05595 | 0.04978 | 0.002228 | PASS |
| biomd0000000715 | 5 | PASS | 1.511 | 0.01105 | 22.22 | 0.0213 | 0.03229 | 0.00181 | PASS |
| biomd0000000716 | 4 | PASS |  |  |  |  | 0.07429 | 0.005571 | PASS |
| biomd0000000717 | 4 | PASS | 1.815 | 0.006325 | 26.85 | 0.0402 | 0.05236 | 0.002155 | PASS |
| biomd0000000718 | 16 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'Pelong_threshold' ha) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000719 | 7 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000720 | 9 | PASS | 2.086 | 0.3778 | 26.66 | 0.5235 | 0.06158 | 0.01497 | PASS |
| biomd0000000721 | 5 | PASS | 2.532 | 0.04856 | 22.08 | 0.05331 | 0.0397 | 0.001856 | PASS |
| biomd0000000722 | 5 | PASS | 2.534 | 0.06229 | 27.12 | 0.06751 | 0.06256 | 0.003187 | PASS |
| biomd0000000723 | 25 | PASS | 6.933 | 4.263 | 26.29 | 5.705 | 0.2001 | 0.08198 | PASS |
| biomd0000000724 | 39 | PASS | 2.778 | 0.1338 | 25.76 | 0.2388 | 0.08684 | 0.0054 | PASS |
| biomd0000000725 | 51 | PASS | 4.916 | 0.9233 | 30.03 | 4.251 | 0.1107 | 0.01106 | PASS |
| biomd0000000726 | 8 | PASS | 2.102 | 0.01836 | 22.8 | 0.03961 | 0.06006 | 0.001434 | PASS |
| biomd0000000727 | 30 | PASS | 6.007 | 1.847 | 42.89 | 2.334 | 0.1388 | 0.009007 | PASS |
| biomd0000000728 | 2 | PASS | 1.897 | 0.3717 | 22.8 | 0.6615 | 0.01817 | 0.07806 | PASS |
| biomd0000000729 | 3 | PASS | 1.609 | 0.06003 | 24.99 | 0.1512 | 0.03082 | 0.005371 | PASS |
| biomd0000000730 | 45 | PASS | 6.972 | 2.947 | 30.64 | 7.473 | 0.2446 | 0.02271 | PASS |
| biomd0000000731 | 18 | PASS | 4.428 | 0.2467 | 29.42 | 0.6502 | 0.07272 | 0.003831 | PASS |
| biomd0000000732 | 5 | PASS | 2.061 | 0.05006 | 26.02 | 0.1394 | 0.02838 | 0.003944 | PASS |
| biomd0000000733 | 3 | PASS | 1.784 | 0.01442 | 22.74 | 0.03466 | 0.03092 | 0.002128 | PASS |
| biomd0000000734 | 23 | PASS | 4.357 | 0.06888 | 29.08 | 0.3333 | 0.1296 | 0.005037 | PASS |
| biomd0000000735 | 23 | PASS | 4.93 | 0.1063 | 29.42 | 0.5311 | 0.1324 | 0.007184 | PASS |
| biomd0000000736 | 12 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000737 | 12 | PASS | 3.037 | 0.02586 | 27.14 | 0.1378 | 0.06591 | 0.002164 | PASS |
| biomd0000000738 | 12 | PASS | 2.71 | 0.02204 | 30.29 | 0.1256 | 0.06401 | 0.001751 | PASS |
| biomd0000000739 | 24 | PASS | 1.78 | 0.01515 | 28.15 | 0.07748 | 0.08188 | 0.0008673 | PASS |
| biomd0000000740 | 43 | PASS | 6.092 | 0.1869 | 29.46 | 0.2915 | 0.09519 | 0.004665 | PASS |
| biomd0000000741 | 4 | PASS | 2.061 | 0.01 | 22.55 | 0.06631 | 0.04333 | 0.001346 | PASS |
| biomd0000000742 | 2 | PASS | 1.861 | 0.004223 | 22.18 | 0.02454 | 0.02429 | 0.0009625 | PASS |
| biomd0000000743 | 4 | PASS | 2.39 | 0.02104 | 24.64 | 0.07442 | 0.06587 | 0.00136 | PASS |
| biomd0000000744 | 5 | PASS | 2.446 | 0.03503 | 22.49 | 0.1343 | 0.05855 | 0.002279 | PASS |
| biomd0000000745 | 5 | PASS | 2.114 | 0.003162 | 22.59 | 0.01092 | 0.05375 | 0.000537 | PASS |
| biomd0000000746 | 3 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, 20000) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000747 | 33 | PASS | 2.222 | 0.4277 | 23.88 | 1.545 | 0.08215 | 0.0114 | PASS |
| biomd0000000748 | 4 | PASS | 1.595 | 0.0168 | 21.41 | 0.03524 | 0.0442 | 0.002355 | PASS |
| biomd0000000749 | 4 | PASS | 1.957 | 0.01016 | 25.55 | 0.01521 | 0.04791 | 0.001271 | PASS |
| biomd0000000750 | 8 | PASS | 2.915 | 0.06647 | 23.27 | 0.119 | 0.05593 | 0.002922 | PASS |
| biomd0000000751 | 2 | PASS | 1.836 | 0.05009 | 22.61 | 0.1077 | 0.02189 | 0.007096 | PASS |
| biomd0000000752 | 3 | PASS | 1.524 | 0.05656 | 23.87 | 0.1359 | 0.03171 | 0.005683 | PASS |
| biomd0000000753 | 2 | PASS | 1.643 | 0.007597 | 22.9 | 0.02509 | 0.02865 | 0.001367 | PASS |
| biomd0000000754 | 3 | PASS | 2.204 | 0.02927 | 23.03 | 0.07498 | 0.03998 | 0.002646 | PASS |
| biomd0000000755 | 9 | DIFF: amici wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000756 | 4 | PASS | 1.921 | 0.07116 | 23.23 | 0.1553 | 0.04269 | 0.004044 | PASS |
| biomd0000000757 | 10 | PASS | 2.553 | 0.07962 | 23.38 | 0.2351 | 0.07114 | 0.004314 | PASS |
| biomd0000000758 | 2 | PASS | 1.652 | 0.0133 | 22.87 | 0.02632 | 0.01987 | 0.002625 | PASS |
| biomd0000000759 | 6 | PASS | 2.549 | 0.03254 | 23.2 | 0.06416 | 0.07627 | 0.002394 | PASS |
| biomd0000000760 | 2 | EXCEPTION (bngsim: ParameterError: sensitivity_params: 't' is the species 'T', not a parameter: sensitivity_ic=['T'] computes sensitivities) |  |  |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000761 | 6 | PASS | 2.249 | 0.02139 | 23.06 | 0.03534 | 0.05585 | 0.001915 | PASS |
| biomd0000000762 | 2 | PASS | 1.936 | 0.006762 | 22.28 | 0.01549 | 0.02596 | 0.00108 | PASS |
| biomd0000000763 | 3 | PASS | 1.935 | 0.03102 | 22.6 | 0.09164 | 0.0308 | 0.003817 | PASS |
| biomd0000000764 | 4 | PASS | 1.82 | 0.01968 | 25.82 | 0.04972 | 0.05498 | 0.002936 | PASS |
| biomd0000000765 | 4 | PASS | 1.766 | 0.007907 | 23.94 | 0.01914 | 0.03141 | 0.002268 | PASS |
| biomd0000000766 | 5 | PASS | 1.803 | 0.03994 | 22.3 | 0.07562 | 0.04049 | 0.003621 | PASS |
| biomd0000000767 | 3 | PASS | 1.888 | 0.006483 | 26.62 | 0.02323 | 0.02562 | 0.001061 | PASS |
| biomd0000000768 | 5 | PASS | 2.416 | 0.018 | 22.86 | 0.03961 | 0.06427 | 0.001781 | PASS |
| biomd0000000769 | 5 | PASS | 2.562 | 0.1842 | 21.9 | 0.6673 | 0.06555 | 0.00859 | PASS |
| biomd0000000770 | 4 | PASS | 1.674 | 3.072 | 23.98 | 20.98 | 0.028 | 0.005695 | PASS |
| biomd0000000771 | 3 | PASS | 1.643 | 0.007817 | 23.01 | 0.01854 | 0.02281 | 0.001133 | PASS |
| biomd0000000773 | 3 | PASS | 2.912 | 0.03683 | 23.02 | 0.08676 | 0.02699 | 0.001676 | PASS |
| biomd0000000774 | 2 | PASS | 2.059 | 0.01726 | 22.64 | 0.04824 | 0.03039 | 0.001391 | PASS |
| biomd0000000775 | 4 | PASS | 1.989 | 0.01646 | 28.49 | 0.02321 | 0.07935 | 0.003518 | PASS |
| biomd0000000776 | 2 | PASS | 1.983 | 0.004672 | 23.29 | 0.009488 | 0.04121 | 0.001163 | PASS |
| biomd0000000777 | 3 | PASS | 1.991 | 0.003389 | 22.76 | 0.01024 | 0.02903 | 0.0006926 | PASS |
| biomd0000000778 | 3 | PASS | 1.618 | 0.04515 | 21.72 | 0.08832 | 0.0324 | 0.004242 | PASS |
| biomd0000000779 | 6 | PASS | 2.868 | 0.03918 | 25.56 | 0.06618 | 0.05455 | 0.002223 | PASS |
| biomd0000000780 | 4 | PASS | 1.736 | 0.01378 | 23.32 | 0.06769 | 0.05085 | 0.00185 | PASS |
| biomd0000000781 | 3 | PASS | 1.93 | 0.008262 | 22.01 | 0.04068 | 0.03793 | 0.001545 | PASS |
| biomd0000000782 | 2 | PASS | 1.593 | 0.007279 | 23.57 | 0.03853 | 0.02588 | 0.001621 | PASS |
| biomd0000000783 | 3 | PASS | 2.021 | 0.1475 | 21.96 | 0.2774 | 0.02399 | 0.01153 | PASS |
| biomd0000000784 | 3 | PASS | 2.884 | 0.03351 | 23.52 | 0.01944 | 0.02499 | 0.001338 | PASS |
| biomd0000000785 | 2 | PASS | 1.534 | 0.02 | 23.41 | 0.05214 | 0.01959 | 0.00403 | PASS |
| biomd0000000786 | 16 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000787 | 2 | PASS | 2.031 | 0.04918 | 26.59 | 0.08535 | 0.03123 | 0.0103 | PASS |
| biomd0000000788 | 8 | PASS | 2.089 | 0.04641 | 22.44 | 0.08399 | 0.05273 | 0.004029 | PASS |
| biomd0000000789 | 4 | REFERENCE_FAILED (amici: SBMLException: Event virus_treatment_1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000790 | 4 | PASS | 2.073 | 0.1172 | 22.59 | 0.2703 | 0.04491 | 0.006423 | PASS |
| biomd0000000791 | 5 | REFERENCE_FAILED (amici: SBMLException: Event vaccine_administration has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000792 | 6 | PASS | 1.787 | 0.03917 | 23.03 | 0.1765 | 0.04227 | 0.002187 | PASS |
| biomd0000000793 | 2 | PASS | 1.781 | 0.0033 | 22.48 | 0.008163 | 0.0219 | 0.0009998 | PASS |
| biomd0000000794 | 17 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000795 | 2 | PASS | 1.835 | 0.004767 | 24.92 | 0.01129 | 0.02348 | 0.001094 | PASS |
| biomd0000000796 | 5 | PASS | 1.755 | 0.01947 | 23.43 | 0.08846 | 0.05092 | 0.001764 | PASS |
| biomd0000000797 | 4 | PASS | 1.724 | 0.02504 | 24.92 | 0.1067 | 0.03943 | 0.002726 | PASS |
| biomd0000000798 | 5 | PASS | 1.795 | 0.01198 | 22.91 | 0.07246 | 0.03657 | 0.00135 | PASS |
| biomd0000000799 | 2 | PASS | 1.601 | 0.00254 | 22.61 | 0.006838 | 0.01843 | 0.0006769 | PASS |
| biomd0000000800 | 3 | PASS | 2.124 | 0.009777 | 23.96 | 0.04802 | 0.03092 | 0.00128 | PASS |
| biomd0000000801 | 4 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Forward sensitivity is not supported for this model: it branches on a rate-law condition wh) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000802 | 4 | PASS | 2.113 | 0.008735 | 22.5 | 0.05371 | 0.03952 | 0.001543 | PASS |
| biomd0000000804 | 3 | PASS | 2.182 | 0.006558 | 23.05 | 0.01091 | 0.03891 | 0.0008225 | PASS |
| biomd0000000805 | 4 | PASS | 1.634 | 0.01557 | 27.2 | 0.02689 | 0.0627 | 0.002605 | PASS |
| biomd0000000806 | 6 | PASS | 2.58 | 0.0849 | 27.99 | 0.1596 | 0.08191 | 0.006689 | PASS |
| biomd0000000807 | 3 | PASS | 2.325 | 0.02444 | 24.3 | 0.0751 | 0.05797 | 0.001334 | PASS |
| biomd0000000808 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000809 | 4 | PASS | 1.713 | 0.01154 | 26.13 | 0.02539 | 0.04003 | 0.001612 | PASS |
| biomd0000000810 | 14 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000811 | 6 | PASS | 3.51 | 0.0966 | 23.54 | 0.3238 | 0.06324 | 0.00337 | PASS |
| biomd0000000812 | 6 | PASS | 1.586 | 0.004903 | 23.55 | 0.01028 | 0.04104 | 0.0009544 | PASS |
| biomd0000000813 | 3 | PASS | 1.968 | 0.01103 | 23.01 | 0.07273 | 0.03417 | 0.001594 | PASS |
| biomd0000000814 | 3 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000815 | 2 | PASS |  |  |  |  | 0.05687 | 0.002174 | PASS |
| biomd0000000816 | 8 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000817 | 8 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000818 | 11 | PASS | 2.153 | 0.08784 | 28.08 | 0.108 | 0.0395 | 0.008079 | PASS |
| biomd0000000819 | 11 | PASS | 4.031 | 0.1819 | 24.51 | 0.3114 | 0.08469 | 0.006595 | PASS |
| biomd0000000820 | 7 | PASS | 1.829 | 0.02202 | 28.11 | 0.07509 | 0.04411 | 0.003737 | PASS |
| biomd0000000821 | 3 | PASS | 1.696 | 0.01019 | 22.37 | 0.03587 | 0.03379 | 0.001753 | PASS |
| biomd0000000822 | 8 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000823 | 16 | PASS | 2.471 | 1.05 | 26.33 | 1.638 | 0.04012 | 0.02064 | PASS |
| biomd0000000824 | 2 | PASS | 1.72 | 0.003929 | 22.54 | 0.00719 | 0.01988 | 0.0007318 | PASS |
| biomd0000000825 | 3 | UNSUPPORTED (amici, bngsim: RuntimeError: AMICI simulation failed with status -99) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000000826 | 13 | PASS | 4.586 | 1.071 | 24.25 | 1.897 | 0.08888 | 0.02529 | PASS |
| biomd0000000827 | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000828 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000829 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000830 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000831 | 3 | PASS | 1.549 | 0.02898 | 27.83 | 0.03842 | 0.03656 | 0.0039 | PASS |
| biomd0000000832 | 20 | PASS | 3.41 | 0.7825 | 23.74 | 2.374 | 0.06826 | 0.02033 | PASS |
| biomd0000000833 | 61 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -43) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000834 | 75 | PASS | 9.186 | 3 | 32.74 | 2.394 | 0.287 | 0.07895 | PASS |
| biomd0000000835 | 55 | PASS | 70 | 14.7 | 71.55 | 2.723 | 0.7396 | 0.04592 | PASS |
| biomd0000000836 | 2 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000837 | 8 | PASS | 2.865 | 0.05993 | 27.85 | 0.1589 | 0.09336 | 0.003354 | PASS |
| biomd0000000838 | 3 | PASS | 1.94 | 0.02764 | 25.38 | 0.04052 | 0.04036 | 0.001168 | PASS |
| biomd0000000839 | 8 | PASS | 2.554 | 0.1305 | 23.02 | 0.3404 | 0.06476 | 0.01189 | PASS |
| biomd0000000840 | 5 | PASS | 1.493 | 0.009533 | 22.13 | 0.06644 | 0.03133 | 0.001295 | PASS |
| biomd0000000842 | 21 | PASS | 2.455 | 0.05315 | 28.46 | 0.09771 | 0.09706 | 0.003022 | PASS |
| biomd0000000843 | 10 | PASS | 2.103 | 0.03317 | 23.54 | 0.1737 | 0.0559 | 0.002626 | PASS |
| biomd0000000844 | 9 | PASS | 5.048 | 12.06 | 24.71 | 4.281 | 0.09586 | 0.1071 | PASS |
| biomd0000000845 | 3 | PASS | 1.904 | 0.05685 | 23.44 | 0.1351 | 0.02589 | 0.01251 | PASS |
| biomd0000000846 | 3 | PASS | 2.058 | 0.005545 | 22.85 | 0.02019 | 0.03043 | 0.001263 | PASS |
| biomd0000000848 | 9 | PASS | 1.982 | 0.05572 | 22.41 | 0.2625 | 0.05995 | 0.002848 | PASS |
| biomd0000000849 | 23 | BAD_TEST (amici, bngsim: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000850 | 3 | PASS | 1.513 | 0.006667 | 23.32 | 0.03801 | 0.01991 | 0.001572 | PASS |
| biomd0000000851 | 5 | PASS | 1.813 | 0.002498 | 26.37 | 0.003914 | 0.02668 | 0.0007283 | PASS |
| biomd0000000852 | 6 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -3) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000853 | 9 | PASS | 2.291 | 0.08161 | 27.14 | 0.2172 | 0.08452 | 0.004303 | PASS |
| biomd0000000854 | 4 | PASS | 1.799 | 0.004683 | 23.28 | 0.0371 | 0.03195 | 0.001604 | PASS |
| biomd0000000855 | 4 | PASS | 2.746 | 0.04803 | 23.37 | 0.1778 | 0.04118 | 0.002511 | PASS |
| biomd0000000856 | 26 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000857 | 10 | PASS | 2.508 | 0.3448 | 27.31 | 0.7686 | 0.06623 | 0.01473 | PASS |
| biomd0000000858 | 10 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000859 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000860 | 4 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000861 | 26 | PASS | 3.599 | 0.1322 | 27.01 | 0.9519 | 0.07163 | 0.005034 | PASS |
| biomd0000000862 | 9 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000863 | 6 | PASS | 4 | 0.02239 | 27.94 | 0.03495 | 0.05128 | 0.001737 | PASS |
| biomd0000000864 | 7 | PASS | 1.964 | 0.01559 | 24.74 | 0.02772 | 0.04195 | 0.003041 | PASS |
| biomd0000000867 | 10 | PASS | 2.963 | 0.1231 | 24.97 | 0.4779 | 0.05779 | 0.004227 | PASS |
| biomd0000000872 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000873 | 42 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000874 | 4 | PASS | 1.893 | 0.008198 | 21.93 | 0.0233 | 0.03994 | 0.001236 | PASS |
| biomd0000000875 | 4 | PASS | 1.439 | 0.004734 | 22.85 | 0.0128 | 0.02832 | 0.0009463 | PASS |
| biomd0000000876 | 4 | PASS | 1.589 | 0.1657 | 23.5 | 0.3268 | 0.02866 | 0.01795 | PASS |
| biomd0000000877 | 4 | PASS | 1.646 | 0.01209 | 21.5 | 0.07004 | 0.03211 | 0.001729 | PASS |
| biomd0000000878 | 3 | PASS | 1.817 | 1.704 | 21.19 | 2.617 | 0.01707 | 0.1405 | PASS |
| biomd0000000879 | 3 | PASS | 1.883 | 0.124 | 28.27 | 0.123 | 0.06923 | 0.01757 | PASS |
| biomd0000000880 | 4 | PASS | 2.084 | 0.01374 | 24.97 | 0.06358 | 0.03821 | 0.001624 | PASS |
| biomd0000000882 | 3 | PASS | 1.975 | 0.003745 | 22.42 | 0.008018 | 0.02488 | 0.0009865 | PASS |
| biomd0000000883 | 75 | PASS | 5.139 | 3.213 | 39.41 | 10.99 | 0.1919 | 0.038 | PASS |
| biomd0000000884 | 3 | PASS | 1.741 | 0.01198 | 23.75 | 0.0632 | 0.03507 | 0.002345 | PASS |
| biomd0000000885 | 4 | PASS | 1.54 | 0.01147 | 21.98 | 0.06512 | 0.03081 | 0.002092 | PASS |
| biomd0000000886 | 5 | PASS | 1.714 | 0.03598 | 22.99 | 0.1355 | 0.0443 | 0.003467 | PASS |
| biomd0000000887 | 4 | PASS | 2.116 | 0.008164 | 24.86 | 0.05514 | 0.03152 | 0.001223 | PASS |
| biomd0000000888 | 4 | PASS | 1.864 | 0.01482 | 22.89 | 0.03838 | 0.04334 | 0.001446 | PASS |
| biomd0000000889 | 12 | PASS | 6.363 | 0.3348 | 23.7 | 0.426 | 0.06177 | 0.0039 | PASS |
| biomd0000000890 | 3 | PASS | 2.101 | 0.01592 | 24.51 | 0.04851 | 0.02541 | 0.001328 | PASS |
| biomd0000000891 | 3 | PASS | 1.931 | 0.01353 | 22.77 | 0.02723 | 0.02976 | 0.001615 | PASS |
| biomd0000000892 | 4 | PASS | 1.772 | 0.007609 | 22.29 | 0.01558 | 0.03471 | 0.001149 | PASS |
| biomd0000000893 | 3 | PASS | 1.813 | 0.1824 | 22.16 | 0.3323 | 0.02178 | 0.03264 | PASS |
| biomd0000000894 | 3 | PASS | 1.605 | 0.005764 | 21.72 | 0.01277 | 0.03086 | 0.001137 | PASS |
| biomd0000000895 | 9 | PASS | 3.626 | 0.454 | 23.87 | 0.656 | 0.0627 | 0.006944 | PASS |
| biomd0000000896 | 9 | PASS | 2.224 | 0.04502 | 25.54 | 0.1876 | 0.05738 | 0.004101 | PASS |
| biomd0000000897 | 2 | PASS | 1.794 | 0.005771 | 22.61 | 0.01325 | 0.02316 | 0.000841 | PASS |
| biomd0000000898 | 5 | PASS | 2.651 | 0.03933 | 25.28 | 0.1103 | 0.04655 | 0.002627 | PASS |
| biomd0000000899 | 12 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000900 | 3 | PASS | 1.774 | 0.114 | 23.27 | 0.2221 | 0.02948 | 0.01637 | PASS |
| biomd0000000901 | 3 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000903 | 5 | PASS | 2.369 | 0.03496 | 23.19 | 0.1569 | 0.04751 | 0.002066 | PASS |
| biomd0000000904 | 4 | PASS | 2.16 | 0.02697 | 21.86 | 0.0819 | 0.04125 | 0.00185 | PASS |
| biomd0000000905 | 5 | PASS | 1.703 | 0.01104 | 22 | 0.02209 | 0.03883 | 0.001351 | PASS |
| biomd0000000906 | 3 | PASS | 1.78 | 0.008629 | 23.75 | 0.01857 | 0.02361 | 0.001208 | PASS |
| biomd0000000907 | 34 | PASS | 3.831 | 0.08532 | 27.24 | 0.1689 | 0.1235 | 0.002779 | PASS |
| biomd0000000908 | 7 | PASS | 2.567 | 0.05187 | 23.69 | 0.272 | 0.04031 | 0.002984 | PASS |
| biomd0000000909 | 4 | PASS | 2.114 | 0.01547 | 22.49 | 0.07975 | 0.03532 | 0.001697 | PASS |
| biomd0000000910 | 3 | PASS | 1.861 | 0.01688 | 22.75 | 0.03285 | 0.02674 | 0.001602 | PASS |
| biomd0000000911 | 3 | PASS | 1.573 | 0.009083 | 22.76 | 0.04539 | 0.0239 | 0.00165 | PASS |
| biomd0000000912 | 3 | PASS | 1.662 | 0.06082 | 22.15 | 0.158 | 0.02729 | 0.007546 | PASS |
| biomd0000000913 | 6 | PASS | 2.73 | 0.04301 | 22.71 | 0.1756 | 0.05851 | 0.002338 | PASS |
| biomd0000000914 | 5 | PASS | 1.589 | 0.01613 | 22.95 | 0.04888 | 0.03063 | 0.001952 | PASS |
| biomd0000000915 | 10 | PASS | 1.813 | 0.004674 | 23.55 | 0.03509 | 0.03264 | 0.001672 | PASS |
| biomd0000000916 | 5 | PASS | 1.79 | 0.005553 | 22.96 | 0.01253 | 0.02198 | 0.001435 | PASS |
| biomd0000000917 | 3 | PASS | 1.843 | 0.08927 | 23.3 | 0.2619 | 0.03929 | 0.008477 | PASS |
| biomd0000000918 | 8 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000920 | 4 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000921 | 5 | PASS | 2.296 | 0.03677 | 22.73 | 0.1419 | 0.05232 | 0.003321 | PASS |
| biomd0000000922 | 3 | PASS | 1.378 | 0.006116 | 22.13 | 0.04021 | 0.02116 | 0.001038 | PASS |
| biomd0000000923 | 4 | DIFF: bngsim wrong (tight tolerance (sensitivities)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000924 | 6 | PASS | 2.685 | 0.05335 | 23.3 | 0.102 | 0.05471 | 0.003074 | PASS |
| biomd0000000925 | 16 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000926 | 8 | PASS | 7.682 | 0.4632 | 27.18 | 0.7224 | 0.1651 | 0.006567 | PASS |
| biomd0000000928 | 4 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000929 | 5 | PASS | 2.879 | 0.115 | 24.12 | 0.2432 | 0.0539 | 0.003626 | PASS |
| biomd0000000930 | 4 | PASS | 2.016 | 0.01199 | 22.22 | 0.03304 | 0.04864 | 0.00163 | PASS |
| biomd0000000931 | 3 | PASS | 3.101 | 0.08054 | 25.2 | 0.1055 | 0.02247 | 0.001921 | PASS |
| biomd0000000932 | 4 | PASS | 1.622 | 0.0262 | 22.44 | 0.05767 | 0.02498 | 0.004573 | PASS |
| biomd0000000933 | 3 | PASS | 1.987 | 0.0113 | 21.26 | 0.02947 | 0.02573 | 0.004841 | PASS |
| biomd0000000934 | 16 | PASS | 1.574 | 0.03401 | 22.39 | 0.07172 | 0.06203 | 0.001842 | PASS |
| biomd0000000935 | 2 | PASS | 2.11 | 0.02587 | 22 | 0.02345 | 0.0216 | 0.001409 | PASS |
| biomd0000000936 | 1 | PASS | 1.548 | 0.005857 | 22.27 | 0.008058 | 0.01249 | 0.0008223 | PASS |
| biomd0000000937 | 3 | PASS | 2.178 | 0.1313 | 22.51 | 0.08127 | 0.02406 | 0.003796 | PASS |
| biomd0000000938 | 5 | PASS | 1.844 | 0.04474 | 28.72 | 0.06692 | 0.03263 | 0.003816 | PASS |
| biomd0000000939 | 60 | PASS | 5.847 | 3.236 | 25.56 | 9.017 | 0.2046 | 0.03158 | PASS |
| biomd0000000940 | 20 | PASS | 2.828 | 0.2122 | 23.3 | 0.8052 | 0.08044 | 0.00855 | PASS |
| biomd0000000941 | 8 | PASS | 2.461 | 0.2425 | 28.73 | 0.4726 | 0.04421 | 0.01283 | PASS |
| biomd0000000942 | 18 | PASS | 2.63 | 0.2029 | 29.44 | 0.1946 | 0.06465 | 0.007013 | PASS |
| biomd0000000943 | 52 | REFERENCE_FAILED (amici: TIMEOUT: no result within the 1200 s per-engine budget (stopped in: first solve)) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000944 | 3 | PASS | 1.683 | 0.06974 | 24.99 | 0.1229 | 0.02861 | 0.007612 | PASS |
| biomd0000000945 | 5 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000946 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000947 | 9 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000948 | 6 | PASS | 1.858 | 0.03377 | 29.12 | 0.04472 | 0.03724 | 0.002865 | PASS |
| biomd0000000949 | 7 | PASS |  |  |  |  | 1.576 | 0.005907 | PASS |
| biomd0000000950 | 7 | BAD_TEST |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000951 | 34 | DIFF: both wrong (tight tolerance (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000952 | 15 | BAD_TEST (amici, bngsim: RuntimeError: AMICI simulation failed with status -42) |  |  |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000953 | 27 | PASS | 3.67 | 0.4905 | 26.57 | 1.171 | 0.08624 | 0.01437 | PASS |
| biomd0000000954 | 25 | PASS | 4.339 | 0.5047 | 28.28 | 0.6087 | 0.1073 | 0.01658 | PASS |
| biomd0000000959 | 41 | PASS | 3.601 | 1.777 | 23.03 | 4.552 | 0.1178 | 0.02746 | PASS |
| biomd0000000965 | 5 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000966 | 7 | PASS | 1.32 | 0.008382 | 22.89 | 0.03588 | 0.04578 | 0.001281 | PASS |
| biomd0000000967 | 4 | REFERENCE_FAILED (amici: SBMLException: AMICI tried to add a local symbol pi with value pi, but pi is a reserved symbol in AMICI. This can be fix) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000968 | 10 | PASS | 1.507 | 0.01241 | 28.44 | 0.02017 | 0.03427 | 0.001602 | PASS |
| biomd0000000973 | 2 | PASS | 1.929 | 0.00467 | 23.76 | 0.009317 | 0.02541 | 0.001126 | PASS |
| biomd0000000975 | 19 | PASS | 5.189 | 1.15 | 30.21 | 0.8323 | 0.1515 | 0.01873 | PASS |
| biomd0000000979 | 5 | PASS | 1.414 | 0.005463 | 28.17 | 0.02344 | 0.02408 | 0.001054 | PASS |
| biomd0000000985 | 7 | PASS | 2.338 | 0.01679 | 24.28 | 0.03625 | 0.0474 | 0.002387 | PASS |
| biomd0000000986 | 8 | PASS | 1.617 | 0.00923 | 24.66 | 0.0258 | 0.03376 | 0.002854 | PASS |
| biomd0000000987 | 9 | PASS | 1.945 | 0.01048 | 21.44 | 0.03783 | 0.04171 | 0.00145 | PASS |
| biomd0000000989 | 23 | PASS | 3.88 | 0.7929 | 25.12 | 1.362 | 0.1233 | 0.01345 | PASS |
| biomd0000000990 | 23 | PASS | 4.221 | 0.7938 | 23.23 | 1.375 | 0.1235 | 0.01352 | PASS |
| biomd0000000994 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000995 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000996 | 23 | DIFF: bngsim wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000000997 | 23 | PASS | 3.984 | 0.5722 | 24.81 | 0.5748 | 0.1208 | 0.009632 | PASS |
| biomd0000000998 | 23 | PASS | 4.109 | 0.6987 | 24.19 | 1.218 | 0.1223 | 0.01238 | PASS |
| biomd0000000999 | 23 | PASS | 4.103 | 0.7148 | 25.8 | 1.299 | 0.1231 | 0.01288 | PASS |
| biomd0000001000 | 23 | PASS | 4.539 | 0.7071 | 24.85 | 1.277 | 0.1287 | 0.01201 | PASS |
| biomd0000001001 | 23 | PASS | 4.679 | 0.6843 | 25.9 | 1.306 | 0.1222 | 0.01179 | PASS |
| biomd0000001002 | 23 | PASS | 4.399 | 0.6588 | 24.72 | 1.235 | 0.1243 | 0.01242 | PASS |
| biomd0000001003 | 23 | PASS | 4.253 | 0.6836 | 23.51 | 1.263 | 0.1247 | 0.01286 | PASS |
| biomd0000001004 | 10 | PASS | 1.75 | 0.02751 | 21.68 | 0.1411 | 0.043 | 0.002193 | PASS |
| biomd0000001005 | 41 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001006 | 10 | UNSUPPORTED (amici, bngsim: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001007 | 4 | PASS | 3.168 | 0.4037 | 29.6 | 0.2688 | 0.03726 | 0.01065 | PASS |
| biomd0000001009 | 6 | PASS | 3.492 | 0.3126 | 29.63 | 0.2341 | 0.04483 | 0.007834 | PASS |
| biomd0000001010 | 3 | PASS | 2.781 | 0.2095 | 26.85 | 0.1081 | 0.05134 | 0.005325 | PASS |
| biomd0000001011 | 3 | PASS | 1.535 | 0.007556 | 24.64 | 0.03344 | 0.02713 | 0.002074 | PASS |
| biomd0000001012 | 4 | PASS | 2.136 | 0.03086 | 25.49 | 0.1043 | 0.03701 | 0.005781 | PASS |
| biomd0000001013 | 2 | PASS | 1.925 | 0.005556 | 21.16 | 0.0277 | 0.02266 | 0.001089 | PASS |
| biomd0000001014 | 5 | PASS | 1.73 | 0.02862 | 22.6 | 0.1106 | 0.0354 | 0.003417 | PASS |
| biomd0000001015 | 6 | PASS | 2.067 | 0.03047 | 23.35 | 0.129 | 0.04376 | 0.002237 | PASS |
| biomd0000001016 | 8 | PASS | 1.866 | 0.02155 | 27.32 | 0.14 | 0.03246 | 0.002124 | PASS |
| biomd0000001017 | 13 | PASS | 1.668 | 0.02856 | 29.08 | 0.2746 | 0.04947 | 0.001841 | PASS |
| biomd0000001018 | 22 | PASS | 2.382 | 0.08612 | 27.29 | 0.5106 | 0.08253 | 0.003663 | PASS |
| biomd0000001019 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001020 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001021 | 7 | PASS | 1.97 | 0.01688 | 22.91 | 0.04878 | 0.03821 | 0.002191 | PASS |
| biomd0000001022 | 4 | PASS | 1.446 | 0.01601 | 22.75 | 0.05689 | 0.02631 | 0.002437 | PASS |
| biomd0000001023 | 3 | PASS | 1.65 | 0.01128 | 22.85 | 0.02429 | 0.03387 | 0.001232 | PASS |
| biomd0000001024 | 2 | PASS | 1.812 | 0.01671 | 22.84 | 0.05085 | 0.01933 | 0.004066 | PASS |
| biomd0000001025 | 4 | PASS | 2.169 | 0.03449 | 27.75 | 0.06907 | 0.044 | 0.003949 | PASS |
| biomd0000001026 | 1 | PASS | 1.775 | 0.004121 | 29.59 | 0.02349 | 0.01945 | 0.001586 | PASS |
| biomd0000001027 | 20 | PASS | 4.47 | 0.1878 | 32.43 | 1.407 | 0.1206 | 0.01368 | PASS |
| biomd0000001028 | 21 | PASS | 4.514 | 0.1314 | 29.87 | 1.089 | 0.1299 | 0.01231 | PASS |
| biomd0000001029 | 21 | DIFF: amici wrong (third engine roadrunner (trajectories)) |  |  |  |  |  |  | withheld: correctness DIFF |
| biomd0000001030 | 3 | PASS | 1.435 | 0.01603 | 26.45 | 0.03751 | 0.03803 | 0.001882 | PASS |
| biomd0000001031 | 3 | PASS | 1.457 | 0.006911 | 22.38 | 0.03439 | 0.01921 | 0.001961 | PASS |
| biomd0000001032 | 4 | PASS | 2.074 | 0.007999 | 24.88 | 0.03703 | 0.02738 | 0.002915 | PASS |
| biomd0000001033 | 6 | PASS | 2.451 | 0.1049 | 23.1 | 0.3402 | 0.05519 | 0.004741 | PASS |
| biomd0000001034 | 4 | PASS | 1.593 | 0.00939 | 23.73 | 0.05899 | 0.03269 | 0.001359 | PASS |
| biomd0000001035 | 4 | PASS | 1.963 | 0.01201 | 22.61 | 0.0662 | 0.03504 | 0.001677 | PASS |
| biomd0000001036 | 3 | PASS | 2.005 | 0.01419 | 21.17 | 0.07787 | 0.02931 | 0.001868 | PASS |
| biomd0000001037 | 2 | PASS | 1.465 | 0.005167 | 22.38 | 0.01205 | 0.0186 | 0.001026 | PASS |
| biomd0000001038 | 3 | PASS | 1.966 | 0.01163 | 22.16 | 0.0524 | 0.02644 | 0.001544 | PASS |
| biomd0000001039 | 20 | PASS | 3.859 | 0.2686 | 31.32 | 1.53 | 0.1221 | 0.01456 | PASS |
| biomd0000001040 | 1 | PASS | 1.699 | 0.003546 | 27.46 | 0.01918 | 0.02195 | 0.001574 | PASS |
| biomd0000001041 | 4 | PASS | 2.011 | 0.01512 | 26.22 | 0.0515 | 0.04762 | 0.001809 | PASS |
| biomd0000001042 | 6 | PASS | 2.616 | 0.2842 | 23.78 | 0.2997 | 0.03763 | 0.004483 | PASS |
| biomd0000001043 | 4 | PASS | 1.981 | 0.01507 | 26.52 | 0.04046 | 0.0303 | 0.003303 | PASS |
| biomd0000001044 | 30 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001047 | 4 | PASS | 2.448 | 0.007458 | 22.58 | 0.02665 | 0.04086 | 0.002112 | PASS |
| biomd0000001048 | 3 | PASS | 1.688 | 0.009429 | 23.1 | 0.05094 | 0.02805 | 0.001514 | PASS |
| biomd0000001052 | 3 | PASS | 2.177 | 0.01158 | 25.3 | 0.02243 | 0.04904 | 0.001442 | PASS |
| biomd0000001053 | 6 | PASS | 1.977 | 0.03663 | 22.64 | 0.0985 | 0.03878 | 0.004674 | PASS |
| biomd0000001054 | 7 | PASS | 0.3812 | 0.01223 | 22.04 | 0.09724 | 0.03715 | 0.001361 | PASS |
| biomd0000001055 | 19 | PASS | 2.229 | 0.05369 | 24.29 | 0.1479 | 0.08752 | 0.002702 | PASS |
| biomd0000001056 | 3 | PASS | 1.784 | 0.007786 | 23.52 | 0.04224 | 0.02482 | 0.001837 | PASS |
| biomd0000001057 | 2 | PASS | 1.782 | 0.008429 | 20.44 | 0.03241 | 0.02031 | 0.001301 | PASS |
| biomd0000001058 | 10 | PASS | 4.405 | 0.4744 | 23.9 | 0.4842 | 0.07393 | 0.01548 | PASS |
| biomd0000001059 | 10 | UNSUPPORTED (bngsim: SensitivityUnsupportedError: Output sensitivities are not supported for this model's events: event 'cascade__1' has a st) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001060 | 2 | PASS | 2.469 | 0.03971 | 26.16 | 0.0326 | 0.03289 | 0.001489 | PASS |
| biomd0000001065 | 148 | PASS | 33.5 | 26.71 | 72.95 | 5.104 | 0.8597 | 0.1044 | PASS |
| biomd0000001072 | 6 | UNSUPPORTED (amici, bngsim: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  |  |  | withheld: correctness UNSUPPORTED |
| biomd0000001077 | 15 | PASS | 2.72 | 0.0541 | 28.25 | 0.1808 | 0.08998 | 0.002784 | PASS |

Structure not shown on 34 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

