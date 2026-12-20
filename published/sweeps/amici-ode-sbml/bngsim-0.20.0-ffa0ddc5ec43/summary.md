## amici-ode-sbml: BNGsim vs AMICI: plain ODE on BioModels SBML

992 of 992 models have a correctness result: BAD_TEST 33, DIFF 13, PASS 861, REFERENCE_FAILED 85.
DIFF attributions by the sweep's checks: attributed: amici 1, attributed: both 2, unattributed 10.
amici refuted by other engines (REFERENCE_FAILED): 15.
Timed where both agreed: 861 models.
- other/bngsim warm solve, geometric mean 2.93 (95% CI 2.81-3.06; 861 models)
- other/bngsim pre-simulation, geometric mean 42.4 (95% CI 40.5-44.5; 861 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | timing |
|---|---:|---|---:|---:|---:|---:|---|
| biomd0000000001 | 12 | PASS | 2.112 | 0.004949 | 33.95 | 0.01284 | PASS |
| biomd0000000002 | 13 | PASS | 2.076 | 0.001853 | 35.98 | 0.007145 | PASS |
| biomd0000000003 | 3 | PASS | 0.51 | 0.002165 | 28.73 | 0.009419 | PASS |
| biomd0000000004 | 5 | PASS | 0.3646 | 0.002219 | 29.2 | 0.009569 | PASS |
| biomd0000000005 | 9 | PASS | 1.885 | 0.004435 | 37.28 | 0.01169 | PASS |
| biomd0000000006 | 4 | PASS | 0.4987 | 0.001592 | 35.38 | 0.008705 | PASS |
| biomd0000000007 | 22 | REFERENCE_FAILED (amici: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000008 | 5 | PASS | 0.5725 | 0.001138 | 36.75 | 0.005842 | PASS |
| biomd0000000009 | 26 | PASS | 0.4441 | 0.00325 | 30.23 | 0.01164 | PASS |
| biomd0000000010 | 8 | PASS | 0.5561 | 0.005392 | 28.43 | 0.01146 | PASS |
| biomd0000000011 | 22 | PASS | 0.4874 | 0.001542 | 27.14 | 0.006839 | PASS |
| biomd0000000012 | 6 | PASS | 1.439 | 0.002162 | 28.27 | 0.01088 | PASS |
| biomd0000000013 | 27 | PASS | 1.044 | 0.004257 | 34.4 | 0.01302 | PASS |
| biomd0000000014 | 86 | PASS | 2.79 | 0.004374 | 34.35 | 0.01806 | PASS |
| biomd0000000015 | 18 | PASS | 1.074 | 0.001219 | 33.78 | 0.01721 | PASS |
| biomd0000000016 | 7 | PASS | 0.3846 | 0.001442 | 30.56 | 0.004262 | PASS |
| biomd0000000017 | 19 | PASS | 1.04 | 0.002138 | 34.12 | 0.006883 | PASS |
| biomd0000000018 | 33 | PASS | 1.308 | 0.001958 | 37.16 | 0.007205 | PASS |
| biomd0000000019 | 100 | PASS | 3.513 | 0.02162 | 39.1 | 0.03375 | PASS |
| biomd0000000020 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000021 | 10 | PASS | 0.4806 | 0.001719 | 27.97 | 0.007751 | PASS |
| biomd0000000022 | 13 | PASS | 0.6741 | 0.00131 | 32.88 | 0.005438 | PASS |
| biomd0000000023 | 13 | PASS | 0.7123 | 0.0009429 | 34.4 | 0.0044 | PASS |
| biomd0000000026 | 11 | PASS | 0.3774 | 0.001735 | 28.13 | 0.007714 | PASS |
| biomd0000000027 | 5 | PASS | 0.4558 | 0.001501 | 32.13 | 0.009206 | PASS |
| biomd0000000028 | 16 | PASS | 0.4587 | 0.00341 | 27.75 | 0.01176 | PASS |
| biomd0000000029 | 6 | PASS | 0.5253 | 0.001441 | 32.95 | 0.009286 | PASS |
| biomd0000000030 | 18 | PASS | 0.4652 | 0.00358 | 28.39 | 0.01245 | PASS |
| biomd0000000031 | 6 | PASS | 0.3755 | 0.001569 | 31.31 | 0.009352 | PASS |
| biomd0000000032 | 37 | PASS | 0.5932 | 0.006818 | 32.39 | 0.01533 | PASS |
| biomd0000000033 | 32 | PASS | 0.6196 | 0.003505 | 32.61 | 0.009224 | PASS |
| biomd0000000035 | 10 | PASS | 0.3846 | 0.003531 | 32.48 | 0.009176 | PASS |
| biomd0000000036 | 3 | PASS | 0.3435 | 0.00195 | 29.98 | 0.007889 | PASS |
| biomd0000000037 | 12 | PASS | 0.3565 | 0.0009932 | 32.45 | 0.004337 | PASS |
| biomd0000000038 | 17 | PASS | 0.4312 | 0.003417 | 31.63 | 0.009577 | PASS |
| biomd0000000039 | 5 | PASS | 0.4025 | 0.002142 | 27.31 | 0.008352 | PASS |
| biomd0000000040 | 5 | REFERENCE_FAILED (amici: SBMLException: StoichiometryMath is currently not supported for species references.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000041 | 10 | PASS | 2.188 | 0.004073 | 37.23 | 0.01237 | PASS |
| biomd0000000042 | 15 | PASS | 1.841 | 0.02437 | 37.06 | 0.0302 | PASS |
| biomd0000000043 | 5 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000044 | 4 | PASS | 1.789 | 0.005584 | 36.03 | 0.02161 | PASS |
| biomd0000000045 | 4 | PASS | 0.3868 | 0.001815 | 28.16 | 0.00786 | PASS |
| biomd0000000046 | 16 | PASS | 0.5155 | 0.0007911 | 33.68 | 0.004555 | PASS |
| biomd0000000047 | 2 | PASS | 0.4095 | 0.002077 | 29.31 | 0.009801 | PASS |
| biomd0000000048 | 23 | PASS | 0.6207 | 0.00382 | 29.68 | 0.01392 | PASS |
| biomd0000000049 | 99 | PASS | 2.086 | 0.004796 | 39.28 | 0.02334 | PASS |
| biomd0000000050 | 14 | PASS | 2.097 | 0.001882 | 38.56 | 0.01051 | PASS |
| biomd0000000051 | 18 | PASS | 1.86 | 0.004863 | 33.26 | 0.02195 | PASS |
| biomd0000000052 | 11 | PASS | 0.3973 | 0.0007072 | 27.42 | 0.003935 | PASS |
| biomd0000000053 | 6 | PASS | 0.4179 | 0.001603 | 27.94 | 0.01044 | PASS |
| biomd0000000054 | 3 | PASS | 0.5221 | 0.001514 | 28.38 | 0.008559 | PASS |
| biomd0000000055 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000056 | 54 | PASS | 3.559 | 0.01291 | 34.36 | 0.01431 | PASS |
| biomd0000000057 | 6 | PASS | 0.4289 | 0.002659 | 27.93 | 0.01116 | PASS |
| biomd0000000058 | 4 | PASS | 0.5119 | 0.002673 | 28.73 | 0.0122 | PASS |
| biomd0000000059 | 6 | PASS | 2.868 | 0.001489 | 32.6 | 0.006665 | PASS |
| biomd0000000060 | 4 | PASS | 0.379 | 0.002414 | 27.74 | 0.01493 | PASS |
| biomd0000000061 | 25 | PASS | 0.8573 | 0.004702 | 34.02 | 0.01328 | PASS |
| biomd0000000062 | 4 | PASS | 0.3809 | 0.002321 | 28.41 | 0.01011 | PASS |
| biomd0000000063 | 9 | PASS | 1.662 | 0.001519 | 38.71 | 0.005772 | PASS |
| biomd0000000064 | 26 | PASS | 2.407 | 0.009228 | 36.53 | 0.01923 | PASS |
| biomd0000000065 | 9 | PASS | 0.5863 | 0.002206 | 34.36 | 0.01067 | PASS |
| biomd0000000066 | 11 | PASS | 2.439 | 0.002691 | 36.45 | 0.01324 | PASS |
| biomd0000000067 | 8 | PASS | 0.4007 | 0.003747 | 32.3 | 0.01255 | PASS |
| biomd0000000068 | 9 | PASS | 1.514 | 0.001368 | 43.73 | 0.009203 | PASS |
| biomd0000000069 | 10 | PASS | 0.4672 | 0.001751 | 30.07 | 0.01024 | PASS |
| biomd0000000070 | 45 | PASS | 2.055 | 0.004372 | 37.98 | 0.01235 | PASS |
| biomd0000000071 | 27 | PASS | 3.622 | 0.003148 | 36.96 | 0.00911 | PASS |
| biomd0000000072 | 7 | PASS | 0.2941 | 0.002672 | 26.56 | 0.007866 | PASS |
| biomd0000000073 | 16 | PASS | 0.6875 | 0.001393 | 27.15 | 0.005398 | PASS |
| biomd0000000074 | 19 | PASS | 0.8077 | 0.001174 | 29.17 | 0.004889 | PASS |
| biomd0000000075 | 13 | PASS | 1.872 | 0.00367 | 34.77 | 0.008425 | PASS |
| biomd0000000076 | 3 | PASS | 0.3383 | 0.001398 | 35.25 | 0.007529 | PASS |
| biomd0000000077 | 8 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000078 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000079 | 3 | PASS | 0.399 | 0.002174 | 27.67 | 0.00913 | PASS |
| biomd0000000080 | 10 | PASS | 0.308 | 0.001828 | 26.8 | 0.00678 | PASS |
| biomd0000000081 | 23 | PASS | 0.6957 | 0.007794 | 34.36 | 0.01078 | PASS |
| biomd0000000082 | 10 | PASS | 0.3044 | 0.001616 | 25.5 | 0.009594 | PASS |
| biomd0000000083 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000084 | 8 | PASS | 0.4412 | 0.002259 | 26.32 | 0.01115 | PASS |
| biomd0000000085 | 17 | PASS | 0.4925 | 0.001897 | 27.61 | 0.007039 | PASS |
| biomd0000000086 | 17 | PASS | 0.5412 | 0.003079 | 27.54 | 0.01138 | PASS |
| biomd0000000087 | 55 | PASS | 1.087 | 0.005478 | 36.29 | 0.006659 | PASS |
| biomd0000000088 | 105 | PASS | 1.8 | 0.009622 | 41.97 | 0.01848 | PASS |
| biomd0000000089 | 16 | PASS | 0.71 | 0.002896 | 27.39 | 0.01136 | PASS |
| biomd0000000090 | 26 | PASS | 0.5945 | 0.002975 | 34.19 | 0.01268 | PASS |
| biomd0000000091 | 16 | PASS | 0.3953 | 0.002467 | 32.15 | 0.008275 | PASS |
| biomd0000000092 | 4 | PASS | 1.435 | 0.001253 | 36.25 | 0.008912 | PASS |
| biomd0000000093 | 34 | PASS | 0.7877 | 0.001346 | 32.51 | 0.006405 | PASS |
| biomd0000000094 | 34 | PASS | 0.7766 | 0.001214 | 33.15 | 0.005898 | PASS |
| biomd0000000095 | 19 | PASS | 0.8311 | 0.006603 | 29.61 | 0.01994 | PASS |
| biomd0000000096 | 19 | PASS | 0.8457 | 0.004994 | 30 | 0.009984 | PASS |
| biomd0000000097 | 19 | PASS | 0.9058 | 0.00554 | 29.63 | 0.01016 | PASS |
| biomd0000000098 | 2 | PASS | 0.3722 | 0.003328 | 28.23 | 0.007472 | PASS |
| biomd0000000099 | 7 | PASS | 0.3007 | 0.0008854 | 26.63 | 0.003716 | PASS |
| biomd0000000100 | 5 | PASS | 0.5178 | 0.004641 | 32 | 0.01462 | PASS |
| biomd0000000101 | 6 | PASS | 0.3862 | 0.002181 | 28.92 | 0.005975 | PASS |
| biomd0000000102 | 13 | PASS | 0.6238 | 0.001871 | 26.72 | 0.01055 | PASS |
| biomd0000000103 | 17 | PASS | 0.5985 | 0.002213 | 29.69 | 0.01211 | PASS |
| biomd0000000104 | 6 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000105 | 39 | PASS | 1.185 | 0.001077 | 34.89 | 0.006039 | PASS |
| biomd0000000106 | 25 | PASS | 0.8306 | 0.004511 | 38.57 | 0.01303 | PASS |
| biomd0000000107 | 14 | PASS | 0.6522 | 0.002861 | 29.63 | 0.01289 | PASS |
| biomd0000000108 | 9 | PASS | 0.3851 | 0.001711 | 33.13 | 0.009462 | PASS |
| biomd0000000109 | 57 | PASS | 1.259 | 0.006167 | 32.6 | 0.01215 | PASS |
| biomd0000000110 | 15 | PASS | 0.5034 | 0.002785 | 32.8 | 0.008899 | PASS |
| biomd0000000111 | 10 | PASS | 2.373 | 0.009761 | 33.65 | 0.01052 | PASS |
| biomd0000000112 | 10 | PASS | 0.427 | 0.001081 | 26.24 | 0.004365 | PASS |
| biomd0000000113 | 4 | PASS | 0.4646 | 0.007915 | 32.53 | 0.01725 | PASS |
| biomd0000000114 | 2 | PASS | 0.3221 | 0.001674 | 28.35 | 0.009837 | PASS |
| biomd0000000115 | 2 | PASS | 0.3486 | 0.001013 | 29.84 | 0.004216 | PASS |
| biomd0000000116 | 6 | PASS | 0.4277 | 0.001194 | 27.32 | 0.008232 | PASS |
| biomd0000000117 | 2 | PASS | 0.4991 | 0.00852 | 29.06 | 0.01399 | PASS |
| biomd0000000118 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000119 | 1 | PASS | 0.6106 | 0.001416 | 30.78 | 0.008117 | PASS |
| biomd0000000120 | 5 | PASS | 0.3119 | 0.004329 | 26.98 | 0.009501 | PASS |
| biomd0000000121 | 6 | PASS | 1.54 | 0.005469 | 30.92 | 0.01259 | PASS |
| biomd0000000122 | 14 | PASS | 0.4347 | 0.005546 | 29.58 | 0.01093 | PASS |
| biomd0000000123 | 14 | PASS | 0.5086 | 0.001017 | 27 | 0.004886 | PASS |
| biomd0000000124 | 2 | PASS | 0.5698 | 0.002439 | 31.66 | 0.007175 | PASS |
| biomd0000000125 | 5 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000126 | 9 | PASS | 1.673 | 0.003201 | 29.5 | 0.006173 | PASS |
| biomd0000000127 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000128 | 3 | PASS | 1.62 | 0.004176 | 31.74 | 0.01244 | PASS |
| biomd0000000129 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000130 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000131 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000132 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000133 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000134 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000135 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000136 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000137 | 21 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000138 | 1 | PASS | 1.72 | 0.001466 | 30.48 | 0.009889 | PASS |
| biomd0000000139 | 24 | PASS | 0.6419 | 0.004475 | 30.25 | 0.009672 | PASS |
| biomd0000000140 | 24 | PASS | 0.6533 | 0.00433 | 30.04 | 0.009086 | PASS |
| biomd0000000141 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000142 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000143 | 20 | PASS | 0.4693 | 0.003866 | 26.58 | 0.01416 | PASS |
| biomd0000000144 | 18 | PASS | 0.8521 | 0.006573 | 30.84 | 0.00926 | PASS |
| biomd0000000145 | 7 | PASS | 0.517 | 0.003772 | 30.43 | 0.0143 | PASS |
| biomd0000000146 | 36 | PASS | 0.8572 | 0.00347 | 34.62 | 0.008259 | PASS |
| biomd0000000147 | 24 | PASS | 0.6021 | 0.002496 | 27.29 | 0.01286 | PASS |
| biomd0000000148 | 7 | PASS | 0.37 | 0.003408 | 34.07 | 0.005153 | PASS |
| biomd0000000149 | 28 | PASS | 0.64 | 0.004174 | 30.34 | 0.008337 | PASS |
| biomd0000000150 | 4 | PASS | 0.4106 | 0.001712 | 28.72 | 0.009123 | PASS |
| biomd0000000151 | 68 | PASS | 1.049 | 0.002111 | 34.88 | 0.01216 | PASS |
| biomd0000000152 | 64 | PASS | 1.127 | 0.01086 | 36.83 | 0.01411 | PASS |
| biomd0000000153 | 75 | PASS | 1.389 | 0.007053 | 38.62 | 0.009855 | PASS |
| biomd0000000154 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000155 | 2 | BAD_TEST (amici, bngsim: SBMLException: Encountered unsupported expression "delay" of type "<class 'sbmlmath.cfunction.Delay'>" as part of a : "d) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000156 | 3 | PASS | 0.3279 | 0.002002 | 27.08 | 0.008729 | PASS |
| biomd0000000157 | 3 | PASS | 0.2782 | 0.003759 | 26.13 | 0.01164 | PASS |
| biomd0000000158 | 3 | PASS | 0.3239 | 0.002306 | 29.68 | 0.004612 | PASS |
| biomd0000000159 | 3 | PASS | 0.2949 | 0.001535 | 27.56 | 0.008246 | PASS |
| biomd0000000160 | 25 | PASS | 0.6043 | 0.002284 | 34.09 | 0.009381 | PASS |
| biomd0000000161 | 46 | PASS | 2.652 | 0.006628 | 37.33 | 0.01159 | PASS |
| biomd0000000162 | 32 | PASS | 3.149 | 0.00908 | 37.76 | 0.01743 | PASS |
| biomd0000000163 | 16 | PASS | 0.4649 | 0.002001 | 26.8 | 0.00701 | PASS |
| biomd0000000164 | 26 | PASS | 2.008 | 0.00532 | 34.82 | 0.01068 | PASS |
| biomd0000000165 | 37 | PASS | 2.052 | 0.003802 | 35.91 | 0.006706 | PASS |
| biomd0000000166 | 3 | PASS | 0.4438 | 0.006396 | 29.8 | 0.01569 | PASS |
| biomd0000000167 | 9 | PASS | 1.605 | 0.002193 | 33.41 | 0.006411 | PASS |
| biomd0000000168 | 7 | PASS | 0.3981 | 0.001518 | 27.29 | 0.01046 | PASS |
| biomd0000000169 | 11 | PASS | 0.4335 | 0.001575 | 28.19 | 0.008172 | PASS |
| biomd0000000170 | 7 | PASS | 0.3801 | 0.002199 | 27.13 | 0.01161 | PASS |
| biomd0000000171 | 12 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000172 | 25 | PASS | 1.12 | 0.003217 | 35.13 | 0.008318 | PASS |
| biomd0000000173 | 26 | PASS | 1.962 | 0.003261 | 34.42 | 0.01578 | PASS |
| biomd0000000174 | 4 | PASS | 0.3775 | 0.00143 | 27.37 | 0.009457 | PASS |
| biomd0000000175 | 120 | PASS | 3.759 | 0.01168 | 34.83 | 0.06551 | PASS |
| biomd0000000176 | 25 | PASS | 1.192 | 0.001973 | 35.8 | 0.01056 | PASS |
| biomd0000000177 | 28 | PASS | 1.276 | 0.00329 | 35.76 | 0.008415 | PASS |
| biomd0000000178 | 6 | PASS | 0.2544 | 0.000624 | 26.62 | 0.003259 | PASS |
| biomd0000000179 | 7 | PASS | 1.4 | 0.003572 | 29.11 | 0.009468 | PASS |
| biomd0000000180 | 8 | PASS | 1.509 | 0.004987 | 29.18 | 0.01236 | PASS |
| biomd0000000181 | 6 | PASS | 0.5083 | 0.001841 | 27.57 | 0.009756 | PASS |
| biomd0000000182 | 37 | PASS | 1.045 | 0.003231 | 35.14 | 0.01326 | PASS |
| biomd0000000183 | 67 | PASS | 3.645 | 0.01541 | 44.22 | 0.01804 | PASS |
| biomd0000000184 | 3 | PASS | 0.4052 | 0.001569 | 26.94 | 0.007058 | PASS |
| biomd0000000185 | 8 | PASS | 0.4618 | 0.001281 | 27.49 | 0.005156 | PASS |
| biomd0000000186 | 11 | PASS | 0.4122 | 0.004156 | 27.2 | 0.01042 | PASS |
| biomd0000000187 | 11 | PASS | 0.4219 | 0.001749 | 29.63 | 0.004091 | PASS |
| biomd0000000188 | 20 | PASS | 0.4112 | 0.004243 | 33.61 | 0.01092 | PASS |
| biomd0000000189 | 18 | PASS | 0.3143 | 0.004292 | 32.71 | 0.0106 | PASS |
| biomd0000000190 | 11 | PASS | 0.6864 | 0.003027 | 34.29 | 0.01305 | PASS |
| biomd0000000191 | 3 | PASS | 0.3842 | 0.001719 | 32.92 | 0.009253 | PASS |
| biomd0000000192 | 13 | PASS | 0.3974 | 0.003283 | 33.79 | 0.01129 | PASS |
| biomd0000000193 | 8 | PASS | 0.3487 | 0.002059 | 27.8 | 0.005457 | PASS |
| biomd0000000194 | 5 | PASS | 0.3688 | 0.002382 | 29.19 | 0.006878 | PASS |
| biomd0000000195 | 11 | PASS | 1.307 | 0.003148 | 32.62 | 0.004985 | PASS |
| biomd0000000197 | 7 | PASS | 0.3496 | 0.002087 | 26.5 | 0.009588 | PASS |
| biomd0000000198 | 12 | PASS | 0.369 | 0.003392 | 33.09 | 0.01142 | PASS |
| biomd0000000199 | 15 | PASS | 0.3424 | 0.002962 | 32.09 | 0.01085 | PASS |
| biomd0000000200 | 22 | PASS | 0.5621 | 0.001417 | 33.92 | 0.005897 | PASS |
| biomd0000000201 | 26 | PASS | 0.7168 | 0.002243 | 33.07 | 0.006542 | PASS |
| biomd0000000202 | 9 | PASS | 0.6123 | 0.004073 | 31.49 | 0.01292 | PASS |
| biomd0000000203 | 12 | PASS | 0.4707 | 0.00117 | 33.75 | 0.006064 | PASS |
| biomd0000000204 | 12 | PASS | 0.4524 | 0.00212 | 33.49 | 0.01155 | PASS |
| biomd0000000205 | 194 | PASS | 2.753 | 0.01014 | 41.29 | 0.05219 | PASS |
| biomd0000000206 | 9 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -1 (too much work: it used up its step budget for the whole run, AMICI) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000207 | 6 | PASS | 0.4264 | 0.0007845 | 27.64 | 0.005574 | PASS |
| biomd0000000208 | 6 | PASS | 1.418 | 0.003139 | 29.39 | 0.008797 | PASS |
| biomd0000000209 | 20 | PASS | 0.5502 | 0.002178 | 34.04 | 0.01286 | PASS |
| biomd0000000210 | 18 | PASS | 0.5081 | 0.002026 | 33.95 | 0.01206 | PASS |
| biomd0000000211 | 27 | PASS | 0.9994 | 0.007177 | 34.79 | 0.01506 | PASS |
| biomd0000000212 | 31 | PASS | 0.793 | 0.002137 | 36.08 | 0.01026 | PASS |
| biomd0000000213 | 14 | PASS | 0.5189 | 0.002099 | 32.93 | 0.01088 | PASS |
| biomd0000000214 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000215 | 7 | PASS | 0.421 | 0.00227 | 29.88 | 0.01048 | PASS |
| biomd0000000216 | 6 | PASS | 0.4148 | 0.001821 | 26.79 | 0.008556 | PASS |
| biomd0000000217 | 22 | PASS | 2.249 | 0.003568 | 42.83 | 0.02123 | PASS |
| biomd0000000218 | 13 | PASS | 0.7798 | 0.004152 | 34.39 | 0.01526 | PASS |
| biomd0000000219 | 13 | PASS | 0.7601 | 0.002904 | 34.12 | 0.009141 | PASS |
| biomd0000000220 | 58 | PASS | 0.7921 | 0.001024 | 31.06 | 0.007057 | PASS |
| biomd0000000221 | 12 | PASS | 0.5732 | 0.002594 | 34.22 | 0.008896 | PASS |
| biomd0000000222 | 12 | PASS | 0.6449 | 0.002359 | 32.9 | 0.00825 | PASS |
| biomd0000000223 | 86 | PASS | 2.2 | 0.003075 | 41.59 | 0.01184 | PASS |
| biomd0000000224 | 4 | PASS | 0.3779 | 0.002258 | 26.35 | 0.01081 | PASS |
| biomd0000000225 | 5 | PASS | 1.676 | 0.001951 | 32.15 | 0.007112 | PASS |
| biomd0000000226 | 24 | PASS | 0.4131 | 0.000705 | 32.47 | 0.005385 | PASS |
| biomd0000000227 | 60 | PASS | 0.8576 | 0.004152 | 35.99 | 0.01186 | PASS |
| biomd0000000228 | 9 | PASS | 0.5356 | 0.001661 | 26.09 | 0.01001 | PASS |
| biomd0000000229 | 7 | PASS | 0.2663 | 0.001848 | 26.5 | 0.009272 | PASS |
| biomd0000000230 | 26 | PASS | 0.5657 | 0.001811 | 33.8 | 0.01209 | PASS |
| biomd0000000231 | 6 | PASS | 0.3598 | 0.001061 | 30.96 | 0.006429 | PASS |
| biomd0000000232 | 14 | PASS | 0.5749 | 0.001558 | 32.94 | 0.005017 | PASS |
| biomd0000000233 | 4 | PASS | 0.2936 | 0.001876 | 33.99 | 0.008732 | PASS |
| biomd0000000234 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000235 | 622 | PASS | 12.32 | 0.09291 | 107.4 | 1.158 | PASS |
| biomd0000000236 | 7 | PASS | 1.744 | 0.002778 | 32.77 | 0.01083 | PASS |
| biomd0000000237 | 26 | PASS | 1.916 | 0.005106 | 34.2 | 0.01457 | PASS |
| biomd0000000238 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000239 | 59 | PASS | 4.454 | 0.003816 | 35.28 | 0.009612 | PASS |
| biomd0000000240 | 6 | PASS | 0.3604 | 0.0007277 | 27.48 | 0.005698 | PASS |
| biomd0000000241 | 5 | PASS | 0.2957 | 0.003382 | 28.09 | 0.0063 | PASS |
| biomd0000000242 | 6 | PASS | 0.44 | 0.001879 | 27.56 | 0.009192 | PASS |
| biomd0000000243 | 23 | PASS | 0.4522 | 0.003622 | 27.32 | 0.01277 | PASS |
| biomd0000000244 | 47 | PASS | 2.823 | 0.01176 | 37.03 | 0.03981 | PASS |
| biomd0000000245 | 11 | PASS | 0.7288 | 0.00287 | 36.74 | 0.01255 | PASS |
| biomd0000000246 | 29 | PASS | 2.053 | 0.0123 | 64.39 | 0.01903 | PASS |
| biomd0000000247 | 31 | PASS | 2.859 | 0.01099 | 45.18 | 0.0159 | PASS |
| biomd0000000248 | 9 | PASS | 2.257 | 0.004446 | 36.91 | 0.009875 | PASS |
| biomd0000000249 | 9 | PASS | 0.5018 | 0.002991 | 33.23 | 0.007325 | PASS |
| biomd0000000250 | 49 | PASS | 1.283 | 0.001883 | 36.09 | 0.01346 | PASS |
| biomd0000000251 | 10 | PASS | 0.4276 | 0.002646 | 28.62 | 0.01123 | PASS |
| biomd0000000252 | 4 | PASS | 1.837 | 0.007469 | 34.61 | 0.01465 | PASS |
| biomd0000000253 | 6 | PASS | 0.4298 | 0.002406 | 34.46 | 0.008621 | PASS |
| biomd0000000254 | 4 | PASS | 0.2999 | 0.001453 | 26.71 | 0.0089 | PASS |
| biomd0000000255 | 504 | PASS | 29.95 | 0.02805 | 93.88 | 0.0704 | PASS |
| biomd0000000256 | 27 | PASS | 2.055 | 0.003773 | 31.56 | 0.007114 | PASS |
| biomd0000000257 | 11 | PASS | 0.4773 | 0.001756 | 33.13 | 0.007927 | PASS |
| biomd0000000258 | 3 | PASS | 0.3772 | 0.001606 | 28.14 | 0.008756 | PASS |
| biomd0000000259 | 17 | PASS | 0.3805 | 0.001147 | 26.81 | 0.004661 | PASS |
| biomd0000000260 | 17 | PASS | 0.3784 | 0.00125 | 27.94 | 0.005046 | PASS |
| biomd0000000261 | 17 | PASS | 0.3818 | 0.00212 | 27.8 | 0.009031 | PASS |
| biomd0000000262 | 11 | PASS | 1.701 | 0.003195 | 33.38 | 0.008638 | PASS |
| biomd0000000263 | 11 | PASS | 1.871 | 0.002029 | 33.56 | 0.00626 | PASS |
| biomd0000000264 | 14 | PASS | 1.86 | 0.001851 | 33.76 | 0.004753 | PASS |
| biomd0000000265 | 23 | PASS | 0.8943 | 0.01437 | 31 | 0.01522 | PASS |
| biomd0000000266 | 8 | PASS | 1.978 | 0.001133 | 33.91 | 0.01255 | PASS |
| biomd0000000267 | 4 | PASS | 0.2763 | 0.001436 | 27.36 | 0.008529 | PASS |
| biomd0000000268 | 44 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000269 | 18 | PASS | 0.4903 | 0.002726 | 33.71 | 0.01133 | PASS |
| biomd0000000270 | 33 | PASS | 0.5012 | 0.002591 | 33.77 | 0.008063 | PASS |
| biomd0000000271 | 6 | PASS | 0.2769 | 0.000657 | 26.62 | 0.003501 | PASS |
| biomd0000000272 | 6 | PASS | 0.3197 | 0.001052 | 27.4 | 0.006875 | PASS |
| biomd0000000273 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000274 | 3 | PASS | 0.3491 | 0.001338 | 26.33 | 0.008236 | PASS |
| biomd0000000275 | 5 | PASS | 0.3675 | 0.002598 | 28.29 | 0.01004 | PASS |
| biomd0000000276 | 3 | PASS | 2.206 | 0.00366 | 29.8 | 0.01019 | PASS |
| biomd0000000277 | 3 | PASS | 1.971 | 0.00373 | 30.86 | 0.0103 | PASS |
| biomd0000000278 | 3 | PASS | 1.448 | 0.003024 | 30.52 | 0.006434 | PASS |
| biomd0000000279 | 3 | PASS | 1.548 | 0.004355 | 31.14 | 0.006866 | PASS |
| biomd0000000280 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000281 | 32 | PASS | 0.5631 | 0.002686 | 30.55 | 0.00571 | PASS |
| biomd0000000282 | 6 | PASS | 0.3396 | 0.002275 | 33.91 | 0.009975 | PASS |
| biomd0000000283 | 4 | PASS | 0.3138 | 0.001471 | 27.63 | 0.007775 | PASS |
| biomd0000000284 | 9 | PASS | 0.4435 | 0.002242 | 34.38 | 0.009386 | PASS |
| biomd0000000285 | 27 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000286 | 59 | PASS | 2.501 | 0.003668 | 36.12 | 0.009013 | PASS |
| biomd0000000287 | 23 | PASS | 0.4375 | 0.003158 | 33.67 | 0.009395 | PASS |
| biomd0000000288 | 19 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -10) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000289 | 5 | PASS | 0.3359 | 0.002036 | 33.86 | 0.01059 | PASS |
| biomd0000000290 | 5 | PASS | 0.3622 | 0.001963 | 32.98 | 0.009951 | PASS |
| biomd0000000291 | 10 | PASS | 0.458 | 0.0009996 | 32.13 | 0.004868 | PASS |
| biomd0000000292 | 6 | PASS | 0.3258 | 0.001824 | 32.7 | 0.008936 | PASS |
| biomd0000000293 | 136 | PASS | 3.927 | 0.004926 | 44.52 | 0.02484 | PASS |
| biomd0000000294 | 11 | PASS | 0.5412 | 0.004572 | 34.13 | 0.01215 | PASS |
| biomd0000000295 | 5 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000296 | 7 | PASS | 0.3448 | 0.001402 | 31.63 | 0.007294 | PASS |
| biomd0000000297 | 19 | PASS | 0.7609 | 0.01187 | 31.21 | 0.01029 | PASS |
| biomd0000000298 | 10 | PASS | 0.4799 | 0.001479 | 27.4 | 0.007237 | PASS |
| biomd0000000299 | 3 | PASS | 0.3139 | 0.001395 | 25.99 | 0.006714 | PASS |
| biomd0000000300 | 16 | PASS | 0.8039 | 0.003179 | 32.54 | 0.01238 | PASS |
| biomd0000000301 | 8 | PASS | 1.732 | 0.004209 | 32.73 | 0.006466 | PASS |
| biomd0000000302 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000303 | 42 | PASS | 0.8843 | 0.003058 | 32.71 | 0.01437 | PASS |
| biomd0000000304 | 5 | PASS | 0.5907 | 0.0007799 | 31.16 | 0.007056 | PASS |
| biomd0000000305 | 9 | PASS | 0.5009 | 0.00212 | 34.38 | 0.0103 | PASS |
| biomd0000000306 | 5 | PASS | 0.399 | 0.001516 | 32.29 | 0.008143 | PASS |
| biomd0000000307 | 5 | PASS | 0.4238 | 0.001543 | 32.38 | 0.008382 | PASS |
| biomd0000000308 | 6 | PASS | 0.3711 | 0.001457 | 32.51 | 0.0079 | PASS |
| biomd0000000309 | 4 | PASS | 0.3708 | 0.002009 | 33.2 | 0.007264 | PASS |
| biomd0000000310 | 4 | PASS | 0.3627 | 0.001453 | 31.93 | 0.007404 | PASS |
| biomd0000000311 | 4 | PASS | 0.3904 | 0.001538 | 33.38 | 0.007984 | PASS |
| biomd0000000312 | 3 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000313 | 16 | PASS | 0.3843 | 0.001775 | 33.37 | 0.006562 | PASS |
| biomd0000000314 | 12 | PASS | 0.3783 | 0.002495 | 32.55 | 0.01008 | PASS |
| biomd0000000315 | 20 | PASS | 0.5666 | 0.002187 | 33.13 | 0.008278 | PASS |
| biomd0000000316 | 3 | PASS | 1.486 | 0.0086 | 29.76 | 0.009723 | PASS |
| biomd0000000317 | 4 | PASS | 1.411 | 0.00832 | 29.96 | 0.01171 | PASS |
| biomd0000000318 | 7 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000319 | 3 | PASS | 0.3455 | 0.001405 | 27.31 | 0.009204 | PASS |
| biomd0000000320 | 9 | PASS | 0.4792 | 0.001276 | 27.38 | 0.00446 | PASS |
| biomd0000000321 | 3 | PASS | 0.3513 | 0.001662 | 29.12 | 0.006673 | PASS |
| biomd0000000322 | 4 | PASS | 0.3569 | 0.001897 | 28.34 | 0.01029 | PASS |
| biomd0000000323 | 3 | PASS | 0.398 | 0.0009623 | 27.01 | 0.004082 | PASS |
| biomd0000000324 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000325 | 6 | PASS | 0.3396 | 0.001445 | 33.28 | 0.009315 | PASS |
| biomd0000000326 | 71 | PASS | 2.642 | 0.006024 | 33.57 | 0.009771 | PASS |
| biomd0000000327 | 8 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000328 | 18 | PASS | 0.5824 | 0.002146 | 27.4 | 0.009188 | PASS |
| biomd0000000329 | 3 | PASS | 0.3433 | 0.004803 | 27.9 | 0.01371 | PASS |
| biomd0000000330 | 5 | PASS | 0.3955 | 0.002221 | 26.18 | 0.01199 | PASS |
| biomd0000000331 | 7 | PASS | 0.5027 | 0.004222 | 26.83 | 0.01444 | PASS |
| biomd0000000332 | 78 | PASS | 1.483 | 0.003051 | 34.74 | 0.01087 | PASS |
| biomd0000000333 | 54 | PASS | 1.009 | 0.003466 | 29.83 | 0.01324 | PASS |
| biomd0000000334 | 74 | PASS | 1.418 | 0.004732 | 34.88 | 0.01639 | PASS |
| biomd0000000335 | 34 | PASS | 0.5764 | 0.0009391 | 27.29 | 0.005635 | PASS |
| biomd0000000336 | 18 | PASS | 1.533 | 0.005825 | 26.96 | 0.009809 | PASS |
| biomd0000000337 | 3 | PASS | 0.2967 | 0.002619 | 28.27 | 0.008627 | PASS |
| biomd0000000338 | 54 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000339 | 54 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000340 | 54 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000341 | 3 | PASS | 0.3217 | 0.001475 | 25.92 | 0.008863 | PASS |
| biomd0000000342 | 21 | PASS | 1.601 | 0.005388 | 31.56 | 0.009488 | PASS |
| biomd0000000343 | 26 | PASS | 0.3891 | 0.005675 | 28.3 | 0.008903 | PASS |
| biomd0000000344 | 54 | PASS | 1.521 | 0.009196 | 36.4 | 0.01316 | PASS |
| biomd0000000345 | 13 | PASS | 0.4982 | 0.001083 | 34.24 | 0.00433 | PASS |
| biomd0000000346 | 2 | PASS | 0.276 | 0.0008349 | 26.23 | 0.003678 | PASS |
| biomd0000000347 | 26 | PASS | 0.6458 | 0.001651 | 34.29 | 0.004983 | PASS |
| biomd0000000348 | 7 | PASS | 1.304 | 0.001029 | 33.56 | 0.01089 | PASS |
| biomd0000000349 | 7 | PASS | 1.039 | 0.001801 | 32.28 | 0.01918 | PASS |
| biomd0000000350 | 14 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000351 | 6 | PASS | 1.549 | 0.002178 | 28.93 | 0.005834 | PASS |
| biomd0000000352 | 6 | PASS | 1.532 | 0.002134 | 27.76 | 0.0141 | PASS |
| biomd0000000353 | 28 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000354 | 6 | PASS | 0.4682 | 0.002535 | 31.68 | 0.01334 | PASS |
| biomd0000000355 | 9 | PASS | 0.5343 | 0.002227 | 33.24 | 0.01251 | PASS |
| biomd0000000356 | 32 | PASS | 2.639 | 0.00152 | 32.15 | 0.006923 | PASS |
| biomd0000000357 | 9 | PASS | 0.3247 | 0.001793 | 26.93 | 0.009207 | PASS |
| biomd0000000358 | 12 | PASS | 0.3745 | 0.00496 | 32.95 | 0.0131 | PASS |
| biomd0000000359 | 9 | PASS | 0.3747 | 0.003093 | 27.52 | 0.0122 | PASS |
| biomd0000000360 | 9 | PASS | 0.3446 | 0.003014 | 26.38 | 0.01679 | PASS |
| biomd0000000361 | 8 | PASS | 0.3123 | 0.002344 | 28.05 | 0.008835 | PASS |
| biomd0000000362 | 34 | PASS | 0.5634 | 0.001617 | 28.5 | 0.008316 | PASS |
| biomd0000000363 | 4 | PASS | 0.2768 | 0.001276 | 27.79 | 0.008656 | PASS |
| biomd0000000364 | 14 | PASS | 0.3703 | 0.001338 | 31.38 | 0.00686 | PASS |
| biomd0000000365 | 30 | PASS | 0.6576 | 0.003376 | 28.13 | 0.01221 | PASS |
| biomd0000000366 | 12 | PASS | 0.4031 | 0.0009356 | 33.44 | 0.003938 | PASS |
| biomd0000000367 | 3 | PASS | 0.3431 | 0.001353 | 26.02 | 0.007256 | PASS |
| biomd0000000368 | 8 | PASS | 0.353 | 0.0018 | 25.97 | 0.01495 | PASS |
| biomd0000000369 | 7 | PASS | 0.3541 | 0.002702 | 25.69 | 0.009903 | PASS |
| biomd0000000370 | 32 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000371 | 3 | PASS | 0.3291 | 0.001381 | 30.09 | 0.008982 | PASS |
| biomd0000000372 | 6 | PASS | 1.582 | 0.0006114 | 29.02 | 0.003962 | PASS |
| biomd0000000373 | 7 | DIFF: unattributed (no check decided) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000374 | 5 | DIFF: both wrong (tight tolerance) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000375 | 5 | DIFF: both wrong (tight tolerance) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000376 | 11 | DIFF: unattributed (no check decided) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000377 | 4 | PASS | 0.3866 | 0.0257 | 29.52 | 0.03696 | PASS |
| biomd0000000378 | 6 | PASS | 0.6464 | 0.02181 | 31.18 | 0.03761 | PASS |
| biomd0000000379 | 12 | PASS | 2.23 | 0.001324 | 29.03 | 0.006431 | PASS |
| biomd0000000380 | 16 | PASS | 1.75 | 0.001935 | 33.08 | 0.01293 | PASS |
| biomd0000000381 | 5 | PASS | 0.4068 | 0.002965 | 28.87 | 0.01205 | PASS |
| biomd0000000382 | 6 | PASS | 1.567 | 0.00146 | 27.51 | 0.00976 | PASS |
| biomd0000000383 | 6 | PASS | 1.855 | 0.003056 | 33.4 | 0.006725 | PASS |
| biomd0000000384 | 6 | PASS | 1.633 | 0.002523 | 32.35 | 0.005453 | PASS |
| biomd0000000385 | 6 | PASS | 2.502 | 0.03744 | 231.5 | 0.003767 | PASS |
| biomd0000000386 | 6 | PASS | 5.965 | 0.01793 | 35.82 | 0.005383 | PASS |
| biomd0000000387 | 7 | PASS | 2.465 | 0.009378 | 32.54 | 0.009378 | PASS |
| biomd0000000388 | 8 | PASS | 0.4431 | 0.001221 | 33.42 | 0.004167 | PASS |
| biomd0000000389 | 22 | PASS | 0.4829 | 0.002589 | 33.43 | 0.01104 | PASS |
| biomd0000000390 | 11 | PASS | 0.5827 | 0.00286 | 33.1 | 0.01016 | PASS |
| biomd0000000391 | 22 | PASS | 1.983 | 0.006948 | 35.79 | 0.009966 | PASS |
| biomd0000000392 | 53 | PASS | 3.374 | 0.007427 | 39.62 | 0.01093 | PASS |
| biomd0000000393 | 58 | PASS | 6.342 | 0.0166 | 41.23 | 0.01953 | PASS |
| biomd0000000394 | 23 | PASS | 0.596 | 0.002434 | 34.54 | 0.009959 | PASS |
| biomd0000000395 | 23 | PASS | 0.5137 | 0.001828 | 33.59 | 0.007817 | PASS |
| biomd0000000396 | 36 | PASS | 0.8123 | 0.002142 | 34.45 | 0.01662 | PASS |
| biomd0000000397 | 50 | PASS | 0.7043 | 0.002904 | 34.97 | 0.01183 | PASS |
| biomd0000000398 | 27 | PASS | 0.6362 | 0.001789 | 33.02 | 0.008214 | PASS |
| biomd0000000399 | 100 | PASS | 3.961 | 0.03533 | 38.56 | 0.05331 | PASS |
| biomd0000000400 | 13 | PASS | 1.875 | 0.002556 | 29.03 | 0.007114 | PASS |
| biomd0000000401 | 3 | PASS | 1.63 | 0.005284 | 31.27 | 0.01038 | PASS |
| biomd0000000402 | 4 | PASS | 1.762 | 0.005915 | 31.22 | 0.01021 | PASS |
| biomd0000000403 | 4 | PASS | 1.802 | 0.002847 | 31.21 | 0.00488 | PASS |
| biomd0000000404 | 29 | PASS | 0.7674 | 0.004853 | 34.61 | 0.006194 | PASS |
| biomd0000000405 | 6 | PASS | 0.3259 | 0.003905 | 32.44 | 0.0124 | PASS |
| biomd0000000406 | 49 | PASS | 2.008 | 0.00383 | 35.72 | 0.01562 | PASS |
| biomd0000000407 | 47 | PASS | 0.793 | 0.002078 | 29.91 | 0.01444 | PASS |
| biomd0000000408 | 10 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000409 | 24 | PASS | 1.007 | 0.002806 | 34.62 | 0.006887 | PASS |
| biomd0000000410 | 53 | PASS | 1.228 | 0.001311 | 30.99 | 0.007953 | PASS |
| biomd0000000411 | 10 | PASS | 1.887 | 0.004614 | 32.35 | 0.01184 | PASS |
| biomd0000000412 | 79 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000413 | 5 | PASS | 0.3315 | 0.0006505 | 28.01 | 0.003415 | PASS |
| biomd0000000414 | 1 | PASS | 0.271 | 0.0004843 | 26.63 | 0.003083 | PASS |
| biomd0000000415 | 10 | PASS | 0.3581 | 0.001678 | 28.14 | 0.009396 | PASS |
| biomd0000000416 | 32 | PASS | 0.8492 | 0.005348 | 31.43 | 0.007324 | PASS |
| biomd0000000417 | 1 | PASS | 0.3688 | 0.0005701 | 28.2 | 0.003148 | PASS |
| biomd0000000418 | 1 | PASS | 0.6285 | 0.0007888 | 28.64 | 0.004921 | PASS |
| biomd0000000419 | 3 | PASS | 1.519 | 0.001372 | 28.74 | 0.008845 | PASS |
| biomd0000000420 | 2 | PASS | 0.7275 | 0.0005325 | 29.02 | 0.003286 | PASS |
| biomd0000000421 | 2 | PASS | 0.7173 | 0.0005378 | 28.23 | 0.003382 | PASS |
| biomd0000000422 | 37 | PASS | 0.5216 | 0.003731 | 34.63 | 0.007743 | PASS |
| biomd0000000423 | 9 | PASS | 0.3599 | 0.003082 | 26.68 | 0.01133 | PASS |
| biomd0000000424 | 55 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000425 | 1 | PASS | 0.2507 | 0.001453 | 27.68 | 0.008296 | PASS |
| biomd0000000426 | 34 | PASS | 2.339 | 0.006132 | 42.68 | 0.01802 | PASS |
| biomd0000000427 | 21 | PASS | 0.763 | 0.002908 | 35.9 | 0.00796 | PASS |
| biomd0000000428 | 31 | PASS | 1.196 | 0.005025 | 35.38 | 0.01058 | PASS |
| biomd0000000429 | 15 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read species_13's concentration from AMICI's amount: its compartment compa) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000430 | 27 | PASS | 0.5304 | 0.001818 | 28.2 | 0.008699 | PASS |
| biomd0000000431 | 27 | PASS | 0.5589 | 0.001593 | 28.54 | 0.006732 | PASS |
| biomd0000000432 | 11 | PASS | 0.7474 | 0.001706 | 33.32 | 0.008867 | PASS |
| biomd0000000433 | 11 | PASS | 0.758 | 0.002027 | 34 | 0.01125 | PASS |
| biomd0000000434 | 34 | PASS | 0.6256 | 0.003147 | 34.03 | 0.01339 | PASS |
| biomd0000000435 | 4 | PASS | 0.4552 | 0.001642 | 27.82 | 0.008678 | PASS |
| biomd0000000436 | 13 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000437 | 61 | REFERENCE_FAILED (amici: SBMLException: AMICI does not support SBML elements or measurement channels with ID `time`. This can be fixed by renamin) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000438 | 10 | PASS | 0.3512 | 0.002538 | 27.17 | 0.0104 | PASS |
| biomd0000000439 | 20 | PASS | 0.3696 | 0.004936 | 27.72 | 0.006902 | PASS |
| biomd0000000440 | 11 | PASS | 0.5499 | 0.001819 | 33.29 | 0.01036 | PASS |
| biomd0000000441 | 11 | PASS | 0.5487 | 0.000844 | 33.39 | 0.004424 | PASS |
| biomd0000000442 | 13 | PASS | 0.6183 | 0.0008159 | 34.19 | 0.004297 | PASS |
| biomd0000000443 | 19 | PASS | 0.6683 | 0.001901 | 33.7 | 0.008543 | PASS |
| biomd0000000444 | 18 | PASS | 0.6396 | 0.001246 | 34.8 | 0.005455 | PASS |
| biomd0000000445 | 32 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000446 | 27 | PASS | 1.865 | 0.00592 | 31.09 | 0.009931 | PASS |
| biomd0000000447 | 13 | PASS | 0.5891 | 0.0006887 | 28.2 | 0.004034 | PASS |
| biomd0000000448 | 27 | PASS | 0.512 | 0.004644 | 29.41 | 0.01563 | PASS |
| biomd0000000449 | 27 | PASS | 0.564 | 0.002876 | 29.75 | 0.008204 | PASS |
| biomd0000000450 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000451 | 94 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -4) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000452 | 109 | PASS | 1.667 | 0.005519 | 34.69 | 0.01859 | PASS |
| biomd0000000453 | 109 | PASS | 1.729 | 0.00388 | 33.35 | 0.01184 | PASS |
| biomd0000000454 | 8 | PASS | 0.4014 | 0.000879 | 32.83 | 0.006341 | PASS |
| biomd0000000455 | 9 | PASS | 0.3976 | 0.001152 | 32.51 | 0.008526 | PASS |
| biomd0000000456 | 11 | PASS | 0.3744 | 0.001187 | 32.1 | 0.008669 | PASS |
| biomd0000000457 | 166 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000458 | 7 | PASS | 0.3285 | 0.002271 | 32.55 | 0.01012 | PASS |
| biomd0000000459 | 4 | PASS | 0.3114 | 0.001734 | 33.1 | 0.008863 | PASS |
| biomd0000000460 | 4 | PASS | 0.3287 | 0.001839 | 33.37 | 0.008873 | PASS |
| biomd0000000461 | 4 | PASS | 0.3203 | 0.00102 | 33.29 | 0.004017 | PASS |
| biomd0000000462 | 6 | PASS | 0.3536 | 0.001184 | 33.01 | 0.008898 | PASS |
| biomd0000000463 | 39 | PASS | 0.8355 | 0.009114 | 29.63 | 0.01635 | PASS |
| biomd0000000464 | 14 | PASS | 0.4931 | 0.001619 | 31.74 | 0.008309 | PASS |
| biomd0000000465 | 16 | PASS | 0.4217 | 0.002405 | 32.32 | 0.01067 | PASS |
| biomd0000000466 | 34 | PASS | 0.5484 | 0.005488 | 32.77 | 0.008287 | PASS |
| biomd0000000467 | 20 | PASS | 0.5894 | 0.001088 | 33.93 | 0.004779 | PASS |
| biomd0000000468 | 79 | PASS | 0.9903 | 0.03739 | 31.77 | 0.05356 | PASS |
| biomd0000000469 | 786 | PASS | 50.78 | 0.08186 | 320.9 | 0.1564 | PASS |
| biomd0000000470 | 786 | PASS | 54.04 | 0.05864 | 398.3 | 0.1246 | PASS |
| biomd0000000471 | 657 | PASS | 50.87 | 0.05949 | 182.2 | 2.096 | PASS |
| biomd0000000472 | 657 | PASS | 37.53 | 0.04281 | 244.4 | 2.094 | PASS |
| biomd0000000473 | 713 | PASS | 39.02 | 0.04768 | 261.2 | 2.399 | PASS |
| biomd0000000474 | 133 | DIFF: amici wrong (third engine roadrunner) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000475 | 23 | PASS | 0.4628 | 0.004186 | 27.8 | 0.01031 | PASS |
| biomd0000000476 | 16 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000477 | 43 | PASS | 0.7624 | 0.003534 | 30.73 | 0.0084 | PASS |
| biomd0000000478 | 33 | PASS | 0.4828 | 0.003294 | 33.59 | 0.008844 | PASS |
| biomd0000000479 | 28 | PASS | 0.5418 | 0.01049 | 28.41 | 0.01257 | PASS |
| biomd0000000480 | 41 | PASS | 2.025 | 0.01803 | 40.62 | 0.0257 | PASS |
| biomd0000000481 | 42 | PASS | 2.098 | 0.004643 | 34.33 | 0.012 | PASS |
| biomd0000000482 | 23 | PASS | 0.6774 | 0.003144 | 28.03 | 0.01422 | PASS |
| biomd0000000483 | 8 | PASS | 0.3484 | 0.001066 | 27.92 | 0.008254 | PASS |
| biomd0000000484 | 2 | PASS | 0.2567 | 0.001261 | 26.5 | 0.008343 | PASS |
| biomd0000000485 | 2 | PASS | 0.2954 | 0.00164 | 27.88 | 0.008869 | PASS |
| biomd0000000486 | 2 | PASS | 0.2515 | 0.001019 | 27.88 | 0.007109 | PASS |
| biomd0000000487 | 6 | PASS | 0.2834 | 0.0008636 | 26.63 | 0.00619 | PASS |
| biomd0000000488 | 69 | PASS | 1.17 | 0.005886 | 37.95 | 0.01347 | PASS |
| biomd0000000489 | 53 | PASS | 0.8524 | 0.001073 | 34.36 | 0.007888 | PASS |
| biomd0000000490 | 33 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000491 | 57 | PASS | 1.009 | 0.001609 | 28.53 | 0.007367 | PASS |
| biomd0000000492 | 52 | PASS | 0.999 | 0.002243 | 29.6 | 0.01172 | PASS |
| biomd0000000493 | 3 | REFERENCE_FAILED (amici: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000494 | 80 | PASS | 2.039 | 0.009071 | 41.63 | 0.02578 | PASS |
| biomd0000000495 | 11 | PASS | 0.4751 | 0.0009158 | 33.83 | 0.006301 | PASS |
| biomd0000000496 | 295 | PASS | 37.62 | 0.06474 | 172.2 | 0.1711 | PASS |
| biomd0000000497 | 295 | PASS | 38.54 | 0.07704 | 175.2 | 0.4733 | PASS |
| biomd0000000499 | 26 | PASS | 0.7684 | 0.002131 | 35.51 | 0.00729 | PASS |
| biomd0000000502 | 21 | PASS | 2.065 | 0.002358 | 34.97 | 0.005564 | PASS |
| biomd0000000503 | 76 | PASS | 2.376 | 0.006127 | 42.56 | 0.0326 | PASS |
| biomd0000000504 | 75 | PASS | 1.069 | 0.001661 | 37.44 | 0.01292 | PASS |
| biomd0000000505 | 54 | PASS | 19.1 | 0.01718 | 64.25 | 0.02939 | PASS |
| biomd0000000506 | 54 | PASS | 22.33 | 0.0164 | 71.94 | 0.0701 | PASS |
| biomd0000000507 | 3 | PASS | 0.3324 | 0.001785 | 32.63 | 0.008123 | PASS |
| biomd0000000508 | 16 | PASS | 1.79 | 0.002524 | 29.43 | 0.005784 | PASS |
| biomd0000000509 | 16 | PASS | 1.732 | 0.003108 | 28.41 | 0.006977 | PASS |
| biomd0000000510 | 47 | PASS | 1.875 | 0.01146 | 38.78 | 0.02222 | PASS |
| biomd0000000511 | 46 | PASS | 1.965 | 0.01201 | 39.48 | 0.02253 | PASS |
| biomd0000000512 | 39 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000513 | 31 | PASS | 1.278 | 0.004907 | 35.39 | 0.01028 | PASS |
| biomd0000000514 | 46 | PASS | 1.817 | 0.008066 | 37.54 | 0.01509 | PASS |
| biomd0000000515 | 51 | PASS | 2.306 | 0.01186 | 43.36 | 0.02373 | PASS |
| biomd0000000516 | 50 | PASS | 2.191 | 0.007988 | 39.77 | 0.02287 | PASS |
| biomd0000000517 | 4 | PASS | 0.4341 | 0.0006424 | 27.61 | 0.003664 | PASS |
| biomd0000000518 | 4 | PASS | 0.4433 | 0.001036 | 28.84 | 0.007834 | PASS |
| biomd0000000519 | 3 | PASS | 0.35 | 0.001109 | 29.37 | 0.008016 | PASS |
| biomd0000000520 | 3 | PASS | 0.3238 | 0.001126 | 27.61 | 0.007737 | PASS |
| biomd0000000521 | 4 | PASS | 0.339 | 0.001521 | 28.52 | 0.009099 | PASS |
| biomd0000000522 | 16 | PASS | 0.4837 | 0.00152 | 33.17 | 0.008389 | PASS |
| biomd0000000523 | 18 | PASS | 0.4824 | 0.001558 | 34.55 | 0.008281 | PASS |
| biomd0000000524 | 18 | PASS | 0.4601 | 0.001784 | 31.98 | 0.01102 | PASS |
| biomd0000000525 | 18 | PASS | 0.5043 | 0.002011 | 33.34 | 0.01094 | PASS |
| biomd0000000526 | 18 | PASS | 0.4706 | 0.001778 | 34 | 0.01095 | PASS |
| biomd0000000527 | 1 | PASS | 1.824 | 0.005277 | 26.51 | 0.009132 | PASS |
| biomd0000000528 | 13 | PASS | 1.617 | 0.001286 | 31.98 | 0.007582 | PASS |
| biomd0000000529 | 13 | PASS | 1.739 | 0.002785 | 32.39 | 0.01491 | PASS |
| biomd0000000530 | 10 | PASS | 0.4673 | 0.001998 | 34.02 | 0.01003 | PASS |
| biomd0000000533 | 11 | PASS | 0.3695 | 0.002951 | 27.16 | 0.009715 | PASS |
| biomd0000000534 | 41 | PASS | 1.089 | 0.01004 | 30.19 | 0.01161 | PASS |
| biomd0000000535 | 42 | PASS | 1.089 | 0.01078 | 29.6 | 0.0114 | PASS |
| biomd0000000536 | 39 | PASS | 1.147 | 0.007855 | 37.57 | 0.01062 | PASS |
| biomd0000000537 | 44 | PASS | 1.126 | 0.01084 | 30.32 | 0.01521 | PASS |
| biomd0000000538 | 3 | PASS | 0.3567 | 0.001704 | 26.11 | 0.008795 | PASS |
| biomd0000000539 | 6 | PASS | 0.2926 | 0.01714 | 26.48 | 0.03108 | PASS |
| biomd0000000540 | 22 | PASS | 0.4892 | 0.004741 | 34.52 | 0.007029 | PASS |
| biomd0000000541 | 37 | PASS | 0.6061 | 0.003476 | 35.07 | 0.006131 | PASS |
| biomd0000000542 | 45 | PASS | 1.273 | 0.005078 | 32.49 | 0.01221 | PASS |
| biomd0000000543 | 111 | PASS | 1.865 | 0.004923 | 39.67 | 0.02193 | PASS |
| biomd0000000544 | 108 | PASS | 1.777 | 0.004796 | 39.76 | 0.01975 | PASS |
| biomd0000000545 | 14 | PASS | 0.4375 | 0.002858 | 32.7 | 0.007201 | PASS |
| biomd0000000546 | 3 | PASS | 0.3661 | 0.002778 | 27.51 | 0.004318 | PASS |
| biomd0000000547 | 12 | REFERENCE_FAILED (amici: CalledProcessError: Command '['/vast/home/wish/bngsim-benchmarks/.pixi/envs/default/bin/python3.12', PosixPath('/tmp/wis) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000548 | 3 | PASS | 0.2885 | 0.003194 | 24.39 | 0.007653 | PASS |
| biomd0000000549 | 2 | PASS | 0.3408 | 0.00146 | 27.92 | 0.008664 | PASS |
| biomd0000000550 | 2 | PASS | 0.3321 | 0.0006868 | 25.41 | 0.004505 | PASS |
| biomd0000000551 | 2 | PASS | 1.585 | 0.00364 | 28.44 | 0.007722 | PASS |
| biomd0000000552 | 3 | PASS | 0.3226 | 0.002029 | 26.9 | 0.008306 | PASS |
| biomd0000000553 | 3 | PASS | 0.2902 | 0.0008833 | 27.23 | 0.003283 | PASS |
| biomd0000000554 | 51 | PASS | 5.314 | 0.01495 | 40.78 | 0.01532 | PASS |
| biomd0000000556 | 6 | PASS | 0.5259 | 0.0008675 | 29.02 | 0.0008274 | PASS |
| biomd0000000557 | 25 | PASS | 1.796 | 0.009063 | 29.58 | 0.01654 | PASS |
| biomd0000000558 | 2 | PASS | 1.395 | 0.006135 | 28.95 | 0.01184 | PASS |
| biomd0000000559 | 90 | PASS | 1.453 | 0.006203 | 31.5 | 0.02136 | PASS |
| biomd0000000560 | 65 | PASS | 1.016 | 0.001636 | 36.61 | 0.008635 | PASS |
| biomd0000000563 | 10 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000564 | 19 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000565 | 26 | PASS | 1.419 | 0.005428 | 29.68 | 0.01227 | PASS |
| biomd0000000566 | 2 | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000567 | 2 | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000568 | 39 | PASS | 3.425 | 0.0207 | 32.26 | 0.0181 | PASS |
| biomd0000000569 | 21 | PASS | 0.7696 | 0.002069 | 30.32 | 0.009244 | PASS |
| biomd0000000570 | 20 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000571 | 76 | PASS | 1.348 | 0.03283 | 33.58 | 0.02793 | PASS |
| biomd0000000572 | 26 | PASS | 1.583 | 0.02716 | 30.98 | 0.03575 | PASS |
| biomd0000000573 | 2 | PASS | 0.2891 | 0.002475 | 26 | 0.003826 | PASS |
| biomd0000000575 | 76 | PASS | 1.966 | 0.004771 | 34.87 | 0.02033 | PASS |
| biomd0000000576 | 42 | PASS | 0.8048 | 0.002731 | 33.98 | 0.008165 | PASS |
| biomd0000000577 | 32 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000578 | 76 | PASS | 2.707 | 0.008109 | 36.71 | 0.01416 | PASS |
| biomd0000000579 | 240 | PASS | 4.93 | 0.01983 | 53.13 | 0.09797 | PASS |
| biomd0000000580 | 39 | PASS | 1.612 | 0.006622 | 30.14 | 0.008255 | PASS |
| biomd0000000581 | 28 | PASS | 0.4563 | 0.003872 | 31.95 | 0.01312 | PASS |
| biomd0000000582 | 40 | PASS | 1.656 | 0.005102 | 29.91 | 0.006105 | PASS |
| biomd0000000583 | 23 | PASS | 0.6064 | 0.003779 | 33.01 | 0.007231 | PASS |
| biomd0000000584 | 35 | PASS | 0.4717 | 0.003908 | 33.56 | 0.009125 | PASS |
| biomd0000000585 | 23 | PASS | 0.5187 | 0.001724 | 27.67 | 0.004814 | PASS |
| biomd0000000586 | 10 | PASS | 1.484 | 0.002401 | 32.33 | 0.01207 | PASS |
| biomd0000000587 | 10 | PASS | 1.55 | 0.001337 | 31.11 | 0.01067 | PASS |
| biomd0000000588 | 76 | BAD_TEST (amici, bngsim: SBMLException: Fast reactions are currently not supported!) |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000589 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000590 | 9 | PASS | 0.4781 | 0.003497 | 26.31 | 0.01131 | PASS |
| biomd0000000591 | 13 | PASS | 0.459 | 0.002127 | 29.42 | 0.007267 | PASS |
| biomd0000000594 | 33 | PASS | 1.47 | 0.001951 | 30.43 | 0.005023 | PASS |
| biomd0000000595 | 218 | PASS | 18.92 | 0.03557 | 106.1 | 0.0868 | PASS |
| biomd0000000596 | 15 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000597 | 28 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000598 | 28 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000599 | 30 | PASS | 0.7187 | 0.003224 | 28.58 | 0.004665 | PASS |
| biomd0000000600 | 18 | PASS | 0.5223 | 0.00136 | 33.86 | 0.007637 | PASS |
| biomd0000000602 | 56 | PASS | 1.766 | 0.0013 | 35.48 | 0.01686 | PASS |
| biomd0000000603 | 29 | PASS | 3.893 | 0.02301 | 33.39 | 0.03055 | PASS |
| biomd0000000604 | 29 | PASS | 3.855 | 0.02007 | 33.69 | 0.02989 | PASS |
| biomd0000000605 | 29 | PASS | 3.994 | 0.02139 | 33.29 | 0.02966 | PASS |
| biomd0000000606 | 29 | PASS | 4.219 | 0.01079 | 33.31 | 0.01598 | PASS |
| biomd0000000607 | 29 | PASS | 3.924 | 0.02029 | 32.9 | 0.0296 | PASS |
| biomd0000000608 | 52 | PASS | 3.702 | 0.003135 | 42.43 | 0.01363 | PASS |
| biomd0000000609 | 5 | PASS | 0.3198 | 0.002916 | 28.59 | 0.008164 | PASS |
| biomd0000000610 | 29 | PASS | 3.876 | 0.004583 | 33.19 | 0.008196 | PASS |
| biomd0000000611 | 66 | PASS | 0.9101 | 0.00413 | 34.88 | 0.01229 | PASS |
| biomd0000000612 | 37 | PASS | 0.809 | 0.0056 | 35.38 | 0.01168 | PASS |
| biomd0000000613 | 31 | PASS | 4.611 | 0.02267 | 49.38 | 0.03192 | PASS |
| biomd0000000614 | 1 | PASS | 0.2878 | 0.001076 | 27.1 | 0.007857 | PASS |
| biomd0000000615 | 4 | PASS | 1.476 | 0.0006746 | 25.7 | 0.00508 | PASS |
| biomd0000000616 | 4 | PASS | 1.609 | 0.001956 | 25.61 | 0.003785 | PASS |
| biomd0000000617 | 1 | PASS | 0.4222 | 0.0006751 | 27.64 | 0.008614 | PASS |
| biomd0000000618 | 52 | PASS | 1.41 | 0.005443 | 33.03 | 0.01172 | PASS |
| biomd0000000620 | 35 | PASS | 2.382 | 0.02695 | 41.93 | 0.03047 | PASS |
| biomd0000000621 | 35 | PASS | 2.357 | 0.02597 | 39.35 | 0.02803 | PASS |
| biomd0000000622 | 11 | PASS | 0.4581 | 0.003303 | 28.12 | 0.01301 | PASS |
| biomd0000000623 | 31 | PASS | 0.6646 | 0.002933 | 27.54 | 0.006635 | PASS |
| biomd0000000624 | 7 | PASS | 0.3124 | 0.001426 | 29.73 | 0.00901 | PASS |
| biomd0000000625 | 19 | PASS | 0.5586 | 0.00137 | 31.54 | 0.005298 | PASS |
| biomd0000000626 | 6 | PASS | 0.4176 | 0.002029 | 27.95 | 0.01035 | PASS |
| biomd0000000627 | 65 | PASS | 4.221 | 0.01857 | 42.82 | 0.03131 | PASS |
| biomd0000000628 | 135 | PASS | 4.433 | 0.07387 | 78.8 | 0.0417 | PASS |
| biomd0000000629 | 5 | PASS | 0.2713 | 0.001374 | 26.08 | 0.008909 | PASS |
| biomd0000000630 | 6 | PASS | 0.3692 | 0.001342 | 33.32 | 0.009632 | PASS |
| biomd0000000631 | 12 | PASS | 0.5356 | 0.002583 | 27.38 | 0.01082 | PASS |
| biomd0000000632 | 9 | PASS | 0.5183 | 0.001594 | 30.29 | 0.004076 | PASS |
| biomd0000000634 | 69 | PASS | 1.355 | 0.004113 | 37.57 | 0.009499 | PASS |
| biomd0000000635 | 80 | PASS | 1.658 | 0.001865 | 37.18 | 0.01128 | PASS |
| biomd0000000636 | 78 | PASS | 3.904 | 0.003565 | 40 | 0.01159 | PASS |
| biomd0000000639 | 17 | PASS | 0.3759 | 0.001613 | 32.69 | 0.01003 | PASS |
| biomd0000000640 | 45 | PASS | 1.742 | 0.005786 | 30.75 | 0.008979 | PASS |
| biomd0000000641 | 12 | PASS | 0.3699 | 0.002964 | 33.75 | 0.01447 | PASS |
| biomd0000000642 | 4 | PASS | 0.3757 | 0.001743 | 31.49 | 0.01188 | PASS |
| biomd0000000644 | 6 | PASS | 0.4727 | 0.003393 | 30.14 | 0.01061 | PASS |
| biomd0000000646 | 18 | PASS | 0.5886 | 0.005268 | 27.38 | 0.0118 | PASS |
| biomd0000000647 | 11 | PASS | 0.3337 | 0.00235 | 26.72 | 0.00348 | PASS |
| biomd0000000648 | 54 | PASS | 1.311 | 0.01048 | 28.97 | 0.01198 | PASS |
| biomd0000000650 | 3 | PASS | 0.3657 | 0.00349 | 26.24 | 0.006036 | PASS |
| biomd0000000651 | 29 | PASS | 0.54 | 0.00698 | 29.26 | 0.01656 | PASS |
| biomd0000000652 | 54 | PASS | 1.268 | 0.001952 | 35.13 | 0.008137 | PASS |
| biomd0000000653 | 54 | PASS | 1.256 | 0.002862 | 35.13 | 0.01204 | PASS |
| biomd0000000654 | 54 | PASS | 1.301 | 0.002832 | 34.93 | 0.01221 | PASS |
| biomd0000000655 | 54 | PASS | 1.297 | 0.001942 | 35.11 | 0.008234 | PASS |
| biomd0000000656 | 54 | PASS | 1.273 | 0.001793 | 36.03 | 0.008216 | PASS |
| biomd0000000657 | 3 | PASS | 0.4931 | 0.01392 | 28.04 | 0.0209 | PASS |
| biomd0000000658 | 16 | PASS | 2.256 | 0.005101 | 30.04 | 0.01275 | PASS |
| biomd0000000659 | 7 | PASS | 0.4683 | 0.008801 | 30.21 | 0.01495 | PASS |
| biomd0000000660 | 20 | PASS | 1.917 | 0.007561 | 28.62 | 0.01186 | PASS |
| biomd0000000661 | 7 | PASS | 0.4514 | 0.00393 | 26.39 | 0.00597 | PASS |
| biomd0000000662 | 5 | PASS | 1.527 | 0.002406 | 23.72 | 0.006424 | PASS |
| biomd0000000663 | 3 | PASS | 0.3257 | 0.002085 | 25.54 | 0.004483 | PASS |
| biomd0000000664 | 8 | PASS | 1.498 | 0.003286 | 28.4 | 0.002535 | PASS |
| biomd0000000665 | 8 | PASS | 1.662 | 0.006537 | 29.89 | 0.0115 | PASS |
| biomd0000000666 | 48 | PASS | 1.026 | 0.02161 | 29.87 | 0.03938 | PASS |
| biomd0000000667 | 103 | PASS | 2.031 | 0.02749 | 32.93 | 0.03356 | PASS |
| biomd0000000668 | 14 | PASS | 0.4409 | 0.001177 | 30.44 | 0.004287 | PASS |
| biomd0000000669 | 7 | PASS | 2.402 | 0.005065 | 31.61 | 0.004199 | PASS |
| biomd0000000670 | 3 | PASS | 0.3544 | 0.001302 | 24.39 | 0.003535 | PASS |
| biomd0000000671 | 7 | PASS | 1.454 | 0.001634 | 23.15 | 0.009625 | PASS |
| biomd0000000672 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000674 | 53 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000675 | 21 | PASS | 2.826 | 0.01447 | 40.75 | 0.008415 | PASS |
| biomd0000000676 | 15 | PASS | 0.4256 | 0.001029 | 26.83 | 0.001327 | PASS |
| biomd0000000677 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000678 | 4 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000679 | 4 | PASS | 0.3522 | 0.0008235 | 29.61 | 0.001431 | PASS |
| biomd0000000680 | 4 | PASS | 0.3852 | 0.001916 | 29.3 | 0.00356 | PASS |
| biomd0000000681 | 4 | PASS | 0.3224 | 0.003266 | 28.95 | 0.004441 | PASS |
| biomd0000000682 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000683 | 4 | PASS | 1.385 | 0.003481 | 28.11 | 0.004263 | PASS |
| biomd0000000684 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000685 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000686 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000687 | 15 | PASS | 1.54 | 0.003313 | 26.31 | 0.007952 | PASS |
| biomd0000000688 | 16 | PASS | 1.593 | 0.0029 | 26.29 | 0.008515 | PASS |
| biomd0000000689 | 17 | PASS | 0.4064 | 0.002508 | 28.29 | 0.01125 | PASS |
| biomd0000000690 | 17 | PASS | 0.4206 | 0.002756 | 26.6 | 0.01071 | PASS |
| biomd0000000691 | 19 | PASS | 0.5069 | 0.2248 | 29.62 | 0.2409 | PASS |
| biomd0000000692 | 8 | PASS | 0.4344 | 0.002214 | 27.58 | 0.006932 | PASS |
| biomd0000000693 | 27 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "floor" of type "<class 'sympy.core.function.FunctionClass'>" as part ) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000695 | 12 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000696 | 9 | PASS | 1.658 | 0.02488 | 28.33 | 0.009605 | PASS |
| biomd0000000697 | 16 | PASS | 1.979 | 0.005115 | 31.12 | 0.009047 | PASS |
| biomd0000000698 | 7 | PASS | 1.632 | 0.00579 | 30.34 | 0.01111 | PASS |
| biomd0000000699 | 36 | PASS | 1.023 | 0.007356 | 32.41 | 0.00384 | PASS |
| biomd0000000700 | 30 | PASS | 2.015 | 0.01493 | 30.1 | 0.01175 | PASS |
| biomd0000000701 | 36 | PASS | 0.9987 | 0.004583 | 32.04 | 0.00271 | PASS |
| biomd0000000702 | 36 | PASS | 0.9862 | 0.005221 | 30.27 | 0.004133 | PASS |
| biomd0000000703 | 11 | PASS | 1.009 | 0.002979 | 30.42 | 0.008774 | PASS |
| biomd0000000704 | 17 | PASS | 0.6195 | 0.003518 | 27.98 | 0.007242 | PASS |
| biomd0000000705 | 43 | PASS | 0.9856 | 0.004801 | 31.11 | 0.009568 | PASS |
| biomd0000000706 | 57 | PASS | 2.044 | 0.01085 | 33.38 | 0.00892 | PASS |
| biomd0000000707 | 5 | PASS | 0.3359 | 0.00367 | 26.08 | 0.00614 | PASS |
| biomd0000000708 | 5 | PASS | 0.3475 | 0.0006228 | 26.22 | 0.003691 | PASS |
| biomd0000000709 | 5 | PASS | 0.2977 | 0.002437 | 26.35 | 0.01003 | PASS |
| biomd0000000710 | 7 | PASS | 0.4071 | 0.003584 | 29.74 | 0.005015 | PASS |
| biomd0000000711 | 11 | PASS | 0.5263 | 0.02182 | 29.49 | 0.01696 | PASS |
| biomd0000000712 | 4 | PASS | 1.461 | 0.003296 | 26.15 | 0.00488 | PASS |
| biomd0000000713 | 3 | PASS | 0.3398 | 0.0008899 | 25.62 | 0.001308 | PASS |
| biomd0000000714 | 4 | PASS | 0.4456 | 0.0009588 | 27.81 | 0.00166 | PASS |
| biomd0000000715 | 5 | PASS | 0.4531 | 0.00228 | 27.31 | 0.002927 | PASS |
| biomd0000000716 | 4 | PASS | 0.423 | 0.004305 | 29.25 | 0.01358 | PASS |
| biomd0000000717 | 4 | PASS | 0.4314 | 0.001126 | 29.81 | 0.006339 | PASS |
| biomd0000000718 | 16 | PASS | 0.6763 | 0.004102 | 29.67 | 0.01254 | PASS |
| biomd0000000719 | 7 | PASS | 0.4921 | 0.004181 | 28.56 | 0.01168 | PASS |
| biomd0000000720 | 9 | PASS | 0.5182 | 0.01173 | 27.91 | 0.01377 | PASS |
| biomd0000000721 | 5 | PASS | 0.4649 | 0.002202 | 27.79 | 0.00348 | PASS |
| biomd0000000722 | 5 | PASS | 1.542 | 0.003147 | 28.74 | 0.00314 | PASS |
| biomd0000000723 | 25 | PASS | 1.929 | 0.02152 | 33.82 | 0.02571 | PASS |
| biomd0000000724 | 39 | PASS | 0.747 | 0.006121 | 31.43 | 0.00769 | PASS |
| biomd0000000725 | 51 | PASS | 1.157 | 0.003489 | 35.59 | 0.009306 | PASS |
| biomd0000000726 | 8 | PASS | 0.4333 | 0.0009615 | 26.79 | 0.001445 | PASS |
| biomd0000000727 | 30 | PASS | 1.268 | 0.006587 | 30.97 | 0.02241 | PASS |
| biomd0000000728 | 2 | PASS | 0.3215 | 0.05358 | 27.56 | 0.07844 | PASS |
| biomd0000000729 | 3 | PASS | 0.3583 | 0.003315 | 27.11 | 0.00844 | PASS |
| biomd0000000730 | 45 | PASS | 1.68 | 0.00316 | 30.58 | 0.008893 | PASS |
| biomd0000000731 | 18 | PASS | 2.023 | 0.002478 | 28.88 | 0.01438 | PASS |
| biomd0000000732 | 5 | PASS | 0.372 | 0.004431 | 27.13 | 0.01312 | PASS |
| biomd0000000733 | 3 | PASS | 1.539 | 0.002173 | 26.16 | 0.003149 | PASS |
| biomd0000000734 | 23 | PASS | 0.9604 | 0.004977 | 32.24 | 0.002956 | PASS |
| biomd0000000735 | 23 | PASS | 0.9979 | 0.006585 | 32.39 | 0.007986 | PASS |
| biomd0000000736 | 12 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000737 | 12 | PASS | 0.5973 | 0.00129 | 29.41 | 0.003198 | PASS |
| biomd0000000738 | 12 | PASS | 0.5869 | 0.002537 | 29.93 | 0.006111 | PASS |
| biomd0000000739 | 24 | PASS | 0.4923 | 0.003819 | 30.3 | 0.002926 | PASS |
| biomd0000000740 | 43 | PASS | 1.805 | 0.005136 | 32.79 | 0.00625 | PASS |
| biomd0000000741 | 4 | PASS | 0.3757 | 0.001431 | 28.98 | 0.007737 | PASS |
| biomd0000000742 | 2 | PASS | 0.302 | 0.001396 | 26.29 | 0.008734 | PASS |
| biomd0000000743 | 4 | PASS | 0.5657 | 0.0006631 | 27.78 | 0.002268 | PASS |
| biomd0000000744 | 5 | PASS | 0.3969 | 0.00178 | 27.2 | 0.007659 | PASS |
| biomd0000000745 | 5 | PASS | 0.4353 | 0.001026 | 26.36 | 0.001583 | PASS |
| biomd0000000746 | 3 | PASS | 0.3455 | 0.005846 | 27.75 | 0.01026 | PASS |
| biomd0000000747 | 33 | PASS | 0.5589 | 0.004612 | 29.9 | 0.01087 | PASS |
| biomd0000000748 | 4 | PASS | 0.3772 | 0.001137 | 26.44 | 0.002172 | PASS |
| biomd0000000749 | 4 | PASS | 1.553 | 0.0008496 | 27.14 | 0.001282 | PASS |
| biomd0000000750 | 8 | PASS | 0.5411 | 0.003743 | 27.79 | 0.004559 | PASS |
| biomd0000000751 | 2 | PASS | 0.292 | 0.008924 | 26.64 | 0.01726 | PASS |
| biomd0000000752 | 3 | PASS | 0.3872 | 0.005359 | 29.76 | 0.01406 | PASS |
| biomd0000000753 | 2 | PASS | 0.3426 | 0.00135 | 27.39 | 0.003823 | PASS |
| biomd0000000754 | 3 | PASS | 0.3568 | 0.004072 | 28.75 | 0.0122 | PASS |
| biomd0000000755 | 9 | PASS | 0.3092 | 0.002099 | 27.74 | 0.001075 | PASS |
| biomd0000000756 | 4 | PASS | 0.4208 | 0.00608 | 26.78 | 0.01539 | PASS |
| biomd0000000757 | 10 | PASS | 0.5047 | 0.004814 | 29.07 | 0.01158 | PASS |
| biomd0000000758 | 2 | PASS | 0.3617 | 0.00224 | 25.6 | 0.003447 | PASS |
| biomd0000000759 | 6 | PASS | 1.566 | 0.003215 | 26.31 | 0.005283 | PASS |
| biomd0000000760 | 2 | PASS | 0.3444 | 0.002059 | 28.08 | 0.003287 | PASS |
| biomd0000000761 | 6 | PASS | 0.4295 | 0.003217 | 26.76 | 0.004268 | PASS |
| biomd0000000762 | 2 | PASS | 0.2956 | 0.00149 | 26.13 | 0.002631 | PASS |
| biomd0000000763 | 3 | PASS | 0.3589 | 0.003348 | 26.57 | 0.01092 | PASS |
| biomd0000000764 | 4 | PASS | 0.4435 | 0.003229 | 29.26 | 0.005051 | PASS |
| biomd0000000765 | 4 | PASS | 0.3805 | 0.002591 | 29.3 | 0.003879 | PASS |
| biomd0000000766 | 5 | PASS | 0.4012 | 0.005796 | 27.19 | 0.008308 | PASS |
| biomd0000000767 | 3 | PASS | 0.3095 | 0.001555 | 24.93 | 0.003478 | PASS |
| biomd0000000768 | 5 | PASS | 0.4946 | 0.002535 | 30.13 | 0.003789 | PASS |
| biomd0000000769 | 5 | PASS | 0.506 | 0.005067 | 28.52 | 0.01388 | PASS |
| biomd0000000770 | 4 | PASS | 0.4448 | 0.005294 | 27.17 | 0.01337 | PASS |
| biomd0000000771 | 3 | PASS | 0.3003 | 0.001713 | 26.67 | 0.003689 | PASS |
| biomd0000000773 | 3 | PASS | 0.5229 | 0.001064 | 29.91 | 0.004886 | PASS |
| biomd0000000774 | 2 | PASS | 0.3742 | 0.002506 | 28.75 | 0.01251 | PASS |
| biomd0000000775 | 4 | PASS | 1.603 | 0.005075 | 29.09 | 0.002886 | PASS |
| biomd0000000776 | 2 | PASS | 1.511 | 0.002151 | 27.32 | 0.003449 | PASS |
| biomd0000000777 | 3 | PASS | 0.3019 | 0.001082 | 26.88 | 0.001812 | PASS |
| biomd0000000778 | 3 | PASS | 0.3186 | 0.007205 | 27.75 | 0.0112 | PASS |
| biomd0000000779 | 6 | PASS | 0.625 | 0.002796 | 30.29 | 0.003564 | PASS |
| biomd0000000780 | 4 | PASS | 0.4483 | 0.00195 | 29.38 | 0.01005 | PASS |
| biomd0000000781 | 3 | PASS | 0.381 | 0.0019 | 27.22 | 0.009536 | PASS |
| biomd0000000782 | 2 | PASS | 0.3172 | 0.001707 | 27.81 | 0.009062 | PASS |
| biomd0000000783 | 3 | PASS | 0.3387 | 0.01129 | 26.21 | 0.02138 | PASS |
| biomd0000000784 | 3 | PASS | 0.4844 | 0.0007015 | 28.83 | 0.001243 | PASS |
| biomd0000000785 | 2 | PASS | 0.2945 | 0.004529 | 26.29 | 0.01256 | PASS |
| biomd0000000786 | 16 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000787 | 2 | PASS | 1.472 | 0.01217 | 29.39 | 0.02268 | PASS |
| biomd0000000788 | 8 | PASS | 0.4248 | 0.002285 | 27.41 | 0.003134 | PASS |
| biomd0000000789 | 4 | REFERENCE_FAILED (amici: SBMLException: Event virus_treatment_1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000790 | 4 | PASS | 0.4184 | 0.004554 | 27.78 | 0.01266 | PASS |
| biomd0000000791 | 5 | REFERENCE_FAILED (amici: SBMLException: Event vaccine_administration has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000792 | 6 | PASS | 0.4402 | 0.001171 | 26.3 | 0.004522 | PASS |
| biomd0000000793 | 2 | PASS | 0.3248 | 0.001505 | 28.2 | 0.002297 | PASS |
| biomd0000000794 | 17 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000795 | 2 | PASS | 0.3399 | 0.001536 | 27.31 | 0.002757 | PASS |
| biomd0000000796 | 5 | PASS | 0.4335 | 0.0009673 | 27.44 | 0.002817 | PASS |
| biomd0000000797 | 4 | PASS | 0.3706 | 0.003303 | 26.55 | 0.01317 | PASS |
| biomd0000000798 | 5 | PASS | 0.4054 | 0.00152 | 28.59 | 0.006178 | PASS |
| biomd0000000799 | 2 | PASS | 0.3097 | 0.001195 | 27.54 | 0.001902 | PASS |
| biomd0000000800 | 3 | PASS | 0.4609 | 0.00173 | 27.73 | 0.008832 | PASS |
| biomd0000000801 | 4 | PASS | 1.493 | 2.815 | 29.53 | 2.878 | PASS |
| biomd0000000802 | 4 | PASS | 0.4221 | 0.002353 | 29.97 | 0.009751 | PASS |
| biomd0000000804 | 3 | PASS | 0.3417 | 0.0005162 | 27.42 | 0.0008207 | PASS |
| biomd0000000805 | 4 | PASS | 1.548 | 0.003668 | 28.87 | 0.004199 | PASS |
| biomd0000000806 | 6 | PASS | 0.521 | 0.0108 | 29.36 | 0.008258 | PASS |
| biomd0000000807 | 3 | PASS | 0.4121 | 0.001434 | 27.73 | 0.009304 | PASS |
| biomd0000000808 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000809 | 4 | PASS | 0.3823 | 0.001321 | 27.79 | 0.002142 | PASS |
| biomd0000000810 | 14 | PASS | 2.034 | 0.006724 | 28.36 | 0.006527 | PASS |
| biomd0000000811 | 6 | PASS | 0.6057 | 0.00239 | 29.76 | 0.01104 | PASS |
| biomd0000000812 | 6 | PASS | 0.3375 | 0.00197 | 28.69 | 0.002754 | PASS |
| biomd0000000813 | 3 | PASS | 0.3446 | 0.002206 | 25.91 | 0.009305 | PASS |
| biomd0000000814 | 3 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000815 | 2 | PASS | 0.3971 | 0.001487 | 29.23 | 0.006253 | PASS |
| biomd0000000816 | 8 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000817 | 8 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000818 | 11 | PASS | 0.4554 | 0.009005 | 29.9 | 0.006898 | PASS |
| biomd0000000819 | 11 | PASS | 1.976 | 0.003098 | 28.38 | 0.01237 | PASS |
| biomd0000000820 | 7 | PASS | 1.448 | 0.006599 | 28.8 | 0.01057 | PASS |
| biomd0000000821 | 3 | PASS | 1.478 | 0.001403 | 25.99 | 0.007068 | PASS |
| biomd0000000822 | 8 | REFERENCE_FAILED (amici: AttributeError: 'And' object has no attribute 'evalf') |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000823 | 16 | PASS | 0.5447 | 0.01335 | 27.62 | 0.01817 | PASS |
| biomd0000000824 | 2 | PASS | 0.3501 | 0.00179 | 29.23 | 0.002479 | PASS |
| biomd0000000825 | 3 | PASS | 0.3412 | 0.00558 | 28.42 | 0.01137 | PASS |
| biomd0000000826 | 13 | PASS | 0.7627 | 0.009026 | 28.38 | 0.01136 | PASS |
| biomd0000000827 | 10 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -10) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000828 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000829 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000830 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000831 | 3 | PASS | 1.277 | 0.006159 | 28.34 | 0.006931 | PASS |
| biomd0000000832 | 20 | PASS | 0.63 | 0.007667 | 29.39 | 0.01239 | PASS |
| biomd0000000833 | 61 | PASS | 1.9 | 0.009289 | 36.49 | 0.01145 | PASS |
| biomd0000000834 | 75 | PASS | 2.385 | 0.02148 | 35.41 | 0.02833 | PASS |
| biomd0000000835 | 55 | PASS | 16.36 | 0.02587 | 50.3 | 0.01839 | PASS |
| biomd0000000836 | 2 | PASS | 0.2619 | 0.001525 | 25.18 | 0.002554 | PASS |
| biomd0000000837 | 8 | PASS | 1.75 | 0.002274 | 29.3 | 0.004742 | PASS |
| biomd0000000838 | 3 | PASS | 0.3244 | 0.001876 | 27.78 | 0.009691 | PASS |
| biomd0000000839 | 8 | PASS | 0.5042 | 0.006006 | 27.9 | 0.01357 | PASS |
| biomd0000000840 | 5 | PASS | 1.497 | 0.001901 | 26.38 | 0.008964 | PASS |
| biomd0000000842 | 21 | PASS | 0.5728 | 0.003446 | 28.5 | 0.005009 | PASS |
| biomd0000000843 | 10 | PASS | 0.4305 | 0.001909 | 28.2 | 0.0075 | PASS |
| biomd0000000844 | 9 | PASS | 2.322 | 0.07066 | 29.73 | 0.09038 | PASS |
| biomd0000000845 | 3 | PASS | 0.3322 | 0.00752 | 28.21 | 0.01493 | PASS |
| biomd0000000846 | 3 | PASS | 0.309 | 0.000809 | 28.23 | 0.002289 | PASS |
| biomd0000000848 | 9 | PASS | 0.4789 | 0.001248 | 26.92 | 0.005027 | PASS |
| biomd0000000849 | 23 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000850 | 3 | PASS | 1.41 | 0.001794 | 27.22 | 0.009232 | PASS |
| biomd0000000851 | 5 | PASS | 0.3389 | 0.00127 | 28.68 | 0.00121 | PASS |
| biomd0000000852 | 6 | PASS | 0.4265 | 0.001422 | 28.35 | 0.004804 | PASS |
| biomd0000000853 | 9 | PASS | 1.817 | 0.002631 | 29.54 | 0.005081 | PASS |
| biomd0000000854 | 4 | PASS | 0.3308 | 0.001651 | 28.24 | 0.008245 | PASS |
| biomd0000000855 | 4 | PASS | 0.5842 | 0.002623 | 26.76 | 0.01031 | PASS |
| biomd0000000856 | 26 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read TM's concentration from AMICI's amount: its compartment tV changes si) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000857 | 10 | PASS | 0.4999 | 0.01038 | 29.99 | 0.01796 | PASS |
| biomd0000000858 | 10 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000859 | 13 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000860 | 4 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000861 | 26 | PASS | 0.6707 | 0.003003 | 28.16 | 0.009998 | PASS |
| biomd0000000862 | 9 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000863 | 6 | PASS | 0.644 | 0.002226 | 31.74 | 0.00341 | PASS |
| biomd0000000864 | 7 | PASS | 0.424 | 0.003515 | 29.2 | 0.002868 | PASS |
| biomd0000000867 | 10 | PASS | 0.56 | 0.002978 | 29.79 | 0.01102 | PASS |
| biomd0000000872 | 7 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000873 | 42 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -4) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000874 | 4 | PASS | 0.354 | 0.002154 | 25.67 | 0.004467 | PASS |
| biomd0000000875 | 4 | PASS | 1.402 | 0.00144 | 25.54 | 0.002568 | PASS |
| biomd0000000876 | 4 | PASS | 1.416 | 0.01229 | 27.39 | 0.02141 | PASS |
| biomd0000000877 | 4 | PASS | 0.3565 | 0.002395 | 26.75 | 0.01066 | PASS |
| biomd0000000878 | 3 | PASS | 0.3543 | 0.095 | 27.77 | 0.1193 | PASS |
| biomd0000000879 | 3 | PASS | 1.504 | 0.01683 | 32.14 | 0.01262 | PASS |
| biomd0000000880 | 4 | PASS | 0.3944 | 0.001871 | 26.47 | 0.009364 | PASS |
| biomd0000000882 | 3 | PASS | 0.303 | 0.001391 | 27.1 | 0.001907 | PASS |
| biomd0000000883 | 75 | PASS | 2.824 | 0.02663 | 32.53 | 0.03049 | PASS |
| biomd0000000884 | 3 | PASS | 0.3593 | 0.001372 | 28.02 | 0.004691 | PASS |
| biomd0000000885 | 4 | PASS | 0.4004 | 0.002593 | 26.92 | 0.01089 | PASS |
| biomd0000000886 | 5 | PASS | 0.3601 | 0.001683 | 27.41 | 0.005314 | PASS |
| biomd0000000887 | 4 | PASS | 1.455 | 0.001873 | 26.29 | 0.01001 | PASS |
| biomd0000000888 | 4 | PASS | 0.3895 | 0.002397 | 26.99 | 0.003785 | PASS |
| biomd0000000889 | 12 | PASS | 1.574 | 0.001175 | 28.14 | 0.005326 | PASS |
| biomd0000000890 | 3 | PASS | 0.3596 | 0.002279 | 28.1 | 0.009859 | PASS |
| biomd0000000891 | 3 | PASS | 0.3766 | 0.002008 | 28.53 | 0.003138 | PASS |
| biomd0000000892 | 4 | PASS | 0.3698 | 0.001263 | 27.41 | 0.001949 | PASS |
| biomd0000000893 | 3 | PASS | 0.3449 | 0.02106 | 27.27 | 0.03251 | PASS |
| biomd0000000894 | 3 | PASS | 0.3566 | 0.002442 | 27.78 | 0.003469 | PASS |
| biomd0000000895 | 9 | PASS | 0.6637 | 0.002972 | 27.92 | 0.008942 | PASS |
| biomd0000000896 | 9 | PASS | 1.573 | 0.007989 | 29.35 | 0.01535 | PASS |
| biomd0000000897 | 2 | PASS | 0.3032 | 0.001343 | 27.33 | 0.002393 | PASS |
| biomd0000000898 | 5 | PASS | 0.4832 | 0.003169 | 28.7 | 0.01149 | PASS |
| biomd0000000899 | 12 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000900 | 3 | PASS | 1.261 | 0.01473 | 27.66 | 0.02607 | PASS |
| biomd0000000901 | 3 | REFERENCE_FAILED (amici: SBMLException: Event Fat_Removal has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000903 | 5 | PASS | 0.4755 | 0.00164 | 27.64 | 0.007339 | PASS |
| biomd0000000904 | 4 | PASS | 0.3997 | 0.002012 | 26.83 | 0.00952 | PASS |
| biomd0000000905 | 5 | PASS | 0.3628 | 0.002252 | 26.52 | 0.00341 | PASS |
| biomd0000000906 | 3 | PASS | 0.3206 | 0.001595 | 26.89 | 0.002546 | PASS |
| biomd0000000907 | 34 | PASS | 1.01 | 0.003147 | 31.7 | 0.004365 | PASS |
| biomd0000000908 | 7 | PASS | 0.5192 | 0.002778 | 29.78 | 0.01143 | PASS |
| biomd0000000909 | 4 | PASS | 0.4065 | 0.002014 | 27.47 | 0.01025 | PASS |
| biomd0000000910 | 3 | PASS | 1.238 | 0.00233 | 25.6 | 0.003863 | PASS |
| biomd0000000911 | 3 | PASS | 0.3187 | 0.001889 | 26.75 | 0.009912 | PASS |
| biomd0000000912 | 3 | PASS | 0.2973 | 0.007577 | 27.39 | 0.01639 | PASS |
| biomd0000000913 | 6 | PASS | 0.48 | 0.002315 | 29.57 | 0.01156 | PASS |
| biomd0000000914 | 5 | PASS | 0.3635 | 0.001975 | 27.84 | 0.009081 | PASS |
| biomd0000000915 | 10 | PASS | 0.3786 | 0.0006102 | 27.27 | 0.003698 | PASS |
| biomd0000000916 | 5 | PASS | 0.3451 | 0.002019 | 25.73 | 0.003152 | PASS |
| biomd0000000917 | 3 | PASS | 1.416 | 0.00442 | 27.56 | 0.0102 | PASS |
| biomd0000000918 | 8 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000920 | 4 | PASS | 0.3922 | 0.001755 | 26.6 | 0.002964 | PASS |
| biomd0000000921 | 5 | PASS | 0.4351 | 0.002381 | 27.59 | 0.007567 | PASS |
| biomd0000000922 | 3 | PASS | 0.327 | 0.001554 | 26.58 | 0.008605 | PASS |
| biomd0000000923 | 4 | PASS | 1.651 | 0.006442 | 27.7 | 0.01335 | PASS |
| biomd0000000924 | 6 | PASS | 1.621 | 0.001764 | 27.61 | 0.002601 | PASS |
| biomd0000000925 | 16 | PASS | 1.61 | 0.004557 | 28.33 | 0.008538 | PASS |
| biomd0000000926 | 8 | PASS | 4.079 | 0.001757 | 28.88 | 0.006357 | PASS |
| biomd0000000928 | 4 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000929 | 5 | PASS | 0.6374 | 0.001167 | 28.57 | 0.004517 | PASS |
| biomd0000000930 | 4 | PASS | 0.4284 | 0.00169 | 26.3 | 0.003107 | PASS |
| biomd0000000931 | 3 | PASS | 0.4725 | 0.00108 | 28.62 | 0.004304 | PASS |
| biomd0000000932 | 4 | PASS | 0.2935 | 0.003318 | 26.5 | 0.005498 | PASS |
| biomd0000000933 | 3 | PASS | 0.3372 | 0.005295 | 27.89 | 0.00824 | PASS |
| biomd0000000934 | 16 | PASS | 0.4574 | 0.001367 | 27.83 | 0.00186 | PASS |
| biomd0000000935 | 2 | PASS | 0.3637 | 0.001154 | 27.42 | 0.001629 | PASS |
| biomd0000000936 | 1 | PASS | 0.2968 | 0.001388 | 27.54 | 0.002064 | PASS |
| biomd0000000937 | 3 | PASS | 0.4016 | 0.005668 | 27.24 | 0.008339 | PASS |
| biomd0000000938 | 5 | PASS | 0.3792 | 0.002686 | 28.81 | 0.00331 | PASS |
| biomd0000000939 | 60 | PASS | 1.495 | 0.01578 | 31.25 | 0.03493 | PASS |
| biomd0000000940 | 20 | PASS | 0.6375 | 0.002107 | 29.22 | 0.005991 | PASS |
| biomd0000000941 | 8 | PASS | 0.4232 | 0.01129 | 28.19 | 0.0195 | PASS |
| biomd0000000942 | 18 | PASS | 0.4714 | 0.003493 | 29.93 | 0.003946 | PASS |
| biomd0000000943 | 52 | PASS | 1.189 | 0.02696 | 31.49 | 0.03247 | PASS |
| biomd0000000944 | 3 | PASS | 0.3487 | 0.00464 | 27.82 | 0.005992 | PASS |
| biomd0000000945 | 5 | PASS | 0.3547 | 0.001053 | 27.41 | 0.005944 | PASS |
| biomd0000000946 | 7 | PASS | 0.3957 | 0.0008488 | 28.71 | 0.004167 | PASS |
| biomd0000000947 | 9 | PASS | 1.833 | 0.004963 | 27.22 | 0.005616 | PASS |
| biomd0000000948 | 6 | PASS | 1.652 | 0.00361 | 29.2 | 0.006915 | PASS |
| biomd0000000949 | 7 | PASS | 2.231 | 0.001045 | 30 | 0.00472 | PASS |
| biomd0000000950 | 7 | PASS | 2.26 | 0.003635 | 30.41 | 0.01279 | PASS |
| biomd0000000951 | 34 | REFERENCE_FAILED: amici refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000952 | 15 | PASS | 0.4393 | 0.00867 | 29 | 0.01291 | PASS |
| biomd0000000953 | 27 | PASS | 0.7607 | 0.005452 | 30.32 | 0.009197 | PASS |
| biomd0000000954 | 25 | PASS | 1.118 | 0.008143 | 29.03 | 0.005973 | PASS |
| biomd0000000959 | 41 | PASS | 1.857 | 0.01082 | 28.08 | 0.02819 | PASS |
| biomd0000000965 | 5 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000966 | 7 | PASS | 0.4196 | 0.002407 | 26.16 | 0.006283 | PASS |
| biomd0000000967 | 4 | PASS | 0.404 | 0.002176 | 26.51 | 0.003001 | PASS |
| biomd0000000968 | 10 | PASS | 0.3284 | 0.002343 | 25.73 | 0.002564 | PASS |
| biomd0000000973 | 2 | PASS | 0.3282 | 0.001546 | 29.96 | 0.002183 | PASS |
| biomd0000000975 | 19 | PASS | 1.109 | 0.007844 | 33.01 | 0.008083 | PASS |
| biomd0000000979 | 5 | PASS | 0.2865 | 0.002163 | 26.92 | 0.005872 | PASS |
| biomd0000000985 | 7 | PASS | 0.3825 | 0.002328 | 26.67 | 0.004114 | PASS |
| biomd0000000986 | 8 | PASS | 0.3947 | 0.003804 | 28.98 | 0.005186 | PASS |
| biomd0000000987 | 9 | PASS | 0.3397 | 0.001889 | 27.56 | 0.003633 | PASS |
| biomd0000000989 | 23 | PASS | 0.8102 | 0.00435 | 28.9 | 0.01033 | PASS |
| biomd0000000990 | 23 | PASS | 0.7969 | 0.004443 | 27.54 | 0.01022 | PASS |
| biomd0000000994 | 23 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000995 | 23 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000996 | 23 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000997 | 23 | PASS | 0.8023 | 0.003567 | 28.31 | 0.006467 | PASS |
| biomd0000000998 | 23 | PASS | 0.8077 | 0.005553 | 28.68 | 0.01426 | PASS |
| biomd0000000999 | 23 | PASS | 0.7672 | 0.005708 | 28.4 | 0.01536 | PASS |
| biomd0000001000 | 23 | PASS | 0.8182 | 0.007617 | 28.61 | 0.0191 | PASS |
| biomd0000001001 | 23 | PASS | 0.8177 | 0.004742 | 28.19 | 0.009281 | PASS |
| biomd0000001002 | 23 | PASS | 0.8136 | 0.007136 | 27.54 | 0.01311 | PASS |
| biomd0000001003 | 23 | PASS | 0.8471 | 0.007175 | 29.94 | 0.01446 | PASS |
| biomd0000001004 | 10 | PASS | 0.3471 | 0.001545 | 27.03 | 0.003806 | PASS |
| biomd0000001005 | 41 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001006 | 10 | REFERENCE_FAILED (amici: SBMLException: Events with execution delays are currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001007 | 4 | PASS | 1.858 | 0.01261 | 30.24 | 0.01877 | PASS |
| biomd0000001009 | 6 | PASS | 2.153 | 0.005262 | 32.03 | 0.009987 | PASS |
| biomd0000001010 | 3 | PASS | 1.91 | 0.004189 | 29.92 | 0.00746 | PASS |
| biomd0000001011 | 3 | PASS | 0.3304 | 0.002183 | 28.51 | 0.00789 | PASS |
| biomd0000001012 | 4 | PASS | 0.3487 | 0.003348 | 28 | 0.009962 | PASS |
| biomd0000001013 | 2 | PASS | 0.3755 | 0.001706 | 26.38 | 0.00898 | PASS |
| biomd0000001014 | 5 | PASS | 0.4061 | 0.003185 | 27.54 | 0.01017 | PASS |
| biomd0000001015 | 6 | PASS | 1.54 | 0.003038 | 26.9 | 0.01213 | PASS |
| biomd0000001016 | 8 | PASS | 0.3888 | 0.003379 | 33.34 | 0.01274 | PASS |
| biomd0000001017 | 13 | PASS | 0.3925 | 0.002412 | 34.12 | 0.01097 | PASS |
| biomd0000001018 | 22 | PASS | 0.5335 | 0.001668 | 32.93 | 0.008131 | PASS |
| biomd0000001019 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001020 | 3 | REFERENCE_FAILED (amici: SBMLException: Event event1 has a non-persistent trigger.This is currently not supported in AMICI.) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001021 | 7 | PASS | 0.3453 | 0.003714 | 26.7 | 0.007771 | PASS |
| biomd0000001022 | 4 | PASS | 0.3691 | 0.004095 | 27.35 | 0.01325 | PASS |
| biomd0000001023 | 3 | PASS | 0.3506 | 0.001731 | 27.69 | 0.002592 | PASS |
| biomd0000001024 | 2 | PASS | 0.3275 | 0.002941 | 26.77 | 0.00831 | PASS |
| biomd0000001025 | 4 | PASS | 1.914 | 0.004565 | 31.44 | 0.008198 | PASS |
| biomd0000001026 | 1 | PASS | 0.3179 | 0.001619 | 28.39 | 0.009066 | PASS |
| biomd0000001027 | 20 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read mLiver's concentration from AMICI's amount: its compartment Liver cha) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001028 | 21 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read mLiver's concentration from AMICI's amount: its compartment Liver cha) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001029 | 21 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read mLiver's concentration from AMICI's amount: its compartment Liver cha) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001030 | 3 | PASS | 1.356 | 0.002447 | 29.99 | 0.00831 | PASS |
| biomd0000001031 | 3 | PASS | 0.3015 | 0.001004 | 27.69 | 0.003966 | PASS |
| biomd0000001032 | 4 | PASS | 0.3319 | 0.00579 | 28.73 | 0.01198 | PASS |
| biomd0000001033 | 6 | PASS | 0.6382 | 0.003028 | 28.93 | 0.007379 | PASS |
| biomd0000001034 | 4 | PASS | 0.3671 | 0.001834 | 28.64 | 0.00865 | PASS |
| biomd0000001035 | 4 | PASS | 0.3554 | 0.002233 | 26.48 | 0.01086 | PASS |
| biomd0000001036 | 3 | PASS | 0.3553 | 0.003334 | 28.23 | 0.01025 | PASS |
| biomd0000001037 | 2 | PASS | 0.3341 | 0.001217 | 27.39 | 0.001849 | PASS |
| biomd0000001038 | 3 | PASS | 0.2968 | 0.001517 | 27.21 | 0.006753 | PASS |
| biomd0000001039 | 20 | REFERENCE_FAILED (amici: RuntimeError: UNSUPPORTED: the harness cannot read mLiver's concentration from AMICI's amount: its compartment Liver cha) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001040 | 1 | PASS | 0.3049 | 0.001671 | 27.42 | 0.009402 | PASS |
| biomd0000001041 | 4 | PASS | 1.595 | 0.002937 | 27.02 | 0.01138 | PASS |
| biomd0000001042 | 6 | PASS | 0.5671 | 0.003319 | 27.51 | 0.009159 | PASS |
| biomd0000001043 | 4 | PASS | 0.3668 | 0.006688 | 28.81 | 0.01328 | PASS |
| biomd0000001044 | 30 | REFERENCE_FAILED (amici: SBMLException: SBML extensions are currently not supported!) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001047 | 4 | PASS | 0.3904 | 0.001679 | 28.11 | 0.006784 | PASS |
| biomd0000001048 | 3 | PASS | 0.3741 | 0.001885 | 28.94 | 0.009937 | PASS |
| biomd0000001052 | 3 | PASS | 0.4408 | 0.001632 | 27.99 | 0.002544 | PASS |
| biomd0000001053 | 6 | PASS | 0.3824 | 0.003825 | 28.47 | 0.01256 | PASS |
| biomd0000001054 | 7 | PASS | 0.3377 | 0.002703 | 28.14 | 0.01107 | PASS |
| biomd0000001055 | 19 | PASS | 0.606 | 0.004482 | 28.35 | 0.006943 | PASS |
| biomd0000001056 | 3 | PASS | 0.389 | 0.00104 | 28.91 | 0.004337 | PASS |
| biomd0000001057 | 2 | PASS | 0.324 | 0.002148 | 26.28 | 0.009848 | PASS |
| biomd0000001058 | 10 | PASS | 1.246 | 0.01087 | 29.34 | 0.01113 | PASS |
| biomd0000001059 | 10 | DIFF: unattributed (checks disagree: third engine roadrunner -> bngsim; third engine copasi -> amici) |  |  |  |  | withheld: correctness DIFF |
| biomd0000001060 | 2 | PASS | 0.382 | 0.001089 | 26.8 | 0.001592 | PASS |
| biomd0000001065 | 148 | REFERENCE_FAILED (amici: RuntimeError: AMICI simulation failed with status -10) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001072 | 6 | REFERENCE_FAILED (amici: SBMLException: Encountered unsupported expression "ceiling" of type "<class 'sympy.core.function.FunctionClass'>" as par) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000001077 | 15 | PASS | 0.5905 | 0.002865 | 28.98 | 0.005273 | PASS |

Structure not shown on 992 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

