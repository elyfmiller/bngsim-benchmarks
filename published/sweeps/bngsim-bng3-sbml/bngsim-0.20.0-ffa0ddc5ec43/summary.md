## bngsim-bng3-sbml: BNGsim vs BioNetGen 3: ODE on BioModels SBML, through the network derived from it

992 of 992 models have a correctness result: BAD_TEST 26, DIFF 11, EXCEPTION 7, NOT_APPLICABLE 162, PASS 778, REFERENCE_FAILED 8.
DIFF attributions by the sweep's checks: attributed: bng3 6, attributed: both 1, unattributed 4.
bng3 refuted by other engines (REFERENCE_FAILED): 3.
Timed where both agreed: 778 models.
- other/bngsim per solve, bng3 reading the .net in every run (input included), geometric mean 58.9 (95% CI 55.1-63; 778 models)

| model | species | finding | bngsim pre-sim s | bngsim solve s | other pre-sim s | other solve s | timing |
|---|---:|---|---:|---:|---:|---:|---|
| biomd0000000001 | 12 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000002 | 13 | PASS | 0.07779 | 0.001655 |  | 0.05809 | PASS |
| biomd0000000003 | 3 | PASS | 0.08302 | 0.001146 |  | 0.0727 | PASS |
| biomd0000000004 | 5 | PASS | 0.07875 | 0.0009042 |  | 0.06827 | PASS |
| biomd0000000005 | 9 | PASS | 0.07246 | 0.004177 |  | 0.05776 | PASS |
| biomd0000000006 | 4 | PASS | 0.0486 | 0.0009104 |  | 0.03169 | PASS |
| biomd0000000007 | 22 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000008 | 5 | PASS | 0.09368 | 0.001074 |  | 0.08079 | PASS |
| biomd0000000009 | 26 | PASS | 0.09281 | 0.001823 |  | 0.07413 | PASS |
| biomd0000000010 | 8 | PASS | 0.09351 | 0.005334 |  | 0.28 | PASS |
| biomd0000000011 | 22 | PASS | 0.1207 | 0.001369 |  | 0.07472 | PASS |
| biomd0000000012 | 6 | PASS | 0.9246 | 0.0008656 |  | 0.08173 | PASS |
| biomd0000000013 | 27 | PASS | 0.2069 | 0.004156 |  | 0.6794 | PASS |
| biomd0000000014 | 86 | PASS | 0.3862 | 0.004543 |  | 0.4708 | PASS |
| biomd0000000015 | 18 | PASS | 0.195 | 0.0008171 |  | 0.2815 | PASS |
| biomd0000000016 | 7 | PASS | 0.08771 | 0.00122 |  | 0.0902 | PASS |
| biomd0000000017 | 19 | PASS | 0.2647 | 0.002017 |  | 0.4893 | PASS |
| biomd0000000018 | 33 | PASS | 0.3145 | 0.001728 |  | 0.3494 | PASS |
| biomd0000000019 | 100 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000020 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000021 | 10 | PASS | 0.1584 | 0.001049 |  | 0.1268 | PASS |
| biomd0000000022 | 13 | PASS | 0.2126 | 0.001213 |  | 0.1603 | PASS |
| biomd0000000023 | 13 | PASS | 0.2525 | 0.0009169 |  | 0.2153 | PASS |
| biomd0000000026 | 11 | PASS | 0.06426 | 0.001396 |  | 0.03638 | PASS |
| biomd0000000027 | 5 | PASS | 0.07706 | 0.0008457 |  | 0.065 | PASS |
| biomd0000000028 | 16 | PASS | 0.08722 | 0.001931 |  | 0.04753 | PASS |
| biomd0000000029 | 6 | PASS | 0.1453 | 0.0005816 |  | 0.08976 | PASS |
| biomd0000000030 | 18 | PASS | 0.08951 | 0.001994 |  | 0.05161 | PASS |
| biomd0000000031 | 6 | PASS | 0.07304 | 0.0008972 |  | 0.06459 | PASS |
| biomd0000000032 | 37 | PASS | 0.1711 | 0.006837 |  | 0.1036 | PASS |
| biomd0000000033 | 32 | PASS | 0.1771 | 0.003369 |  | 0.3674 | PASS |
| biomd0000000035 | 10 | PASS | 0.07171 | 0.003514 |  | 0.04813 | PASS |
| biomd0000000036 | 3 | PASS | 0.06253 | 0.001292 |  | 0.04525 | PASS |
| biomd0000000037 | 12 | PASS | 0.066 | 0.001411 |  | 0.04967 | PASS |
| biomd0000000038 | 17 | PASS | 0.07863 | 0.00255 |  | 0.06773 | PASS |
| biomd0000000039 | 5 | PASS | 0.08219 | 0.002063 |  | 0.1066 | PASS |
| biomd0000000040 | 5 | PASS | 0.04778 | 0.001852 |  | 0.04176 | PASS |
| biomd0000000041 | 10 | PASS | 0.1572 | 0.001596 |  | 0.2805 | PASS |
| biomd0000000042 | 15 | PASS | 0.1329 | 0.01551 |  | 0.7802 | PASS |
| biomd0000000043 | 5 | PASS | 0.07295 | 0.006178 |  | 0.1687 | PASS |
| biomd0000000044 | 4 | PASS | 0.0885 | 0.00361 |  | 0.1063 | PASS |
| biomd0000000045 | 4 | PASS | 0.07975 | 0.001347 |  | 0.08141 | PASS |
| biomd0000000046 | 16 | PASS | 0.07874 | 0.0009868 |  | 0.04548 | PASS |
| biomd0000000047 | 2 | PASS | 0.06455 | 0.001154 |  | 0.08616 | PASS |
| biomd0000000048 | 23 | PASS | 0.1318 | 0.002157 |  | 0.1334 | PASS |
| biomd0000000049 | 99 | PASS | 0.3987 | 0.003253 |  | 0.4939 | PASS |
| biomd0000000050 | 14 | PASS | 0.06923 | 0.001077 |  | 0.04467 | PASS |
| biomd0000000051 | 18 | PASS | 0.3607 | 0.003265 |  | 1.077 | PASS |
| biomd0000000052 | 11 | PASS | 0.05702 | 0.0009756 |  | 0.03546 | PASS |
| biomd0000000053 | 6 | PASS | 0.09065 | 0.0008947 |  | 0.07316 | PASS |
| biomd0000000054 | 3 | PASS | 0.07554 | 0.0006958 |  | 0.06954 | PASS |
| biomd0000000055 | 13 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000056 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000057 | 6 | PASS | 0.1095 | 0.001041 |  | 0.1274 | PASS |
| biomd0000000058 | 4 | PASS | 0.1486 | 0.001069 |  | 0.1264 | PASS |
| biomd0000000059 | 6 | PASS | 1.152 | 0.001309 |  | 0.5826 | PASS |
| biomd0000000060 | 4 | PASS | 0.05103 | 0.001352 |  | 0.04562 | PASS |
| biomd0000000061 | 25 | PASS | 0.2453 | 0.004848 |  | 1.016 | PASS |
| biomd0000000062 | 4 | PASS | 0.07768 | 0.001268 |  | 0.08244 | PASS |
| biomd0000000063 | 9 | PASS | 0.3499 | 0.001434 |  | 0.4062 | PASS |
| biomd0000000064 | 26 | PASS | 0.3454 | 0.006051 |  | 2.263 | PASS |
| biomd0000000065 | 9 | PASS | 0.1179 | 0.001235 |  | 0.1345 | PASS |
| biomd0000000066 | 11 | PASS | 0.1782 | 0.001032 |  | 0.2384 | PASS |
| biomd0000000067 | 8 | PASS | 0.08996 | 0.00211 |  | 0.09459 | PASS |
| biomd0000000068 | 9 | PASS | 0.07047 | 0.0007696 |  | 0.03988 | PASS |
| biomd0000000069 | 10 | PASS | 0.0886 | 0.0006827 |  | 0.08532 | PASS |
| biomd0000000070 | 45 | PASS | 0.3506 | 0.004461 |  | 1.733 | PASS |
| biomd0000000071 | 27 | PASS | 0.7586 | 0.002191 |  | 2.361 | PASS |
| biomd0000000072 | 7 | PASS | 0.04675 | 0.002512 |  | 0.02839 | PASS |
| biomd0000000073 | 16 | PASS | 0.1941 | 0.001441 |  | 0.2216 | PASS |
| biomd0000000074 | 19 | PASS | 0.2679 | 0.001145 |  | 0.237 | PASS |
| biomd0000000075 | 13 | PASS | 1.297 | 0.002387 |  | 0.1697 | PASS |
| biomd0000000076 | 3 | PASS | 0.06566 | 0.0009358 |  | 0.04838 | PASS |
| biomd0000000077 | 8 | PASS | 0.06043 | 0.003464 |  | 0.0405 | PASS |
| biomd0000000078 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000079 | 3 | PASS | 0.06818 | 0.001225 |  | 0.05172 | PASS |
| biomd0000000080 | 10 | PASS | 0.05018 | 0.00139 |  | 0.03306 | PASS |
| biomd0000000081 | 23 | DIFF: bng3 wrong (third engine roadrunner, third engine copasi) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000082 | 10 | PASS | 0.05075 | 0.0009034 |  | 0.03204 | PASS |
| biomd0000000083 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000084 | 8 | PASS | 0.08176 | 0.001102 |  | 0.0687 | PASS |
| biomd0000000085 | 17 | PASS | 0.1132 | 0.001625 |  | 0.063 | PASS |
| biomd0000000086 | 17 | PASS | 0.1446 | 0.001751 |  | 0.07556 | PASS |
| biomd0000000087 | 55 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000088 | 105 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000089 | 16 | PASS | 0.2208 | 0.001886 |  | 0.1811 | PASS |
| biomd0000000090 | 26 | PASS | 0.1592 | 0.002047 |  | 0.1177 | PASS |
| biomd0000000091 | 16 | PASS | 0.07254 | 0.001807 |  | 0.06277 | PASS |
| biomd0000000092 | 4 | PASS | 0.02289 | 0.0006948 |  | 0.02088 | PASS |
| biomd0000000093 | 34 | PASS | 0.2364 | 0.001206 |  | 0.3191 | PASS |
| biomd0000000094 | 34 | PASS | 0.2253 | 0.001182 |  | 0.3172 | PASS |
| biomd0000000095 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000096 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000097 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000098 | 2 | PASS | 0.05913 | 0.004929 |  | 0.09669 | PASS |
| biomd0000000099 | 7 | PASS | 0.0584 | 0.001316 |  | 0.03056 | PASS |
| biomd0000000100 | 5 | PASS | 0.1143 | 0.004539 |  | 0.1697 | PASS |
| biomd0000000101 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000102 | 13 | PASS | 0.1029 | 0.001114 |  | 0.06637 | PASS |
| biomd0000000103 | 17 | PASS | 0.1806 | 0.0008828 |  | 0.06665 | PASS |
| biomd0000000104 | 6 | PASS | 0.04412 | 0.002308 |  | 0.03695 | PASS |
| biomd0000000105 | 39 | PASS | 0.2578 | 0.0009858 |  | 0.19 | PASS |
| biomd0000000106 | 25 | PASS | 0.2476 | 0.002936 |  | 0.3411 | PASS |
| biomd0000000107 | 14 | PASS | 0.1546 | 0.001426 |  | 0.1474 | PASS |
| biomd0000000108 | 9 | PASS | 0.08691 | 0.0009598 |  | 0.06919 | PASS |
| biomd0000000109 | 57 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000110 | 15 | PASS | 0.1363 | 0.001848 |  | 0.1189 | PASS |
| biomd0000000111 | 10 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000112 | 10 | PASS | 0.07816 | 0.001531 |  | 0.06497 | PASS |
| biomd0000000113 | 4 | PASS | 0.08291 | 0.005164 |  | 0.1202 | PASS |
| biomd0000000114 | 2 | PASS | 0.04985 | 0.0009505 |  | 0.03659 | PASS |
| biomd0000000115 | 2 | PASS | 0.05465 | 0.001423 |  | 0.04727 | PASS |
| biomd0000000116 | 6 | PASS | 0.08918 | 0.0005273 |  | 0.06631 | PASS |
| biomd0000000117 | 2 | PASS | 0.06423 | 0.005382 |  | 0.0763 | PASS |
| biomd0000000118 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000119 | 1 | PASS | 0.095 | 0.0008099 |  | 0.1 | PASS |
| biomd0000000120 | 5 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000121 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000122 | 14 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000123 | 14 | PASS | 0.1087 | 0.001296 |  | 0.1219 | PASS |
| biomd0000000124 | 2 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000125 | 5 | PASS | 0.04718 | 0.002548 |  | 0.03145 | PASS |
| biomd0000000126 | 9 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000127 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000128 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000129 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000130 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000131 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000132 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000133 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000134 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000135 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000136 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000137 | 21 | EXCEPTION (bngsim: ModelError: Model contains fast="true" reaction(s) [reaction:R12], a fast-equilibrium constraint bngsim cannot honor und) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000138 | 1 | PASS | 1.038 | 0.0008138 |  | 0.1208 | PASS |
| biomd0000000139 | 24 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000140 | 24 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000141 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000142 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000143 | 20 | PASS | 0.07522 | 0.002029 |  | 0.1592 | PASS |
| biomd0000000144 | 18 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000145 | 7 | PASS | 0.08586 | 0.001479 |  | 0.09091 | PASS |
| biomd0000000146 | 36 | PASS | 0.2783 | 0.003499 |  | 0.411 | PASS |
| biomd0000000147 | 24 | PASS | 0.1931 | 0.001416 |  | 0.09285 | PASS |
| biomd0000000148 | 7 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000149 | 28 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000150 | 4 | PASS | 0.04305 | 0.0009703 |  | 0.02671 | PASS |
| biomd0000000151 | 68 | PASS | 0.2546 | 0.001484 |  | 0.1595 | PASS |
| biomd0000000152 | 64 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000153 | 75 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000154 | 2 | EXCEPTION (bngsim: ModelError: Failed to load SBML file /tmp/wish/bench-job-57xinhom/sbml/BIOMD0000000154_url.xml: Model contains construct) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000155 | 2 | EXCEPTION (bngsim: ModelError: Failed to load SBML file /tmp/wish/bench-job-yfa6cfd0/sbml/BIOMD0000000155_url.xml: Model contains construct) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000156 | 3 | PASS | 0.0406 | 0.001133 |  | 0.02363 | PASS |
| biomd0000000157 | 3 | PASS | 0.04829 | 0.00211 |  | 0.03194 | PASS |
| biomd0000000158 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000159 | 3 | PASS | 0.04162 | 0.00088 |  | 0.02276 | PASS |
| biomd0000000160 | 25 | PASS | 0.1647 | 0.00155 |  | 0.1081 | PASS |
| biomd0000000161 | 46 | PASS | 1.147 | 0.005907 |  | 0.7756 | PASS |
| biomd0000000162 | 32 | PASS | 1.183 | 0.008676 |  | 1.698 | PASS |
| biomd0000000163 | 16 | PASS | 0.1193 | 0.001248 |  | 0.09717 | PASS |
| biomd0000000164 | 26 | PASS | 1.267 | 0.003517 |  | 0.3748 | PASS |
| biomd0000000165 | 37 | PASS | 1.42 | 0.003428 |  | 0.3663 | PASS |
| biomd0000000166 | 3 | PASS | 0.08502 | 0.006408 |  | 0.1538 | PASS |
| biomd0000000167 | 9 | PASS | 1.195 | 0.001384 |  | 0.07463 | PASS |
| biomd0000000168 | 7 | PASS | 0.09289 | 0.001149 |  | 0.08778 | PASS |
| biomd0000000169 | 11 | PASS | 0.1361 | 0.0008387 |  | 0.1008 | PASS |
| biomd0000000170 | 7 | PASS | 0.09779 | 0.00121 |  | 0.06814 | PASS |
| biomd0000000171 | 12 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000172 | 25 | PASS | 0.2431 | 0.003101 |  | 0.9714 | PASS |
| biomd0000000173 | 26 | PASS | 1.322 | 0.001784 |  | 0.1042 | PASS |
| biomd0000000174 | 4 | PASS | 0.09327 | 0.0008652 |  | 0.08998 | PASS |
| biomd0000000175 | 120 | PASS | 0.3933 | 0.01045 |  | 3.18 | PASS |
| biomd0000000176 | 25 | PASS | 0.2174 | 0.001291 |  | 0.5871 | PASS |
| biomd0000000177 | 28 | PASS | 0.1865 | 0.003093 |  | 0.9926 | PASS |
| biomd0000000178 | 6 | PASS | 0.04403 | 0.0008806 |  | 0.02279 | PASS |
| biomd0000000179 | 7 | PASS | 0.8859 | 0.002614 |  | 0.06283 | PASS |
| biomd0000000180 | 8 | PASS | 1.049 | 0.003208 |  | 0.08189 | PASS |
| biomd0000000181 | 6 | PASS | 0.07869 | 0.001123 |  | 0.08014 | PASS |
| biomd0000000182 | 37 | PASS | 0.3382 | 0.001892 |  | 0.6148 | PASS |
| biomd0000000183 | 67 | PASS | 0.5924 | 0.01056 |  | 2.572 | PASS |
| biomd0000000184 | 3 | PASS | 0.05808 | 0.001439 |  | 0.0717 | PASS |
| biomd0000000185 | 8 | PASS | 0.1186 | 0.00118 |  | 0.08478 | PASS |
| biomd0000000186 | 11 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000187 | 11 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000188 | 20 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000189 | 18 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000190 | 11 | PASS | 0.1544 | 0.001159 |  | 0.204 | PASS |
| biomd0000000191 | 3 | PASS | 0.09159 | 0.0009769 |  | 0.07269 | PASS |
| biomd0000000192 | 13 | PASS | 0.08342 | 0.001801 |  | 0.105 | PASS |
| biomd0000000193 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000194 | 5 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000195 | 11 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000197 | 7 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000198 | 12 | PASS | 0.08091 | 0.00193 |  | 0.07074 | PASS |
| biomd0000000199 | 15 | PASS | 0.07398 | 0.001732 |  | 0.08511 | PASS |
| biomd0000000200 | 22 | REFERENCE_FAILED (bng3: RuntimeError: Failed to parse expression: 1-((Yp^Hill)/((2.333*(SetYp^Hill))+(Yp^Hill)))) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000201 | 26 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000202 | 9 | PASS | 0.105 | 0.001572 |  | 0.1283 | PASS |
| biomd0000000203 | 12 | PASS | 0.1037 | 0.0008522 |  | 0.06601 | PASS |
| biomd0000000204 | 12 | PASS | 0.1065 | 0.001159 |  | 0.09921 | PASS |
| biomd0000000205 | 194 | PASS | 0.4012 | 0.01044 |  | 0.4264 | PASS |
| biomd0000000206 | 9 | PASS | 0.09108 | 0.03175 |  | 1.326 | PASS |
| biomd0000000207 | 6 | PASS | 0.06065 | 0.0007976 |  | 0.06443 | PASS |
| biomd0000000208 | 6 | PASS | 0.9965 | 0.002103 |  | 0.04876 | PASS |
| biomd0000000209 | 20 | PASS | 0.1532 | 0.0008766 |  | 0.08416 | PASS |
| biomd0000000210 | 18 | PASS | 0.09471 | 0.001158 |  | 0.1148 | PASS |
| biomd0000000211 | 27 | PASS | 0.2892 | 0.004508 |  | 1.044 | PASS |
| biomd0000000212 | 31 | PASS | 0.1614 | 0.0013 |  | 0.1979 | PASS |
| biomd0000000213 | 14 | PASS | 0.1004 | 0.0008353 |  | 0.1274 | PASS |
| biomd0000000214 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000215 | 7 | PASS | 0.0976 | 0.0009161 |  | 0.07456 | PASS |
| biomd0000000216 | 6 | PASS | 0.1111 | 0.001161 |  | 0.07264 | PASS |
| biomd0000000217 | 22 | PASS | 0.4158 | 0.002361 |  | 1.035 | PASS |
| biomd0000000218 | 13 | REFERENCE_FAILED (bng3: RuntimeError: Could not parse .net species pattern: @comp1:ssa()) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000219 | 13 | REFERENCE_FAILED (bng3: RuntimeError: Could not parse .net species pattern: @comp1:ssa()) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000220 | 58 | PASS | 0.2247 | 0.0009032 |  | 0.1659 | PASS |
| biomd0000000221 | 12 | PASS | 0.1721 | 0.001652 |  | 0.2431 | PASS |
| biomd0000000222 | 12 | PASS | 0.1738 | 0.001603 |  | 0.2435 | PASS |
| biomd0000000223 | 86 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000224 | 4 | PASS | 0.06822 | 0.001241 |  | 0.06378 | PASS |
| biomd0000000225 | 5 | PASS | 1.283 | 0.001164 |  | 0.07752 | PASS |
| biomd0000000226 | 24 | PASS | 0.1383 | 0.0005862 |  | 0.06948 | PASS |
| biomd0000000227 | 60 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000228 | 9 | PASS | 0.123 | 0.0006757 |  | 0.07071 | PASS |
| biomd0000000229 | 7 | PASS | 0.06046 | 0.001063 |  | 0.03646 | PASS |
| biomd0000000230 | 26 | PASS | 0.2083 | 0.001056 |  | 0.1198 | PASS |
| biomd0000000231 | 6 | PASS | 0.05536 | 0.0008823 |  | 0.05502 | PASS |
| biomd0000000232 | 14 | PASS | 0.1216 | 0.001373 |  | 0.1052 | PASS |
| biomd0000000233 | 4 | PASS | 0.04095 | 0.001129 |  | 0.02909 | PASS |
| biomd0000000234 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000235 | 622 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000236 | 7 | PASS | 1.268 | 0.001131 |  | 0.1287 | PASS |
| biomd0000000237 | 26 | PASS | 1.119 | 0.003121 |  | 0.1646 | PASS |
| biomd0000000238 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000239 | 59 | PASS | 2.001 | 0.004071 |  | 3.469 | PASS |
| biomd0000000240 | 6 | PASS | 0.09613 | 0.0008552 |  | 0.08187 | PASS |
| biomd0000000241 | 5 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000242 | 6 | PASS | 0.09865 | 0.001023 |  | 0.09708 | PASS |
| biomd0000000243 | 23 | PASS | 0.0969 | 0.002576 |  | 0.0531 | PASS |
| biomd0000000244 | 47 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000245 | 11 | PASS | 0.1741 | 0.001129 |  | 0.2069 | PASS |
| biomd0000000246 | 29 | PASS | 1.351 | 0.008278 |  | 18.35 | PASS |
| biomd0000000247 | 31 | PASS | 0.5272 | 0.007104 |  | 2.492 | PASS |
| biomd0000000248 | 9 | PASS | 1.493 | 0.002951 |  | 0.3372 | PASS |
| biomd0000000249 | 9 | PASS | 0.1453 | 0.002754 |  | 0.2023 | PASS |
| biomd0000000250 | 49 | PASS | 0.3417 | 0.001281 |  | 0.5047 | PASS |
| biomd0000000251 | 10 | PASS | 0.07719 | 0.001025 |  | 0.07717 | PASS |
| biomd0000000252 | 4 | PASS | 0.04672 | 0.004253 |  | 0.06737 | PASS |
| biomd0000000253 | 6 | PASS | 0.1133 | 0.001109 |  | 0.1629 | PASS |
| biomd0000000254 | 4 | PASS | 0.04908 | 0.0008092 |  | 0.03243 | PASS |
| biomd0000000255 | 504 | PASS | 3.798 | 0.02576 |  | 2.989 | PASS |
| biomd0000000256 | 27 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000257 | 11 | PASS | 0.08418 | 0.00153 |  | 0.09119 | PASS |
| biomd0000000258 | 3 | PASS | 0.06481 | 0.0009268 |  | 0.05981 | PASS |
| biomd0000000259 | 17 | PASS | 0.07977 | 0.001659 |  | 0.0595 | PASS |
| biomd0000000260 | 17 | PASS | 0.1236 | 0.00159 |  | 0.05837 | PASS |
| biomd0000000261 | 17 | PASS | 0.124 | 0.001584 |  | 0.05839 | PASS |
| biomd0000000262 | 11 | PASS | 1.275 | 0.002039 |  | 0.06685 | PASS |
| biomd0000000263 | 11 | PASS | 1.116 | 0.001912 |  | 0.06628 | PASS |
| biomd0000000264 | 14 | PASS | 1.297 | 0.002312 |  | 0.1168 | PASS |
| biomd0000000265 | 23 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000266 | 8 | PASS | 1.589 | 0.001114 |  | 0.1568 | PASS |
| biomd0000000267 | 4 | PASS | 0.0397 | 0.0007974 |  | 0.02079 | PASS |
| biomd0000000268 | 44 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000269 | 18 | PASS | 0.1507 | 0.001052 |  | 0.1047 | PASS |
| biomd0000000270 | 33 | PASS | 0.158 | 0.003727 |  | 0.07962 | PASS |
| biomd0000000271 | 6 | PASS | 0.05648 | 0.0009191 |  | 0.03025 | PASS |
| biomd0000000272 | 6 | PASS | 0.05561 | 0.0008141 |  | 0.02821 | PASS |
| biomd0000000273 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000274 | 3 | PASS | 0.04438 | 0.0007421 |  | 0.03167 | PASS |
| biomd0000000275 | 5 | PASS | 0.08139 | 0.001442 |  | 0.06724 | PASS |
| biomd0000000276 | 3 | PASS | 0.7682 | 0.001447 |  | 0.1225 | PASS |
| biomd0000000277 | 3 | PASS | 1.33 | 0.001431 |  | 0.1215 | PASS |
| biomd0000000278 | 3 | PASS | 1.032 | 0.001817 |  | 0.06226 | PASS |
| biomd0000000279 | 3 | PASS | 1.152 | 0.002802 |  | 0.07243 | PASS |
| biomd0000000280 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000281 | 32 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000282 | 6 | PASS | 0.04409 | 0.001285 |  | 0.0321 | PASS |
| biomd0000000283 | 4 | PASS | 0.03845 | 0.001041 |  | 0.0286 | PASS |
| biomd0000000284 | 9 | PASS | 0.07596 | 0.001254 |  | 0.0751 | PASS |
| biomd0000000285 | 27 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000286 | 59 | PASS | 1.103 | 0.003357 |  | 0.1928 | PASS |
| biomd0000000287 | 23 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000288 | 19 | PASS | 0.2122 | 0.00238 |  | 0.2373 | PASS |
| biomd0000000289 | 5 | PASS | 0.06767 | 0.001121 |  | 0.04343 | PASS |
| biomd0000000290 | 5 | PASS | 0.07349 | 0.001124 |  | 0.05064 | PASS |
| biomd0000000291 | 10 | PASS | 0.0687 | 0.001222 |  | 0.06833 | PASS |
| biomd0000000292 | 6 | PASS | 0.04993 | 0.001009 |  | 0.04751 | PASS |
| biomd0000000293 | 136 | PASS | 0.597 | 0.005199 |  | 0.8957 | PASS |
| biomd0000000294 | 11 | PASS | 0.1765 | 0.002811 |  | 0.2647 | PASS |
| biomd0000000295 | 5 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000296 | 7 | PASS | 0.0955 | 0.0009585 |  | 0.08418 | PASS |
| biomd0000000297 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000298 | 10 | PASS | 0.1145 | 0.0009261 |  | 0.07413 | PASS |
| biomd0000000299 | 3 | PASS | 0.04394 | 0.001129 |  | 0.03439 | PASS |
| biomd0000000300 | 16 | PASS | 0.2319 | 0.001246 |  | 0.2081 | PASS |
| biomd0000000301 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000302 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000303 | 42 | PASS | 0.2239 | 0.00119 |  | 0.2208 | PASS |
| biomd0000000304 | 5 | PASS | 0.1332 | 0.0005435 |  | 0.1326 | PASS |
| biomd0000000305 | 9 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000306 | 5 | PASS | 0.0698 | 0.0006165 |  | 0.1116 | PASS |
| biomd0000000307 | 5 | PASS | 0.07731 | 0.0006159 |  | 0.1155 | PASS |
| biomd0000000308 | 6 | PASS | 0.07269 | 0.0008158 |  | 0.05363 | PASS |
| biomd0000000309 | 4 | PASS | 0.06953 | 0.0009881 |  | 0.09953 | PASS |
| biomd0000000310 | 4 | PASS | 0.0761 | 0.000619 |  | 0.09904 | PASS |
| biomd0000000311 | 4 | PASS | 0.0695 | 0.0005978 |  | 0.09764 | PASS |
| biomd0000000312 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000313 | 16 | PASS | 0.09846 | 0.001702 |  | 0.09189 | PASS |
| biomd0000000314 | 12 | PASS | 0.0584 | 0.001401 |  | 0.05048 | PASS |
| biomd0000000315 | 20 | PASS | 0.1621 | 0.002171 |  | 0.07198 | PASS |
| biomd0000000316 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000317 | 4 | PASS | 1.014 | 0.004299 |  | 0.05407 | PASS |
| biomd0000000318 | 7 | PASS | 0.1213 | 0.002646 |  | 0.09721 | PASS |
| biomd0000000319 | 3 | PASS | 0.06248 | 0.0007804 |  | 0.04332 | PASS |
| biomd0000000320 | 9 | PASS | 0.1138 | 0.001231 |  | 0.1541 | PASS |
| biomd0000000321 | 3 | PASS | 0.08137 | 0.001264 |  | 0.1362 | PASS |
| biomd0000000322 | 4 | PASS | 0.04717 | 0.001054 |  | 0.03926 | PASS |
| biomd0000000323 | 3 | PASS | 0.07258 | 0.001366 |  | 0.05498 | PASS |
| biomd0000000324 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000325 | 6 | PASS | 0.05324 | 0.0008167 |  | 0.04291 | PASS |
| biomd0000000326 | 71 | PASS | 1.496 | 0.005306 |  | 0.4876 | PASS |
| biomd0000000327 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000328 | 18 | PASS | 0.1938 | 0.001089 |  | 0.2196 | PASS |
| biomd0000000329 | 3 | PASS | 0.07415 | 0.00273 |  | 0.0999 | PASS |
| biomd0000000330 | 5 | PASS | 0.07967 | 0.001272 |  | 0.06529 | PASS |
| biomd0000000331 | 7 | PASS | 0.08819 | 0.003458 |  | 0.1246 | PASS |
| biomd0000000332 | 78 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000333 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000334 | 74 | PASS | 0.2918 | 0.003164 |  | 0.8708 | PASS |
| biomd0000000335 | 34 | PASS | 0.09372 | 0.00115 |  | 0.07876 | PASS |
| biomd0000000336 | 18 | PASS | 1.064 | 0.00358 |  | 0.05782 | PASS |
| biomd0000000337 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000338 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000339 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000340 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000341 | 3 | PASS | 0.03967 | 0.0008343 |  | 0.02899 | PASS |
| biomd0000000342 | 21 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000343 | 26 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000344 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000345 | 13 | PASS | 0.1802 | 0.001086 |  | 0.2952 | PASS |
| biomd0000000346 | 2 | PASS | 0.03187 | 0.001163 |  | 0.02611 | PASS |
| biomd0000000347 | 26 | PASS | 0.2182 | 0.001542 |  | 0.2044 | PASS |
| biomd0000000348 | 7 | PASS | 0.3168 | 0.0007108 |  | 0.41 | PASS |
| biomd0000000349 | 7 | PASS | 0.2651 | 0.0007154 |  | 0.3362 | PASS |
| biomd0000000350 | 14 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000351 | 6 | PASS | 1.064 | 0.001465 |  | 0.0937 | PASS |
| biomd0000000352 | 6 | PASS | 1.075 | 0.0008821 |  | 0.1108 | PASS |
| biomd0000000353 | 28 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000354 | 6 | PASS | 0.09018 | 0.001485 |  | 0.1307 | PASS |
| biomd0000000355 | 9 | PASS | 0.1012 | 0.001098 |  | 0.1202 | PASS |
| biomd0000000356 | 32 | PASS | 1.728 | 0.001388 |  | 0.3385 | PASS |
| biomd0000000357 | 9 | PASS | 0.05214 | 0.001116 |  | 0.03029 | PASS |
| biomd0000000358 | 12 | PASS | 0.07794 | 0.003825 |  | 0.1031 | PASS |
| biomd0000000359 | 9 | PASS | 0.05247 | 0.001754 |  | 0.03581 | PASS |
| biomd0000000360 | 9 | PASS | 0.05868 | 0.001752 |  | 0.03629 | PASS |
| biomd0000000361 | 8 | PASS | 0.0455 | 0.001666 |  | 0.02946 | PASS |
| biomd0000000362 | 34 | PASS | 0.1513 | 0.001406 |  | 0.07815 | PASS |
| biomd0000000363 | 4 | PASS | 0.03715 | 0.0007132 |  | 0.02072 | PASS |
| biomd0000000364 | 14 | PASS | 0.0694 | 0.001298 |  | 0.04147 | PASS |
| biomd0000000365 | 30 | PASS | 0.1384 | 0.001928 |  | 0.06416 | PASS |
| biomd0000000366 | 12 | PASS | 0.07371 | 0.00129 |  | 0.06867 | PASS |
| biomd0000000367 | 3 | PASS | 0.02954 | 0.0008629 |  | 0.03126 | PASS |
| biomd0000000368 | 8 | PASS | 0.05649 | 0.001019 |  | 0.04768 | PASS |
| biomd0000000369 | 7 | PASS | 0.04697 | 0.001521 |  | 0.05332 | PASS |
| biomd0000000370 | 32 | PASS | 0.2488 | 0.003334 |  | 0.385 | PASS |
| biomd0000000371 | 3 | PASS | 0.06617 | 0.000778 |  | 0.04854 | PASS |
| biomd0000000372 | 6 | PASS | 1.228 | 0.0008121 |  | 0.06502 | PASS |
| biomd0000000373 | 7 | DIFF: unattributed (no check decided) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000374 | 5 | DIFF: both wrong (tight tolerance) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000375 | 5 | DIFF: unattributed (no check decided) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000376 | 11 | DIFF: unattributed (no check decided) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000377 | 4 | PASS | 0.06563 | 0.02557 |  | 0.4242 | PASS |
| biomd0000000378 | 6 | PASS | 0.1276 | 0.02285 |  | 0.8969 | PASS |
| biomd0000000379 | 12 | PASS | 1.774 | 0.0009002 |  | 0.1237 | PASS |
| biomd0000000380 | 16 | PASS | 0.7821 | 0.0007616 |  | 0.1371 | PASS |
| biomd0000000381 | 5 | PASS | 0.06147 | 0.001684 |  | 0.05889 | PASS |
| biomd0000000382 | 6 | PASS | 1.163 | 0.000829 |  | 0.05247 | PASS |
| biomd0000000383 | 6 | PASS | 1.158 | 0.001745 |  | 0.09451 | PASS |
| biomd0000000384 | 6 | PASS | 1.25 | 0.001654 |  | 0.1105 | PASS |
| biomd0000000385 | 6 | PASS | 1.198 | 0.03642 |  | 19.62 | PASS |
| biomd0000000386 | 6 | PASS | 3.207 | 0.01136 |  | 2.033 | PASS |
| biomd0000000387 | 7 | PASS | 1.641 | 0.00354 |  | 0.3439 | PASS |
| biomd0000000388 | 8 | PASS | 0.08981 | 0.00164 |  | 0.09905 | PASS |
| biomd0000000389 | 22 | PASS | 0.06425 | 0.001811 |  | 0.06778 | PASS |
| biomd0000000390 | 11 | PASS | 0.1446 | 0.001146 |  | 0.1464 | PASS |
| biomd0000000391 | 22 | PASS | 0.3796 | 0.00718 |  | 0.8857 | PASS |
| biomd0000000392 | 53 | PASS | 0.6443 | 0.007283 |  | 2.39 | PASS |
| biomd0000000393 | 58 | PASS | 1.767 | 0.01104 |  | 2.406 | PASS |
| biomd0000000394 | 23 | PASS | 0.1726 | 0.001318 |  | 0.1297 | PASS |
| biomd0000000395 | 23 | PASS | 0.1312 | 0.001742 |  | 0.06851 | PASS |
| biomd0000000396 | 36 | PASS | 0.2191 | 0.001381 |  | 0.2842 | PASS |
| biomd0000000397 | 50 | PASS | 0.2416 | 0.001826 |  | 0.1044 | PASS |
| biomd0000000398 | 27 | PASS | 0.1752 | 0.001251 |  | 0.1425 | PASS |
| biomd0000000399 | 100 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000400 | 13 | PASS | 1.436 | 0.001751 |  | 0.1367 | PASS |
| biomd0000000401 | 3 | PASS | 1.204 | 0.002304 |  | 0.07779 | PASS |
| biomd0000000402 | 4 | PASS | 1.373 | 0.002676 |  | 0.1429 | PASS |
| biomd0000000403 | 4 | PASS | 1.395 | 0.002883 |  | 0.1513 | PASS |
| biomd0000000404 | 29 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000405 | 6 | PASS | 0.05375 | 0.002426 |  | 0.03708 | PASS |
| biomd0000000406 | 49 | PASS | 0.323 | 0.002624 |  | 1.023 | PASS |
| biomd0000000407 | 47 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000408 | 10 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000409 | 24 | PASS | 0.17 | 0.001793 |  | 0.2368 | PASS |
| biomd0000000410 | 53 | PASS | 0.3649 | 0.001297 |  | 0.257 | PASS |
| biomd0000000411 | 10 | PASS | 1.378 | 0.003093 |  | 0.6254 | PASS |
| biomd0000000412 | 79 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000413 | 5 | PASS | 0.04964 | 0.0009054 |  | 0.03082 | PASS |
| biomd0000000414 | 1 | PASS | 0.03808 | 0.0006787 |  | 0.02411 | PASS |
| biomd0000000415 | 10 | PASS | 0.07408 | 0.0006589 |  | 0.09943 | PASS |
| biomd0000000416 | 32 | PASS | 0.2568 | 0.005083 |  | 0.7389 | PASS |
| biomd0000000417 | 1 | PASS | 0.06666 | 0.0007337 |  | 0.09027 | PASS |
| biomd0000000418 | 1 | PASS | 0.08631 | 0.0005167 |  | 0.06388 | PASS |
| biomd0000000419 | 3 | PASS | 0.08887 | 0.0005263 |  | 0.1198 | PASS |
| biomd0000000420 | 2 | PASS | 0.1271 | 0.0005154 |  | 0.08316 | PASS |
| biomd0000000421 | 2 | PASS | 0.1403 | 0.0005131 |  | 0.08998 | PASS |
| biomd0000000422 | 37 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000423 | 9 | PASS | 0.07965 | 0.001773 |  | 0.07264 | PASS |
| biomd0000000424 | 55 | EXCEPTION (bngsim: ModelError: Model contains fast="true" reaction(s) [reaction:R1, reaction:R2, reaction:R3, reaction:R4, reaction:R5, rea) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000425 | 1 | PASS | 0.04317 | 0.0008345 |  | 0.02801 | PASS |
| biomd0000000426 | 34 | PASS | 0.5037 | 0.004198 |  | 1.698 | PASS |
| biomd0000000427 | 21 | PASS | 0.2113 | 0.002841 |  | 0.3233 | PASS |
| biomd0000000428 | 31 | PASS | 0.1711 | 0.005058 |  | 1.199 | PASS |
| biomd0000000429 | 15 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000430 | 27 | PASS | 0.0843 | 0.00163 |  | 0.06292 | PASS |
| biomd0000000431 | 27 | PASS | 0.126 | 0.001596 |  | 0.06001 | PASS |
| biomd0000000432 | 11 | PASS | 0.2352 | 0.0007958 |  | 0.1668 | PASS |
| biomd0000000433 | 11 | PASS | 0.1666 | 0.0007915 |  | 0.1673 | PASS |
| biomd0000000434 | 34 | PASS | 0.186 | 0.001504 |  | 0.161 | PASS |
| biomd0000000435 | 4 | PASS | 0.08947 | 0.00134 |  | 0.06543 | PASS |
| biomd0000000436 | 13 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000437 | 61 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000438 | 10 | PASS | 0.07555 | 0.001457 |  | 0.08717 | PASS |
| biomd0000000439 | 20 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000440 | 11 | PASS | 0.162 | 0.0007294 |  | 0.122 | PASS |
| biomd0000000441 | 11 | PASS | 0.1313 | 0.0007589 |  | 0.121 | PASS |
| biomd0000000442 | 13 | PASS | 0.1873 | 0.0007871 |  | 0.1498 | PASS |
| biomd0000000443 | 19 | PASS | 0.1918 | 0.001241 |  | 0.1911 | PASS |
| biomd0000000444 | 18 | PASS | 0.1546 | 0.001194 |  | 0.187 | PASS |
| biomd0000000445 | 32 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000446 | 27 | PASS | 1.592 | 0.005744 |  | 0.5178 | PASS |
| biomd0000000447 | 13 | PASS | 0.1003 | 0.0009342 |  | 0.05556 | PASS |
| biomd0000000448 | 27 | PASS | 0.1737 | 0.002577 |  | 0.1087 | PASS |
| biomd0000000449 | 27 | PASS | 0.1732 | 0.002972 |  | 0.1103 | PASS |
| biomd0000000450 | 53 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000451 | 94 | PASS | 0.4202 | 0.006758 |  | 1.527 | PASS |
| biomd0000000452 | 109 | PASS | 0.2196 | 0.003775 |  | 0.3605 | PASS |
| biomd0000000453 | 109 | PASS | 0.217 | 0.003692 |  | 0.377 | PASS |
| biomd0000000454 | 8 | PASS | 0.07824 | 0.0006525 |  | 0.0644 | PASS |
| biomd0000000455 | 9 | PASS | 0.07242 | 0.0006816 |  | 0.07234 | PASS |
| biomd0000000456 | 11 | PASS | 0.09313 | 0.0006551 |  | 0.07333 | PASS |
| biomd0000000457 | 166 | REFERENCE_FAILED: bng3 refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000458 | 7 | PASS | 0.06975 | 0.001307 |  | 0.05454 | PASS |
| biomd0000000459 | 4 | PASS | 0.04569 | 0.00102 |  | 0.0337 | PASS |
| biomd0000000460 | 4 | PASS | 0.04571 | 0.00108 |  | 0.03563 | PASS |
| biomd0000000461 | 4 | PASS | 0.04974 | 0.001343 |  | 0.04124 | PASS |
| biomd0000000462 | 6 | PASS | 0.06388 | 0.0006659 |  | 0.04861 | PASS |
| biomd0000000463 | 39 | PASS | 0.2688 | 0.008716 |  | 0.9594 | PASS |
| biomd0000000464 | 14 | PASS | 0.1218 | 0.001072 |  | 0.1083 | PASS |
| biomd0000000465 | 16 | PASS | 0.1264 | 0.001118 |  | 0.08481 | PASS |
| biomd0000000466 | 34 | PASS | 0.2381 | 0.005474 |  | 0.3244 | PASS |
| biomd0000000467 | 20 | PASS | 0.09274 | 0.0009613 |  | 0.07197 | PASS |
| biomd0000000468 | 79 | PASS | 0.368 | 0.02386 |  | 2.019 | PASS |
| biomd0000000469 | 786 | PASS | 16.64 | 0.08142 |  | 23.34 | PASS |
| biomd0000000470 | 786 | PASS | 11.43 | 0.05827 |  | 24.51 | PASS |
| biomd0000000471 | 657 | PASS | 12.16 | 0.05808 |  | 18.61 | PASS |
| biomd0000000472 | 657 | PASS | 8.833 | 0.04281 |  | 19.45 | PASS |
| biomd0000000473 | 713 | PASS | 9.219 | 0.04651 |  | 19.84 | PASS |
| biomd0000000474 | 133 | DIFF: bng3 wrong (third engine roadrunner) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000475 | 23 | PASS | 0.1221 | 0.003329 |  | 0.06539 | PASS |
| biomd0000000476 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000477 | 43 | PASS | 0.185 | 0.002298 |  | 0.3012 | PASS |
| biomd0000000478 | 33 | PASS | 0.1504 | 0.00317 |  | 0.09374 | PASS |
| biomd0000000479 | 28 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000480 | 41 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000481 | 42 | PASS | 1.333 | 0.004578 |  | 0.4591 | PASS |
| biomd0000000482 | 23 | PASS | 0.1104 | 0.002027 |  | 0.2078 | PASS |
| biomd0000000483 | 8 | PASS | 0.05265 | 0.0005991 |  | 0.05276 | PASS |
| biomd0000000484 | 2 | PASS | 0.03323 | 0.0006909 |  | 0.02326 | PASS |
| biomd0000000485 | 2 | PASS | 0.0491 | 0.0009207 |  | 0.0436 | PASS |
| biomd0000000486 | 2 | PASS | 0.03006 | 0.0005722 |  | 0.0187 | PASS |
| biomd0000000487 | 6 | PASS | 0.04554 | 0.0005934 |  | 0.02459 | PASS |
| biomd0000000488 | 69 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000489 | 53 | PASS | 0.2458 | 0.0009791 |  | 0.1449 | PASS |
| biomd0000000490 | 33 | EXCEPTION (bngsim: ModelError: Model contains fast="true" reaction(s) [reaction:v1, reaction:v2, reaction:v3, reaction:v4, reaction:v5, rea) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000491 | 57 | PASS | 0.3136 | 0.001652 |  | 0.1585 | PASS |
| biomd0000000492 | 52 | PASS | 0.2757 | 0.001711 |  | 0.1649 | PASS |
| biomd0000000493 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000494 | 80 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000495 | 11 | PASS | 0.1281 | 0.0005829 |  | 0.09905 | PASS |
| biomd0000000496 | 295 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000497 | 295 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000499 | 26 | PASS | 0.223 | 0.001826 |  | 0.2024 | PASS |
| biomd0000000502 | 21 | PASS | 1.362 | 0.00213 |  | 0.2575 | PASS |
| biomd0000000503 | 76 | PASS | 0.3891 | 0.00558 |  | 2.185 | PASS |
| biomd0000000504 | 75 | PASS | 0.331 | 0.001216 |  | 0.171 | PASS |
| biomd0000000505 | 54 | PASS | 3.085 | 0.0174 |  | 11.44 | PASS |
| biomd0000000506 | 54 | PASS | 3.154 | 0.0168 |  | 11.07 | PASS |
| biomd0000000507 | 3 | PASS | 0.06227 | 0.001264 |  | 0.03962 | PASS |
| biomd0000000508 | 16 | PASS | 1.299 | 0.002506 |  | 0.1328 | PASS |
| biomd0000000509 | 16 | PASS | 1.314 | 0.003062 |  | 0.153 | PASS |
| biomd0000000510 | 47 | PASS | 0.3849 | 0.007596 |  | 2.59 | PASS |
| biomd0000000511 | 46 | PASS | 0.3658 | 0.007987 |  | 2.788 | PASS |
| biomd0000000512 | 39 | EXCEPTION (bngsim: ModelError: Model contains fast="true" reaction(s) [reaction:vA_degr_b, reaction:vO_degr_b, reaction:vP_degr_b, reaction) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000513 | 31 | PASS | 0.1826 | 0.004959 |  | 1.246 | PASS |
| biomd0000000514 | 46 | PASS | 0.4132 | 0.008087 |  | 2.717 | PASS |
| biomd0000000515 | 51 | PASS | 0.4917 | 0.00803 |  | 3.077 | PASS |
| biomd0000000516 | 50 | PASS | 0.3947 | 0.007918 |  | 3.033 | PASS |
| biomd0000000517 | 4 | PASS | 0.1052 | 0.0008749 |  | 0.118 | PASS |
| biomd0000000518 | 4 | PASS | 0.1053 | 0.000459 |  | 0.07622 | PASS |
| biomd0000000519 | 3 | PASS | 0.0765 | 0.0005975 |  | 0.07021 | PASS |
| biomd0000000520 | 3 | PASS | 0.06138 | 0.0006375 |  | 0.03437 | PASS |
| biomd0000000521 | 4 | PASS | 0.05052 | 0.0008474 |  | 0.03347 | PASS |
| biomd0000000522 | 16 | PASS | 0.1017 | 0.00144 |  | 0.09796 | PASS |
| biomd0000000523 | 18 | PASS | 0.1095 | 0.001127 |  | 0.113 | PASS |
| biomd0000000524 | 18 | PASS | 0.09918 | 0.0007112 |  | 0.07366 | PASS |
| biomd0000000525 | 18 | PASS | 0.1208 | 0.001131 |  | 0.1319 | PASS |
| biomd0000000526 | 18 | PASS | 0.1332 | 0.001013 |  | 0.1299 | PASS |
| biomd0000000527 | 1 | PASS | 1.133 | 0.002896 |  | 0.03478 | PASS |
| biomd0000000528 | 13 | PASS | 1.061 | 0.0008165 |  | 0.2036 | PASS |
| biomd0000000529 | 13 | PASS | 1.073 | 0.001061 |  | 0.3346 | PASS |
| biomd0000000530 | 10 | PASS | 0.09027 | 0.001172 |  | 0.04944 | PASS |
| biomd0000000533 | 11 | PASS | 0.04837 | 0.001772 |  | 0.05761 | PASS |
| biomd0000000534 | 41 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000535 | 42 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000536 | 39 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000537 | 44 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000538 | 3 | PASS | 0.03802 | 0.0009715 |  | 0.02519 | PASS |
| biomd0000000539 | 6 | PASS | 0.07177 | 0.0109 |  | 0.1015 | PASS |
| biomd0000000540 | 22 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000541 | 37 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000542 | 45 | PASS | 0.222 | 0.005141 |  | 1.145 | PASS |
| biomd0000000543 | 111 | PASS | 0.3683 | 0.003037 |  | 0.3027 | PASS |
| biomd0000000544 | 108 | PASS | 0.3536 | 0.002945 |  | 0.2926 | PASS |
| biomd0000000545 | 14 | PASS | 0.08937 | 0.002818 |  | 0.08862 | PASS |
| biomd0000000546 | 3 | PASS | 0.1229 | 0.001575 |  | 0.01604 | PASS |
| biomd0000000547 | 12 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000548 | 3 | PASS | 0.0389 | 0.004333 |  | 0.04959 | PASS |
| biomd0000000549 | 2 | PASS | 0.05036 | 0.0008395 |  | 0.03157 | PASS |
| biomd0000000550 | 2 | PASS | 0.04089 | 0.0006165 |  | 0.02576 | PASS |
| biomd0000000551 | 2 | PASS | 1.251 | 0.00297 |  | 0.04653 | PASS |
| biomd0000000552 | 3 | PASS | 0.05258 | 0.001123 |  | 0.03176 | PASS |
| biomd0000000553 | 3 | PASS | 0.05232 | 0.001115 |  | 0.03178 | PASS |
| biomd0000000554 | 51 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000556 | 6 | PASS | 0.1481 | 0.001226 |  | 0.03767 | PASS |
| biomd0000000557 | 25 | PASS | 1.093 | 0.003427 |  | 0.3153 | PASS |
| biomd0000000558 | 2 | PASS | 1.019 | 0.003713 |  | 0.06323 | PASS |
| biomd0000000559 | 90 | PASS | 0.1971 | 0.003902 |  | 0.119 | PASS |
| biomd0000000560 | 65 | PASS | 0.2437 | 0.001699 |  | 0.1853 | PASS |
| biomd0000000563 | 10 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000564 | 19 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000565 | 26 | PASS | 0.2607 | 0.005448 |  | 1.123 | PASS |
| biomd0000000566 | 2 | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000567 | 2 | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000568 | 39 | PASS | 1.103 | 0.02061 |  | 4.581 | PASS |
| biomd0000000569 | 21 | PASS | 0.2988 | 0.001315 |  | 0.3037 | PASS |
| biomd0000000570 | 20 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000571 | 76 | DIFF: bng3 wrong (third engine roadrunner, third engine copasi) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000572 | 26 | PASS | 0.2157 | 0.01702 |  | 4.21 | PASS |
| biomd0000000573 | 2 | PASS | 0.05673 | 0.002091 |  | 0.017 | PASS |
| biomd0000000575 | 76 | PASS | 0.2741 | 0.003403 |  | 1.171 | PASS |
| biomd0000000576 | 42 | PASS | 0.2825 | 0.002576 |  | 0.1916 | PASS |
| biomd0000000577 | 32 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000578 | 76 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000579 | 240 | PASS | 0.617 | 0.0195 |  | 6.318 | PASS |
| biomd0000000580 | 39 | PASS | 1.009 | 0.003827 |  | 0.1999 | PASS |
| biomd0000000581 | 28 | PASS | 0.1421 | 0.002208 |  | 0.08556 | PASS |
| biomd0000000582 | 40 | PASS | 1.298 | 0.004772 |  | 0.3487 | PASS |
| biomd0000000583 | 23 | PASS | 0.1391 | 0.003559 |  | 0.2589 | PASS |
| biomd0000000584 | 35 | PASS | 0.0762 | 0.002362 |  | 0.1293 | PASS |
| biomd0000000585 | 23 | PASS | 0.09379 | 0.002011 |  | 0.1045 | PASS |
| biomd0000000586 | 10 | PASS | 1.129 | 0.0009494 |  | 0.1133 | PASS |
| biomd0000000587 | 10 | PASS | 1.139 | 0.0009247 |  | 0.1135 | PASS |
| biomd0000000588 | 76 | EXCEPTION (bngsim: ModelError: Model contains fast="true" reaction(s) [reaction:R1, reaction:R3, reaction:R4, reaction:R5, reaction:R6, rea) |  |  |  |  | withheld: correctness EXCEPTION |
| biomd0000000589 | 13 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000590 | 9 | PASS | 0.1287 | 0.001346 |  | 0.1574 | PASS |
| biomd0000000591 | 13 | PASS | 0.1083 | 0.001413 |  | 0.1219 | PASS |
| biomd0000000594 | 33 | PASS | 0.3437 | 0.001812 |  | 0.7276 | PASS |
| biomd0000000595 | 218 | PASS | 2.487 | 0.031 |  | 8.359 | PASS |
| biomd0000000596 | 15 | PASS | 0.3705 | 0.001135 |  | 0.05368 | PASS |
| biomd0000000597 | 28 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000598 | 28 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000599 | 30 | PASS | 0.2397 | 0.001901 |  | 0.2305 | PASS |
| biomd0000000600 | 18 | PASS | 0.1714 | 0.001254 |  | 0.1204 | PASS |
| biomd0000000602 | 56 | PASS | 0.3662 | 0.0007506 |  | 0.5948 | PASS |
| biomd0000000603 | 29 | PASS | 2.306 | 0.01515 |  | 2.564 | PASS |
| biomd0000000604 | 29 | PASS | 2.672 | 0.01307 |  | 2.563 | PASS |
| biomd0000000605 | 29 | PASS | 1.701 | 0.0141 |  | 2.289 | PASS |
| biomd0000000606 | 29 | PASS | 1.614 | 0.01069 |  | 2.021 | PASS |
| biomd0000000607 | 29 | PASS | 1.615 | 0.01282 |  | 2.309 | PASS |
| biomd0000000608 | 52 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000609 | 5 | PASS | 0.05038 | 0.001618 |  | 0.03295 | PASS |
| biomd0000000610 | 29 | PASS | 1.642 | 0.004301 |  | 1.234 | PASS |
| biomd0000000611 | 66 | PASS | 0.2496 | 0.002088 |  | 0.1555 | PASS |
| biomd0000000612 | 37 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000613 | 31 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000614 | 1 | PASS | 0.02951 | 0.0005933 |  | 0.02787 | PASS |
| biomd0000000615 | 4 | PASS | 1.125 | 0.0004655 |  | 0.0642 | PASS |
| biomd0000000616 | 4 | PASS | 1.256 | 0.002687 |  | 0.07401 | PASS |
| biomd0000000617 | 1 | PASS | 0.1173 | 0.0004394 |  | 0.1309 | PASS |
| biomd0000000618 | 52 | PASS | 0.2186 | 0.005444 |  | 0.5035 | PASS |
| biomd0000000620 | 35 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000621 | 35 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000622 | 11 | PASS | 0.1186 | 0.001858 |  | 0.1244 | PASS |
| biomd0000000623 | 31 | PASS | 0.2075 | 0.002832 |  | 0.3145 | PASS |
| biomd0000000624 | 7 | PASS | 0.05916 | 0.0008106 |  | 0.04504 | PASS |
| biomd0000000625 | 19 | PASS | 0.1784 | 0.001194 |  | 0.115 | PASS |
| biomd0000000626 | 6 | PASS | 0.07474 | 0.00114 |  | 0.07683 | PASS |
| biomd0000000627 | 65 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000628 | 135 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000629 | 5 | PASS | 0.03902 | 0.0007676 |  | 0.02191 | PASS |
| biomd0000000630 | 6 | PASS | 0.06664 | 0.0007664 |  | 0.0506 | PASS |
| biomd0000000631 | 12 | PASS | 0.163 | 0.0009973 |  | 0.09159 | PASS |
| biomd0000000632 | 9 | PASS | 0.1599 | 0.002066 |  | 0.1079 | PASS |
| biomd0000000634 | 69 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000635 | 80 | PASS | 0.2305 | 0.001725 |  | 0.4578 | PASS |
| biomd0000000636 | 78 | PASS | 1.092 | 0.00333 |  | 0.5106 | PASS |
| biomd0000000639 | 17 | PASS | 0.08804 | 0.000932 |  | 0.079 | PASS |
| biomd0000000640 | 45 | PASS | 1.235 | 0.003393 |  | 0.2669 | PASS |
| biomd0000000641 | 12 | PASS | 0.0746 | 0.001723 |  | 0.05732 | PASS |
| biomd0000000642 | 4 | PASS | 0.05246 | 0.0009865 |  | 0.03892 | PASS |
| biomd0000000644 | 6 | PASS | 0.1059 | 0.001365 |  | 0.06858 | PASS |
| biomd0000000646 | 18 | PASS | 0.1945 | 0.00206 |  | 0.1501 | PASS |
| biomd0000000647 | 11 | PASS | 0.06585 | 0.00125 |  | 0.009773 | PASS |
| biomd0000000648 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000650 | 3 | PASS | 0.0626 | 0.004862 |  | 0.06338 | PASS |
| biomd0000000651 | 29 | PASS | 0.1059 | 0.003951 |  | 0.2918 | PASS |
| biomd0000000652 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000653 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000654 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000655 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000656 | 54 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000657 | 3 | PASS | 0.07716 | 0.01398 |  | 0.178 | PASS |
| biomd0000000658 | 16 | PASS | 1.328 | 0.003301 |  | 0.1508 | PASS |
| biomd0000000659 | 7 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000660 | 20 | PASS | 1.233 | 0.007362 |  | 0.3013 | PASS |
| biomd0000000661 | 7 | PASS | 0.1255 | 0.003802 |  | 0.1213 | PASS |
| biomd0000000662 | 5 | PASS | 1.032 | 0.001333 |  | 0.0421 | PASS |
| biomd0000000663 | 3 | PASS | 0.07858 | 0.001171 |  | 0.02517 | PASS |
| biomd0000000664 | 8 | PASS | 1.088 | 0.003331 |  | 0.05642 | PASS |
| biomd0000000665 | 8 | PASS | 1.229 | 0.002538 |  | 0.09919 | PASS |
| biomd0000000666 | 48 | PASS | 0.2977 | 0.01381 |  | 1.596 | PASS |
| biomd0000000667 | 103 | PASS | 0.3025 | 0.02802 |  | 0.2684 | PASS |
| biomd0000000668 | 14 | PASS | 0.1175 | 0.001699 |  | 0.0891 | PASS |
| biomd0000000669 | 7 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000670 | 3 | PASS | 0.05285 | 0.001125 |  | 0.02341 | PASS |
| biomd0000000671 | 7 | PASS | 1.028 | 0.0009198 |  | 0.04292 | PASS |
| biomd0000000672 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000674 | 53 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000675 | 21 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000676 | 15 | PASS | 0.1054 | 0.001432 |  | 0.03474 | PASS |
| biomd0000000677 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000678 | 4 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000679 | 4 | PASS | 0.09069 | 0.001093 |  | 0.02166 | PASS |
| biomd0000000680 | 4 | PASS | 0.05821 | 0.001063 |  | 0.01613 | PASS |
| biomd0000000681 | 4 | PASS | 0.06662 | 0.002586 |  | 0.03469 | PASS |
| biomd0000000682 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000683 | 4 | PASS | 1.041 | 0.004984 |  | 0.06907 | PASS |
| biomd0000000684 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000685 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000686 |  | BAD_TEST |  |  |  |  | withheld: correctness BAD_TEST |
| biomd0000000687 | 15 | PASS | 0.9097 | 0.003212 |  | 0.0855 | PASS |
| biomd0000000688 | 16 | PASS | 1.081 | 0.003014 |  | 0.09749 | PASS |
| biomd0000000689 | 17 | PASS | 0.09519 | 0.001373 |  | 0.08654 | PASS |
| biomd0000000690 | 17 | PASS | 0.0924 | 0.001292 |  | 0.06264 | PASS |
| biomd0000000691 | 19 | REFERENCE_FAILED (bng3: RuntimeError: CVODE failed with flag -1 after reaching the internal step budget) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000692 | 8 | PASS | 0.08586 | 0.001243 |  | 0.07547 | PASS |
| biomd0000000693 | 27 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000695 | 12 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000696 | 9 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000697 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000698 | 7 | PASS | 1.108 | 0.003587 |  | 0.155 | PASS |
| biomd0000000699 | 36 | PASS | 0.3131 | 0.004504 |  | 0.3198 | PASS |
| biomd0000000700 | 30 | PASS | 1.288 | 0.008741 |  | 0.4767 | PASS |
| biomd0000000701 | 36 | PASS | 0.3172 | 0.00453 |  | 0.3242 | PASS |
| biomd0000000702 | 36 | PASS | 0.2802 | 0.004917 |  | 0.394 | PASS |
| biomd0000000703 | 11 | PASS | 0.3248 | 0.001911 |  | 0.4908 | PASS |
| biomd0000000704 | 17 | PASS | 0.1839 | 0.003337 |  | 0.1791 | PASS |
| biomd0000000705 | 43 | PASS | 0.3209 | 0.002834 |  | 0.5869 | PASS |
| biomd0000000706 | 57 | PASS | 0.635 | 0.007046 |  | 1.55 | PASS |
| biomd0000000707 | 5 | PASS | 0.07134 | 0.005381 |  | 0.07942 | PASS |
| biomd0000000708 | 5 | PASS | 0.07394 | 0.0008833 |  | 0.04384 | PASS |
| biomd0000000709 | 5 | PASS | 0.07557 | 0.001395 |  | 0.05052 | PASS |
| biomd0000000710 | 7 | PASS | 0.08356 | 0.002045 |  | 0.04777 | PASS |
| biomd0000000711 | 11 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000712 | 4 | PASS | 1.159 | 0.001866 |  | 0.02116 | PASS |
| biomd0000000713 | 3 | PASS | 0.07788 | 0.001253 |  | 0.02284 | PASS |
| biomd0000000714 | 4 | PASS | 0.1467 | 0.001386 |  | 0.04741 | PASS |
| biomd0000000715 | 5 | PASS | 0.07966 | 0.001337 |  | 0.02194 | PASS |
| biomd0000000716 | 4 | PASS | 0.1073 | 0.002418 |  | 0.1363 | PASS |
| biomd0000000717 | 4 | PASS | 0.08383 | 0.0009029 |  | 0.09778 | PASS |
| biomd0000000718 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000719 | 7 | PASS | 0.1184 | 0.002778 |  | 0.1189 | PASS |
| biomd0000000720 | 9 | PASS | 0.1557 | 0.007099 |  | 0.4214 | PASS |
| biomd0000000721 | 5 | PASS | 0.1008 | 0.001682 |  | 0.05523 | PASS |
| biomd0000000722 | 5 | PASS | 1.097 | 0.003105 |  | 0.05985 | PASS |
| biomd0000000723 | 25 | PASS | 0.3779 | 0.02204 |  | 4.421 | PASS |
| biomd0000000724 | 39 | PASS | 0.2683 | 0.002322 |  | 0.1217 | PASS |
| biomd0000000725 | 51 | PASS | 0.2552 | 0.003509 |  | 1.182 | PASS |
| biomd0000000726 | 8 | PASS | 0.112 | 0.001363 |  | 0.0433 | PASS |
| biomd0000000727 | 30 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000728 | 2 | PASS | 0.03397 | 0.05336 |  | 0.5118 | PASS |
| biomd0000000729 | 3 | PASS | 0.08522 | 0.004839 |  | 0.1305 | PASS |
| biomd0000000730 | 45 | PASS | 0.3994 | 0.003241 |  | 1.208 | PASS |
| biomd0000000731 | 18 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000732 | 5 | PASS | 0.07348 | 0.003976 |  | 0.07592 | PASS |
| biomd0000000733 | 3 | PASS | 1.028 | 0.001598 |  | 0.02976 | PASS |
| biomd0000000734 | 23 | PASS | 0.3314 | 0.004619 |  | 0.3069 | PASS |
| biomd0000000735 | 23 | PASS | 0.321 | 0.00411 |  | 0.4777 | PASS |
| biomd0000000736 | 12 | DIFF: bng3 wrong (third engine roadrunner, third engine copasi) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000737 | 12 | PASS | 0.2188 | 0.00129 |  | 0.1092 | PASS |
| biomd0000000738 | 12 | PASS | 0.1823 | 0.001028 |  | 0.1001 | PASS |
| biomd0000000739 | 24 | PASS | 0.1529 | 0.002217 |  | 0.02389 | PASS |
| biomd0000000740 | 43 | PASS | 0.3208 | 0.001977 |  | 0.2304 | PASS |
| biomd0000000741 | 4 | PASS | 0.1006 | 0.0009458 |  | 0.06256 | PASS |
| biomd0000000742 | 2 | PASS | 0.0638 | 0.0007921 |  | 0.03545 | PASS |
| biomd0000000743 | 4 | PASS | 0.1589 | 0.0009138 |  | 0.07837 | PASS |
| biomd0000000744 | 5 | PASS | 0.113 | 0.000928 |  | 0.07832 | PASS |
| biomd0000000745 | 5 | PASS | 0.1124 | 0.0006154 |  | 0.0199 | PASS |
| biomd0000000746 | 3 | PASS | 0.08038 | 0.003127 |  | 0.05537 | PASS |
| biomd0000000747 | 33 | PASS | 0.1116 | 0.004551 |  | 0.1381 | PASS |
| biomd0000000748 | 4 | PASS | 0.09557 | 0.001604 |  | 0.04744 | PASS |
| biomd0000000749 | 4 | PASS | 1.17 | 0.001014 |  | 0.02324 | PASS |
| biomd0000000750 | 8 | PASS | 0.2003 | 0.00206 |  | 0.09888 | PASS |
| biomd0000000751 | 2 | PASS | 0.06235 | 0.007318 |  | 0.08946 | PASS |
| biomd0000000752 | 3 | PASS | 0.08057 | 0.005044 |  | 0.1077 | PASS |
| biomd0000000753 | 2 | PASS | 0.07228 | 0.0009583 |  | 0.02515 | PASS |
| biomd0000000754 | 3 | PASS | 0.08809 | 0.002291 |  | 0.06502 | PASS |
| biomd0000000755 | 9 | PASS | 0.05318 | 0.003056 |  | 0.008335 | PASS |
| biomd0000000756 | 4 | PASS | 0.116 | 0.003466 |  | 0.1122 | PASS |
| biomd0000000757 | 10 | PASS | 0.1606 | 0.001911 |  | 0.1272 | PASS |
| biomd0000000758 | 2 | PASS | 0.05223 | 0.00192 |  | 0.01541 | PASS |
| biomd0000000759 | 6 | PASS | 1.117 | 0.001807 |  | 0.07624 | PASS |
| biomd0000000760 | 2 | PASS | 0.06106 | 0.001137 |  | 0.01515 | PASS |
| biomd0000000761 | 6 | PASS | 0.1199 | 0.001809 |  | 0.04604 | PASS |
| biomd0000000762 | 2 | PASS | 0.06913 | 0.0008626 |  | 0.01436 | PASS |
| biomd0000000763 | 3 | PASS | 0.07949 | 0.003259 |  | 0.09002 | PASS |
| biomd0000000764 | 4 | PASS | 0.1169 | 0.001814 |  | 0.05496 | PASS |
| biomd0000000765 | 4 | PASS | 0.08013 | 0.001496 |  | 0.02654 | PASS |
| biomd0000000766 | 5 | PASS | 0.1089 | 0.003301 |  | 0.0881 | PASS |
| biomd0000000767 | 3 | PASS | 0.06738 | 0.0008679 |  | 0.01418 | PASS |
| biomd0000000768 | 5 | PASS | 0.1358 | 0.001423 |  | 0.04679 | PASS |
| biomd0000000769 | 5 | PASS | 0.148 | 0.003318 |  | 0.1797 | PASS |
| biomd0000000770 | 4 | PASS | 0.1067 | 0.002733 |  | 0.1004 | PASS |
| biomd0000000771 | 3 | PASS | 0.06105 | 0.0009518 |  | 0.01161 | PASS |
| biomd0000000773 | 3 | PASS | 0.1208 | 0.0009585 |  | 0.0886 | PASS |
| biomd0000000774 | 2 | PASS | 0.07043 | 0.001387 |  | 0.06842 | PASS |
| biomd0000000775 | 4 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000776 | 2 | PASS | 1.028 | 0.001184 |  | 0.02148 | PASS |
| biomd0000000777 | 3 | PASS | 0.07178 | 0.001118 |  | 0.02082 | PASS |
| biomd0000000778 | 3 | PASS | 0.08622 | 0.004102 |  | 0.06318 | PASS |
| biomd0000000779 | 6 | PASS | 0.1538 | 0.001626 |  | 0.07942 | PASS |
| biomd0000000780 | 4 | PASS | 0.09293 | 0.0007716 |  | 0.06944 | PASS |
| biomd0000000781 | 3 | PASS | 0.08513 | 0.001083 |  | 0.05608 | PASS |
| biomd0000000782 | 2 | PASS | 0.06376 | 0.0009301 |  | 0.03329 | PASS |
| biomd0000000783 | 3 | PASS | 0.06993 | 0.007 |  | 0.1056 | PASS |
| biomd0000000784 | 3 | PASS | 0.1036 | 0.0009686 |  | 0.02714 | PASS |
| biomd0000000785 | 2 | PASS | 0.05439 | 0.003978 |  | 0.06792 | PASS |
| biomd0000000786 | 16 | PASS | 0.2809 | 0.005633 |  | 0.1379 | PASS |
| biomd0000000787 | 2 | PASS | 1.017 | 0.00782 |  | 0.07353 | PASS |
| biomd0000000788 | 8 | PASS | 0.124 | 0.00332 |  | 0.1003 | PASS |
| biomd0000000789 | 4 | PASS | 1.009 | 0.002324 |  | 0.04648 | PASS |
| biomd0000000790 | 4 | PASS | 0.1189 | 0.002993 |  | 0.1133 | PASS |
| biomd0000000791 | 5 | PASS | 0.1049 | 0.001754 |  | 0.02931 | PASS |
| biomd0000000792 | 6 | PASS | 0.1118 | 0.001518 |  | 0.09108 | PASS |
| biomd0000000793 | 2 | PASS | 0.05837 | 0.001512 |  | 0.01694 | PASS |
| biomd0000000794 | 17 | PASS | 0.294 | 0.003651 |  | 0.1336 | PASS |
| biomd0000000795 | 2 | PASS | 0.06749 | 0.0009055 |  | 0.01311 | PASS |
| biomd0000000796 | 5 | PASS | 0.1131 | 0.001288 |  | 0.06024 | PASS |
| biomd0000000797 | 4 | PASS | 0.1057 | 0.00186 |  | 0.08949 | PASS |
| biomd0000000798 | 5 | PASS | 0.08361 | 0.001211 |  | 0.05118 | PASS |
| biomd0000000799 | 2 | PASS | 0.05319 | 0.0006908 |  | 0.007545 | PASS |
| biomd0000000800 | 3 | PASS | 0.09611 | 0.0009805 |  | 0.04853 | PASS |
| biomd0000000801 | 4 | PASS | 1.113 | 2.657 |  | 27.32 | PASS |
| biomd0000000802 | 4 | PASS | 0.09196 | 0.001324 |  | 0.06883 | PASS |
| biomd0000000804 | 3 | PASS | 0.09219 | 0.0007125 |  | 0.012 | PASS |
| biomd0000000805 | 4 | PASS | 1.125 | 0.002083 |  | 0.03638 | PASS |
| biomd0000000806 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000807 | 3 | PASS | 0.1358 | 0.0007822 |  | 0.08367 | PASS |
| biomd0000000808 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000809 | 4 | PASS | 0.09744 | 0.001081 |  | 0.02863 | PASS |
| biomd0000000810 | 14 | PASS | 1.59 | 0.006707 |  | 0.5534 | PASS |
| biomd0000000811 | 6 | PASS | 0.2447 | 0.0009 |  | 0.13 | PASS |
| biomd0000000812 | 6 | PASS | 0.0933 | 0.001098 |  | 0.02144 | PASS |
| biomd0000000813 | 3 | PASS | 0.07398 | 0.001264 |  | 0.05151 | PASS |
| biomd0000000814 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000815 | 2 | PASS | 0.0737 | 0.001103 |  | 0.05429 | PASS |
| biomd0000000816 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000817 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000818 | 11 | DIFF: bng3 wrong (third engine roadrunner, third engine copasi) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000819 | 11 | PASS | 1.207 | 0.002041 |  | 0.4368 | PASS |
| biomd0000000820 | 7 | PASS | 1.049 | 0.003902 |  | 0.08757 | PASS |
| biomd0000000821 | 3 | PASS | 1.011 | 0.001272 |  | 0.05577 | PASS |
| biomd0000000822 | 8 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000823 | 16 | PASS | 0.1458 | 0.01135 |  | 0.6571 | PASS |
| biomd0000000824 | 2 | PASS | 0.05688 | 0.00167 |  | 0.01854 | PASS |
| biomd0000000825 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000826 | 13 | PASS | 0.2039 | 0.008598 |  | 1.022 | PASS |
| biomd0000000827 | 10 | REFERENCE_FAILED: bng3 refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000828 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000829 | 13 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000830 | 7 | PASS | 0.1251 | 0.0007444 |  | 0.02391 | PASS |
| biomd0000000831 | 3 | PASS | 1.008 | 0.003416 |  | 0.04184 | PASS |
| biomd0000000832 | 20 | PASS | 0.1574 | 0.007161 |  | 0.953 | PASS |
| biomd0000000833 | 61 | PASS | 0.4972 | 0.005907 |  | 1.384 | PASS |
| biomd0000000834 | 75 | PASS | 0.5308 | 0.02188 |  | 4.328 | PASS |
| biomd0000000835 | 55 | PASS | 2.107 | 0.01708 |  | 5.527 | PASS |
| biomd0000000836 | 2 | PASS | 0.03372 | 0.001484 |  | 0.01171 | PASS |
| biomd0000000837 | 8 | PASS | 1.164 | 0.002179 |  | 0.1135 | PASS |
| biomd0000000838 | 3 | PASS | 0.06535 | 0.001053 |  | 0.0374 | PASS |
| biomd0000000839 | 8 | PASS | 0.1168 | 0.005859 |  | 0.3134 | PASS |
| biomd0000000840 | 5 | PASS | 1.01 | 0.001269 |  | 0.03627 | PASS |
| biomd0000000842 | 21 | PASS | 0.2269 | 0.001333 |  | 0.1375 | PASS |
| biomd0000000843 | 10 | PASS | 0.1172 | 0.00124 |  | 0.09408 | PASS |
| biomd0000000844 | 9 | PASS | 1.641 | 0.04515 |  | 2.13 | PASS |
| biomd0000000845 | 3 | PASS | 0.05823 | 0.007604 |  | 0.1594 | PASS |
| biomd0000000846 | 3 | PASS | 0.07806 | 0.001165 |  | 0.03508 | PASS |
| biomd0000000848 | 9 | PASS | 0.148 | 0.001145 |  | 0.09547 | PASS |
| biomd0000000849 | 23 | PASS | 0.8193 | 0.009603 |  | 1.426 | PASS |
| biomd0000000850 | 3 | PASS | 0.9714 | 0.001029 |  | 0.0315 | PASS |
| biomd0000000851 | 5 | PASS | 0.07083 | 0.0007206 |  | 0.01199 | PASS |
| biomd0000000852 | 6 | PASS | 0.1402 | 0.001359 |  | 0.09687 | PASS |
| biomd0000000853 | 9 | PASS | 1.361 | 0.002421 |  | 0.1349 | PASS |
| biomd0000000854 | 4 | PASS | 0.07135 | 0.001046 |  | 0.05339 | PASS |
| biomd0000000855 | 4 | PASS | 0.1786 | 0.001011 |  | 0.1411 | PASS |
| biomd0000000856 | 26 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000857 | 10 | PASS | 0.1443 | 0.006745 |  | 0.3013 | PASS |
| biomd0000000858 | 10 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000859 | 13 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000860 | 4 | PASS | 0.04211 | 0.002252 |  | 0.02916 | PASS |
| biomd0000000861 | 26 | PASS | 0.2221 | 0.002044 |  | 0.2384 | PASS |
| biomd0000000862 | 9 | PASS | 0.1047 | 0.002749 |  | 0.09416 | PASS |
| biomd0000000863 | 6 | PASS | 0.2535 | 0.001225 |  | 0.06967 | PASS |
| biomd0000000864 | 7 | PASS | 0.08925 | 0.002327 |  | 0.06001 | PASS |
| biomd0000000867 | 10 | PASS | 0.1765 | 0.001418 |  | 0.1403 | PASS |
| biomd0000000872 | 7 | PASS | 0.2144 | 0.001739 |  | 0.059 | PASS |
| biomd0000000873 | 42 | PASS | 0.294 | 0.003218 |  | 0.2584 | PASS |
| biomd0000000874 | 4 | PASS | 0.08653 | 0.001253 |  | 0.02853 | PASS |
| biomd0000000875 | 4 | PASS | 0.9899 | 0.0007928 |  | 0.01382 | PASS |
| biomd0000000876 | 4 | PASS | 1.001 | 0.01188 |  | 0.1871 | PASS |
| biomd0000000877 | 4 | PASS | 0.08338 | 0.001342 |  | 0.06457 | PASS |
| biomd0000000878 | 3 | REFERENCE_FAILED (bng3: RuntimeError: CVODE failed with flag -1 after reaching the internal step budget) |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000879 | 3 | DIFF: unattributed (checks disagree: third engine roadrunner -> bng3; third engine copasi -> bngsim) |  |  |  |  | withheld: correctness DIFF |
| biomd0000000880 | 4 | PASS | 0.09115 | 0.001063 |  | 0.06503 | PASS |
| biomd0000000882 | 3 | PASS | 0.06727 | 0.001407 |  | 0.02118 | PASS |
| biomd0000000883 | 75 | PASS | 1.077 | 0.01701 |  | 2.159 | PASS |
| biomd0000000884 | 3 | PASS | 0.09272 | 0.001363 |  | 0.07107 | PASS |
| biomd0000000885 | 4 | PASS | 0.07781 | 0.00158 |  | 0.07333 | PASS |
| biomd0000000886 | 5 | PASS | 0.07703 | 0.002407 |  | 0.1177 | PASS |
| biomd0000000887 | 4 | PASS | 0.976 | 0.001048 |  | 0.04343 | PASS |
| biomd0000000888 | 4 | PASS | 0.1014 | 0.001432 |  | 0.03858 | PASS |
| biomd0000000889 | 12 | PASS | 0.9913 | 0.001067 |  | 0.3463 | PASS |
| biomd0000000890 | 3 | PASS | 0.04365 | 0.001268 |  | 0.03494 | PASS |
| biomd0000000891 | 3 | PASS | 0.07852 | 0.001148 |  | 0.02147 | PASS |
| biomd0000000892 | 4 | PASS | 0.05193 | 0.001091 |  | 0.02615 | PASS |
| biomd0000000893 | 3 | PASS | 0.06491 | 0.02114 |  | 0.2561 | PASS |
| biomd0000000894 | 3 | PASS | 0.07824 | 0.00135 |  | 0.02477 | PASS |
| biomd0000000895 | 9 | PASS | 0.2167 | 0.002833 |  | 0.2295 | PASS |
| biomd0000000896 | 9 | PASS | 1.031 | 0.004416 |  | 0.08235 | PASS |
| biomd0000000897 | 2 | PASS | 0.05919 | 0.001274 |  | 0.01894 | PASS |
| biomd0000000898 | 5 | PASS | 0.09966 | 0.001825 |  | 0.1533 | PASS |
| biomd0000000899 | 12 | PASS | 0.209 | 0.001326 |  | 0.1234 | PASS |
| biomd0000000900 | 3 | PASS | 0.8884 | 0.009753 |  | 0.2309 | PASS |
| biomd0000000901 | 3 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000903 | 5 | PASS | 0.1208 | 0.001225 |  | 0.1079 | PASS |
| biomd0000000904 | 4 | PASS | 0.09845 | 0.001242 |  | 0.07646 | PASS |
| biomd0000000905 | 5 | PASS | 0.08111 | 0.001275 |  | 0.03262 | PASS |
| biomd0000000906 | 3 | PASS | 0.06765 | 0.0009234 |  | 0.01603 | PASS |
| biomd0000000907 | 34 | PASS | 0.3738 | 0.001337 |  | 0.09797 | PASS |
| biomd0000000908 | 7 | PASS | 0.1572 | 0.001088 |  | 0.09792 | PASS |
| biomd0000000909 | 4 | PASS | 0.096 | 0.001118 |  | 0.0758 | PASS |
| biomd0000000910 | 3 | PASS | 1.029 | 0.001314 |  | 0.01922 | PASS |
| biomd0000000911 | 3 | PASS | 0.06918 | 0.001036 |  | 0.04693 | PASS |
| biomd0000000912 | 3 | PASS | 0.07652 | 0.004459 |  | 0.1006 | PASS |
| biomd0000000913 | 6 | PASS | 0.1354 | 0.00134 |  | 0.133 | PASS |
| biomd0000000914 | 5 | PASS | 0.07842 | 0.001267 |  | 0.06336 | PASS |
| biomd0000000915 | 10 | PASS | 0.08162 | 0.0008099 |  | 0.09864 | PASS |
| biomd0000000916 | 5 | PASS | 0.0565 | 0.001186 |  | 0.01928 | PASS |
| biomd0000000917 | 3 | PASS | 1.08 | 0.004351 |  | 0.1059 | PASS |
| biomd0000000918 | 8 | PASS | 0.1397 | 0.003171 |  | 0.08419 | PASS |
| biomd0000000920 | 4 | PASS | 0.08517 | 0.0009797 |  | 0.01857 | PASS |
| biomd0000000921 | 5 | PASS | 0.07627 | 0.002138 |  | 0.1257 | PASS |
| biomd0000000922 | 3 | PASS | 0.05724 | 0.0008732 |  | 0.03619 | PASS |
| biomd0000000923 | 4 | PASS | 1.228 | 0.00606 |  | 0.08386 | PASS |
| biomd0000000924 | 6 | PASS | 1.041 | 0.002531 |  | 0.09414 | PASS |
| biomd0000000925 | 16 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000926 | 8 | PASS | 2.666 | 0.001734 |  | 0.4144 | PASS |
| biomd0000000928 | 4 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000929 | 5 | PASS | 0.1843 | 0.001062 |  | 0.1309 | PASS |
| biomd0000000930 | 4 | PASS | 0.07665 | 0.0009829 |  | 0.02807 | PASS |
| biomd0000000931 | 3 | PASS | 0.09722 | 0.001085 |  | 0.07533 | PASS |
| biomd0000000932 | 4 | PASS | 0.0639 | 0.004756 |  | 0.06929 | PASS |
| biomd0000000933 | 3 | PASS | 0.06877 | 0.005203 |  | 0.05715 | PASS |
| biomd0000000934 | 16 | PASS | 0.1282 | 0.001941 |  | 0.04858 | PASS |
| biomd0000000935 | 2 | PASS | 0.06037 | 0.001666 |  | 0.01553 | PASS |
| biomd0000000936 | 1 | PASS | 0.04313 | 0.001377 |  | 0.01219 | PASS |
| biomd0000000937 | 3 | PASS | 0.07327 | 0.004316 |  | 0.04271 | PASS |
| biomd0000000938 | 5 | PASS | 0.08952 | 0.003788 |  | 0.06483 | PASS |
| biomd0000000939 | 60 | PASS | 0.3322 | 0.009711 |  | 1.174 | PASS |
| biomd0000000940 | 20 | PASS | 0.2416 | 0.002013 |  | 0.2144 | PASS |
| biomd0000000941 | 8 | PASS | 0.07214 | 0.006947 |  | 0.2406 | PASS |
| biomd0000000942 | 18 | PASS | 0.1687 | 0.0034 |  | 0.1388 | PASS |
| biomd0000000943 | 52 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000944 | 3 | PASS | 0.08393 | 0.007004 |  | 0.1331 | PASS |
| biomd0000000945 | 5 | PASS | 0.06326 | 0.0009595 |  | 0.04909 | PASS |
| biomd0000000946 | 7 | PASS | 0.08687 | 0.001099 |  | 0.07529 | PASS |
| biomd0000000947 | 9 | PASS | 1.375 | 0.002704 |  | 0.06722 | PASS |
| biomd0000000948 | 6 | PASS | 1.234 | 0.00331 |  | 0.05781 | PASS |
| biomd0000000949 | 7 | PASS | 1.376 | 0.001021 |  | 0.289 | PASS |
| biomd0000000950 | 7 | PASS | 1.6 | 0.002336 |  | 0.2328 | PASS |
| biomd0000000951 | 34 | REFERENCE_FAILED: bng3 refuted by copasi, roadrunner |  |  |  |  | withheld: correctness REFERENCE_FAILED |
| biomd0000000952 | 15 | PASS | 0.1547 | 0.008478 |  | 0.2865 | PASS |
| biomd0000000953 | 27 | PASS | 0.2137 | 0.005251 |  | 0.4987 | PASS |
| biomd0000000954 | 25 | PASS | 0.3305 | 0.00903 |  | 0.7015 | PASS |
| biomd0000000959 | 41 | PASS | 1.085 | 0.007031 |  | 0.5161 | PASS |
| biomd0000000965 | 5 | PASS | 0.1488 | 0.003097 |  | 0.1221 | PASS |
| biomd0000000966 | 7 | PASS | 0.09709 | 0.001348 |  | 0.03382 | PASS |
| biomd0000000967 | 4 | PASS | 0.09841 | 0.001298 |  | 0.02121 | PASS |
| biomd0000000968 | 10 | PASS | 0.07144 | 0.001337 |  | 0.01146 | PASS |
| biomd0000000973 | 2 | PASS | 0.06633 | 0.001604 |  | 0.02152 | PASS |
| biomd0000000975 | 19 | PASS | 0.3234 | 0.007893 |  | 0.6119 | PASS |
| biomd0000000979 | 5 | PASS | 0.04374 | 0.001215 |  | 0.01917 | PASS |
| biomd0000000985 | 7 | PASS | 0.06596 | 0.001615 |  | 0.06282 | PASS |
| biomd0000000986 | 8 | PASS | 0.07856 | 0.002128 |  | 0.02513 | PASS |
| biomd0000000987 | 9 | PASS | 0.0719 | 0.001118 |  | 0.01319 | PASS |
| biomd0000000989 | 23 | PASS | 0.317 | 0.004232 |  | 0.6118 | PASS |
| biomd0000000990 | 23 | PASS | 0.2846 | 0.004277 |  | 0.6091 | PASS |
| biomd0000000994 | 23 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000995 | 23 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000996 | 23 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000000997 | 23 | PASS | 0.2835 | 0.003329 |  | 0.4109 | PASS |
| biomd0000000998 | 23 | PASS | 0.3024 | 0.003613 |  | 0.5494 | PASS |
| biomd0000000999 | 23 | PASS | 0.2987 | 0.00356 |  | 0.5724 | PASS |
| biomd0000001000 | 23 | PASS | 0.3352 | 0.004875 |  | 0.5308 | PASS |
| biomd0000001001 | 23 | PASS | 0.2852 | 0.004574 |  | 0.5361 | PASS |
| biomd0000001002 | 23 | PASS | 0.3059 | 0.004575 |  | 0.5374 | PASS |
| biomd0000001003 | 23 | PASS | 0.2998 | 0.004522 |  | 0.5429 | PASS |
| biomd0000001004 | 10 | PASS | 0.08872 | 0.00221 |  | 0.03848 | PASS |
| biomd0000001005 | 41 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001006 | 10 | PASS | 0.1094 | 0.005802 |  | 0.1703 | PASS |
| biomd0000001007 | 4 | PASS | 1.471 | 0.007828 |  | 0.191 | PASS |
| biomd0000001009 | 6 | PASS | 1.653 | 0.005166 |  | 0.2305 | PASS |
| biomd0000001010 | 3 | PASS | 1.447 | 0.003882 |  | 0.1346 | PASS |
| biomd0000001011 | 3 | PASS | 0.06593 | 0.001326 |  | 0.0352 | PASS |
| biomd0000001012 | 4 | PASS | 0.08541 | 0.003267 |  | 0.1025 | PASS |
| biomd0000001013 | 2 | PASS | 0.05981 | 0.0009709 |  | 0.03963 | PASS |
| biomd0000001014 | 5 | PASS | 0.08928 | 0.002992 |  | 0.09769 | PASS |
| biomd0000001015 | 6 | PASS | 1.103 | 0.001178 |  | 0.07544 | PASS |
| biomd0000001016 | 8 | PASS | 0.07649 | 0.001903 |  | 0.06422 | PASS |
| biomd0000001017 | 13 | PASS | 0.1055 | 0.001385 |  | 0.0842 | PASS |
| biomd0000001018 | 22 | PASS | 0.1754 | 0.00148 |  | 0.1362 | PASS |
| biomd0000001019 | 3 | DIFF: bng3 wrong (third engine roadrunner, third engine copasi) |  |  |  |  | withheld: correctness DIFF |
| biomd0000001020 | 3 | PASS | 0.9754 | 0.003271 |  | 0.0504 | PASS |
| biomd0000001021 | 7 | PASS | 0.08611 | 0.00212 |  | 0.05182 | PASS |
| biomd0000001022 | 4 | PASS | 0.06677 | 0.002284 |  | 0.0549 | PASS |
| biomd0000001023 | 3 | PASS | 0.08431 | 0.0009469 |  | 0.02101 | PASS |
| biomd0000001024 | 2 | PASS | 0.05119 | 0.004325 |  | 0.05113 | PASS |
| biomd0000001025 | 4 | PASS | 1.327 | 0.004585 |  | 0.06624 | PASS |
| biomd0000001026 | 1 | PASS | 0.05145 | 0.0009089 |  | 0.04006 | PASS |
| biomd0000001027 | 20 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001028 | 21 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001029 | 21 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001030 | 3 | PASS | 1.033 | 0.001387 |  | 0.04066 | PASS |
| biomd0000001031 | 3 | PASS | 0.0517 | 0.001312 |  | 0.03419 | PASS |
| biomd0000001032 | 4 | PASS | 0.0704 | 0.003259 |  | 0.06811 | PASS |
| biomd0000001033 | 6 | PASS | 0.1398 | 0.002836 |  | 0.1434 | PASS |
| biomd0000001034 | 4 | PASS | 0.07772 | 0.001041 |  | 0.05422 | PASS |
| biomd0000001035 | 4 | PASS | 0.08187 | 0.001254 |  | 0.05626 | PASS |
| biomd0000001036 | 3 | PASS | 0.0654 | 0.001899 |  | 0.05071 | PASS |
| biomd0000001037 | 2 | PASS | 0.05271 | 0.0009275 |  | 0.01057 | PASS |
| biomd0000001038 | 3 | PASS | 0.06881 | 0.001232 |  | 0.04853 | PASS |
| biomd0000001039 | 20 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001040 | 1 | PASS | 0.05299 | 0.0009287 |  | 0.03994 | PASS |
| biomd0000001041 | 4 | PASS | 1.071 | 0.001587 |  | 0.05973 | PASS |
| biomd0000001042 | 6 | PASS | 0.1687 | 0.002215 |  | 0.1424 | PASS |
| biomd0000001043 | 4 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001044 | 30 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001047 | 4 | PASS | 0.0973 | 0.001367 |  | 0.08584 | PASS |
| biomd0000001048 | 3 | PASS | 0.07546 | 0.001073 |  | 0.05741 | PASS |
| biomd0000001052 | 3 | PASS | 0.1133 | 0.0009344 |  | 0.0317 | PASS |
| biomd0000001053 | 6 | PASS | 0.07282 | 0.002678 |  | 0.09727 | PASS |
| biomd0000001054 | 7 | PASS | 0.06456 | 0.001536 |  | 0.02869 | PASS |
| biomd0000001055 | 19 | PASS | 0.1493 | 0.00278 |  | 0.09305 | PASS |
| biomd0000001056 | 3 | PASS | 0.06684 | 0.001351 |  | 0.04184 | PASS |
| biomd0000001057 | 2 | PASS | 0.05397 | 0.001219 |  | 0.03229 | PASS |
| biomd0000001058 | 10 | PASS | 0.281 | 0.006744 |  | 0.5685 | PASS |
| biomd0000001059 | 10 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001060 | 2 | PASS | 0.08904 | 0.001544 |  | 0.02647 | PASS |
| biomd0000001065 | 148 | PASS | 1.287 | 0.04402 |  | 10.65 | PASS |
| biomd0000001072 | 6 | NOT_APPLICABLE |  |  |  |  | withheld: correctness NOT_APPLICABLE |
| biomd0000001077 | 15 | PASS | 0.1797 | 0.001424 |  | 0.12 | PASS |

Structure not shown on 992 of 992 rows (the model's structure record missing, not current or not a PASS: `structure_outcome`).

