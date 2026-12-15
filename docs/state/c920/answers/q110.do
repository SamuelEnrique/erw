* Reprint the figures of question q110 of chain 920 from q110.csv (Stata; not run here).
* How many hours without power did the average customer have in a year, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q110.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_cm; expected 35325799498.2937
quietly summarize value if role == "us_cm"
scalar f1 = r(sum)
display "us_cm = " %20.6f f1
* f2 = us_cu; expected 131245265.1
quietly summarize value if role == "us_cu"
scalar f2 = r(sum)
display "us_cu = " %20.6f f2
* f3 = us_min; expected 269.1586585723899
scalar f3 = f1/f2
display "us_min = " %20.6f f3
* f4 = us_hours; expected 4.4859776428731655
scalar f4 = f3*0.016666666666666666
display "us_hours = " %20.6f f4
* f5 = AK_cm; expected 161616183.78599998
quietly summarize value if role == "AK_cm"
scalar f5 = r(sum)
display "AK_cm = " %20.6f f5
* f6 = AK_cu; expected 286815.0
quietly summarize value if role == "AK_cu"
scalar f6 = r(sum)
display "AK_cu = " %20.6f f6
* f7 = AK_min; expected 563.4858141519794
scalar f7 = f5/f6
display "AK_min = " %20.6f f7
* f8 = AK_hours; expected 9.391430235866324
scalar f8 = f7*0.016666666666666666
display "AK_hours = " %20.6f f8
* f9 = AL_cm; expected 115679490.9466
quietly summarize value if role == "AL_cm"
scalar f9 = r(sum)
display "AL_cm = " %20.6f f9
* f10 = AL_cu; expected 428051.0
quietly summarize value if role == "AL_cu"
scalar f10 = r(sum)
display "AL_cu = " %20.6f f10
* f11 = AL_min; expected 270.24698212736337
scalar f11 = f9/f10
display "AL_min = " %20.6f f11
* f12 = AL_hours; expected 4.504116368789389
scalar f12 = f11*0.016666666666666666
display "AL_hours = " %20.6f f12
* f13 = AR_cm; expected 678212866.481
quietly summarize value if role == "AR_cm"
scalar f13 = r(sum)
display "AR_cm = " %20.6f f13
* f14 = AR_cu; expected 1429225.0
quietly summarize value if role == "AR_cu"
scalar f14 = r(sum)
display "AR_cu = " %20.6f f14
* f15 = AR_min; expected 474.53190818870365
scalar f15 = f13/f14
display "AR_min = " %20.6f f15
* f16 = AR_hours; expected 7.908865136478394
scalar f16 = f15*0.016666666666666666
display "AR_hours = " %20.6f f16
* f17 = AZ_cm; expected 232459239.463
quietly summarize value if role == "AZ_cm"
scalar f17 = r(sum)
display "AZ_cm = " %20.6f f17
* f18 = AZ_cu; expected 3384796.0
quietly summarize value if role == "AZ_cu"
scalar f18 = r(sum)
display "AZ_cu = " %20.6f f18
* f19 = AZ_min; expected 68.67747405249828
scalar f19 = f17/f18
display "AZ_min = " %20.6f f19
* f20 = AZ_hours; expected 1.144624567541638
scalar f20 = f19*0.016666666666666666
display "AZ_hours = " %20.6f f20
* f21 = CA_cm; expected 5430294410.592999
quietly summarize value if role == "CA_cm"
scalar f21 = r(sum)
display "CA_cm = " %20.6f f21
* f22 = CA_cu; expected 15156099.0
quietly summarize value if role == "CA_cu"
scalar f22 = r(sum)
display "CA_cu = " %20.6f f22
* f23 = CA_min; expected 358.2910358788894
scalar f23 = f21/f22
display "CA_min = " %20.6f f23
* f24 = CA_hours; expected 5.971517264648156
scalar f24 = f23*0.016666666666666666
display "CA_hours = " %20.6f f24
* f25 = CO_cm; expected 762118630.926
quietly summarize value if role == "CO_cm"
scalar f25 = r(sum)
display "CO_cm = " %20.6f f25
* f26 = CO_cu; expected 2796602.0
quietly summarize value if role == "CO_cu"
scalar f26 = r(sum)
display "CO_cu = " %20.6f f26
* f27 = CO_min; expected 272.51594289283923
scalar f27 = f25/f26
display "CO_min = " %20.6f f27
* f28 = CO_hours; expected 4.541932381547321
scalar f28 = f27*0.016666666666666666
display "CO_hours = " %20.6f f28
* f29 = CT_cm; expected 321906479.5
quietly summarize value if role == "CT_cm"
scalar f29 = r(sum)
display "CT_cm = " %20.6f f29
* f30 = CT_cu; expected 1732728.0
quietly summarize value if role == "CT_cu"
scalar f30 = r(sum)
display "CT_cu = " %20.6f f30
* f31 = CT_min; expected 185.78015678167606
scalar f31 = f29/f30
display "CT_min = " %20.6f f31
* f32 = CT_hours; expected 3.0963359463612674
scalar f32 = f31*0.016666666666666666
display "CT_hours = " %20.6f f32
* f33 = DC_cm; expected 17497831.68
quietly summarize value if role == "DC_cm"
scalar f33 = r(sum)
display "DC_cm = " %20.6f f33
* f34 = DC_cu; expected 347904.0
quietly summarize value if role == "DC_cu"
scalar f34 = r(sum)
display "DC_cu = " %20.6f f34
* f35 = DC_min; expected 50.295
scalar f35 = f33/f34
display "DC_min = " %20.6f f35
* f36 = DC_hours; expected 0.83825
scalar f36 = f35*0.016666666666666666
display "DC_hours = " %20.6f f36
* f37 = DE_cm; expected 49334949.598
quietly summarize value if role == "DE_cm"
scalar f37 = r(sum)
display "DE_cm = " %20.6f f37
* f38 = DE_cu; expected 474613.0
quietly summarize value if role == "DE_cu"
scalar f38 = r(sum)
display "DE_cu = " %20.6f f38
* f39 = DE_min; expected 103.947741840194
scalar f39 = f37/f38
display "DE_min = " %20.6f f39
* f40 = DE_hours; expected 1.7324623640032333
scalar f40 = f39*0.016666666666666666
display "DE_hours = " %20.6f f40
* f41 = FL_cm; expected 731764034.986
quietly summarize value if role == "FL_cm"
scalar f41 = r(sum)
display "FL_cm = " %20.6f f41
* f42 = FL_cu; expected 10070491.4
quietly summarize value if role == "FL_cu"
scalar f42 = r(sum)
display "FL_cu = " %20.6f f42
* f43 = FL_min; expected 72.66418349614995
scalar f43 = f41/f42
display "FL_min = " %20.6f f43
* f44 = FL_hours; expected 1.2110697249358324
scalar f44 = f43*0.016666666666666666
display "FL_hours = " %20.6f f44
* f45 = GA_cm; expected 1308474355.0876
quietly summarize value if role == "GA_cm"
scalar f45 = r(sum)
display "GA_cm = " %20.6f f45
* f46 = GA_cu; expected 4866140.3
quietly summarize value if role == "GA_cu"
scalar f46 = r(sum)
display "GA_cu = " %20.6f f46
* f47 = GA_min; expected 268.8936763881633
scalar f47 = f45/f46
display "GA_min = " %20.6f f47
* f48 = GA_hours; expected 4.481561273136055
scalar f48 = f47*0.016666666666666666
display "GA_hours = " %20.6f f48
* f49 = HI_cm; expected 11897347.4
quietly summarize value if role == "HI_cm"
scalar f49 = r(sum)
display "HI_cm = " %20.6f f49
* f50 = HI_cu; expected 35470.0
quietly summarize value if role == "HI_cu"
scalar f50 = r(sum)
display "HI_cu = " %20.6f f50
* f51 = HI_min; expected 335.42
scalar f51 = f49/f50
display "HI_min = " %20.6f f51
* f52 = HI_hours; expected 5.590333333333334
scalar f52 = f51*0.016666666666666666
display "HI_hours = " %20.6f f52
* f53 = IA_cm; expected 167676980.926
quietly summarize value if role == "IA_cm"
scalar f53 = r(sum)
display "IA_cm = " %20.6f f53
* f54 = IA_cu; expected 915285.0
quietly summarize value if role == "IA_cu"
scalar f54 = r(sum)
display "IA_cu = " %20.6f f54
* f55 = IA_min; expected 183.19646987113305
scalar f55 = f53/f54
display "IA_min = " %20.6f f55
* f56 = IA_hours; expected 3.0532744978522173
scalar f56 = f55*0.016666666666666666
display "IA_hours = " %20.6f f56
* f57 = ID_cm; expected 283922737.27
quietly summarize value if role == "ID_cm"
scalar f57 = r(sum)
display "ID_cm = " %20.6f f57
* f58 = ID_cu; expected 974392.0
quietly summarize value if role == "ID_cu"
scalar f58 = r(sum)
display "ID_cu = " %20.6f f58
* f59 = ID_min; expected 291.38451184944046
scalar f59 = f57/f58
display "ID_min = " %20.6f f59
* f60 = ID_hours; expected 4.856408530824008
scalar f60 = f59*0.016666666666666666
display "ID_hours = " %20.6f f60
* f61 = IL_cm; expected 845508669.665
quietly summarize value if role == "IL_cm"
scalar f61 = r(sum)
display "IL_cm = " %20.6f f61
* f62 = IL_cu; expected 5800427.9
quietly summarize value if role == "IL_cu"
scalar f62 = r(sum)
display "IL_cu = " %20.6f f62
* f63 = IL_min; expected 145.76660278201197
scalar f63 = f61/f62
display "IL_min = " %20.6f f63
* f64 = IL_hours; expected 2.4294433797001993
scalar f64 = f63*0.016666666666666666
display "IL_hours = " %20.6f f64
* f65 = IN_cm; expected 1181059277.808
quietly summarize value if role == "IN_cm"
scalar f65 = r(sum)
display "IN_cm = " %20.6f f65
* f66 = IN_cu; expected 3116110.0
quietly summarize value if role == "IN_cu"
scalar f66 = r(sum)
display "IN_cu = " %20.6f f66
* f67 = IN_min; expected 379.01719702064435
scalar f67 = f65/f66
display "IN_min = " %20.6f f67
* f68 = IN_hours; expected 6.316953283677406
scalar f68 = f67*0.016666666666666666
display "IN_hours = " %20.6f f68
* f69 = KS_cm; expected 246125696.683
quietly summarize value if role == "KS_cm"
scalar f69 = r(sum)
display "KS_cm = " %20.6f f69
* f70 = KS_cu; expected 1276721.0
quietly summarize value if role == "KS_cu"
scalar f70 = r(sum)
display "KS_cu = " %20.6f f70
* f71 = KS_min; expected 192.77954751507966
scalar f71 = f69/f70
display "KS_min = " %20.6f f71
* f72 = KS_hours; expected 3.2129924585846608
scalar f72 = f71*0.016666666666666666
display "KS_hours = " %20.6f f72
* f73 = KY_cm; expected 901285686.641
quietly summarize value if role == "KY_cm"
scalar f73 = r(sum)
display "KY_cm = " %20.6f f73
* f74 = KY_cu; expected 2274187.0
quietly summarize value if role == "KY_cu"
scalar f74 = r(sum)
display "KY_cu = " %20.6f f74
* f75 = KY_min; expected 396.3111593905866
scalar f75 = f73/f74
display "KY_min = " %20.6f f75
* f76 = KY_hours; expected 6.60518598984311
scalar f76 = f75*0.016666666666666666
display "KY_hours = " %20.6f f76
* f77 = LA_cm; expected 490864483.714
quietly summarize value if role == "LA_cm"
scalar f77 = r(sum)
display "LA_cm = " %20.6f f77
* f78 = LA_cu; expected 1807077.0
quietly summarize value if role == "LA_cu"
scalar f78 = r(sum)
display "LA_cu = " %20.6f f78
* f79 = LA_min; expected 271.6345145857094
scalar f79 = f77/f78
display "LA_min = " %20.6f f79
* f80 = LA_hours; expected 4.527241909761823
scalar f80 = f79*0.016666666666666666
display "LA_hours = " %20.6f f80
* f81 = MA_cm; expected 375843218.34400004
quietly summarize value if role == "MA_cm"
scalar f81 = r(sum)
display "MA_cm = " %20.6f f81
* f82 = MA_cu; expected 3076191.0
quietly summarize value if role == "MA_cu"
scalar f82 = r(sum)
display "MA_cu = " %20.6f f82
* f83 = MA_min; expected 122.17811518985656
scalar f83 = f81/f82
display "MA_min = " %20.6f f83
* f84 = MA_hours; expected 2.0363019198309424
scalar f84 = f83*0.016666666666666666
display "MA_hours = " %20.6f f84
* f85 = MD_cm; expected 481864617.92200005
quietly summarize value if role == "MD_cm"
scalar f85 = r(sum)
display "MD_cm = " %20.6f f85
* f86 = MD_cu; expected 2702635.0
quietly summarize value if role == "MD_cu"
scalar f86 = r(sum)
display "MD_cu = " %20.6f f86
* f87 = MD_min; expected 178.2943749052314
scalar f87 = f85/f86
display "MD_min = " %20.6f f87
* f88 = MD_hours; expected 2.9715729150871897
scalar f88 = f87*0.016666666666666666
display "MD_hours = " %20.6f f88
* f89 = ME_cm; expected 314180055.985
quietly summarize value if role == "ME_cm"
scalar f89 = r(sum)
display "ME_cm = " %20.6f f89
* f90 = ME_cu; expected 864575.0
quietly summarize value if role == "ME_cu"
scalar f90 = r(sum)
display "ME_cu = " %20.6f f90
* f91 = ME_min; expected 363.39248299453493
scalar f91 = f89/f90
display "ME_min = " %20.6f f91
* f92 = ME_hours; expected 6.056541383242249
scalar f92 = f91*0.016666666666666666
display "ME_hours = " %20.6f f92
* f93 = MI_cm; expected 2937565622.35
quietly summarize value if role == "MI_cm"
scalar f93 = r(sum)
display "MI_cm = " %20.6f f93
* f94 = MI_cu; expected 4826558.0
quietly summarize value if role == "MI_cu"
scalar f94 = r(sum)
display "MI_cu = " %20.6f f94
* f95 = MI_min; expected 608.6253645662188
scalar f95 = f93/f94
display "MI_min = " %20.6f f95
* f96 = MI_hours; expected 10.143756076103646
scalar f96 = f95*0.016666666666666666
display "MI_hours = " %20.6f f96
* f97 = MN_cm; expected 459279950.3166
quietly summarize value if role == "MN_cm"
scalar f97 = r(sum)
display "MN_cm = " %20.6f f97
* f98 = MN_cu; expected 2523977.3
quietly summarize value if role == "MN_cu"
scalar f98 = r(sum)
display "MN_cu = " %20.6f f98
* f99 = MN_min; expected 181.96675156967538
scalar f99 = f97/f98
display "MN_min = " %20.6f f99
* f100 = MN_hours; expected 3.032779192827923
scalar f100 = f99*0.016666666666666666
display "MN_hours = " %20.6f f100
* f101 = MO_cm; expected 1295929570.24
quietly summarize value if role == "MO_cm"
scalar f101 = r(sum)
display "MO_cm = " %20.6f f101
* f102 = MO_cu; expected 2780992.6
quietly summarize value if role == "MO_cu"
scalar f102 = r(sum)
display "MO_cu = " %20.6f f102
* f103 = MO_min; expected 465.995332112714
scalar f103 = f101/f102
display "MO_min = " %20.6f f103
* f104 = MO_hours; expected 7.766588868545233
scalar f104 = f103*0.016666666666666666
display "MO_hours = " %20.6f f104
* f105 = MS_cm; expected 582247346.6452
quietly summarize value if role == "MS_cm"
scalar f105 = r(sum)
display "MS_cm = " %20.6f f105
* f106 = MS_cu; expected 1110277.2
quietly summarize value if role == "MS_cu"
scalar f106 = r(sum)
display "MS_cu = " %20.6f f106
* f107 = MS_min; expected 524.4161968247209
scalar f107 = f105/f106
display "MS_min = " %20.6f f107
* f108 = MS_hours; expected 8.740269947078682
scalar f108 = f107*0.016666666666666666
display "MS_hours = " %20.6f f108
* f109 = MT_cm; expected 146207717.247
quietly summarize value if role == "MT_cm"
scalar f109 = r(sum)
display "MT_cm = " %20.6f f109
* f110 = MT_cu; expected 510555.0
quietly summarize value if role == "MT_cu"
scalar f110 = r(sum)
display "MT_cu = " %20.6f f110
* f111 = MT_min; expected 286.37016040779156
scalar f111 = f109/f110
display "MT_min = " %20.6f f111
* f112 = MT_hours; expected 4.772836006796526
scalar f112 = f111*0.016666666666666666
display "MT_hours = " %20.6f f112
* f113 = NC_cm; expected 1024793913.3149999
quietly summarize value if role == "NC_cm"
scalar f113 = r(sum)
display "NC_cm = " %20.6f f113
* f114 = NC_cu; expected 5352738.7
quietly summarize value if role == "NC_cu"
scalar f114 = r(sum)
display "NC_cu = " %20.6f f114
* f115 = NC_min; expected 191.45225850740667
scalar f115 = f113/f114
display "NC_min = " %20.6f f115
* f116 = NC_hours; expected 3.1908709751234445
scalar f116 = f115*0.016666666666666666
display "NC_hours = " %20.6f f116
* f117 = ND_cm; expected 87390055.454
quietly summarize value if role == "ND_cm"
scalar f117 = r(sum)
display "ND_cm = " %20.6f f117
* f118 = ND_cu; expected 412043.0
quietly summarize value if role == "ND_cu"
scalar f118 = r(sum)
display "ND_cu = " %20.6f f118
* f119 = ND_min; expected 212.08964951230817
scalar f119 = f117/f118
display "ND_min = " %20.6f f119
* f120 = ND_hours; expected 3.534827491871803
scalar f120 = f119*0.016666666666666666
display "ND_hours = " %20.6f f120
* f121 = NE_cm; expected 411340319.549
quietly summarize value if role == "NE_cm"
scalar f121 = r(sum)
display "NE_cm = " %20.6f f121
* f122 = NE_cu; expected 757833.0
quietly summarize value if role == "NE_cu"
scalar f122 = r(sum)
display "NE_cu = " %20.6f f122
* f123 = NE_min; expected 542.7849137593639
scalar f123 = f121/f122
display "NE_min = " %20.6f f123
* f124 = NE_hours; expected 9.046415229322731
scalar f124 = f123*0.016666666666666666
display "NE_hours = " %20.6f f124
* f125 = NH_cm; expected 103036907.02
quietly summarize value if role == "NH_cm"
scalar f125 = r(sum)
display "NH_cm = " %20.6f f125
* f126 = NH_cu; expected 683695.0
quietly summarize value if role == "NH_cu"
scalar f126 = r(sum)
display "NH_cu = " %20.6f f126
* f127 = NH_min; expected 150.70595370742802
scalar f127 = f125/f126
display "NH_min = " %20.6f f127
* f128 = NH_hours; expected 2.5117658951238004
scalar f128 = f127*0.016666666666666666
display "NH_hours = " %20.6f f128
* f129 = NJ_cm; expected 667120305.94
quietly summarize value if role == "NJ_cm"
scalar f129 = r(sum)
display "NJ_cm = " %20.6f f129
* f130 = NJ_cu; expected 4301741.0
quietly summarize value if role == "NJ_cu"
scalar f130 = r(sum)
display "NJ_cu = " %20.6f f130
* f131 = NJ_min; expected 155.0814672338479
scalar f131 = f129/f130
display "NJ_min = " %20.6f f131
* f132 = NJ_hours; expected 2.5846911205641314
scalar f132 = f131*0.016666666666666666
display "NJ_hours = " %20.6f f132
* f133 = NM_cm; expected 155566160.394
quietly summarize value if role == "NM_cm"
scalar f133 = r(sum)
display "NM_cm = " %20.6f f133
* f134 = NM_cu; expected 960611.0
quietly summarize value if role == "NM_cu"
scalar f134 = r(sum)
display "NM_cu = " %20.6f f134
* f135 = NM_min; expected 161.94501249100833
scalar f135 = f133/f134
display "NM_min = " %20.6f f135
* f136 = NM_hours; expected 2.6990835415168055
scalar f136 = f135*0.016666666666666666
display "NM_hours = " %20.6f f136
* f137 = NV_cm; expected 200103886.62
quietly summarize value if role == "NV_cm"
scalar f137 = r(sum)
display "NV_cm = " %20.6f f137
* f138 = NV_cu; expected 1565800.0
quietly summarize value if role == "NV_cu"
scalar f138 = r(sum)
display "NV_cu = " %20.6f f138
* f139 = NV_min; expected 127.79658105760633
scalar f139 = f137/f138
display "NV_min = " %20.6f f139
* f140 = NV_hours; expected 2.129943017626772
scalar f140 = f139*0.016666666666666666
display "NV_hours = " %20.6f f140
* f141 = NY_cm; expected 505034046.051
quietly summarize value if role == "NY_cm"
scalar f141 = r(sum)
display "NY_cm = " %20.6f f141
* f142 = NY_cu; expected 2045998.0
quietly summarize value if role == "NY_cu"
scalar f142 = r(sum)
display "NY_cu = " %20.6f f142
* f143 = NY_min; expected 246.83995099262071
scalar f143 = f141/f142
display "NY_min = " %20.6f f143
* f144 = NY_hours; expected 4.113999183210345
scalar f144 = f143*0.016666666666666666
display "NY_hours = " %20.6f f144
* f145 = OH_cm; expected 1150872122.2089999
quietly summarize value if role == "OH_cm"
scalar f145 = r(sum)
display "OH_cm = " %20.6f f145
* f146 = OH_cu; expected 5601440.0
quietly summarize value if role == "OH_cu"
scalar f146 = r(sum)
display "OH_cu = " %20.6f f146
* f147 = OH_min; expected 205.4600463825373
scalar f147 = f145/f146
display "OH_min = " %20.6f f147
* f148 = OH_hours; expected 3.4243341063756216
scalar f148 = f147*0.016666666666666666
display "OH_hours = " %20.6f f148
* f149 = OK_cm; expected 303676065.87
quietly summarize value if role == "OK_cm"
scalar f149 = r(sum)
display "OK_cm = " %20.6f f149
* f150 = OK_cu; expected 1022350.0
quietly summarize value if role == "OK_cu"
scalar f150 = r(sum)
display "OK_cu = " %20.6f f150
* f151 = OK_min; expected 297.03728260380495
scalar f151 = f149/f150
display "OK_min = " %20.6f f151
* f152 = OK_hours; expected 4.950621376730083
scalar f152 = f151*0.016666666666666666
display "OK_hours = " %20.6f f152
* f153 = OR_cm; expected 572082924.713
quietly summarize value if role == "OR_cm"
scalar f153 = r(sum)
display "OR_cm = " %20.6f f153
* f154 = OR_cu; expected 1891922.0
quietly summarize value if role == "OR_cu"
scalar f154 = r(sum)
display "OR_cu = " %20.6f f154
* f155 = OR_min; expected 302.3818765852927
scalar f155 = f153/f154
display "OR_min = " %20.6f f155
* f156 = OR_hours; expected 5.039697943088211
scalar f156 = f155*0.016666666666666666
display "OR_hours = " %20.6f f156
* f157 = PA_cm; expected 2203924282.2999997
quietly summarize value if role == "PA_cm"
scalar f157 = r(sum)
display "PA_cm = " %20.6f f157
* f158 = PA_cu; expected 5335766.0
quietly summarize value if role == "PA_cu"
scalar f158 = r(sum)
display "PA_cu = " %20.6f f158
* f159 = PA_min; expected 413.04740168515633
scalar f159 = f157/f158
display "PA_min = " %20.6f f159
* f160 = PA_hours; expected 6.884123361419272
scalar f160 = f159*0.016666666666666666
display "PA_hours = " %20.6f f160
* f161 = RI_cm; expected 94155400.44999999
quietly summarize value if role == "RI_cm"
scalar f161 = r(sum)
display "RI_cm = " %20.6f f161
* f162 = RI_cu; expected 514651.0
quietly summarize value if role == "RI_cu"
scalar f162 = r(sum)
display "RI_cu = " %20.6f f162
* f163 = RI_min; expected 182.95
scalar f163 = f161/f162
display "RI_min = " %20.6f f163
* f164 = RI_hours; expected 3.0491666666666664
scalar f164 = f163*0.016666666666666666
display "RI_hours = " %20.6f f164
* f165 = SC_cm; expected 444354259.486
quietly summarize value if role == "SC_cm"
scalar f165 = r(sum)
display "SC_cm = " %20.6f f165
* f166 = SC_cu; expected 2905071.0
quietly summarize value if role == "SC_cu"
scalar f166 = r(sum)
display "SC_cu = " %20.6f f166
* f167 = SC_min; expected 152.95814094939504
scalar f167 = f165/f166
display "SC_min = " %20.6f f167
* f168 = SC_hours; expected 2.549302349156584
scalar f168 = f167*0.016666666666666666
display "SC_hours = " %20.6f f168
* f169 = SD_cm; expected 108483040.76
quietly summarize value if role == "SD_cm"
scalar f169 = r(sum)
display "SD_cm = " %20.6f f169
* f170 = SD_cu; expected 381659.0
quietly summarize value if role == "SD_cu"
scalar f170 = r(sum)
display "SD_cu = " %20.6f f170
* f171 = SD_min; expected 284.2407509321148
scalar f171 = f169/f170
display "SD_min = " %20.6f f171
* f172 = SD_hours; expected 4.73734584886858
scalar f172 = f171*0.016666666666666666
display "SD_hours = " %20.6f f172
* f173 = TN_cm; expected 591366671.969
quietly summarize value if role == "TN_cm"
scalar f173 = r(sum)
display "TN_cm = " %20.6f f173
* f174 = TN_cu; expected 2596644.0
quietly summarize value if role == "TN_cu"
scalar f174 = r(sum)
display "TN_cu = " %20.6f f174
* f175 = TN_min; expected 227.74268323613094
scalar f175 = f173/f174
display "TN_min = " %20.6f f175
* f176 = TN_hours; expected 3.795711387268849
scalar f176 = f175*0.016666666666666666
display "TN_hours = " %20.6f f176
* f177 = TX_cm; expected 2046518851.9137
quietly summarize value if role == "TX_cm"
scalar f177 = r(sum)
display "TX_cm = " %20.6f f177
* f178 = TX_cu; expected 9696326.7
quietly summarize value if role == "TX_cu"
scalar f178 = r(sum)
display "TX_cu = " %20.6f f178
* f179 = TX_min; expected 211.06125187734241
scalar f179 = f177/f178
display "TX_min = " %20.6f f179
* f180 = TX_hours; expected 3.5176875312890403
scalar f180 = f179*0.016666666666666666
display "TX_hours = " %20.6f f180
* f181 = UT_cm; expected 147793367.96
quietly summarize value if role == "UT_cm"
scalar f181 = r(sum)
display "UT_cm = " %20.6f f181
* f182 = UT_cu; expected 1263711.0
quietly summarize value if role == "UT_cu"
scalar f182 = r(sum)
display "UT_cu = " %20.6f f182
* f183 = UT_min; expected 116.95187266708923
scalar f183 = f181/f182
display "UT_min = " %20.6f f183
* f184 = UT_hours; expected 1.9491978777848205
scalar f184 = f183*0.016666666666666666
display "UT_hours = " %20.6f f184
* f185 = VA_cm; expected 950738433.919
quietly summarize value if role == "VA_cm"
scalar f185 = r(sum)
display "VA_cm = " %20.6f f185
* f186 = VA_cu; expected 1245929.0
quietly summarize value if role == "VA_cu"
scalar f186 = r(sum)
display "VA_cu = " %20.6f f186
* f187 = VA_min; expected 763.0759328332514
scalar f187 = f185/f186
display "VA_min = " %20.6f f187
* f188 = VA_hours; expected 12.717932213887522
scalar f188 = f187*0.016666666666666666
display "VA_hours = " %20.6f f188
* f189 = VT_cm; expected 10291237.6
quietly summarize value if role == "VT_cm"
scalar f189 = r(sum)
display "VT_cm = " %20.6f f189
* f190 = VT_cu; expected 40952.0
quietly summarize value if role == "VT_cu"
scalar f190 = r(sum)
display "VT_cu = " %20.6f f190
* f191 = VT_min; expected 251.29999999999998
scalar f191 = f189/f190
display "VT_min = " %20.6f f191
* f192 = VT_hours; expected 4.188333333333333
scalar f192 = f191*0.016666666666666666
display "VT_hours = " %20.6f f192
* f193 = WA_cm; expected 1301329564.619
quietly summarize value if role == "WA_cm"
scalar f193 = r(sum)
display "WA_cm = " %20.6f f193
* f194 = WA_cu; expected 3417659.0
quietly summarize value if role == "WA_cu"
scalar f194 = r(sum)
display "WA_cu = " %20.6f f194
* f195 = WA_min; expected 380.7663563330923
scalar f195 = f193/f194
display "WA_min = " %20.6f f195
* f196 = WA_hours; expected 6.346105938884872
scalar f196 = f195*0.016666666666666666
display "WA_hours = " %20.6f f196
* f197 = WI_cm; expected 637786822.036
quietly summarize value if role == "WI_cm"
scalar f197 = r(sum)
display "WI_cm = " %20.6f f197
* f198 = WI_cu; expected 2414692.0
quietly summarize value if role == "WI_cu"
scalar f198 = r(sum)
display "WI_cu = " %20.6f f198
* f199 = WI_min; expected 264.1276080079778
scalar f199 = f197/f198
display "WI_min = " %20.6f f199
* f200 = WI_hours; expected 4.402126800132963
scalar f200 = f199*0.016666666666666666
display "WI_hours = " %20.6f f200
* f201 = WV_cm; expected 1018523099.0699999
quietly summarize value if role == "WV_cm"
scalar f201 = r(sum)
display "WV_cm = " %20.6f f201
* f202 = WV_cu; expected 1005288.0
quietly summarize value if role == "WV_cu"
scalar f202 = r(sum)
display "WV_cu = " %20.6f f202
* f203 = WV_min; expected 1013.165480011698
scalar f203 = f201/f202
display "WV_min = " %20.6f f203
* f204 = WV_hours; expected 16.8860913335283
scalar f204 = f203*0.016666666666666666
display "WV_hours = " %20.6f f204
* f205 = WY_cm; expected 58700306.871999994
quietly summarize value if role == "WY_cm"
scalar f205 = r(sum)
display "WY_cm = " %20.6f f205
* f206 = WY_cu; expected 261849.0
quietly summarize value if role == "WY_cu"
scalar f206 = r(sum)
display "WY_cu = " %20.6f f206
* f207 = WY_min; expected 224.17617356568095
scalar f207 = f205/f206
display "WY_min = " %20.6f f207
* f208 = WY_hours; expected 3.736269559428016
scalar f208 = f207*0.016666666666666666
display "WY_hours = " %20.6f f208
