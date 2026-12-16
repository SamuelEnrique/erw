* Reprint the figures of question q331 of chain 920 from q331.csv (Stata; not run here).
* Did American factories buy more electricity in 2026 than in 2025, and in which states most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q331.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = i_AK_2025; expected 1037687.83
quietly summarize value if role == "i_AK_2025"
scalar f1 = r(sum)
display "i_AK_2025 = " %20.6f f1
* f2 = i_AK_2026; expected 1104949.12
quietly summarize value if role == "i_AK_2026"
scalar f2 = r(sum)
display "i_AK_2026 = " %20.6f f2
* f3 = pct_AK; expected 6.481842424614359
scalar f3 = (f2/f1-1)*100
display "pct_AK = " %20.6f f3
* f4 = diff_AK; expected 67261.29000000015
scalar f4 = f2-f1
display "diff_AK = " %20.6f f4
* f5 = i_AL_2025; expected 24619482.19
quietly summarize value if role == "i_AL_2025"
scalar f5 = r(sum)
display "i_AL_2025 = " %20.6f f5
* f6 = i_AL_2026; expected 25692570.28
quietly summarize value if role == "i_AL_2026"
scalar f6 = r(sum)
display "i_AL_2026 = " %20.6f f6
* f7 = pct_AL; expected 4.358694799990026
scalar f7 = (f6/f5-1)*100
display "pct_AL = " %20.6f f7
* f8 = diff_AL; expected 1073088.0899999999
scalar f8 = f6-f5
display "diff_AL = " %20.6f f8
* f9 = i_AR_2025; expected 16321133.26
quietly summarize value if role == "i_AR_2025"
scalar f9 = r(sum)
display "i_AR_2025 = " %20.6f f9
* f10 = i_AR_2026; expected 17450689.23
quietly summarize value if role == "i_AR_2026"
scalar f10 = r(sum)
display "i_AR_2026 = " %20.6f f10
* f11 = pct_AR; expected 6.920818254503991
scalar f11 = (f10/f9-1)*100
display "pct_AR = " %20.6f f11
* f12 = diff_AR; expected 1129555.9700000007
scalar f12 = f10-f9
display "diff_AR = " %20.6f f12
* f13 = i_AZ_2025; expected 11113552.59
quietly summarize value if role == "i_AZ_2025"
scalar f13 = r(sum)
display "i_AZ_2025 = " %20.6f f13
* f14 = i_AZ_2026; expected 11700910.68
quietly summarize value if role == "i_AZ_2026"
scalar f14 = r(sum)
display "i_AZ_2026 = " %20.6f f14
* f15 = pct_AZ; expected 5.28506150705137
scalar f15 = (f14/f13-1)*100
display "pct_AZ = " %20.6f f15
* f16 = diff_AZ; expected 587358.0899999999
scalar f16 = f14-f13
display "diff_AZ = " %20.6f f16
* f17 = i_CA_2025; expected 32555236.09
quietly summarize value if role == "i_CA_2025"
scalar f17 = r(sum)
display "i_CA_2025 = " %20.6f f17
* f18 = i_CA_2026; expected 31968202.68
quietly summarize value if role == "i_CA_2026"
scalar f18 = r(sum)
display "i_CA_2026 = " %20.6f f18
* f19 = pct_CA; expected -1.8031919915344141
scalar f19 = (f18/f17-1)*100
display "pct_CA = " %20.6f f19
* f20 = diff_CA; expected -587033.4100000001
scalar f20 = f18-f17
display "diff_CA = " %20.6f f20
* f21 = i_CO_2025; expected 11547223.129999999
quietly summarize value if role == "i_CO_2025"
scalar f21 = r(sum)
display "i_CO_2025 = " %20.6f f21
* f22 = i_CO_2026; expected 11510228.790000001
quietly summarize value if role == "i_CO_2026"
scalar f22 = r(sum)
display "i_CO_2026 = " %20.6f f22
* f23 = pct_CO; expected -0.3203743409433746
scalar f23 = (f22/f21-1)*100
display "pct_CO = " %20.6f f23
* f24 = diff_CO; expected -36994.33999999799
scalar f24 = f22-f21
display "diff_CO = " %20.6f f24
* f25 = i_CT_2025; expected 1915563.99
quietly summarize value if role == "i_CT_2025"
scalar f25 = r(sum)
display "i_CT_2025 = " %20.6f f25
* f26 = i_CT_2026; expected 1892369.64
quietly summarize value if role == "i_CT_2026"
scalar f26 = r(sum)
display "i_CT_2026 = " %20.6f f26
* f27 = pct_CT; expected -1.2108366058812825
scalar f27 = (f26/f25-1)*100
display "pct_CT = " %20.6f f27
* f28 = diff_CT; expected -23194.350000000093
scalar f28 = f26-f25
display "diff_CT = " %20.6f f28
* f29 = i_DC_2025; expected 144195.66
quietly summarize value if role == "i_DC_2025"
scalar f29 = r(sum)
display "i_DC_2025 = " %20.6f f29
* f30 = i_DC_2026; expected 141532.35
quietly summarize value if role == "i_DC_2026"
scalar f30 = r(sum)
display "i_DC_2026 = " %20.6f f30
* f31 = pct_DC; expected -1.8470112068560196
scalar f31 = (f30/f29-1)*100
display "pct_DC = " %20.6f f31
* f32 = diff_DC; expected -2663.3099999999977
scalar f32 = f30-f29
display "diff_DC = " %20.6f f32
* f33 = i_DE_2025; expected 1508546.91
quietly summarize value if role == "i_DE_2025"
scalar f33 = r(sum)
display "i_DE_2025 = " %20.6f f33
* f34 = i_DE_2026; expected 1445821.6199999999
quietly summarize value if role == "i_DE_2026"
scalar f34 = r(sum)
display "i_DE_2026 = " %20.6f f34
* f35 = pct_DE; expected -4.157993999669529
scalar f35 = (f34/f33-1)*100
display "pct_DE = " %20.6f f35
* f36 = diff_DE; expected -62725.29000000004
scalar f36 = f34-f33
display "diff_DE = " %20.6f f36
* f37 = i_FL_2025; expected 13096802.64
quietly summarize value if role == "i_FL_2025"
scalar f37 = r(sum)
display "i_FL_2025 = " %20.6f f37
* f38 = i_FL_2026; expected 12815921.1
quietly summarize value if role == "i_FL_2026"
scalar f38 = r(sum)
display "i_FL_2026 = " %20.6f f38
* f39 = pct_FL; expected -2.1446573466880947
scalar f39 = (f38/f37-1)*100
display "pct_FL = " %20.6f f39
* f40 = diff_FL; expected -280881.54000000097
scalar f40 = f38-f37
display "diff_FL = " %20.6f f40
* f41 = i_GA_2025; expected 24888478.5
quietly summarize value if role == "i_GA_2025"
scalar f41 = r(sum)
display "i_GA_2025 = " %20.6f f41
* f42 = i_GA_2026; expected 25000510.97
quietly summarize value if role == "i_GA_2026"
scalar f42 = r(sum)
display "i_GA_2026 = " %20.6f f42
* f43 = pct_GA; expected 0.45013788207262095
scalar f43 = (f42/f41-1)*100
display "pct_GA = " %20.6f f43
* f44 = diff_GA; expected 112032.46999999881
scalar f44 = f42-f41
display "diff_GA = " %20.6f f44
* f45 = i_HI_2025; expected 2655395.56
quietly summarize value if role == "i_HI_2025"
scalar f45 = r(sum)
display "i_HI_2025 = " %20.6f f45
* f46 = i_HI_2026; expected 2651677.49
quietly summarize value if role == "i_HI_2026"
scalar f46 = r(sum)
display "i_HI_2026 = " %20.6f f46
* f47 = pct_HI; expected -0.14001944026749147
scalar f47 = (f46/f45-1)*100
display "pct_HI = " %20.6f f47
* f48 = diff_HI; expected -3718.0699999998324
scalar f48 = f46-f45
display "diff_HI = " %20.6f f48
* f49 = i_IA_2025; expected 22493383.46
quietly summarize value if role == "i_IA_2025"
scalar f49 = r(sum)
display "i_IA_2025 = " %20.6f f49
* f50 = i_IA_2026; expected 24077180.57
quietly summarize value if role == "i_IA_2026"
scalar f50 = r(sum)
display "i_IA_2026 = " %20.6f f50
* f51 = pct_IA; expected 7.041168852238111
scalar f51 = (f50/f49-1)*100
display "pct_IA = " %20.6f f51
* f52 = diff_IA; expected 1583797.1099999994
scalar f52 = f50-f49
display "diff_IA = " %20.6f f52
* f53 = i_ID_2025; expected 7981815.55
quietly summarize value if role == "i_ID_2025"
scalar f53 = r(sum)
display "i_ID_2025 = " %20.6f f53
* f54 = i_ID_2026; expected 7975471.1
quietly summarize value if role == "i_ID_2026"
scalar f54 = r(sum)
display "i_ID_2026 = " %20.6f f54
* f55 = pct_ID; expected -0.07948630183517436
scalar f55 = (f54/f53-1)*100
display "pct_ID = " %20.6f f55
* f56 = diff_ID; expected -6344.450000000186
scalar f56 = f54-f53
display "diff_ID = " %20.6f f56
* f57 = i_IL_2025; expected 32147886.9
quietly summarize value if role == "i_IL_2025"
scalar f57 = r(sum)
display "i_IL_2025 = " %20.6f f57
* f58 = i_IL_2026; expected 32015623.52
quietly summarize value if role == "i_IL_2026"
scalar f58 = r(sum)
display "i_IL_2026 = " %20.6f f58
* f59 = pct_IL; expected -0.4114216912962876
scalar f59 = (f58/f57-1)*100
display "pct_IL = " %20.6f f59
* f60 = diff_IL; expected -132263.37999999896
scalar f60 = f58-f57
display "diff_IL = " %20.6f f60
* f61 = i_IN_2025; expected 32597626.43
quietly summarize value if role == "i_IN_2025"
scalar f61 = r(sum)
display "i_IN_2025 = " %20.6f f61
* f62 = i_IN_2026; expected 33684609.27
quietly summarize value if role == "i_IN_2026"
scalar f62 = r(sum)
display "i_IN_2026 = " %20.6f f62
* f63 = pct_IN; expected 3.3345459747941675
scalar f63 = (f62/f61-1)*100
display "pct_IN = " %20.6f f63
* f64 = diff_IN; expected 1086982.8400000036
scalar f64 = f62-f61
display "diff_IN = " %20.6f f64
* f65 = i_KS_2025; expected 8573288.8
quietly summarize value if role == "i_KS_2025"
scalar f65 = r(sum)
display "i_KS_2025 = " %20.6f f65
* f66 = i_KS_2026; expected 8967667.14
quietly summarize value if role == "i_KS_2026"
scalar f66 = r(sum)
display "i_KS_2026 = " %20.6f f66
* f67 = pct_KS; expected 4.6000822928069285
scalar f67 = (f66/f65-1)*100
display "pct_KS = " %20.6f f67
* f68 = diff_KS; expected 394378.33999999985
scalar f68 = f66-f65
display "diff_KS = " %20.6f f68
* f69 = i_KY_2025; expected 21072879.92
quietly summarize value if role == "i_KY_2025"
scalar f69 = r(sum)
display "i_KY_2025 = " %20.6f f69
* f70 = i_KY_2026; expected 21141607.08
quietly summarize value if role == "i_KY_2026"
scalar f70 = r(sum)
display "i_KY_2026 = " %20.6f f70
* f71 = pct_KY; expected 0.3261403294704257
scalar f71 = (f70/f69-1)*100
display "pct_KY = " %20.6f f71
* f72 = diff_KY; expected 68727.15999999642
scalar f72 = f70-f69
display "diff_KY = " %20.6f f72
* f73 = i_LA_2025; expected 31311310.09
quietly summarize value if role == "i_LA_2025"
scalar f73 = r(sum)
display "i_LA_2025 = " %20.6f f73
* f74 = i_LA_2026; expected 32694669.53
quietly summarize value if role == "i_LA_2026"
scalar f74 = r(sum)
display "i_LA_2026 = " %20.6f f74
* f75 = pct_LA; expected 4.418082271306201
scalar f75 = (f74/f73-1)*100
display "pct_LA = " %20.6f f75
* f76 = diff_LA; expected 1383359.4400000013
scalar f76 = f74-f73
display "diff_LA = " %20.6f f76
* f77 = i_MA_2025; expected 4495518.85
quietly summarize value if role == "i_MA_2025"
scalar f77 = r(sum)
display "i_MA_2025 = " %20.6f f77
* f78 = i_MA_2026; expected 4664272.89
quietly summarize value if role == "i_MA_2026"
scalar f78 = r(sum)
display "i_MA_2026 = " %20.6f f78
* f79 = pct_MA; expected 3.753827881291172
scalar f79 = (f78/f77-1)*100
display "pct_MA = " %20.6f f79
* f80 = diff_MA; expected 168754.04000000004
scalar f80 = f78-f77
display "diff_MA = " %20.6f f80
* f81 = i_MD_2025; expected 2647330.0
quietly summarize value if role == "i_MD_2025"
scalar f81 = r(sum)
display "i_MD_2025 = " %20.6f f81
* f82 = i_MD_2026; expected 2649257.46
quietly summarize value if role == "i_MD_2026"
scalar f82 = r(sum)
display "i_MD_2026 = " %20.6f f82
* f83 = pct_MD; expected 0.07280769681150545
scalar f83 = (f82/f81-1)*100
display "pct_MD = " %20.6f f83
* f84 = diff_MD; expected 1927.4599999999627
scalar f84 = f82-f81
display "diff_MD = " %20.6f f84
* f85 = i_ME_2025; expected 1806301.05
quietly summarize value if role == "i_ME_2025"
scalar f85 = r(sum)
display "i_ME_2025 = " %20.6f f85
* f86 = i_ME_2026; expected 1813713.2
quietly summarize value if role == "i_ME_2026"
scalar f86 = r(sum)
display "i_ME_2026 = " %20.6f f86
* f87 = pct_ME; expected 0.41034964797257434
scalar f87 = (f86/f85-1)*100
display "pct_ME = " %20.6f f87
* f88 = diff_ME; expected 7412.149999999907
scalar f88 = f86-f85
display "diff_ME = " %20.6f f88
* f89 = i_MI_2025; expected 21497861.509999998
quietly summarize value if role == "i_MI_2025"
scalar f89 = r(sum)
display "i_MI_2025 = " %20.6f f89
* f90 = i_MI_2026; expected 21523181.16
quietly summarize value if role == "i_MI_2026"
scalar f90 = r(sum)
display "i_MI_2026 = " %20.6f f90
* f91 = pct_MI; expected 0.1177775286542948
scalar f91 = (f90/f89-1)*100
display "pct_MI = " %20.6f f91
* f92 = diff_MI; expected 25319.650000002235
scalar f92 = f90-f89
display "diff_MI = " %20.6f f92
* f93 = i_MN_2025; expected 14221003.5
quietly summarize value if role == "i_MN_2025"
scalar f93 = r(sum)
display "i_MN_2025 = " %20.6f f93
* f94 = i_MN_2026; expected 14875215.71
quietly summarize value if role == "i_MN_2026"
scalar f94 = r(sum)
display "i_MN_2026 = " %20.6f f94
* f95 = pct_MN; expected 4.600323809778972
scalar f95 = (f94/f93-1)*100
display "pct_MN = " %20.6f f95
* f96 = diff_MN; expected 654212.2100000009
scalar f96 = f94-f93
display "diff_MN = " %20.6f f96
* f97 = i_MO_2025; expected 9722114.9
quietly summarize value if role == "i_MO_2025"
scalar f97 = r(sum)
display "i_MO_2025 = " %20.6f f97
* f98 = i_MO_2026; expected 10036685.41
quietly summarize value if role == "i_MO_2026"
scalar f98 = r(sum)
display "i_MO_2026 = " %20.6f f98
* f99 = pct_MO; expected 3.235618106097471
scalar f99 = (f98/f97-1)*100
display "pct_MO = " %20.6f f99
* f100 = diff_MO; expected 314570.5099999998
scalar f100 = f98-f97
display "diff_MO = " %20.6f f100
* f101 = i_MS_2025; expected 12025922.77
quietly summarize value if role == "i_MS_2025"
scalar f101 = r(sum)
display "i_MS_2025 = " %20.6f f101
* f102 = i_MS_2026; expected 13224868.79
quietly summarize value if role == "i_MS_2026"
scalar f102 = r(sum)
display "i_MS_2026 = " %20.6f f102
* f103 = pct_MS; expected 9.969680023148864
scalar f103 = (f102/f101-1)*100
display "pct_MS = " %20.6f f103
* f104 = diff_MS; expected 1198946.0199999996
scalar f104 = f102-f101
display "diff_MS = " %20.6f f104
* f105 = i_MT_2025; expected 3349811.9299999997
quietly summarize value if role == "i_MT_2025"
scalar f105 = r(sum)
display "i_MT_2025 = " %20.6f f105
* f106 = i_MT_2026; expected 3301635.93
quietly summarize value if role == "i_MT_2026"
scalar f106 = r(sum)
display "i_MT_2026 = " %20.6f f106
* f107 = pct_MT; expected -1.4381702915482686
scalar f107 = (f106/f105-1)*100
display "pct_MT = " %20.6f f107
* f108 = diff_MT; expected -48175.999999999534
scalar f108 = f106-f105
display "diff_MT = " %20.6f f108
* f109 = i_NC_2025; expected 19391462.49
quietly summarize value if role == "i_NC_2025"
scalar f109 = r(sum)
display "i_NC_2025 = " %20.6f f109
* f110 = i_NC_2026; expected 19512955.15
quietly summarize value if role == "i_NC_2026"
scalar f110 = r(sum)
display "i_NC_2026 = " %20.6f f110
* f111 = pct_NC; expected 0.6265265451878665
scalar f111 = (f110/f109-1)*100
display "pct_NC = " %20.6f f111
* f112 = diff_NC; expected 121492.66000000015
scalar f112 = f110-f109
display "diff_NC = " %20.6f f112
* f113 = i_ND_2025; expected 10158166.52
quietly summarize value if role == "i_ND_2025"
scalar f113 = r(sum)
display "i_ND_2025 = " %20.6f f113
* f114 = i_ND_2026; expected 10241033.53
quietly summarize value if role == "i_ND_2026"
scalar f114 = r(sum)
display "i_ND_2026 = " %20.6f f114
* f115 = pct_ND; expected 0.8157673910626162
scalar f115 = (f114/f113-1)*100
display "pct_ND = " %20.6f f115
* f116 = diff_ND; expected 82867.00999999978
scalar f116 = f114-f113
display "diff_ND = " %20.6f f116
* f117 = i_NE_2025; expected 8965729.89
quietly summarize value if role == "i_NE_2025"
scalar f117 = r(sum)
display "i_NE_2025 = " %20.6f f117
* f118 = i_NE_2026; expected 9326668.46
quietly summarize value if role == "i_NE_2026"
scalar f118 = r(sum)
display "i_NE_2026 = " %20.6f f118
* f119 = pct_NE; expected 4.025757795832963
scalar f119 = (f118/f117-1)*100
display "pct_NE = " %20.6f f119
* f120 = diff_NE; expected 360938.5700000003
scalar f120 = f118-f117
display "diff_NE = " %20.6f f120
* f121 = i_NH_2025; expected 1371539.35
quietly summarize value if role == "i_NH_2025"
scalar f121 = r(sum)
display "i_NH_2025 = " %20.6f f121
* f122 = i_NH_2026; expected 1359866.13
quietly summarize value if role == "i_NH_2026"
scalar f122 = r(sum)
display "i_NH_2026 = " %20.6f f122
* f123 = pct_NH; expected -0.8511035428914404
scalar f123 = (f122/f121-1)*100
display "pct_NH = " %20.6f f123
* f124 = diff_NH; expected -11673.220000000205
scalar f124 = f122-f121
display "diff_NH = " %20.6f f124
* f125 = i_NJ_2025; expected 4666703.72
quietly summarize value if role == "i_NJ_2025"
scalar f125 = r(sum)
display "i_NJ_2025 = " %20.6f f125
* f126 = i_NJ_2026; expected 4554564.21
quietly summarize value if role == "i_NJ_2026"
scalar f126 = r(sum)
display "i_NJ_2026 = " %20.6f f126
* f127 = pct_NJ; expected -2.4029704204148628
scalar f127 = (f126/f125-1)*100
display "pct_NJ = " %20.6f f127
* f128 = diff_NJ; expected -112139.50999999978
scalar f128 = f126-f125
display "diff_NJ = " %20.6f f128
* f129 = i_NM_2025; expected 10922508.14
quietly summarize value if role == "i_NM_2025"
scalar f129 = r(sum)
display "i_NM_2025 = " %20.6f f129
* f130 = i_NM_2026; expected 12505952.65
quietly summarize value if role == "i_NM_2026"
scalar f130 = r(sum)
display "i_NM_2026 = " %20.6f f130
* f131 = pct_NM; expected 14.497077866219833
scalar f131 = (f130/f129-1)*100
display "pct_NM = " %20.6f f131
* f132 = diff_NM; expected 1583444.5099999998
scalar f132 = f130-f129
display "diff_NM = " %20.6f f132
* f133 = i_NV_2025; expected 8928024.5
quietly summarize value if role == "i_NV_2025"
scalar f133 = r(sum)
display "i_NV_2025 = " %20.6f f133
* f134 = i_NV_2026; expected 9131733.77
quietly summarize value if role == "i_NV_2026"
scalar f134 = r(sum)
display "i_NV_2026 = " %20.6f f134
* f135 = pct_NV; expected 2.281683590810024
scalar f135 = (f134/f133-1)*100
display "pct_NV = " %20.6f f135
* f136 = diff_NV; expected 203709.26999999955
scalar f136 = f134-f133
display "diff_NV = " %20.6f f136
* f137 = i_NY_2025; expected 12251882.95
quietly summarize value if role == "i_NY_2025"
scalar f137 = r(sum)
display "i_NY_2025 = " %20.6f f137
* f138 = i_NY_2026; expected 11013495.8
quietly summarize value if role == "i_NY_2026"
scalar f138 = r(sum)
display "i_NY_2026 = " %20.6f f138
* f139 = pct_NY; expected -10.107729196025328
scalar f139 = (f138/f137-1)*100
display "pct_NY = " %20.6f f139
* f140 = diff_NY; expected -1238387.1499999985
scalar f140 = f138-f137
display "diff_NY = " %20.6f f140
* f141 = i_OH_2025; expected 37837196.79
quietly summarize value if role == "i_OH_2025"
scalar f141 = r(sum)
display "i_OH_2025 = " %20.6f f141
* f142 = i_OH_2026; expected 38530921.6
quietly summarize value if role == "i_OH_2026"
scalar f142 = r(sum)
display "i_OH_2026 = " %20.6f f142
* f143 = pct_OH; expected 1.8334466314992692
scalar f143 = (f142/f141-1)*100
display "pct_OH = " %20.6f f143
* f144 = diff_OH; expected 693724.8100000024
scalar f144 = f142-f141
display "diff_OH = " %20.6f f144
* f145 = i_OK_2025; expected 17175623.49
quietly summarize value if role == "i_OK_2025"
scalar f145 = r(sum)
display "i_OK_2025 = " %20.6f f145
* f146 = i_OK_2026; expected 16684792.98
quietly summarize value if role == "i_OK_2026"
scalar f146 = r(sum)
display "i_OK_2026 = " %20.6f f146
* f147 = pct_OK; expected -2.8577158219948773
scalar f147 = (f146/f145-1)*100
display "pct_OK = " %20.6f f147
* f148 = diff_OK; expected -490830.5099999979
scalar f148 = f146-f145
display "diff_OK = " %20.6f f148
* f149 = i_OR_2025; expected 9102061.45
quietly summarize value if role == "i_OR_2025"
scalar f149 = r(sum)
display "i_OR_2025 = " %20.6f f149
* f150 = i_OR_2026; expected 11834689.37
quietly summarize value if role == "i_OR_2026"
scalar f150 = r(sum)
display "i_OR_2026 = " %20.6f f150
* f151 = pct_OR; expected 30.02207725152197
scalar f151 = (f150/f149-1)*100
display "pct_OR = " %20.6f f151
* f152 = diff_OR; expected 2732627.92
scalar f152 = f150-f149
display "diff_OR = " %20.6f f152
* f153 = i_PA_2025; expected 35410459.06
quietly summarize value if role == "i_PA_2025"
scalar f153 = r(sum)
display "i_PA_2025 = " %20.6f f153
* f154 = i_PA_2026; expected 35173685.96
quietly summarize value if role == "i_PA_2026"
scalar f154 = r(sum)
display "i_PA_2026 = " %20.6f f154
* f155 = pct_PA; expected -0.6686530089847431
scalar f155 = (f154/f153-1)*100
display "pct_PA = " %20.6f f155
* f156 = diff_PA; expected -236773.1000000015
scalar f156 = f154-f153
display "diff_PA = " %20.6f f156
* f157 = i_RI_2025; expected 483442.21
quietly summarize value if role == "i_RI_2025"
scalar f157 = r(sum)
display "i_RI_2025 = " %20.6f f157
* f158 = i_RI_2026; expected 462133.32
quietly summarize value if role == "i_RI_2026"
scalar f158 = r(sum)
display "i_RI_2026 = " %20.6f f158
* f159 = pct_RI; expected -4.407742964769257
scalar f159 = (f158/f157-1)*100
display "pct_RI = " %20.6f f159
* f160 = diff_RI; expected -21308.890000000014
scalar f160 = f158-f157
display "diff_RI = " %20.6f f160
* f161 = i_SC_2025; expected 18826787.68
quietly summarize value if role == "i_SC_2025"
scalar f161 = r(sum)
display "i_SC_2025 = " %20.6f f161
* f162 = i_SC_2026; expected 19289912.29
quietly summarize value if role == "i_SC_2026"
scalar f162 = r(sum)
display "i_SC_2026 = " %20.6f f162
* f163 = pct_SC; expected 2.4599236889041087
scalar f163 = (f162/f161-1)*100
display "pct_SC = " %20.6f f163
* f164 = diff_SC; expected 463124.6099999994
scalar f164 = f162-f161
display "diff_SC = " %20.6f f164
* f165 = i_SD_2025; expected 2332677.14
quietly summarize value if role == "i_SD_2025"
scalar f165 = r(sum)
display "i_SD_2025 = " %20.6f f165
* f166 = i_SD_2026; expected 2520837.0
quietly summarize value if role == "i_SD_2026"
scalar f166 = r(sum)
display "i_SD_2026 = " %20.6f f166
* f167 = pct_SD; expected 8.066262440416416
scalar f167 = (f166/f165-1)*100
display "pct_SD = " %20.6f f167
* f168 = diff_SD; expected 188159.85999999987
scalar f168 = f166-f165
display "diff_SD = " %20.6f f168
* f169 = i_TN_2025; expected 18908941.92
quietly summarize value if role == "i_TN_2025"
scalar f169 = r(sum)
display "i_TN_2025 = " %20.6f f169
* f170 = i_TN_2026; expected 19729445.06
quietly summarize value if role == "i_TN_2026"
scalar f170 = r(sum)
display "i_TN_2026 = " %20.6f f170
* f171 = pct_TN; expected 4.339233487898908
scalar f171 = (f170/f169-1)*100
display "pct_TN = " %20.6f f171
* f172 = diff_TN; expected 820503.1399999969
scalar f172 = f170-f169
display "diff_TN = " %20.6f f172
* f173 = i_TX_2025; expected 141155827.98
quietly summarize value if role == "i_TX_2025"
scalar f173 = r(sum)
display "i_TX_2025 = " %20.6f f173
* f174 = i_TX_2026; expected 129836513.41
quietly summarize value if role == "i_TX_2026"
scalar f174 = r(sum)
display "i_TX_2026 = " %20.6f f174
* f175 = pct_TX; expected -8.019020349343142
scalar f175 = (f174/f173-1)*100
display "pct_TX = " %20.6f f175
* f176 = diff_TX; expected -11319314.569999993
scalar f176 = f174-f173
display "diff_TX = " %20.6f f176
* f177 = i_UT_2025; expected 6439704.68
quietly summarize value if role == "i_UT_2025"
scalar f177 = r(sum)
display "i_UT_2025 = " %20.6f f177
* f178 = i_UT_2026; expected 6446853.71
quietly summarize value if role == "i_UT_2026"
scalar f178 = r(sum)
display "i_UT_2026 = " %20.6f f178
* f179 = pct_UT; expected 0.1110148734336125
scalar f179 = (f178/f177-1)*100
display "pct_UT = " %20.6f f179
* f180 = diff_UT; expected 7149.030000000261
scalar f180 = f178-f177
display "diff_UT = " %20.6f f180
* f181 = i_VA_2025; expected 10217532.8
quietly summarize value if role == "i_VA_2025"
scalar f181 = r(sum)
display "i_VA_2025 = " %20.6f f181
* f182 = i_VA_2026; expected 10047644.71
quietly summarize value if role == "i_VA_2026"
scalar f182 = r(sum)
display "i_VA_2026 = " %20.6f f182
* f183 = pct_VA; expected -1.662711471794831
scalar f183 = (f182/f181-1)*100
display "pct_VA = " %20.6f f183
* f184 = diff_VA; expected -169888.08999999985
scalar f184 = f182-f181
display "diff_VA = " %20.6f f184
* f185 = i_VT_2025; expected 946117.4299999999
quietly summarize value if role == "i_VT_2025"
scalar f185 = r(sum)
display "i_VT_2025 = " %20.6f f185
* f186 = i_VT_2026; expected 953463.11
quietly summarize value if role == "i_VT_2026"
scalar f186 = r(sum)
display "i_VT_2026 = " %20.6f f186
* f187 = pct_VT; expected 0.7764025655885076
scalar f187 = (f186/f185-1)*100
display "pct_VT = " %20.6f f187
* f188 = diff_VT; expected 7345.680000000051
scalar f188 = f186-f185
display "diff_VT = " %20.6f f188
* f189 = i_WA_2025; expected 13585663.9
quietly summarize value if role == "i_WA_2025"
scalar f189 = r(sum)
display "i_WA_2025 = " %20.6f f189
* f190 = i_WA_2026; expected 13375007.93
quietly summarize value if role == "i_WA_2026"
scalar f190 = r(sum)
display "i_WA_2026 = " %20.6f f190
* f191 = pct_WA; expected -1.5505754562351592
scalar f191 = (f190/f189-1)*100
display "pct_WA = " %20.6f f191
* f192 = diff_WA; expected -210655.97000000067
scalar f192 = f190-f189
display "diff_WA = " %20.6f f192
* f193 = i_WI_2025; expected 17523910.23
quietly summarize value if role == "i_WI_2025"
scalar f193 = r(sum)
display "i_WI_2025 = " %20.6f f193
* f194 = i_WI_2026; expected 18610431.82
quietly summarize value if role == "i_WI_2026"
scalar f194 = r(sum)
display "i_WI_2026 = " %20.6f f194
* f195 = pct_WI; expected 6.200223441797448
scalar f195 = (f194/f193-1)*100
display "pct_WI = " %20.6f f195
* f196 = diff_WI; expected 1086521.5899999999
scalar f196 = f194-f193
display "diff_WI = " %20.6f f196
* f197 = i_WV_2025; expected 10854014.31
quietly summarize value if role == "i_WV_2025"
scalar f197 = r(sum)
display "i_WV_2025 = " %20.6f f197
* f198 = i_WV_2026; expected 10786076.47
quietly summarize value if role == "i_WV_2026"
scalar f198 = r(sum)
display "i_WV_2026 = " %20.6f f198
* f199 = pct_WV; expected -0.6259236265923063
scalar f199 = (f198/f197-1)*100
display "pct_WV = " %20.6f f199
* f200 = diff_WV; expected -67937.83999999985
scalar f200 = f198-f197
display "diff_WV = " %20.6f f200
* f201 = i_WY_2025; expected 6581124.83
quietly summarize value if role == "i_WY_2025"
scalar f201 = r(sum)
display "i_WY_2025 = " %20.6f f201
* f202 = i_WY_2026; expected 6679700.2
quietly summarize value if role == "i_WY_2026"
scalar f202 = r(sum)
display "i_WY_2026 = " %20.6f f202
* f203 = pct_WY; expected 1.4978498743960067
scalar f203 = (f202/f201-1)*100
display "pct_WY = " %20.6f f203
* f204 = diff_WY; expected 98575.37000000011
scalar f204 = f202-f201
display "diff_WY = " %20.6f f204
* f205 = i_US_2025; expected 791384457.34
quietly summarize value if role == "i_US_2025"
scalar f205 = r(sum)
display "i_US_2025 = " %20.6f f205
* f206 = i_US_2026; expected 794629421.12
quietly summarize value if role == "i_US_2026"
scalar f206 = r(sum)
display "i_US_2026 = " %20.6f f206
* f207 = pct_US; expected 0.4100363293596754
scalar f207 = (f206/f205-1)*100
display "pct_US = " %20.6f f207
* f208 = diff_US; expected 3244963.7799999714
scalar f208 = f206-f205
display "diff_US = " %20.6f f208
* f209 = res_2025; expected 1179674807.15
quietly summarize value if role == "res_2025"
scalar f209 = r(sum)
display "res_2025 = " %20.6f f209
* f210 = res_2026; expected 1204880777.0
quietly summarize value if role == "res_2026"
scalar f210 = r(sum)
display "res_2026 = " %20.6f f210
* f211 = pct_res; expected 2.1366879836058894
scalar f211 = (f210/f209-1)*100
display "pct_res = " %20.6f f211
* f212 = com_2025; expected 1138238511.93
quietly summarize value if role == "com_2025"
scalar f212 = r(sum)
display "com_2025 = " %20.6f f212
* f213 = com_2026; expected 1184249966.17
quietly summarize value if role == "com_2026"
scalar f213 = r(sum)
display "com_2026 = " %20.6f f213
* f214 = pct_com; expected 4.0423385571432435
scalar f214 = (f213/f212-1)*100
display "pct_com = " %20.6f f214
