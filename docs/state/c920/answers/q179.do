* Reprint the figures of question q179 of chain 920 from q179.csv (Stata; not run here).
* Which states still make electricity by burning oil, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q179.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_p; expected 1041274.6699999999
quietly summarize value if role == "AK_p"
scalar f1 = r(sum)
display "AK_p = " %20.6f f1
* f2 = AK_a; expected 7537732.25
quietly summarize value if role == "AK_a"
scalar f2 = r(sum)
display "AK_a = " %20.6f f2
* f3 = AK_sh; expected 13.814163669716445
scalar f3 = f1/f2*100
display "AK_sh = " %20.6f f3
* f4 = AL_p; expected 10445.169999999998
quietly summarize value if role == "AL_p"
scalar f4 = r(sum)
display "AL_p = " %20.6f f4
* f5 = AL_a; expected 142994795.07
quietly summarize value if role == "AL_a"
scalar f5 = r(sum)
display "AL_a = " %20.6f f5
* f6 = AL_sh; expected 0.00730458055825514
scalar f6 = f4/f5*100
display "AL_sh = " %20.6f f6
* f7 = AR_p; expected 44355.12
quietly summarize value if role == "AR_p"
scalar f7 = r(sum)
display "AR_p = " %20.6f f7
* f8 = AR_a; expected 68607241.02
quietly summarize value if role == "AR_a"
scalar f8 = r(sum)
display "AR_a = " %20.6f f8
* f9 = AR_sh; expected 0.06465078516576676
scalar f9 = f7/f8*100
display "AR_sh = " %20.6f f9
* f10 = AZ_p; expected 40820.13
quietly summarize value if role == "AZ_p"
scalar f10 = r(sum)
display "AZ_p = " %20.6f f10
* f11 = AZ_a; expected 116470875.97
quietly summarize value if role == "AZ_a"
scalar f11 = r(sum)
display "AZ_a = " %20.6f f11
* f12 = AZ_sh; expected 0.035047499780558225
scalar f12 = f10/f11*100
display "AZ_sh = " %20.6f f12
* f13 = CA_p; expected 54307.22
quietly summarize value if role == "CA_p"
scalar f13 = r(sum)
display "CA_p = " %20.6f f13
* f14 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f14 = r(sum)
display "CA_a = " %20.6f f14
* f15 = CA_sh; expected 0.026477659934327172
scalar f15 = f13/f14*100
display "CA_sh = " %20.6f f15
* f16 = CO_p; expected 13069.0
quietly summarize value if role == "CO_p"
scalar f16 = r(sum)
display "CO_p = " %20.6f f16
* f17 = CO_a; expected 56644901.15
quietly summarize value if role == "CO_a"
scalar f17 = r(sum)
display "CO_a = " %20.6f f17
* f18 = CO_sh; expected 0.023071802994928524
scalar f18 = f16/f17*100
display "CO_sh = " %20.6f f18
* f19 = CT_p; expected 334111.77
quietly summarize value if role == "CT_p"
scalar f19 = r(sum)
display "CT_p = " %20.6f f19
* f20 = CT_a; expected 43773266.27
quietly summarize value if role == "CT_a"
scalar f20 = r(sum)
display "CT_a = " %20.6f f20
* f21 = CT_sh; expected 0.7632781340536688
scalar f21 = f19/f20*100
display "CT_sh = " %20.6f f21
* f22 = DC_p; expected 772.23
quietly summarize value if role == "DC_p"
scalar f22 = r(sum)
display "DC_p = " %20.6f f22
* f23 = DC_a; expected 198158.72
quietly summarize value if role == "DC_a"
scalar f23 = r(sum)
display "DC_a = " %20.6f f23
* f24 = DC_sh; expected 0.389702759484922
scalar f24 = f22/f23*100
display "DC_sh = " %20.6f f24
* f25 = DE_p; expected 71442.51000000001
quietly summarize value if role == "DE_p"
scalar f25 = r(sum)
display "DE_p = " %20.6f f25
* f26 = DE_a; expected 5461634.0200000005
quietly summarize value if role == "DE_a"
scalar f26 = r(sum)
display "DE_a = " %20.6f f26
* f27 = DE_sh; expected 1.3080794088066707
scalar f27 = f25/f26*100
display "DE_sh = " %20.6f f27
* f28 = FL_p; expected 1223899.13
quietly summarize value if role == "FL_p"
scalar f28 = r(sum)
display "FL_p = " %20.6f f28
* f29 = FL_a; expected 268262996.45
quietly summarize value if role == "FL_a"
scalar f29 = r(sum)
display "FL_a = " %20.6f f29
* f30 = FL_sh; expected 0.456231066601135
scalar f30 = f28/f29*100
display "FL_sh = " %20.6f f30
* f31 = GA_p; expected 260938.56
quietly summarize value if role == "GA_p"
scalar f31 = r(sum)
display "GA_p = " %20.6f f31
* f32 = GA_a; expected 145688390.72
quietly summarize value if role == "GA_a"
scalar f32 = r(sum)
display "GA_a = " %20.6f f32
* f33 = GA_sh; expected 0.17910731164674643
scalar f33 = f31/f32*100
display "GA_sh = " %20.6f f33
* f34 = HI_p; expected 6978740.36
quietly summarize value if role == "HI_p"
scalar f34 = r(sum)
display "HI_p = " %20.6f f34
* f35 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f35 = r(sum)
display "HI_a = " %20.6f f35
* f36 = HI_sh; expected 74.85401055878967
scalar f36 = f34/f35*100
display "HI_sh = " %20.6f f36
* f37 = IA_p; expected 69068.0
quietly summarize value if role == "IA_p"
scalar f37 = r(sum)
display "IA_p = " %20.6f f37
* f38 = IA_a; expected 74504731.93
quietly summarize value if role == "IA_a"
scalar f38 = r(sum)
display "IA_a = " %20.6f f38
* f39 = IA_sh; expected 0.09270283673376876
scalar f39 = f37/f38*100
display "IA_sh = " %20.6f f39
* f40 = ID_p; expected 170.64
quietly summarize value if role == "ID_p"
scalar f40 = r(sum)
display "ID_p = " %20.6f f40
* f41 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f41 = r(sum)
display "ID_a = " %20.6f f41
* f42 = ID_sh; expected 0.0008411982336434305
scalar f42 = f40/f41*100
display "ID_sh = " %20.6f f42
* f43 = IL_p; expected 34232.85
quietly summarize value if role == "IL_p"
scalar f43 = r(sum)
display "IL_p = " %20.6f f43
* f44 = IL_a; expected 191820799.09
quietly summarize value if role == "IL_a"
scalar f44 = r(sum)
display "IL_a = " %20.6f f44
* f45 = IL_sh; expected 0.01784626597449339
scalar f45 = f43/f44*100
display "IL_sh = " %20.6f f45
* f46 = IN_p; expected 130045.61
quietly summarize value if role == "IN_p"
scalar f46 = r(sum)
display "IN_p = " %20.6f f46
* f47 = IN_a; expected 106896527.33
quietly summarize value if role == "IN_a"
scalar f47 = r(sum)
display "IN_a = " %20.6f f47
* f48 = IN_sh; expected 0.12165559840736127
scalar f48 = f46/f47*100
display "IN_sh = " %20.6f f48
* f49 = KS_p; expected 74864.84
quietly summarize value if role == "KS_p"
scalar f49 = r(sum)
display "KS_p = " %20.6f f49
* f50 = KS_a; expected 61984540.02
quietly summarize value if role == "KS_a"
scalar f50 = r(sum)
display "KS_a = " %20.6f f50
* f51 = KS_sh; expected 0.12077985893876766
scalar f51 = f49/f50*100
display "KS_sh = " %20.6f f51
* f52 = KY_p; expected 76839.39
quietly summarize value if role == "KY_p"
scalar f52 = r(sum)
display "KY_p = " %20.6f f52
* f53 = KY_a; expected 74373406.58
quietly summarize value if role == "KY_a"
scalar f53 = r(sum)
display "KY_a = " %20.6f f53
* f54 = KY_sh; expected 0.10331567899521646
scalar f54 = f52/f53*100
display "KY_sh = " %20.6f f54
* f55 = LA_p; expected 450892.82
quietly summarize value if role == "LA_p"
scalar f55 = r(sum)
display "LA_p = " %20.6f f55
* f56 = LA_a; expected 102391851.00999999
quietly summarize value if role == "LA_a"
scalar f56 = r(sum)
display "LA_a = " %20.6f f56
* f57 = LA_sh; expected 0.44036006337649275
scalar f57 = f55/f56*100
display "LA_sh = " %20.6f f57
* f58 = MA_p; expected 430143.0
quietly summarize value if role == "MA_p"
scalar f58 = r(sum)
display "MA_p = " %20.6f f58
* f59 = MA_a; expected 22455567.38
quietly summarize value if role == "MA_a"
scalar f59 = r(sum)
display "MA_a = " %20.6f f59
* f60 = MA_sh; expected 1.9155294218177088
scalar f60 = f58/f59*100
display "MA_sh = " %20.6f f60
* f61 = MD_p; expected 360344.51
quietly summarize value if role == "MD_p"
scalar f61 = r(sum)
display "MD_p = " %20.6f f61
* f62 = MD_a; expected 37605845.97
quietly summarize value if role == "MD_a"
scalar f62 = r(sum)
display "MD_a = " %20.6f f62
* f63 = MD_sh; expected 0.9582140773736728
scalar f63 = f61/f62*100
display "MD_sh = " %20.6f f63
* f64 = ME_p; expected 166848.33
quietly summarize value if role == "ME_p"
scalar f64 = r(sum)
display "ME_p = " %20.6f f64
* f65 = ME_a; expected 14843055.42
quietly summarize value if role == "ME_a"
scalar f65 = r(sum)
display "ME_a = " %20.6f f65
* f66 = ME_sh; expected 1.1240834537017446
scalar f66 = f64/f65*100
display "ME_sh = " %20.6f f66
* f67 = MI_p; expected 1734445.11
quietly summarize value if role == "MI_p"
scalar f67 = r(sum)
display "MI_p = " %20.6f f67
* f68 = MI_a; expected 128531694.39
quietly summarize value if role == "MI_a"
scalar f68 = r(sum)
display "MI_a = " %20.6f f68
* f69 = MI_sh; expected 1.3494298960513378
scalar f69 = f67/f68*100
display "MI_sh = " %20.6f f69
* f70 = MN_p; expected 22742.57
quietly summarize value if role == "MN_p"
scalar f70 = r(sum)
display "MN_p = " %20.6f f70
* f71 = MN_a; expected 58830394.84
quietly summarize value if role == "MN_a"
scalar f71 = r(sum)
display "MN_a = " %20.6f f71
* f72 = MN_sh; expected 0.03865785715335171
scalar f72 = f70/f71*100
display "MN_sh = " %20.6f f72
* f73 = MO_p; expected 133564.87
quietly summarize value if role == "MO_p"
scalar f73 = r(sum)
display "MO_p = " %20.6f f73
* f74 = MO_a; expected 71526875.37
quietly summarize value if role == "MO_a"
scalar f74 = r(sum)
display "MO_a = " %20.6f f74
* f75 = MO_sh; expected 0.18673382460660393
scalar f75 = f73/f74*100
display "MO_sh = " %20.6f f75
* f76 = MS_p; expected 10576.81
quietly summarize value if role == "MS_p"
scalar f76 = r(sum)
display "MS_p = " %20.6f f76
* f77 = MS_a; expected 78429347.65
quietly summarize value if role == "MS_a"
scalar f77 = r(sum)
display "MS_a = " %20.6f f77
* f78 = MS_sh; expected 0.013485780918643149
scalar f78 = f76/f77*100
display "MS_sh = " %20.6f f78
* f79 = MT_p; expected 468033.39
quietly summarize value if role == "MT_p"
scalar f79 = r(sum)
display "MT_p = " %20.6f f79
* f80 = MT_a; expected 26725203.009999998
quietly summarize value if role == "MT_a"
scalar f80 = r(sum)
display "MT_a = " %20.6f f80
* f81 = MT_sh; expected 1.7512809531320377
scalar f81 = f79/f80*100
display "MT_sh = " %20.6f f81
* f82 = NC_p; expected 250772.38
quietly summarize value if role == "NC_p"
scalar f82 = r(sum)
display "NC_p = " %20.6f f82
* f83 = NC_a; expected 134695641.93
quietly summarize value if role == "NC_a"
scalar f83 = r(sum)
display "NC_a = " %20.6f f83
* f84 = NC_sh; expected 0.18617705547617044
scalar f84 = f82/f83*100
display "NC_sh = " %20.6f f84
* f85 = ND_p; expected 31552.45
quietly summarize value if role == "ND_p"
scalar f85 = r(sum)
display "ND_p = " %20.6f f85
* f86 = ND_a; expected 42873330.01
quietly summarize value if role == "ND_a"
scalar f86 = r(sum)
display "ND_a = " %20.6f f86
* f87 = ND_sh; expected 0.07359458664078705
scalar f87 = f85/f86*100
display "ND_sh = " %20.6f f87
* f88 = NE_p; expected 76108.95
quietly summarize value if role == "NE_p"
scalar f88 = r(sum)
display "NE_p = " %20.6f f88
* f89 = NE_a; expected 39808303.87
quietly summarize value if role == "NE_a"
scalar f89 = r(sum)
display "NE_a = " %20.6f f89
* f90 = NE_sh; expected 0.1911886280022008
scalar f90 = f88/f89*100
display "NE_sh = " %20.6f f90
* f91 = NH_p; expected 179899.02
quietly summarize value if role == "NH_p"
scalar f91 = r(sum)
display "NH_p = " %20.6f f91
* f92 = NH_a; expected 19112245.580000002
quietly summarize value if role == "NH_a"
scalar f92 = r(sum)
display "NH_a = " %20.6f f92
* f93 = NH_sh; expected 0.9412762055980236
scalar f93 = f91/f92*100
display "NH_sh = " %20.6f f93
* f94 = NJ_p; expected 165083.79
quietly summarize value if role == "NJ_p"
scalar f94 = r(sum)
display "NJ_p = " %20.6f f94
* f95 = NJ_a; expected 60963388.35
quietly summarize value if role == "NJ_a"
scalar f95 = r(sum)
display "NJ_a = " %20.6f f95
* f96 = NJ_sh; expected 0.2707916906655993
scalar f96 = f94/f95*100
display "NJ_sh = " %20.6f f96
* f97 = NM_p; expected 423.38
quietly summarize value if role == "NM_p"
scalar f97 = r(sum)
display "NM_p = " %20.6f f97
* f98 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f98 = r(sum)
display "NM_a = " %20.6f f98
* f99 = NM_sh; expected 0.0010734919623364384
scalar f99 = f97/f98*100
display "NM_sh = " %20.6f f99
* f100 = NV_p; expected 7317.88
quietly summarize value if role == "NV_p"
scalar f100 = r(sum)
display "NV_p = " %20.6f f100
* f101 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f101 = r(sum)
display "NV_a = " %20.6f f101
* f102 = NV_sh; expected 0.016192584719841325
scalar f102 = f100/f101*100
display "NV_sh = " %20.6f f102
* f103 = NY_p; expected 1231205.53
quietly summarize value if role == "NY_p"
scalar f103 = r(sum)
display "NY_p = " %20.6f f103
* f104 = NY_a; expected 130936043.14
quietly summarize value if role == "NY_a"
scalar f104 = r(sum)
display "NY_a = " %20.6f f104
* f105 = NY_sh; expected 0.9403106283604166
scalar f105 = f103/f104*100
display "NY_sh = " %20.6f f105
* f106 = OH_p; expected 1162109.74
quietly summarize value if role == "OH_p"
scalar f106 = r(sum)
display "OH_p = " %20.6f f106
* f107 = OH_a; expected 145331001.56
quietly summarize value if role == "OH_a"
scalar f107 = r(sum)
display "OH_a = " %20.6f f107
* f108 = OH_sh; expected 0.7996296230850802
scalar f108 = f106/f107*100
display "OH_sh = " %20.6f f108
* f109 = OK_p; expected 34911.71
quietly summarize value if role == "OK_p"
scalar f109 = r(sum)
display "OK_p = " %20.6f f109
* f110 = OK_a; expected 89894620.03
quietly summarize value if role == "OK_a"
scalar f110 = r(sum)
display "OK_a = " %20.6f f110
* f111 = OK_sh; expected 0.038836261823398464
scalar f111 = f109/f110*100
display "OK_sh = " %20.6f f111
* f112 = OR_p; expected 156.8
quietly summarize value if role == "OR_p"
scalar f112 = r(sum)
display "OR_p = " %20.6f f112
* f113 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f113 = r(sum)
display "OR_a = " %20.6f f113
* f114 = OR_sh; expected 0.00024392313587666867
scalar f114 = f112/f113*100
display "OR_sh = " %20.6f f114
* f115 = PA_p; expected 294323.85
quietly summarize value if role == "PA_p"
scalar f115 = r(sum)
display "PA_p = " %20.6f f115
* f116 = PA_a; expected 245720750.91
quietly summarize value if role == "PA_a"
scalar f116 = r(sum)
display "PA_a = " %20.6f f116
* f117 = PA_sh; expected 0.11977981058172893
scalar f117 = f115/f116*100
display "PA_sh = " %20.6f f117
* f118 = RI_p; expected 68930.32
quietly summarize value if role == "RI_p"
scalar f118 = r(sum)
display "RI_p = " %20.6f f118
* f119 = RI_a; expected 9812010.14
quietly summarize value if role == "RI_a"
scalar f119 = r(sum)
display "RI_a = " %20.6f f119
* f120 = RI_sh; expected 0.70250966944068
scalar f120 = f118/f119*100
display "RI_sh = " %20.6f f120
* f121 = SC_p; expected 115989.15
quietly summarize value if role == "SC_p"
scalar f121 = r(sum)
display "SC_p = " %20.6f f121
* f122 = SC_a; expected 103942989.53999999
quietly summarize value if role == "SC_a"
scalar f122 = r(sum)
display "SC_a = " %20.6f f122
* f123 = SC_sh; expected 0.11158919953458173
scalar f123 = f121/f122*100
display "SC_sh = " %20.6f f123
* f124 = SD_p; expected 7398.13
quietly summarize value if role == "SD_p"
scalar f124 = r(sum)
display "SD_p = " %20.6f f124
* f125 = SD_a; expected 21865727.34
quietly summarize value if role == "SD_a"
scalar f125 = r(sum)
display "SD_a = " %20.6f f125
* f126 = SD_sh; expected 0.03383436500859614
scalar f126 = f124/f125*100
display "SD_sh = " %20.6f f126
* f127 = TN_p; expected 109459.78
quietly summarize value if role == "TN_p"
scalar f127 = r(sum)
display "TN_p = " %20.6f f127
* f128 = TN_a; expected 75446353.13
quietly summarize value if role == "TN_a"
scalar f128 = r(sum)
display "TN_a = " %20.6f f128
* f129 = TN_sh; expected 0.14508293039875922
scalar f129 = f127/f128*100
display "TN_sh = " %20.6f f129
* f130 = TX_p; expected 244673.22999999998
quietly summarize value if role == "TX_p"
scalar f130 = r(sum)
display "TX_p = " %20.6f f130
* f131 = TX_a; expected 600981979.53
quietly summarize value if role == "TX_a"
scalar f131 = r(sum)
display "TX_a = " %20.6f f131
* f132 = TX_sh; expected 0.04071224068837264
scalar f132 = f130/f131*100
display "TX_sh = " %20.6f f132
* f133 = UT_p; expected 31072.87
quietly summarize value if role == "UT_p"
scalar f133 = r(sum)
display "UT_p = " %20.6f f133
* f134 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f134 = r(sum)
display "UT_a = " %20.6f f134
* f135 = UT_sh; expected 0.0814618953837398
scalar f135 = f133/f134*100
display "UT_sh = " %20.6f f135
* f136 = VA_p; expected 644514.9
quietly summarize value if role == "VA_p"
scalar f136 = r(sum)
display "VA_p = " %20.6f f136
* f137 = VA_a; expected 106388642.5
quietly summarize value if role == "VA_a"
scalar f137 = r(sum)
display "VA_a = " %20.6f f137
* f138 = VA_sh; expected 0.6058117528851823
scalar f138 = f136/f137*100
display "VA_sh = " %20.6f f138
* f139 = VT_p; expected 3891.38
quietly summarize value if role == "VT_p"
scalar f139 = r(sum)
display "VT_p = " %20.6f f139
* f140 = VT_a; expected 2033030.3699999999
quietly summarize value if role == "VT_a"
scalar f140 = r(sum)
display "VT_a = " %20.6f f140
* f141 = VT_sh; expected 0.19140786372020602
scalar f141 = f139/f140*100
display "VT_sh = " %20.6f f141
* f142 = WA_p; expected 13636.6
quietly summarize value if role == "WA_p"
scalar f142 = r(sum)
display "WA_p = " %20.6f f142
* f143 = WA_a; expected 101670382.0
quietly summarize value if role == "WA_a"
scalar f143 = r(sum)
display "WA_a = " %20.6f f143
* f144 = WA_sh; expected 0.013412559028252693
scalar f144 = f142/f143*100
display "WA_sh = " %20.6f f144
* f145 = WI_p; expected 109587.46
quietly summarize value if role == "WI_p"
scalar f145 = r(sum)
display "WI_p = " %20.6f f145
* f146 = WI_a; expected 66253086.199999996
quietly summarize value if role == "WI_a"
scalar f146 = r(sum)
display "WI_a = " %20.6f f146
* f147 = WI_sh; expected 0.16540732860230142
scalar f147 = f145/f146*100
display "WI_sh = " %20.6f f147
* f148 = WV_p; expected 141933.06
quietly summarize value if role == "WV_p"
scalar f148 = r(sum)
display "WV_p = " %20.6f f148
* f149 = WV_a; expected 53389455.5
quietly summarize value if role == "WV_a"
scalar f149 = r(sum)
display "WV_a = " %20.6f f149
* f150 = WV_sh; expected 0.26584474157073956
scalar f150 = f148/f149*100
display "WV_sh = " %20.6f f150
* f151 = WY_p; expected 52701.83
quietly summarize value if role == "WY_p"
scalar f151 = r(sum)
display "WY_p = " %20.6f f151
* f152 = WY_a; expected 45576516.81
quietly summarize value if role == "WY_a"
scalar f152 = r(sum)
display "WY_a = " %20.6f f152
* f153 = WY_sh; expected 0.11563373791749838
scalar f153 = f151/f152*100
display "WY_sh = " %20.6f f153
* f154 = US_p; expected 19244770.96
quietly summarize value if role == "US_p"
scalar f154 = r(sum)
display "US_p = " %20.6f f154
* f155 = US_a; expected 4425028525.98
quietly summarize value if role == "US_a"
scalar f155 = r(sum)
display "US_a = " %20.6f f155
* f156 = US_sh; expected 0.43490727454096834
scalar f156 = f154/f155*100
display "US_sh = " %20.6f f156
