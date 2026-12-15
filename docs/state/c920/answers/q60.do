* Reprint the figures of question q60 of chain 920 from q60.csv (Stata; not run here).
* Did carbon-free power (nuclear, water, wind and sun) make more than half the electricity anywhere in the country this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q60.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_cf_mwh; expected 1617105.82
quietly summarize value if role == "AK_cf"
scalar f1 = r(sum)
display "AK_cf_mwh = " %20.6f f1
* f2 = AK_all_mwh; expected 5527910.5
quietly summarize value if role == "AK_all"
scalar f2 = r(sum)
display "AK_all_mwh = " %20.6f f2
* f3 = AK_cf_pct; expected 29.25347326082794
scalar f3 = f1/f2*100
display "AK_cf_pct = " %20.6f f3
* f4 = AL_cf_mwh; expected 40814849.56
quietly summarize value if role == "AL_cf"
scalar f4 = r(sum)
display "AL_cf_mwh = " %20.6f f4
* f5 = AL_all_mwh; expected 109826269.47
quietly summarize value if role == "AL_all"
scalar f5 = r(sum)
display "AL_all_mwh = " %20.6f f5
* f6 = AL_cf_pct; expected 37.16310292333924
scalar f6 = f4/f5*100
display "AL_cf_pct = " %20.6f f6
* f7 = AR_cf_mwh; expected 18927337.74
quietly summarize value if role == "AR_cf"
scalar f7 = r(sum)
display "AR_cf_mwh = " %20.6f f7
* f8 = AR_all_mwh; expected 52325121.58
quietly summarize value if role == "AR_all"
scalar f8 = r(sum)
display "AR_all_mwh = " %20.6f f8
* f9 = AR_cf_pct; expected 36.17256332804109
scalar f9 = f7/f8*100
display "AR_cf_pct = " %20.6f f9
* f10 = AZ_cf_mwh; expected 46383723.99
quietly summarize value if role == "AZ_cf"
scalar f10 = r(sum)
display "AZ_cf_mwh = " %20.6f f10
* f11 = AZ_all_mwh; expected 92674617.53
quietly summarize value if role == "AZ_all"
scalar f11 = r(sum)
display "AZ_all_mwh = " %20.6f f11
* f12 = AZ_cf_pct; expected 50.05008407505429
scalar f12 = f10/f11*100
display "AZ_cf_pct = " %20.6f f12
* f13 = CA_cf_mwh; expected 94507756.32000001
quietly summarize value if role == "CA_cf"
scalar f13 = r(sum)
display "CA_cf_mwh = " %20.6f f13
* f14 = CA_all_mwh; expected 153208657.45
quietly summarize value if role == "CA_all"
scalar f14 = r(sum)
display "CA_all_mwh = " %20.6f f14
* f15 = CA_cf_pct; expected 61.68565007551406
scalar f15 = f13/f14*100
display "CA_cf_pct = " %20.6f f15
* f16 = CO_cf_mwh; expected 20618937.12
quietly summarize value if role == "CO_cf"
scalar f16 = r(sum)
display "CO_cf_mwh = " %20.6f f16
* f17 = CO_all_mwh; expected 41980286.37
quietly summarize value if role == "CO_all"
scalar f17 = r(sum)
display "CO_all_mwh = " %20.6f f17
* f18 = CO_cf_pct; expected 49.11576099855939
scalar f18 = f16/f17*100
display "CO_cf_pct = " %20.6f f18
* f19 = CT_cf_mwh; expected 13574079.93
quietly summarize value if role == "CT_cf"
scalar f19 = r(sum)
display "CT_cf_mwh = " %20.6f f19
* f20 = CT_all_mwh; expected 34936807.92
quietly summarize value if role == "CT_all"
scalar f20 = r(sum)
display "CT_all_mwh = " %20.6f f20
* f21 = CT_cf_pct; expected 38.853234563050485
scalar f21 = f19/f20*100
display "CT_cf_pct = " %20.6f f21
* f22 = DC_cf_mwh; expected 44249.78
quietly summarize value if role == "DC_cf"
scalar f22 = r(sum)
display "DC_cf_mwh = " %20.6f f22
* f23 = DC_all_mwh; expected 163042.64
quietly summarize value if role == "DC_all"
scalar f23 = r(sum)
display "DC_all_mwh = " %20.6f f23
* f24 = DC_cf_pct; expected 27.140004602476992
scalar f24 = f22/f23*100
display "DC_cf_pct = " %20.6f f24
* f25 = DE_cf_mwh; expected 199927.43
quietly summarize value if role == "DE_cf"
scalar f25 = r(sum)
display "DE_cf_mwh = " %20.6f f25
* f26 = DE_all_mwh; expected 3873396.71
quietly summarize value if role == "DE_all"
scalar f26 = r(sum)
display "DE_all_mwh = " %20.6f f26
* f27 = DE_cf_pct; expected 5.161553152659129
scalar f27 = f25/f26*100
display "DE_cf_pct = " %20.6f f27
* f28 = FL_cf_mwh; expected 42785516.78
quietly summarize value if role == "FL_cf"
scalar f28 = r(sum)
display "FL_cf_mwh = " %20.6f f28
* f29 = FL_all_mwh; expected 211884270.89
quietly summarize value if role == "FL_all"
scalar f29 = r(sum)
display "FL_all_mwh = " %20.6f f29
* f30 = FL_cf_pct; expected 20.19287066486033
scalar f30 = f28/f29*100
display "FL_cf_pct = " %20.6f f30
* f31 = GA_cf_mwh; expected 48506011.45
quietly summarize value if role == "GA_cf"
scalar f31 = r(sum)
display "GA_cf_mwh = " %20.6f f31
* f32 = GA_all_mwh; expected 115149539.17
quietly summarize value if role == "GA_all"
scalar f32 = r(sum)
display "GA_all_mwh = " %20.6f f32
* f33 = GA_cf_pct; expected 42.12436436969894
scalar f33 = f31/f32*100
display "GA_cf_pct = " %20.6f f33
* f34 = HI_cf_mwh; expected 1126587.33
quietly summarize value if role == "HI_cf"
scalar f34 = r(sum)
display "HI_cf_mwh = " %20.6f f34
* f35 = HI_all_mwh; expected 7054447.6899999995
quietly summarize value if role == "HI_all"
scalar f35 = r(sum)
display "HI_all_mwh = " %20.6f f35
* f36 = HI_cf_pct; expected 15.96988707701368
scalar f36 = f34/f35*100
display "HI_cf_pct = " %20.6f f36
* f37 = IA_cf_mwh; expected 33097601.57
quietly summarize value if role == "IA_cf"
scalar f37 = r(sum)
display "IA_cf_mwh = " %20.6f f37
* f38 = IA_all_mwh; expected 55723603.24
quietly summarize value if role == "IA_all"
scalar f38 = r(sum)
display "IA_all_mwh = " %20.6f f38
* f39 = IA_cf_pct; expected 59.39601828591298
scalar f39 = f37/f38*100
display "IA_cf_pct = " %20.6f f39
* f40 = ID_cf_mwh; expected 11429020.45
quietly summarize value if role == "ID_cf"
scalar f40 = r(sum)
display "ID_cf_mwh = " %20.6f f40
* f41 = ID_all_mwh; expected 16376595.9
quietly summarize value if role == "ID_all"
scalar f41 = r(sum)
display "ID_all_mwh = " %20.6f f41
* f42 = ID_cf_pct; expected 69.78874315388094
scalar f42 = f40/f41*100
display "ID_cf_pct = " %20.6f f42
* f43 = IL_cf_mwh; expected 100797384.17
quietly summarize value if role == "IL_cf"
scalar f43 = r(sum)
display "IL_cf_mwh = " %20.6f f43
* f44 = IL_all_mwh; expected 149960167.13
quietly summarize value if role == "IL_all"
scalar f44 = r(sum)
display "IL_all_mwh = " %20.6f f44
* f45 = IL_cf_pct; expected 67.21610551595283
scalar f45 = f43/f44*100
display "IL_cf_pct = " %20.6f f45
* f46 = IN_cf_mwh; expected 15830702.24
quietly summarize value if role == "IN_cf"
scalar f46 = r(sum)
display "IN_cf_mwh = " %20.6f f46
* f47 = IN_all_mwh; expected 83487928.41
quietly summarize value if role == "IN_all"
scalar f47 = r(sum)
display "IN_all_mwh = " %20.6f f47
* f48 = IN_cf_pct; expected 18.961666125259654
scalar f48 = f46/f47*100
display "IN_cf_pct = " %20.6f f48
* f49 = KS_cf_mwh; expected 32769243.31
quietly summarize value if role == "KS_cf"
scalar f49 = r(sum)
display "KS_cf_mwh = " %20.6f f49
* f50 = KS_all_mwh; expected 50216569.61
quietly summarize value if role == "KS_all"
scalar f50 = r(sum)
display "KS_all_mwh = " %20.6f f50
* f51 = KS_cf_pct; expected 65.25583799231562
scalar f51 = f49/f50*100
display "KS_cf_pct = " %20.6f f51
* f52 = KY_cf_mwh; expected 5357448.21
quietly summarize value if role == "KY_cf"
scalar f52 = r(sum)
display "KY_cf_mwh = " %20.6f f52
* f53 = KY_all_mwh; expected 56350660.9
quietly summarize value if role == "KY_all"
scalar f53 = r(sum)
display "KY_all_mwh = " %20.6f f53
* f54 = KY_cf_pct; expected 9.507338732916264
scalar f54 = f52/f53*100
display "KY_cf_pct = " %20.6f f54
* f55 = LA_cf_mwh; expected 16661921.62
quietly summarize value if role == "LA_cf"
scalar f55 = r(sum)
display "LA_cf_mwh = " %20.6f f55
* f56 = LA_all_mwh; expected 83326085.61
quietly summarize value if role == "LA_all"
scalar f56 = r(sum)
display "LA_all_mwh = " %20.6f f56
* f57 = LA_cf_pct; expected 19.996045053627714
scalar f57 = f55/f56*100
display "LA_cf_pct = " %20.6f f57
* f58 = MA_cf_mwh; expected 3632105.42
quietly summarize value if role == "MA_cf"
scalar f58 = r(sum)
display "MA_cf_mwh = " %20.6f f58
* f59 = MA_all_mwh; expected 14403815.04
quietly summarize value if role == "MA_all"
scalar f59 = r(sum)
display "MA_all_mwh = " %20.6f f59
* f60 = MA_cf_pct; expected 25.216273674116827
scalar f60 = f58/f59*100
display "MA_cf_pct = " %20.6f f60
* f61 = MD_cf_mwh; expected 14589935.81
quietly summarize value if role == "MD_cf"
scalar f61 = r(sum)
display "MD_cf_mwh = " %20.6f f61
* f62 = MD_all_mwh; expected 31174244.79
quietly summarize value if role == "MD_all"
scalar f62 = r(sum)
display "MD_all_mwh = " %20.6f f62
* f63 = MD_cf_pct; expected 46.801248621362355
scalar f63 = f61/f62*100
display "MD_cf_pct = " %20.6f f63
* f64 = ME_cf_mwh; expected 5361594.45
quietly summarize value if role == "ME_cf"
scalar f64 = r(sum)
display "ME_cf_mwh = " %20.6f f64
* f65 = ME_all_mwh; expected 10962091.34
quietly summarize value if role == "ME_all"
scalar f65 = r(sum)
display "ME_all_mwh = " %20.6f f65
* f66 = ME_cf_pct; expected 48.91032453301926
scalar f66 = f64/f65*100
display "ME_cf_pct = " %20.6f f66
* f67 = MI_cf_mwh; expected 31388661.17
quietly summarize value if role == "MI_cf"
scalar f67 = r(sum)
display "MI_cf_mwh = " %20.6f f67
* f68 = MI_all_mwh; expected 93343501.56
quietly summarize value if role == "MI_all"
scalar f68 = r(sum)
display "MI_all_mwh = " %20.6f f68
* f69 = MI_cf_pct; expected 33.627044888415476
scalar f69 = f67/f68*100
display "MI_cf_pct = " %20.6f f69
* f70 = MN_cf_mwh; expected 24272106.55
quietly summarize value if role == "MN_cf"
scalar f70 = r(sum)
display "MN_cf_mwh = " %20.6f f70
* f71 = MN_all_mwh; expected 43331928.64
quietly summarize value if role == "MN_all"
scalar f71 = r(sum)
display "MN_all_mwh = " %20.6f f71
* f72 = MN_cf_pct; expected 56.01436933871956
scalar f72 = f70/f71*100
display "MN_cf_pct = " %20.6f f72
* f73 = MO_cf_mwh; expected 16880488.7
quietly summarize value if role == "MO_cf"
scalar f73 = r(sum)
display "MO_cf_mwh = " %20.6f f73
* f74 = MO_all_mwh; expected 55366572.81
quietly summarize value if role == "MO_all"
scalar f74 = r(sum)
display "MO_all_mwh = " %20.6f f74
* f75 = MO_cf_pct; expected 30.488592382137004
scalar f75 = f73/f74*100
display "MO_cf_pct = " %20.6f f75
* f76 = MS_cf_mwh; expected 10845036.02
quietly summarize value if role == "MS_cf"
scalar f76 = r(sum)
display "MS_cf_mwh = " %20.6f f76
* f77 = MS_all_mwh; expected 61388748.489999995
quietly summarize value if role == "MS_all"
scalar f77 = r(sum)
display "MS_all_mwh = " %20.6f f77
* f78 = MS_cf_pct; expected 17.66616242676232
scalar f78 = f76/f77*100
display "MS_cf_pct = " %20.6f f78
* f79 = MT_cf_mwh; expected 12583730.43
quietly summarize value if role == "MT_cf"
scalar f79 = r(sum)
display "MT_cf_mwh = " %20.6f f79
* f80 = MT_all_mwh; expected 19855074.53
quietly summarize value if role == "MT_all"
scalar f80 = r(sum)
display "MT_all_mwh = " %20.6f f80
* f81 = MT_cf_pct; expected 63.37790578920581
scalar f81 = f79/f80*100
display "MT_cf_pct = " %20.6f f81
* f82 = NC_cf_mwh; expected 44711379.37
quietly summarize value if role == "NC_cf"
scalar f82 = r(sum)
display "NC_cf_mwh = " %20.6f f82
* f83 = NC_all_mwh; expected 108362706.46
quietly summarize value if role == "NC_all"
scalar f83 = r(sum)
display "NC_all_mwh = " %20.6f f83
* f84 = NC_cf_pct; expected 41.260855169305266
scalar f84 = f82/f83*100
display "NC_cf_pct = " %20.6f f84
* f85 = ND_cf_mwh; expected 13692497.88
quietly summarize value if role == "ND_cf"
scalar f85 = r(sum)
display "ND_cf_mwh = " %20.6f f85
* f86 = ND_all_mwh; expected 33731045.22
quietly summarize value if role == "ND_all"
scalar f86 = r(sum)
display "ND_all_mwh = " %20.6f f86
* f87 = ND_cf_pct; expected 40.59316214690367
scalar f87 = f85/f86*100
display "ND_cf_pct = " %20.6f f87
* f88 = NE_cf_mwh; expected 14213534.91
quietly summarize value if role == "NE_cf"
scalar f88 = r(sum)
display "NE_cf_mwh = " %20.6f f88
* f89 = NE_all_mwh; expected 29683152.4
quietly summarize value if role == "NE_all"
scalar f89 = r(sum)
display "NE_all_mwh = " %20.6f f89
* f90 = NE_cf_pct; expected 47.884182644967325
scalar f90 = f88/f89*100
display "NE_cf_pct = " %20.6f f90
* f91 = NH_cf_mwh; expected 8256881.67
quietly summarize value if role == "NH_cf"
scalar f91 = r(sum)
display "NH_cf_mwh = " %20.6f f91
* f92 = NH_all_mwh; expected 13839797.63
quietly summarize value if role == "NH_all"
scalar f92 = r(sum)
display "NH_all_mwh = " %20.6f f92
* f93 = NH_cf_pct; expected 59.660421999971106
scalar f93 = f91/f92*100
display "NH_cf_pct = " %20.6f f93
* f94 = NJ_cf_mwh; expected 23057100.17
quietly summarize value if role == "NJ_cf"
scalar f94 = r(sum)
display "NJ_cf_mwh = " %20.6f f94
* f95 = NJ_all_mwh; expected 46608662.589999996
quietly summarize value if role == "NJ_all"
scalar f95 = r(sum)
display "NJ_all_mwh = " %20.6f f95
* f96 = NJ_cf_pct; expected 49.469559710016135
scalar f96 = f94/f95*100
display "NJ_cf_pct = " %20.6f f96
* f97 = NM_cf_mwh; expected 20385704.84
quietly summarize value if role == "NM_cf"
scalar f97 = r(sum)
display "NM_cf_mwh = " %20.6f f97
* f98 = NM_all_mwh; expected 36456452.58
quietly summarize value if role == "NM_all"
scalar f98 = r(sum)
display "NM_all_mwh = " %20.6f f98
* f99 = NM_cf_pct; expected 55.917960737583094
scalar f99 = f97/f98*100
display "NM_cf_pct = " %20.6f f99
* f100 = NV_cf_mwh; expected 12977274.74
quietly summarize value if role == "NV_cf"
scalar f100 = r(sum)
display "NV_cf_mwh = " %20.6f f100
* f101 = NV_all_mwh; expected 37322780.02
quietly summarize value if role == "NV_all"
scalar f101 = r(sum)
display "NV_all_mwh = " %20.6f f101
* f102 = NV_cf_pct; expected 34.77038616374751
scalar f102 = f100/f101*100
display "NV_cf_pct = " %20.6f f102
* f103 = NY_cf_mwh; expected 48454437.95
quietly summarize value if role == "NY_cf"
scalar f103 = r(sum)
display "NY_cf_mwh = " %20.6f f103
* f104 = NY_all_mwh; expected 102733129.75
quietly summarize value if role == "NY_all"
scalar f104 = r(sum)
display "NY_all_mwh = " %20.6f f104
* f105 = NY_cf_pct; expected 47.16534779765142
scalar f105 = f103/f104*100
display "NY_cf_pct = " %20.6f f105
* f106 = OH_cf_mwh; expected 23658794.39
quietly summarize value if role == "OH_cf"
scalar f106 = r(sum)
display "OH_cf_mwh = " %20.6f f106
* f107 = OH_all_mwh; expected 119964672.5
quietly summarize value if role == "OH_all"
scalar f107 = r(sum)
display "OH_all_mwh = " %20.6f f107
* f108 = OH_cf_pct; expected 19.721467909646485
scalar f108 = f106/f107*100
display "OH_cf_pct = " %20.6f f108
* f109 = OK_cf_mwh; expected 37320246.85
quietly summarize value if role == "OK_cf"
scalar f109 = r(sum)
display "OK_cf_mwh = " %20.6f f109
* f110 = OK_all_mwh; expected 76562785.71
quietly summarize value if role == "OK_all"
scalar f110 = r(sum)
display "OK_all_mwh = " %20.6f f110
* f111 = OK_cf_pct; expected 48.744630310813704
scalar f111 = f109/f110*100
display "OK_cf_pct = " %20.6f f111
* f112 = OR_cf_mwh; expected 33504312.88
quietly summarize value if role == "OR_cf"
scalar f112 = r(sum)
display "OR_cf_mwh = " %20.6f f112
* f113 = OR_all_mwh; expected 50071812.45
quietly summarize value if role == "OR_all"
scalar f113 = r(sum)
display "OR_all_mwh = " %20.6f f113
* f114 = OR_cf_pct; expected 66.91252271616143
scalar f114 = f112/f113*100
display "OR_cf_pct = " %20.6f f114
* f115 = PA_cf_mwh; expected 63414908.86
quietly summarize value if role == "PA_cf"
scalar f115 = r(sum)
display "PA_cf_mwh = " %20.6f f115
* f116 = PA_all_mwh; expected 188596013.01
quietly summarize value if role == "PA_all"
scalar f116 = r(sum)
display "PA_all_mwh = " %20.6f f116
* f117 = PA_cf_pct; expected 33.62473461018369
scalar f117 = f115/f116*100
display "PA_cf_pct = " %20.6f f117
* f118 = PR_cf_mwh; expected 333467.66
quietly summarize value if role == "PR_cf"
scalar f118 = r(sum)
display "PR_cf_mwh = " %20.6f f118
* f119 = PR_all_mwh; expected 12536998.67
quietly summarize value if role == "PR_all"
scalar f119 = r(sum)
display "PR_all_mwh = " %20.6f f119
* f120 = PR_cf_pct; expected 2.6598683526860416
scalar f120 = f118/f119*100
display "PR_cf_pct = " %20.6f f120
* f121 = RI_cf_mwh; expected 878111.1799999999
quietly summarize value if role == "RI_cf"
scalar f121 = r(sum)
display "RI_cf_mwh = " %20.6f f121
* f122 = RI_all_mwh; expected 6740001.05
quietly summarize value if role == "RI_all"
scalar f122 = r(sum)
display "RI_all_mwh = " %20.6f f122
* f123 = RI_cf_pct; expected 13.028353756710468
scalar f123 = f121/f122*100
display "RI_cf_pct = " %20.6f f123
* f124 = SC_cf_mwh; expected 44698770.26
quietly summarize value if role == "SC_cf"
scalar f124 = r(sum)
display "SC_cf_mwh = " %20.6f f124
* f125 = SC_all_mwh; expected 79037252.07
quietly summarize value if role == "SC_all"
scalar f125 = r(sum)
display "SC_all_mwh = " %20.6f f125
* f126 = SC_cf_pct; expected 56.55405405594335
scalar f126 = f124/f125*100
display "SC_cf_pct = " %20.6f f126
* f127 = SD_cf_mwh; expected 12809612.93
quietly summarize value if role == "SD_cf"
scalar f127 = r(sum)
display "SD_cf_mwh = " %20.6f f127
* f128 = SD_all_mwh; expected 15877403.05
quietly summarize value if role == "SD_all"
scalar f128 = r(sum)
display "SD_all_mwh = " %20.6f f128
* f129 = SD_cf_pct; expected 80.67826262053603
scalar f129 = f127/f128*100
display "SD_cf_pct = " %20.6f f129
* f130 = TN_cf_mwh; expected 37900026.11
quietly summarize value if role == "TN_cf"
scalar f130 = r(sum)
display "TN_cf_mwh = " %20.6f f130
* f131 = TN_all_mwh; expected 66675166.7
quietly summarize value if role == "TN_all"
scalar f131 = r(sum)
display "TN_all_mwh = " %20.6f f131
* f132 = TN_cf_pct; expected 56.842791680639316
scalar f132 = f130/f131*100
display "TN_cf_pct = " %20.6f f132
* f133 = TX_cf_mwh; expected 202882551.18
quietly summarize value if role == "TX_cf"
scalar f133 = r(sum)
display "TX_cf_mwh = " %20.6f f133
* f134 = TX_all_mwh; expected 484002786.75
quietly summarize value if role == "TX_all"
scalar f134 = r(sum)
display "TX_all_mwh = " %20.6f f134
* f135 = TX_cf_pct; expected 41.91764112399504
scalar f135 = f133/f134*100
display "TX_cf_pct = " %20.6f f135
* f136 = US_cf_mwh; expected 1447556849.29
quietly summarize value if role == "US_cf"
scalar f136 = r(sum)
display "US_cf_mwh = " %20.6f f136
* f137 = US_all_mwh; expected 3468022969.23
quietly summarize value if role == "US_all"
scalar f137 = r(sum)
display "US_all_mwh = " %20.6f f137
* f138 = US_cf_pct; expected 41.740117125331466
scalar f138 = f136/f137*100
display "US_cf_pct = " %20.6f f138
* f139 = UT_cf_mwh; expected 7425466.47
quietly summarize value if role == "UT_cf"
scalar f139 = r(sum)
display "UT_cf_mwh = " %20.6f f139
* f140 = UT_all_mwh; expected 29990354.78
quietly summarize value if role == "UT_all"
scalar f140 = r(sum)
display "UT_all_mwh = " %20.6f f140
* f141 = UT_cf_pct; expected 24.759515265727707
scalar f141 = f139/f140*100
display "UT_cf_pct = " %20.6f f141
* f142 = VA_cf_mwh; expected 30809093.43
quietly summarize value if role == "VA_cf"
scalar f142 = r(sum)
display "VA_cf_mwh = " %20.6f f142
* f143 = VA_all_mwh; expected 81236153.49
quietly summarize value if role == "VA_all"
scalar f143 = r(sum)
display "VA_all_mwh = " %20.6f f143
* f144 = VA_cf_pct; expected 37.92534740556437
scalar f144 = f142/f143*100
display "VA_cf_pct = " %20.6f f144
* f145 = VT_cf_mwh; expected 1177598.66
quietly summarize value if role == "VT_cf"
scalar f145 = r(sum)
display "VT_cf_mwh = " %20.6f f145
* f146 = VT_all_mwh; expected 1520586.32
quietly summarize value if role == "VT_all"
scalar f146 = r(sum)
display "VT_all_mwh = " %20.6f f146
* f147 = VT_cf_pct; expected 77.44372315542071
scalar f147 = f145/f146*100
display "VT_cf_pct = " %20.6f f147
* f148 = WA_cf_mwh; expected 73000745.88
quietly summarize value if role == "WA_cf"
scalar f148 = r(sum)
display "WA_cf_mwh = " %20.6f f148
* f149 = WA_all_mwh; expected 82551338.71
quietly summarize value if role == "WA_all"
scalar f149 = r(sum)
display "WA_all_mwh = " %20.6f f149
* f150 = WA_cf_pct; expected 88.4307232574981
scalar f150 = f148/f149*100
display "WA_cf_pct = " %20.6f f150
* f151 = WI_cf_mwh; expected 13939761.15
quietly summarize value if role == "WI_cf"
scalar f151 = r(sum)
display "WI_cf_mwh = " %20.6f f151
* f152 = WI_all_mwh; expected 48757055.79
quietly summarize value if role == "WI_all"
scalar f152 = r(sum)
display "WI_all_mwh = " %20.6f f152
* f153 = WI_cf_pct; expected 28.59024386140031
scalar f153 = f151/f152*100
display "WI_cf_pct = " %20.6f f153
* f154 = WV_cf_mwh; expected 2442713.18
quietly summarize value if role == "WV_cf"
scalar f154 = r(sum)
display "WV_cf_mwh = " %20.6f f154
* f155 = WV_all_mwh; expected 42774725.97
quietly summarize value if role == "WV_all"
scalar f155 = r(sum)
display "WV_all_mwh = " %20.6f f155
* f156 = WV_cf_pct; expected 5.7106460055715935
scalar f156 = f154/f155*100
display "WV_cf_pct = " %20.6f f156
* f157 = WY_cf_mwh; expected 11090705.41
quietly summarize value if role == "WY_cf"
scalar f157 = r(sum)
display "WY_cf_mwh = " %20.6f f157
* f158 = WY_all_mwh; expected 32165220.79
quietly summarize value if role == "WY_all"
scalar f158 = r(sum)
display "WY_all_mwh = " %20.6f f158
* f159 = WY_cf_pct; expected 34.48042680138556
scalar f159 = f157/f158*100
display "WY_cf_pct = " %20.6f f159
