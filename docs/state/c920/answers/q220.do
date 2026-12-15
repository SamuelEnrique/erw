* Reprint the figures of question q220 of chain 920 from q220.csv (Stata; not run here).
* Do the states that make most of their power from wind pay less for it at home?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q220.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_a; expected 7537732.25
quietly summarize value if role == "AK_a"
scalar f1 = r(sum)
display "AK_a = " %20.6f f1
* f2 = AK_p; expected 262.3833333333333
quietly summarize value if role == "AK_p"
scalar f2 = r(mean)
display "AK_p = " %20.6f f2
* f3 = AK_w; expected 123812.0
quietly summarize value if role == "AK_w"
scalar f3 = r(sum)
display "AK_w = " %20.6f f3
* f4 = AK_ws; expected 1.6425629870310134
scalar f4 = f3/f1*100
display "AK_ws = " %20.6f f4
* f5 = AL_a; expected 142994795.07
quietly summarize value if role == "AL_a"
scalar f5 = r(sum)
display "AL_a = " %20.6f f5
* f6 = AL_p; expected 161.525
quietly summarize value if role == "AL_p"
scalar f6 = r(mean)
display "AL_p = " %20.6f f6
* f7 = AR_a; expected 68607241.02
quietly summarize value if role == "AR_a"
scalar f7 = r(sum)
display "AR_a = " %20.6f f7
* f8 = AR_p; expected 129.46666666666667
quietly summarize value if role == "AR_p"
scalar f8 = r(mean)
display "AR_p = " %20.6f f8
* f9 = AR_w; expected 176213.0
quietly summarize value if role == "AR_w"
scalar f9 = r(sum)
display "AR_w = " %20.6f f9
* f10 = AR_ws; expected 0.25684315151024856
scalar f10 = f9/f7*100
display "AR_ws = " %20.6f f10
* f11 = AZ_a; expected 116470875.97
quietly summarize value if role == "AZ_a"
scalar f11 = r(sum)
display "AZ_a = " %20.6f f11
* f12 = AZ_p; expected 152.84166666666667
quietly summarize value if role == "AZ_p"
scalar f12 = r(mean)
display "AZ_p = " %20.6f f12
* f13 = AZ_w; expected 3149873.7199999997
quietly summarize value if role == "AZ_w"
scalar f13 = r(sum)
display "AZ_w = " %20.6f f13
* f14 = AZ_ws; expected 2.704430351164637
scalar f14 = f13/f11*100
display "AZ_ws = " %20.6f f14
* f15 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f15 = r(sum)
display "CA_a = " %20.6f f15
* f16 = CA_p; expected 313.43333333333334
quietly summarize value if role == "CA_p"
scalar f16 = r(mean)
display "CA_p = " %20.6f f16
* f17 = CA_w; expected 15094716.290000001
quietly summarize value if role == "CA_w"
scalar f17 = r(sum)
display "CA_w = " %20.6f f17
* f18 = CA_ws; expected 7.359477519412129
scalar f18 = f17/f15*100
display "CA_ws = " %20.6f f18
* f19 = CO_a; expected 56644901.15
quietly summarize value if role == "CO_a"
scalar f19 = r(sum)
display "CO_a = " %20.6f f19
* f20 = CO_p; expected 156.76666666666668
quietly summarize value if role == "CO_p"
scalar f20 = r(mean)
display "CO_p = " %20.6f f20
* f21 = CO_w; expected 17017088.0
quietly summarize value if role == "CO_w"
scalar f21 = r(sum)
display "CO_w = " %20.6f f21
* f22 = CO_ws; expected 30.04169422934901
scalar f22 = f21/f19*100
display "CO_ws = " %20.6f f22
* f23 = CT_a; expected 43773266.27
quietly summarize value if role == "CT_a"
scalar f23 = r(sum)
display "CT_a = " %20.6f f23
* f24 = CT_p; expected 295.2416666666667
quietly summarize value if role == "CT_p"
scalar f24 = r(mean)
display "CT_p = " %20.6f f24
* f25 = CT_w; expected 12250.0
quietly summarize value if role == "CT_w"
scalar f25 = r(sum)
display "CT_w = " %20.6f f25
* f26 = CT_ws; expected 0.02798511750171939
scalar f26 = f25/f23*100
display "CT_ws = " %20.6f f26
* f27 = DC_a; expected 198158.72
quietly summarize value if role == "DC_a"
scalar f27 = r(sum)
display "DC_a = " %20.6f f27
* f28 = DC_p; expected 219.6916666666667
quietly summarize value if role == "DC_p"
scalar f28 = r(mean)
display "DC_p = " %20.6f f28
* f29 = DE_a; expected 5461634.0200000005
quietly summarize value if role == "DE_a"
scalar f29 = r(sum)
display "DE_a = " %20.6f f29
* f30 = DE_p; expected 173.48333333333335
quietly summarize value if role == "DE_p"
scalar f30 = r(mean)
display "DE_p = " %20.6f f30
* f31 = DE_w; expected 4952.0
quietly summarize value if role == "DE_w"
scalar f31 = r(sum)
display "DE_w = " %20.6f f31
* f32 = DE_ws; expected 0.09066883613706507
scalar f32 = f31/f29*100
display "DE_ws = " %20.6f f32
* f33 = FL_a; expected 268262996.45
quietly summarize value if role == "FL_a"
scalar f33 = r(sum)
display "FL_a = " %20.6f f33
* f34 = FL_p; expected 152.06666666666666
quietly summarize value if role == "FL_p"
scalar f34 = r(mean)
display "FL_p = " %20.6f f34
* f35 = GA_a; expected 145688390.72
quietly summarize value if role == "GA_a"
scalar f35 = r(sum)
display "GA_a = " %20.6f f35
* f36 = GA_p; expected 147.08333333333334
quietly summarize value if role == "GA_p"
scalar f36 = r(mean)
display "GA_p = " %20.6f f36
* f37 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f37 = r(sum)
display "HI_a = " %20.6f f37
* f38 = HI_p; expected 404.75
quietly summarize value if role == "HI_p"
scalar f38 = r(mean)
display "HI_p = " %20.6f f38
* f39 = HI_w; expected 579268.13
quietly summarize value if role == "HI_w"
scalar f39 = r(sum)
display "HI_w = " %20.6f f39
* f40 = HI_ws; expected 6.2132334035408
scalar f40 = f39/f37*100
display "HI_ws = " %20.6f f40
* f41 = IA_a; expected 74504731.93
quietly summarize value if role == "IA_a"
scalar f41 = r(sum)
display "IA_a = " %20.6f f41
* f42 = IA_p; expected 136.32500000000002
quietly summarize value if role == "IA_p"
scalar f42 = r(mean)
display "IA_p = " %20.6f f42
* f43 = IA_w; expected 43572980.0
quietly summarize value if role == "IA_w"
scalar f43 = r(sum)
display "IA_w = " %20.6f f43
* f44 = IA_ws; expected 58.48350684750929
scalar f44 = f43/f41*100
display "IA_ws = " %20.6f f44
* f45 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f45 = r(sum)
display "ID_a = " %20.6f f45
* f46 = ID_p; expected 118.94166666666666
quietly summarize value if role == "ID_p"
scalar f46 = r(mean)
display "ID_p = " %20.6f f46
* f47 = ID_w; expected 2825418.0
quietly summarize value if role == "ID_w"
scalar f47 = r(sum)
display "ID_w = " %20.6f f47
* f48 = ID_ws; expected 13.92836750412772
scalar f48 = f47/f45*100
display "ID_ws = " %20.6f f48
* f49 = IL_a; expected 191820799.09
quietly summarize value if role == "IL_a"
scalar f49 = r(sum)
display "IL_a = " %20.6f f49
* f50 = IL_p; expected 177.6
quietly summarize value if role == "IL_p"
scalar f50 = r(mean)
display "IL_p = " %20.6f f50
* f51 = IL_w; expected 25109430.0
quietly summarize value if role == "IL_w"
scalar f51 = r(sum)
display "IL_w = " %20.6f f51
* f52 = IL_ws; expected 13.090045562900068
scalar f52 = f51/f49*100
display "IL_ws = " %20.6f f52
* f53 = IN_a; expected 106896527.33
quietly summarize value if role == "IN_a"
scalar f53 = r(sum)
display "IN_a = " %20.6f f53
* f54 = IN_p; expected 161.03333333333333
quietly summarize value if role == "IN_p"
scalar f54 = r(mean)
display "IN_p = " %20.6f f54
* f55 = IN_w; expected 10186258.0
quietly summarize value if role == "IN_w"
scalar f55 = r(sum)
display "IN_w = " %20.6f f55
* f56 = IN_ws; expected 9.529082239083435
scalar f56 = f55/f53*100
display "IN_ws = " %20.6f f56
* f57 = KS_a; expected 61984540.02
quietly summarize value if role == "KS_a"
scalar f57 = r(sum)
display "KS_a = " %20.6f f57
* f58 = KS_p; expected 144.65833333333333
quietly summarize value if role == "KS_p"
scalar f58 = r(mean)
display "KS_p = " %20.6f f58
* f59 = KS_w; expected 29220852.0
quietly summarize value if role == "KS_w"
scalar f59 = r(sum)
display "KS_w = " %20.6f f59
* f60 = KS_ws; expected 47.1421615624986
scalar f60 = f59/f57*100
display "KS_ws = " %20.6f f60
* f61 = KY_a; expected 74373406.58
quietly summarize value if role == "KY_a"
scalar f61 = r(sum)
display "KY_a = " %20.6f f61
* f62 = KY_p; expected 132.125
quietly summarize value if role == "KY_p"
scalar f62 = r(mean)
display "KY_p = " %20.6f f62
* f63 = LA_a; expected 102391851.00999999
quietly summarize value if role == "LA_a"
scalar f63 = r(sum)
display "LA_a = " %20.6f f63
* f64 = LA_p; expected 125.52499999999999
quietly summarize value if role == "LA_p"
scalar f64 = r(mean)
display "LA_p = " %20.6f f64
* f65 = MA_a; expected 22455567.38
quietly summarize value if role == "MA_a"
scalar f65 = r(sum)
display "MA_a = " %20.6f f65
* f66 = MA_p; expected 304.325
quietly summarize value if role == "MA_p"
scalar f66 = r(mean)
display "MA_p = " %20.6f f66
* f67 = MA_w; expected 194008.79
quietly summarize value if role == "MA_w"
scalar f67 = r(sum)
display "MA_w = " %20.6f f67
* f68 = MA_ws; expected 0.8639674371924064
scalar f68 = f67/f65*100
display "MA_ws = " %20.6f f68
* f69 = MD_a; expected 37605845.97
quietly summarize value if role == "MD_a"
scalar f69 = r(sum)
display "MD_a = " %20.6f f69
* f70 = MD_p; expected 196.9416666666667
quietly summarize value if role == "MD_p"
scalar f70 = r(mean)
display "MD_p = " %20.6f f70
* f71 = MD_w; expected 684996.0
quietly summarize value if role == "MD_w"
scalar f71 = r(sum)
display "MD_w = " %20.6f f71
* f72 = MD_ws; expected 1.8215146670186717
scalar f72 = f71/f69*100
display "MD_ws = " %20.6f f72
* f73 = ME_a; expected 14843055.42
quietly summarize value if role == "ME_a"
scalar f73 = r(sum)
display "ME_a = " %20.6f f73
* f74 = ME_p; expected 277.40000000000003
quietly summarize value if role == "ME_p"
scalar f74 = r(mean)
display "ME_p = " %20.6f f74
* f75 = ME_w; expected 2916095.27
quietly summarize value if role == "ME_w"
scalar f75 = r(sum)
display "ME_w = " %20.6f f75
* f76 = ME_ws; expected 19.646192697433182
scalar f76 = f75/f73*100
display "ME_ws = " %20.6f f76
* f77 = MI_a; expected 128531694.39
quietly summarize value if role == "MI_a"
scalar f77 = r(sum)
display "MI_a = " %20.6f f77
* f78 = MI_p; expected 200.275
quietly summarize value if role == "MI_p"
scalar f78 = r(mean)
display "MI_p = " %20.6f f78
* f79 = MI_w; expected 10125161.0
quietly summarize value if role == "MI_w"
scalar f79 = r(sum)
display "MI_w = " %20.6f f79
* f80 = MI_ws; expected 7.87755973190357
scalar f80 = f79/f77*100
display "MI_ws = " %20.6f f80
* f81 = MN_a; expected 58830394.84
quietly summarize value if role == "MN_a"
scalar f81 = r(sum)
display "MN_a = " %20.6f f81
* f82 = MN_p; expected 158.50833333333333
quietly summarize value if role == "MN_p"
scalar f82 = r(mean)
display "MN_p = " %20.6f f82
* f83 = MN_w; expected 14973567.49
quietly summarize value if role == "MN_w"
scalar f83 = r(sum)
display "MN_w = " %20.6f f83
* f84 = MN_ws; expected 25.452094161059684
scalar f84 = f83/f81*100
display "MN_ws = " %20.6f f84
* f85 = MO_a; expected 71526875.37
quietly summarize value if role == "MO_a"
scalar f85 = r(sum)
display "MO_a = " %20.6f f85
* f86 = MO_p; expected 132.49166666666667
quietly summarize value if role == "MO_p"
scalar f86 = r(mean)
display "MO_p = " %20.6f f86
* f87 = MO_w; expected 6483476.0
quietly summarize value if role == "MO_w"
scalar f87 = r(sum)
display "MO_w = " %20.6f f87
* f88 = MO_ws; expected 9.064391484266231
scalar f88 = f87/f85*100
display "MO_ws = " %20.6f f88
* f89 = MS_a; expected 78429347.65
quietly summarize value if role == "MS_a"
scalar f89 = r(sum)
display "MS_a = " %20.6f f89
* f90 = MS_p; expected 141.53333333333333
quietly summarize value if role == "MS_p"
scalar f90 = r(mean)
display "MS_p = " %20.6f f90
* f91 = MS_w; expected 500177.0
quietly summarize value if role == "MS_w"
scalar f91 = r(sum)
display "MS_w = " %20.6f f91
* f92 = MS_ws; expected 0.637742139883781
scalar f92 = f91/f89*100
display "MS_ws = " %20.6f f92
* f93 = MT_a; expected 26725203.009999998
quietly summarize value if role == "MT_a"
scalar f93 = r(sum)
display "MT_a = " %20.6f f93
* f94 = MT_p; expected 131.83333333333334
quietly summarize value if role == "MT_p"
scalar f94 = r(mean)
display "MT_p = " %20.6f f94
* f95 = MT_w; expected 6231948.0
quietly summarize value if role == "MT_w"
scalar f95 = r(sum)
display "MT_w = " %20.6f f95
* f96 = MT_ws; expected 23.318618001397926
scalar f96 = f95/f93*100
display "MT_ws = " %20.6f f96
* f97 = NC_a; expected 134695641.93
quietly summarize value if role == "NC_a"
scalar f97 = r(sum)
display "NC_a = " %20.6f f97
* f98 = NC_p; expected 141.43333333333334
quietly summarize value if role == "NC_p"
scalar f98 = r(mean)
display "NC_p = " %20.6f f98
* f99 = NC_w; expected 936254.0
quietly summarize value if role == "NC_w"
scalar f99 = r(sum)
display "NC_w = " %20.6f f99
* f100 = NC_ws; expected 0.6950885615783783
scalar f100 = f99/f97*100
display "NC_ws = " %20.6f f100
* f101 = ND_a; expected 42873330.01
quietly summarize value if role == "ND_a"
scalar f101 = r(sum)
display "ND_a = " %20.6f f101
* f102 = ND_p; expected 121.3
quietly summarize value if role == "ND_p"
scalar f102 = r(mean)
display "ND_p = " %20.6f f102
* f103 = ND_w; expected 15394895.0
quietly summarize value if role == "ND_w"
scalar f103 = r(sum)
display "ND_w = " %20.6f f103
* f104 = ND_ws; expected 35.90785925984573
scalar f104 = f103/f101*100
display "ND_ws = " %20.6f f104
* f105 = NE_a; expected 39808303.87
quietly summarize value if role == "NE_a"
scalar f105 = r(sum)
display "NE_a = " %20.6f f105
* f106 = NE_p; expected 121.65833333333335
quietly summarize value if role == "NE_p"
scalar f106 = r(mean)
display "NE_p = " %20.6f f106
* f107 = NE_w; expected 11676802.0
quietly summarize value if role == "NE_w"
scalar f107 = r(sum)
display "NE_w = " %20.6f f107
* f108 = NE_ws; expected 29.33257854474874
scalar f108 = f107/f105*100
display "NE_ws = " %20.6f f108
* f109 = NH_a; expected 19112245.580000002
quietly summarize value if role == "NH_a"
scalar f109 = r(sum)
display "NH_a = " %20.6f f109
* f110 = NH_p; expected 246.66666666666666
quietly summarize value if role == "NH_p"
scalar f110 = r(mean)
display "NH_p = " %20.6f f110
* f111 = NH_w; expected 476038.0
quietly summarize value if role == "NH_w"
scalar f111 = r(sum)
display "NH_w = " %20.6f f111
* f112 = NH_ws; expected 2.490748656443331
scalar f112 = f111/f109*100
display "NH_ws = " %20.6f f112
* f113 = NJ_a; expected 60963388.35
quietly summarize value if role == "NJ_a"
scalar f113 = r(sum)
display "NJ_a = " %20.6f f113
* f114 = NJ_p; expected 220.89166666666665
quietly summarize value if role == "NJ_p"
scalar f114 = r(mean)
display "NJ_p = " %20.6f f114
* f115 = NJ_w; expected 20309.0
quietly summarize value if role == "NJ_w"
scalar f115 = r(sum)
display "NJ_w = " %20.6f f115
* f116 = NJ_ws; expected 0.03331343704749967
scalar f116 = f115/f113*100
display "NJ_ws = " %20.6f f116
* f117 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f117 = r(sum)
display "NM_a = " %20.6f f117
* f118 = NM_p; expected 147.79166666666666
quietly summarize value if role == "NM_p"
scalar f118 = r(mean)
display "NM_p = " %20.6f f118
* f119 = NM_w; expected 14389284.0
quietly summarize value if role == "NM_w"
scalar f119 = r(sum)
display "NM_w = " %20.6f f119
* f120 = NM_ws; expected 36.48443648206413
scalar f120 = f119/f117*100
display "NM_ws = " %20.6f f120
* f121 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f121 = r(sum)
display "NV_a = " %20.6f f121
* f122 = NV_p; expected 135.01666666666668
quietly summarize value if role == "NV_p"
scalar f122 = r(mean)
display "NV_p = " %20.6f f122
* f123 = NV_w; expected 350636.0
quietly summarize value if role == "NV_w"
scalar f123 = r(sum)
display "NV_w = " %20.6f f123
* f124 = NV_ws; expected 0.7758672096052794
scalar f124 = f123/f121*100
display "NV_ws = " %20.6f f124
* f125 = NY_a; expected 130936043.14
quietly summarize value if role == "NY_a"
scalar f125 = r(sum)
display "NY_a = " %20.6f f125
* f126 = NY_p; expected 264.0416666666667
quietly summarize value if role == "NY_p"
scalar f126 = r(mean)
display "NY_p = " %20.6f f126
* f127 = NY_w; expected 7068160.1
quietly summarize value if role == "NY_w"
scalar f127 = r(sum)
display "NY_w = " %20.6f f127
* f128 = NY_ws; expected 5.398177560965816
scalar f128 = f127/f125*100
display "NY_ws = " %20.6f f128
* f129 = OH_a; expected 145331001.56
quietly summarize value if role == "OH_a"
scalar f129 = r(sum)
display "OH_a = " %20.6f f129
* f130 = OH_p; expected 169.34166666666667
quietly summarize value if role == "OH_p"
scalar f130 = r(mean)
display "OH_p = " %20.6f f130
* f131 = OH_w; expected 2949851.52
quietly summarize value if role == "OH_w"
scalar f131 = r(sum)
display "OH_w = " %20.6f f131
* f132 = OH_ws; expected 2.0297469145164815
scalar f132 = f131/f129*100
display "OH_ws = " %20.6f f132
* f133 = OK_a; expected 89894620.03
quietly summarize value if role == "OK_a"
scalar f133 = r(sum)
display "OK_a = " %20.6f f133
* f134 = OK_p; expected 132.15833333333333
quietly summarize value if role == "OK_p"
scalar f134 = r(mean)
display "OK_p = " %20.6f f134
* f135 = OK_w; expected 37273075.77
quietly summarize value if role == "OK_w"
scalar f135 = r(sum)
display "OK_w = " %20.6f f135
* f136 = OK_ws; expected 41.46307727599392
scalar f136 = f135/f133*100
display "OK_ws = " %20.6f f136
* f137 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f137 = r(sum)
display "OR_a = " %20.6f f137
* f138 = OR_p; expected 155.48333333333332
quietly summarize value if role == "OR_p"
scalar f138 = r(mean)
display "OR_p = " %20.6f f138
* f139 = OR_w; expected 8965309.43
quietly summarize value if role == "OR_w"
scalar f139 = r(sum)
display "OR_w = " %20.6f f139
* f140 = OR_ws; expected 13.946724427744059
scalar f140 = f139/f137*100
display "OR_ws = " %20.6f f140
* f141 = PA_a; expected 245720750.91
quietly summarize value if role == "PA_a"
scalar f141 = r(sum)
display "PA_a = " %20.6f f141
* f142 = PA_p; expected 193.75833333333333
quietly summarize value if role == "PA_p"
scalar f142 = r(mean)
display "PA_p = " %20.6f f142
* f143 = PA_w; expected 3852325.2199999997
quietly summarize value if role == "PA_w"
scalar f143 = r(sum)
display "PA_w = " %20.6f f143
* f144 = PA_ws; expected 1.56776552478101
scalar f144 = f143/f141*100
display "PA_ws = " %20.6f f144
* f145 = RI_a; expected 9812010.14
quietly summarize value if role == "RI_a"
scalar f145 = r(sum)
display "RI_a = " %20.6f f145
* f146 = RI_p; expected 296.9583333333333
quietly summarize value if role == "RI_p"
scalar f146 = r(mean)
display "RI_p = " %20.6f f146
* f147 = RI_w; expected 192498.0
quietly summarize value if role == "RI_w"
scalar f147 = r(sum)
display "RI_w = " %20.6f f147
* f148 = RI_ws; expected 1.9618609974245298
scalar f148 = f147/f145*100
display "RI_ws = " %20.6f f148
* f149 = SC_a; expected 103942989.53999999
quietly summarize value if role == "SC_a"
scalar f149 = r(sum)
display "SC_a = " %20.6f f149
* f150 = SC_p; expected 152.17499999999998
quietly summarize value if role == "SC_p"
scalar f150 = r(mean)
display "SC_p = " %20.6f f150
* f151 = SD_a; expected 21865727.34
quietly summarize value if role == "SD_a"
scalar f151 = r(sum)
display "SD_a = " %20.6f f151
* f152 = SD_p; expected 134.64166666666668
quietly summarize value if role == "SD_p"
scalar f152 = r(mean)
display "SD_p = " %20.6f f152
* f153 = SD_w; expected 12727932.0
quietly summarize value if role == "SD_w"
scalar f153 = r(sum)
display "SD_w = " %20.6f f153
* f154 = SD_ws; expected 58.209506604046034
scalar f154 = f153/f151*100
display "SD_ws = " %20.6f f154
* f155 = TN_a; expected 75446353.13
quietly summarize value if role == "TN_a"
scalar f155 = r(sum)
display "TN_a = " %20.6f f155
* f156 = TN_p; expected 132.82500000000002
quietly summarize value if role == "TN_p"
scalar f156 = r(mean)
display "TN_p = " %20.6f f156
* f157 = TN_w; expected 0.0
quietly summarize value if role == "TN_w"
scalar f157 = r(sum)
display "TN_w = " %20.6f f157
* f158 = TN_ws; expected 0.0
scalar f158 = f157/f155*100
display "TN_ws = " %20.6f f158
* f159 = TX_a; expected 600981979.53
quietly summarize value if role == "TX_a"
scalar f159 = r(sum)
display "TX_a = " %20.6f f159
* f160 = TX_p; expected 154.13333333333335
quietly summarize value if role == "TX_p"
scalar f160 = r(mean)
display "TX_p = " %20.6f f160
* f161 = TX_w; expected 130135820.25
quietly summarize value if role == "TX_w"
scalar f161 = r(sum)
display "TX_w = " %20.6f f161
* f162 = TX_ws; expected 21.65386395641566
scalar f162 = f161/f159*100
display "TX_ws = " %20.6f f162
* f163 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f163 = r(sum)
display "UT_a = " %20.6f f163
* f164 = UT_p; expected 129.53333333333333
quietly summarize value if role == "UT_p"
scalar f164 = r(mean)
display "UT_p = " %20.6f f164
* f165 = UT_w; expected 793706.0
quietly summarize value if role == "UT_w"
scalar f165 = r(sum)
display "UT_w = " %20.6f f165
* f166 = UT_ws; expected 2.0808118187166675
scalar f166 = f165/f163*100
display "UT_ws = " %20.6f f166
* f167 = VA_a; expected 106388642.5
quietly summarize value if role == "VA_a"
scalar f167 = r(sum)
display "VA_a = " %20.6f f167
* f168 = VA_p; expected 153.89166666666668
quietly summarize value if role == "VA_p"
scalar f168 = r(mean)
display "VA_p = " %20.6f f168
* f169 = VA_w; expected 49933.0
quietly summarize value if role == "VA_w"
scalar f169 = r(sum)
display "VA_w = " %20.6f f169
* f170 = VA_ws; expected 0.046934521229557
scalar f170 = f169/f167*100
display "VA_ws = " %20.6f f170
* f171 = VT_a; expected 2033030.3699999999
quietly summarize value if role == "VT_a"
scalar f171 = r(sum)
display "VT_a = " %20.6f f171
* f172 = VT_p; expected 228.95000000000002
quietly summarize value if role == "VT_p"
scalar f172 = r(mean)
display "VT_p = " %20.6f f172
* f173 = VT_w; expected 384315.0
quietly summarize value if role == "VT_w"
scalar f173 = r(sum)
display "VT_w = " %20.6f f173
* f174 = VT_ws; expected 18.903554303519826
scalar f174 = f173/f171*100
display "VT_ws = " %20.6f f174
* f175 = WA_a; expected 101670382.0
quietly summarize value if role == "WA_a"
scalar f175 = r(sum)
display "WA_a = " %20.6f f175
* f176 = WA_p; expected 132.9
quietly summarize value if role == "WA_p"
scalar f176 = r(mean)
display "WA_p = " %20.6f f176
* f177 = WA_w; expected 8080924.100000001
quietly summarize value if role == "WA_w"
scalar f177 = r(sum)
display "WA_w = " %20.6f f177
* f178 = WA_ws; expected 7.948159474801619
scalar f178 = f177/f175*100
display "WA_ws = " %20.6f f178
* f179 = WI_a; expected 66253086.199999996
quietly summarize value if role == "WI_a"
scalar f179 = r(sum)
display "WI_a = " %20.6f f179
* f180 = WI_p; expected 181.11666666666667
quietly summarize value if role == "WI_p"
scalar f180 = r(mean)
display "WI_p = " %20.6f f180
* f181 = WI_w; expected 1959761.0
quietly summarize value if role == "WI_w"
scalar f181 = r(sum)
display "WI_w = " %20.6f f181
* f182 = WI_ws; expected 2.957992015774203
scalar f182 = f181/f179*100
display "WI_ws = " %20.6f f182
* f183 = WV_a; expected 53389455.5
quietly summarize value if role == "WV_a"
scalar f183 = r(sum)
display "WV_a = " %20.6f f183
* f184 = WV_p; expected 155.5
quietly summarize value if role == "WV_p"
scalar f184 = r(mean)
display "WV_p = " %20.6f f184
* f185 = WV_w; expected 1991205.0
quietly summarize value if role == "WV_w"
scalar f185 = r(sum)
display "WV_w = " %20.6f f185
* f186 = WV_ws; expected 3.7295847679135816
scalar f186 = f185/f183*100
display "WV_ws = " %20.6f f186
* f187 = WY_a; expected 45576516.81
quietly summarize value if role == "WY_a"
scalar f187 = r(sum)
display "WY_a = " %20.6f f187
* f188 = WY_p; expected 136.025
quietly summarize value if role == "WY_p"
scalar f188 = r(mean)
display "WY_p = " %20.6f f188
* f189 = WY_w; expected 12725057.0
quietly summarize value if role == "WY_w"
scalar f189 = r(sum)
display "WY_w = " %20.6f f189
* f190 = WY_ws; expected 27.920205164094458
scalar f190 = f189/f187*100
display "WY_ws = " %20.6f f190
