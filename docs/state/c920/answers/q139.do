* Reprint the figures of question q139 of chain 920 from q139.csv (Stata; not run here).
* Which state makes the most solar power for each person who lives there?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q139.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_sun; expected 393314707.03
quietly summarize value if role == "us_sun"
scalar f1 = r(sum)
display "us_sun = " %20.6f f1
* f2 = us_pop; expected 341784857.0
quietly summarize value if role == "us_pop"
scalar f2 = r(sum)
display "us_pop = " %20.6f f2
* f3 = us_mwh_pp; expected 1.1507669195244656
scalar f3 = f1/f2
display "us_mwh_pp = " %20.6f f3
* f4 = us_kwh_pp; expected 1150.7669195244657
scalar f4 = f3*1000
display "us_kwh_pp = " %20.6f f4
* f5 = AK_sun; expected 29209.96
quietly summarize value if role == "AK_sun"
scalar f5 = r(sum)
display "AK_sun = " %20.6f f5
* f6 = AK_pop; expected 737270.0
quietly summarize value if role == "AK_pop"
scalar f6 = r(sum)
display "AK_pop = " %20.6f f6
* f7 = AK_mwh_pp; expected 0.03961908120498596
scalar f7 = f5/f6
display "AK_mwh_pp = " %20.6f f7
* f8 = AK_kwh_pp; expected 39.61908120498596
scalar f8 = f7*1000
display "AK_kwh_pp = " %20.6f f8
* f9 = AL_sun; expected 1325286.16
quietly summarize value if role == "AL_sun"
scalar f9 = r(sum)
display "AL_sun = " %20.6f f9
* f10 = AL_pop; expected 5193088.0
quietly summarize value if role == "AL_pop"
scalar f10 = r(sum)
display "AL_pop = " %20.6f f10
* f11 = AL_mwh_pp; expected 0.2552019453550565
scalar f11 = f9/f10
display "AL_mwh_pp = " %20.6f f11
* f12 = AL_kwh_pp; expected 255.20194535505652
scalar f12 = f11*1000
display "AL_kwh_pp = " %20.6f f12
* f13 = AR_sun; expected 5316282.35
quietly summarize value if role == "AR_sun"
scalar f13 = r(sum)
display "AR_sun = " %20.6f f13
* f14 = AR_pop; expected 3114791.0
quietly summarize value if role == "AR_pop"
scalar f14 = r(sum)
display "AR_pop = " %20.6f f14
* f15 = AR_mwh_pp; expected 1.7067862177590727
scalar f15 = f13/f14
display "AR_mwh_pp = " %20.6f f15
* f16 = AR_kwh_pp; expected 1706.7862177590728
scalar f16 = f15*1000
display "AR_kwh_pp = " %20.6f f16
* f17 = AZ_sun; expected 21301095.62
quietly summarize value if role == "AZ_sun"
scalar f17 = r(sum)
display "AZ_sun = " %20.6f f17
* f18 = AZ_pop; expected 7623818.0
quietly summarize value if role == "AZ_pop"
scalar f18 = r(sum)
display "AZ_pop = " %20.6f f18
* f19 = AZ_mwh_pp; expected 2.794019429634863
scalar f19 = f17/f18
display "AZ_mwh_pp = " %20.6f f19
* f20 = AZ_kwh_pp; expected 2794.0194296348627
scalar f20 = f19*1000
display "AZ_kwh_pp = " %20.6f f20
* f21 = CA_sun; expected 89294493.38
quietly summarize value if role == "CA_sun"
scalar f21 = r(sum)
display "CA_sun = " %20.6f f21
* f22 = CA_pop; expected 39355309.0
quietly summarize value if role == "CA_pop"
scalar f22 = r(sum)
display "CA_pop = " %20.6f f22
* f23 = CA_mwh_pp; expected 2.268931324614933
scalar f23 = f21/f22
display "CA_mwh_pp = " %20.6f f23
* f24 = CA_kwh_pp; expected 2268.931324614933
scalar f24 = f23*1000
display "CA_kwh_pp = " %20.6f f24
* f25 = CO_sun; expected 7845687.6
quietly summarize value if role == "CO_sun"
scalar f25 = r(sum)
display "CO_sun = " %20.6f f25
* f26 = CO_pop; expected 6012561.0
quietly summarize value if role == "CO_pop"
scalar f26 = r(sum)
display "CO_pop = " %20.6f f26
* f27 = CO_mwh_pp; expected 1.3048828278000006
scalar f27 = f25/f26
display "CO_mwh_pp = " %20.6f f27
* f28 = CO_kwh_pp; expected 1304.8828278000005
scalar f28 = f27*1000
display "CO_kwh_pp = " %20.6f f28
* f29 = CT_sun; expected 2415729.54
quietly summarize value if role == "CT_sun"
scalar f29 = r(sum)
display "CT_sun = " %20.6f f29
* f30 = CT_pop; expected 3688496.0
quietly summarize value if role == "CT_pop"
scalar f30 = r(sum)
display "CT_pop = " %20.6f f30
* f31 = CT_mwh_pp; expected 0.654936196216561
scalar f31 = f29/f30
display "CT_mwh_pp = " %20.6f f31
* f32 = CT_kwh_pp; expected 654.9361962165609
scalar f32 = f31*1000
display "CT_kwh_pp = " %20.6f f32
* f33 = DC_sun; expected 427553.03
quietly summarize value if role == "DC_sun"
scalar f33 = r(sum)
display "DC_sun = " %20.6f f33
* f34 = DC_pop; expected 693645.0
quietly summarize value if role == "DC_pop"
scalar f34 = r(sum)
display "DC_pop = " %20.6f f34
* f35 = DC_mwh_pp; expected 0.6163859467018432
scalar f35 = f33/f34
display "DC_mwh_pp = " %20.6f f35
* f36 = DC_kwh_pp; expected 616.3859467018432
scalar f36 = f35*1000
display "DC_kwh_pp = " %20.6f f36
* f37 = DE_sun; expected 393729.86
quietly summarize value if role == "DE_sun"
scalar f37 = r(sum)
display "DE_sun = " %20.6f f37
* f38 = DE_pop; expected 1059952.0
quietly summarize value if role == "DE_pop"
scalar f38 = r(sum)
display "DE_pop = " %20.6f f38
* f39 = DE_mwh_pp; expected 0.37146008498498045
scalar f39 = f37/f38
display "DE_mwh_pp = " %20.6f f39
* f40 = DE_kwh_pp; expected 371.4600849849804
scalar f40 = f39*1000
display "DE_kwh_pp = " %20.6f f40
* f41 = FL_sun; expected 30130114.43
quietly summarize value if role == "FL_sun"
scalar f41 = r(sum)
display "FL_sun = " %20.6f f41
* f42 = FL_pop; expected 23462518.0
quietly summarize value if role == "FL_pop"
scalar f42 = r(sum)
display "FL_pop = " %20.6f f42
* f43 = FL_mwh_pp; expected 1.2841807699412313
scalar f43 = f41/f42
display "FL_mwh_pp = " %20.6f f43
* f44 = FL_kwh_pp; expected 1284.1807699412313
scalar f44 = f43*1000
display "FL_kwh_pp = " %20.6f f44
* f45 = GA_sun; expected 11800123.32
quietly summarize value if role == "GA_sun"
scalar f45 = r(sum)
display "GA_sun = " %20.6f f45
* f46 = GA_pop; expected 11302748.0
quietly summarize value if role == "GA_pop"
scalar f46 = r(sum)
display "GA_pop = " %20.6f f46
* f47 = GA_mwh_pp; expected 1.0440048136966338
scalar f47 = f45/f46
display "GA_mwh_pp = " %20.6f f47
* f48 = GA_kwh_pp; expected 1044.0048136966338
scalar f48 = f47*1000
display "GA_kwh_pp = " %20.6f f48
* f49 = HI_sun; expected 2593709.83
quietly summarize value if role == "HI_sun"
scalar f49 = r(sum)
display "HI_sun = " %20.6f f49
* f50 = HI_pop; expected 1432820.0
quietly summarize value if role == "HI_pop"
scalar f50 = r(sum)
display "HI_pop = " %20.6f f50
* f51 = HI_mwh_pp; expected 1.8102133066260941
scalar f51 = f49/f50
display "HI_mwh_pp = " %20.6f f51
* f52 = HI_kwh_pp; expected 1810.2133066260942
scalar f52 = f51*1000
display "HI_kwh_pp = " %20.6f f52
* f53 = IA_sun; expected 1837937.69
quietly summarize value if role == "IA_sun"
scalar f53 = r(sum)
display "IA_sun = " %20.6f f53
* f54 = IA_pop; expected 3238387.0
quietly summarize value if role == "IA_pop"
scalar f54 = r(sum)
display "IA_pop = " %20.6f f54
* f55 = IA_mwh_pp; expected 0.5675472665867297
scalar f55 = f53/f54
display "IA_mwh_pp = " %20.6f f55
* f56 = IA_kwh_pp; expected 567.5472665867297
scalar f56 = f55*1000
display "IA_kwh_pp = " %20.6f f56
* f57 = ID_sun; expected 1938340.23
quietly summarize value if role == "ID_sun"
scalar f57 = r(sum)
display "ID_sun = " %20.6f f57
* f58 = ID_pop; expected 2029733.0
quietly summarize value if role == "ID_pop"
scalar f58 = r(sum)
display "ID_pop = " %20.6f f58
* f59 = ID_mwh_pp; expected 0.9549730087651923
scalar f59 = f57/f58
display "ID_mwh_pp = " %20.6f f59
* f60 = ID_kwh_pp; expected 954.9730087651923
scalar f60 = f59*1000
display "ID_kwh_pp = " %20.6f f60
* f61 = IL_sun; expected 8904644.07
quietly summarize value if role == "IL_sun"
scalar f61 = r(sum)
display "IL_sun = " %20.6f f61
* f62 = IL_pop; expected 12719141.0
quietly summarize value if role == "IL_pop"
scalar f62 = r(sum)
display "IL_pop = " %20.6f f62
* f63 = IL_mwh_pp; expected 0.7000979130587514
scalar f63 = f61/f62
display "IL_mwh_pp = " %20.6f f63
* f64 = IL_kwh_pp; expected 700.0979130587514
scalar f64 = f63*1000
display "IL_kwh_pp = " %20.6f f64
* f65 = IN_sun; expected 7062011.14
quietly summarize value if role == "IN_sun"
scalar f65 = r(sum)
display "IN_sun = " %20.6f f65
* f66 = IN_pop; expected 6973333.0
quietly summarize value if role == "IN_pop"
scalar f66 = r(sum)
display "IN_pop = " %20.6f f66
* f67 = IN_mwh_pp; expected 1.0127167510858868
scalar f67 = f65/f66
display "IN_mwh_pp = " %20.6f f67
* f68 = IN_kwh_pp; expected 1012.7167510858868
scalar f68 = f67*1000
display "IN_kwh_pp = " %20.6f f68
* f69 = KS_sun; expected 630901.75
quietly summarize value if role == "KS_sun"
scalar f69 = r(sum)
display "KS_sun = " %20.6f f69
* f70 = KS_pop; expected 2977220.0
quietly summarize value if role == "KS_pop"
scalar f70 = r(sum)
display "KS_pop = " %20.6f f70
* f71 = KS_mwh_pp; expected 0.21190968420204084
scalar f71 = f69/f70
display "KS_mwh_pp = " %20.6f f71
* f72 = KS_kwh_pp; expected 211.90968420204084
scalar f72 = f71*1000
display "KS_kwh_pp = " %20.6f f72
* f73 = KY_sun; expected 1805146.21
quietly summarize value if role == "KY_sun"
scalar f73 = r(sum)
display "KY_sun = " %20.6f f73
* f74 = KY_pop; expected 4606864.0
quietly summarize value if role == "KY_pop"
scalar f74 = r(sum)
display "KY_pop = " %20.6f f74
* f75 = KY_mwh_pp; expected 0.39183839809466914
scalar f75 = f73/f74
display "KY_mwh_pp = " %20.6f f75
* f76 = KY_kwh_pp; expected 391.8383980946691
scalar f76 = f75*1000
display "KY_kwh_pp = " %20.6f f76
* f77 = LA_sun; expected 2782526.95
quietly summarize value if role == "LA_sun"
scalar f77 = r(sum)
display "LA_sun = " %20.6f f77
* f78 = LA_pop; expected 4618189.0
quietly summarize value if role == "LA_pop"
scalar f78 = r(sum)
display "LA_pop = " %20.6f f78
* f79 = LA_mwh_pp; expected 0.6025147411680206
scalar f79 = f77/f78
display "LA_mwh_pp = " %20.6f f79
* f80 = LA_kwh_pp; expected 602.5147411680206
scalar f80 = f79*1000
display "LA_kwh_pp = " %20.6f f80
* f81 = MA_sun; expected 6317349.14
quietly summarize value if role == "MA_sun"
scalar f81 = r(sum)
display "MA_sun = " %20.6f f81
* f82 = MA_pop; expected 7154084.0
quietly summarize value if role == "MA_pop"
scalar f82 = r(sum)
display "MA_pop = " %20.6f f82
* f83 = MA_mwh_pp; expected 0.8830409511546132
scalar f83 = f81/f82
display "MA_mwh_pp = " %20.6f f83
* f84 = MA_kwh_pp; expected 883.0409511546133
scalar f84 = f83*1000
display "MA_kwh_pp = " %20.6f f84
* f85 = MD_sun; expected 3012754.06
quietly summarize value if role == "MD_sun"
scalar f85 = r(sum)
display "MD_sun = " %20.6f f85
* f86 = MD_pop; expected 6265347.0
quietly summarize value if role == "MD_pop"
scalar f86 = r(sum)
display "MD_pop = " %20.6f f86
* f87 = MD_mwh_pp; expected 0.48085988852652534
scalar f87 = f85/f86
display "MD_mwh_pp = " %20.6f f87
* f88 = MD_kwh_pp; expected 480.8598885265253
scalar f88 = f87*1000
display "MD_kwh_pp = " %20.6f f88
* f89 = ME_sun; expected 2828493.07
quietly summarize value if role == "ME_sun"
scalar f89 = r(sum)
display "ME_sun = " %20.6f f89
* f90 = ME_pop; expected 1414874.0
quietly summarize value if role == "ME_pop"
scalar f90 = r(sum)
display "ME_pop = " %20.6f f90
* f91 = ME_mwh_pp; expected 1.999113044695146
scalar f91 = f89/f90
display "ME_mwh_pp = " %20.6f f91
* f92 = ME_kwh_pp; expected 1999.1130446951458
scalar f92 = f91*1000
display "ME_kwh_pp = " %20.6f f92
* f93 = MI_sun; expected 3200793.74
quietly summarize value if role == "MI_sun"
scalar f93 = r(sum)
display "MI_sun = " %20.6f f93
* f94 = MI_pop; expected 10127884.0
quietly summarize value if role == "MI_pop"
scalar f94 = r(sum)
display "MI_pop = " %20.6f f94
* f95 = MI_mwh_pp; expected 0.3160377567515584
scalar f95 = f93/f94
display "MI_mwh_pp = " %20.6f f95
* f96 = MI_kwh_pp; expected 316.0377567515584
scalar f96 = f95*1000
display "MI_kwh_pp = " %20.6f f96
* f97 = MN_sun; expected 3453035.62
quietly summarize value if role == "MN_sun"
scalar f97 = r(sum)
display "MN_sun = " %20.6f f97
* f98 = MN_pop; expected 5830405.0
quietly summarize value if role == "MN_pop"
scalar f98 = r(sum)
display "MN_pop = " %20.6f f98
* f99 = MN_mwh_pp; expected 0.5922462710566418
scalar f99 = f97/f98
display "MN_mwh_pp = " %20.6f f99
* f100 = MN_kwh_pp; expected 592.2462710566418
scalar f100 = f99*1000
display "MN_kwh_pp = " %20.6f f100
* f101 = MO_sun; expected 2376094.53
quietly summarize value if role == "MO_sun"
scalar f101 = r(sum)
display "MO_sun = " %20.6f f101
* f102 = MO_pop; expected 6270541.0
quietly summarize value if role == "MO_pop"
scalar f102 = r(sum)
display "MO_pop = " %20.6f f102
* f103 = MO_mwh_pp; expected 0.37892974944267166
scalar f103 = f101/f102
display "MO_mwh_pp = " %20.6f f103
* f104 = MO_kwh_pp; expected 378.92974944267166
scalar f104 = f103*1000
display "MO_kwh_pp = " %20.6f f104
* f105 = MS_sun; expected 2914374.43
quietly summarize value if role == "MS_sun"
scalar f105 = r(sum)
display "MS_sun = " %20.6f f105
* f106 = MS_pop; expected 2954160.0
quietly summarize value if role == "MS_pop"
scalar f106 = r(sum)
display "MS_pop = " %20.6f f106
* f107 = MS_mwh_pp; expected 0.9865323577599048
scalar f107 = f105/f106
display "MS_mwh_pp = " %20.6f f107
* f108 = MS_kwh_pp; expected 986.5323577599048
scalar f108 = f107*1000
display "MS_kwh_pp = " %20.6f f108
* f109 = MT_sun; expected 498175.74
quietly summarize value if role == "MT_sun"
scalar f109 = r(sum)
display "MT_sun = " %20.6f f109
* f110 = MT_pop; expected 1144694.0
quietly summarize value if role == "MT_pop"
scalar f110 = r(sum)
display "MT_pop = " %20.6f f110
* f111 = MT_mwh_pp; expected 0.43520429040424774
scalar f111 = f109/f110
display "MT_mwh_pp = " %20.6f f111
* f112 = MT_kwh_pp; expected 435.20429040424773
scalar f112 = f111*1000
display "MT_kwh_pp = " %20.6f f112
* f113 = NC_sun; expected 13037272.14
quietly summarize value if role == "NC_sun"
scalar f113 = r(sum)
display "NC_sun = " %20.6f f113
* f114 = NC_pop; expected 11197968.0
quietly summarize value if role == "NC_pop"
scalar f114 = r(sum)
display "NC_pop = " %20.6f f114
* f115 = NC_mwh_pp; expected 1.1642533841854166
scalar f115 = f113/f114
display "NC_mwh_pp = " %20.6f f115
* f116 = NC_kwh_pp; expected 1164.2533841854165
scalar f116 = f115*1000
display "NC_kwh_pp = " %20.6f f116
* f117 = ND_sun; expected 3373.35
quietly summarize value if role == "ND_sun"
scalar f117 = r(sum)
display "ND_sun = " %20.6f f117
* f118 = ND_pop; expected 799358.0
quietly summarize value if role == "ND_pop"
scalar f118 = r(sum)
display "ND_pop = " %20.6f f118
* f119 = ND_mwh_pp; expected 0.004220074109472852
scalar f119 = f117/f118
display "ND_mwh_pp = " %20.6f f119
* f120 = ND_kwh_pp; expected 4.2200741094728516
scalar f120 = f119*1000
display "ND_kwh_pp = " %20.6f f120
* f121 = NE_sun; expected 328419.15
quietly summarize value if role == "NE_sun"
scalar f121 = r(sum)
display "NE_sun = " %20.6f f121
* f122 = NE_pop; expected 2018006.0
quietly summarize value if role == "NE_pop"
scalar f122 = r(sum)
display "NE_pop = " %20.6f f122
* f123 = NE_mwh_pp; expected 0.1627443872813064
scalar f123 = f121/f122
display "NE_mwh_pp = " %20.6f f123
* f124 = NE_kwh_pp; expected 162.74438728130642
scalar f124 = f123*1000
display "NE_kwh_pp = " %20.6f f124
* f125 = NH_sun; expected 411105.97
quietly summarize value if role == "NH_sun"
scalar f125 = r(sum)
display "NH_sun = " %20.6f f125
* f126 = NH_pop; expected 1415342.0
quietly summarize value if role == "NH_pop"
scalar f126 = r(sum)
display "NH_pop = " %20.6f f126
* f127 = NH_mwh_pp; expected 0.2904640503849953
scalar f127 = f125/f126
display "NH_mwh_pp = " %20.6f f127
* f128 = NH_kwh_pp; expected 290.4640503849953
scalar f128 = f127*1000
display "NH_kwh_pp = " %20.6f f128
* f129 = NJ_sun; expected 5280350.1
quietly summarize value if role == "NJ_sun"
scalar f129 = r(sum)
display "NJ_sun = " %20.6f f129
* f130 = NJ_pop; expected 9548215.0
quietly summarize value if role == "NJ_pop"
scalar f130 = r(sum)
display "NJ_pop = " %20.6f f130
* f131 = NJ_mwh_pp; expected 0.5530196062824307
scalar f131 = f129/f130
display "NJ_mwh_pp = " %20.6f f131
* f132 = NJ_kwh_pp; expected 553.0196062824307
scalar f132 = f131*1000
display "NJ_kwh_pp = " %20.6f f132
* f133 = NM_sun; expected 7105837.32
quietly summarize value if role == "NM_sun"
scalar f133 = r(sum)
display "NM_sun = " %20.6f f133
* f134 = NM_pop; expected 2125498.0
quietly summarize value if role == "NM_pop"
scalar f134 = r(sum)
display "NM_pop = " %20.6f f134
* f135 = NM_mwh_pp; expected 3.3431399700211433
scalar f135 = f133/f134
display "NM_mwh_pp = " %20.6f f135
* f136 = NM_kwh_pp; expected 3343.139970021143
scalar f136 = f135*1000
display "NM_kwh_pp = " %20.6f f136
* f137 = NV_sun; expected 16185330.99
quietly summarize value if role == "NV_sun"
scalar f137 = r(sum)
display "NV_sun = " %20.6f f137
* f138 = NV_pop; expected 3282188.0
quietly summarize value if role == "NV_pop"
scalar f138 = r(sum)
display "NV_pop = " %20.6f f138
* f139 = NV_mwh_pp; expected 4.93126261810719
scalar f139 = f137/f138
display "NV_mwh_pp = " %20.6f f139
* f140 = NV_kwh_pp; expected 4931.26261810719
scalar f140 = f139*1000
display "NV_kwh_pp = " %20.6f f140
* f141 = NY_sun; expected 9416104.48
quietly summarize value if role == "NY_sun"
scalar f141 = r(sum)
display "NY_sun = " %20.6f f141
* f142 = NY_pop; expected 20002427.0
quietly summarize value if role == "NY_pop"
scalar f142 = r(sum)
display "NY_pop = " %20.6f f142
* f143 = NY_mwh_pp; expected 0.47074809871822054
scalar f143 = f141/f142
display "NY_mwh_pp = " %20.6f f143
* f144 = NY_kwh_pp; expected 470.74809871822055
scalar f144 = f143*1000
display "NY_kwh_pp = " %20.6f f144
* f145 = OH_sun; expected 8621610.15
quietly summarize value if role == "OH_sun"
scalar f145 = r(sum)
display "OH_sun = " %20.6f f145
* f146 = OH_pop; expected 11900510.0
quietly summarize value if role == "OH_pop"
scalar f146 = r(sum)
display "OH_pop = " %20.6f f146
* f147 = OH_mwh_pp; expected 0.7244740057358887
scalar f147 = f145/f146
display "OH_mwh_pp = " %20.6f f147
* f148 = OH_kwh_pp; expected 724.4740057358887
scalar f148 = f147*1000
display "OH_kwh_pp = " %20.6f f148
* f149 = OK_sun; expected 984938.98
quietly summarize value if role == "OK_sun"
scalar f149 = r(sum)
display "OK_sun = " %20.6f f149
* f150 = OK_pop; expected 4123288.0
quietly summarize value if role == "OK_pop"
scalar f150 = r(sum)
display "OK_pop = " %20.6f f150
* f151 = OK_mwh_pp; expected 0.23887222527264648
scalar f151 = f149/f150
display "OK_mwh_pp = " %20.6f f151
* f152 = OK_kwh_pp; expected 238.8722252726465
scalar f152 = f151*1000
display "OK_kwh_pp = " %20.6f f152
* f153 = OR_sun; expected 3414897.83
quietly summarize value if role == "OR_sun"
scalar f153 = r(sum)
display "OR_sun = " %20.6f f153
* f154 = OR_pop; expected 4273586.0
quietly summarize value if role == "OR_pop"
scalar f154 = r(sum)
display "OR_pop = " %20.6f f154
* f155 = OR_mwh_pp; expected 0.7990708107898145
scalar f155 = f153/f154
display "OR_mwh_pp = " %20.6f f155
* f156 = OR_kwh_pp; expected 799.0708107898145
scalar f156 = f155*1000
display "OR_kwh_pp = " %20.6f f156
* f157 = PA_sun; expected 3150342.31
quietly summarize value if role == "PA_sun"
scalar f157 = r(sum)
display "PA_sun = " %20.6f f157
* f158 = PA_pop; expected 13059432.0
quietly summarize value if role == "PA_pop"
scalar f158 = r(sum)
display "PA_pop = " %20.6f f158
* f159 = PA_mwh_pp; expected 0.24123118907468563
scalar f159 = f157/f158
display "PA_mwh_pp = " %20.6f f159
* f160 = PA_kwh_pp; expected 241.23118907468563
scalar f160 = f159*1000
display "PA_kwh_pp = " %20.6f f160
* f161 = RI_sun; expected 1005433.9
quietly summarize value if role == "RI_sun"
scalar f161 = r(sum)
display "RI_sun = " %20.6f f161
* f162 = RI_pop; expected 1114521.0
quietly summarize value if role == "RI_pop"
scalar f162 = r(sum)
display "RI_pop = " %20.6f f162
* f163 = RI_mwh_pp; expected 0.9021219878315438
scalar f163 = f161/f162
display "RI_mwh_pp = " %20.6f f163
* f164 = RI_kwh_pp; expected 902.1219878315438
scalar f164 = f163*1000
display "RI_kwh_pp = " %20.6f f164
* f165 = SC_sun; expected 3888935.02
quietly summarize value if role == "SC_sun"
scalar f165 = r(sum)
display "SC_sun = " %20.6f f165
* f166 = SC_pop; expected 5570274.0
quietly summarize value if role == "SC_pop"
scalar f166 = r(sum)
display "SC_pop = " %20.6f f166
* f167 = SC_mwh_pp; expected 0.6981586579044406
scalar f167 = f165/f166
display "SC_mwh_pp = " %20.6f f167
* f168 = SC_kwh_pp; expected 698.1586579044407
scalar f168 = f167*1000
display "SC_kwh_pp = " %20.6f f168
* f169 = SD_sun; expected 456000.05
quietly summarize value if role == "SD_sun"
scalar f169 = r(sum)
display "SD_sun = " %20.6f f169
* f170 = SD_pop; expected 935094.0
quietly summarize value if role == "SD_pop"
scalar f170 = r(sum)
display "SD_pop = " %20.6f f170
* f171 = SD_mwh_pp; expected 0.4876515623028273
scalar f171 = f169/f170
display "SD_mwh_pp = " %20.6f f171
* f172 = SD_kwh_pp; expected 487.6515623028273
scalar f172 = f171*1000
display "SD_kwh_pp = " %20.6f f172
* f173 = TN_sun; expected 1361609.58
quietly summarize value if role == "TN_sun"
scalar f173 = r(sum)
display "TN_sun = " %20.6f f173
* f174 = TN_pop; expected 7315076.0
quietly summarize value if role == "TN_pop"
scalar f174 = r(sum)
display "TN_pop = " %20.6f f174
* f175 = TN_mwh_pp; expected 0.18613744819602696
scalar f175 = f173/f174
display "TN_mwh_pp = " %20.6f f175
* f176 = TN_kwh_pp; expected 186.13744819602695
scalar f176 = f175*1000
display "TN_kwh_pp = " %20.6f f176
* f177 = TX_sun; expected 71469939.17999999
quietly summarize value if role == "TX_sun"
scalar f177 = r(sum)
display "TX_sun = " %20.6f f177
* f178 = TX_pop; expected 31709821.0
quietly summarize value if role == "TX_pop"
scalar f178 = r(sum)
display "TX_pop = " %20.6f f178
* f179 = TX_mwh_pp; expected 2.253873939559608
scalar f179 = f177/f178
display "TX_mwh_pp = " %20.6f f179
* f180 = TX_kwh_pp; expected 2253.873939559608
scalar f180 = f179*1000
display "TX_kwh_pp = " %20.6f f180
* f181 = UT_sun; expected 7724429.64
quietly summarize value if role == "UT_sun"
scalar f181 = r(sum)
display "UT_sun = " %20.6f f181
* f182 = UT_pop; expected 3538904.0
quietly summarize value if role == "UT_pop"
scalar f182 = r(sum)
display "UT_pop = " %20.6f f182
* f183 = UT_mwh_pp; expected 2.1827180505602866
scalar f183 = f181/f182
display "UT_mwh_pp = " %20.6f f183
* f184 = UT_kwh_pp; expected 2182.7180505602864
scalar f184 = f183*1000
display "UT_kwh_pp = " %20.6f f184
* f185 = VA_sun; expected 9973344.68
quietly summarize value if role == "VA_sun"
scalar f185 = r(sum)
display "VA_sun = " %20.6f f185
* f186 = VA_pop; expected 8880107.0
quietly summarize value if role == "VA_pop"
scalar f186 = r(sum)
display "VA_pop = " %20.6f f186
* f187 = VA_mwh_pp; expected 1.1231108679208481
scalar f187 = f185/f186
display "VA_mwh_pp = " %20.6f f187
* f188 = VA_kwh_pp; expected 1123.110867920848
scalar f188 = f187*1000
display "VA_kwh_pp = " %20.6f f188
* f189 = VT_sun; expected 458651.33999999997
quietly summarize value if role == "VT_sun"
scalar f189 = r(sum)
display "VT_sun = " %20.6f f189
* f190 = VT_pop; expected 644663.0
quietly summarize value if role == "VT_pop"
scalar f190 = r(sum)
display "VT_pop = " %20.6f f190
* f191 = VT_mwh_pp; expected 0.7114590724145794
scalar f191 = f189/f190
display "VT_mwh_pp = " %20.6f f191
* f192 = VT_kwh_pp; expected 711.4590724145794
scalar f192 = f191*1000
display "VT_kwh_pp = " %20.6f f192
* f193 = WA_sun; expected 1350224.79
quietly summarize value if role == "WA_sun"
scalar f193 = r(sum)
display "WA_sun = " %20.6f f193
* f194 = WA_pop; expected 8001020.0
quietly summarize value if role == "WA_pop"
scalar f194 = r(sum)
display "WA_pop = " %20.6f f194
* f195 = WA_mwh_pp; expected 0.16875658228575857
scalar f195 = f193/f194
display "WA_mwh_pp = " %20.6f f195
* f196 = WA_kwh_pp; expected 168.75658228575858
scalar f196 = f195*1000
display "WA_kwh_pp = " %20.6f f196
* f197 = WI_sun; expected 4400591.64
quietly summarize value if role == "WI_sun"
scalar f197 = r(sum)
display "WI_sun = " %20.6f f197
* f198 = WI_pop; expected 5972787.0
quietly summarize value if role == "WI_pop"
scalar f198 = r(sum)
display "WI_pop = " %20.6f f198
* f199 = WI_mwh_pp; expected 0.7367735765564718
scalar f199 = f197/f198
display "WI_mwh_pp = " %20.6f f199
* f200 = WI_kwh_pp; expected 736.7735765564718
scalar f200 = f199*1000
display "WI_kwh_pp = " %20.6f f200
* f201 = WV_sun; expected 313321.9
quietly summarize value if role == "WV_sun"
scalar f201 = r(sum)
display "WV_sun = " %20.6f f201
* f202 = WV_pop; expected 1766147.0
quietly summarize value if role == "WV_pop"
scalar f202 = r(sum)
display "WV_pop = " %20.6f f202
* f203 = WV_mwh_pp; expected 0.17740420248144692
scalar f203 = f201/f202
display "WV_mwh_pp = " %20.6f f203
* f204 = WV_kwh_pp; expected 177.40420248144693
scalar f204 = f203*1000
display "WV_kwh_pp = " %20.6f f204
* f205 = WY_sun; expected 537049.09
quietly summarize value if role == "WY_sun"
scalar f205 = r(sum)
display "WY_sun = " %20.6f f205
* f206 = WY_pop; expected 588753.0
quietly summarize value if role == "WY_pop"
scalar f206 = r(sum)
display "WY_pop = " %20.6f f206
* f207 = WY_mwh_pp; expected 0.9121806428162573
scalar f207 = f205/f206
display "WY_mwh_pp = " %20.6f f207
* f208 = WY_kwh_pp; expected 912.1806428162573
scalar f208 = f207*1000
display "WY_kwh_pp = " %20.6f f208
