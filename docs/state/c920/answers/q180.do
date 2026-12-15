* Reprint the figures of question q180 of chain 920 from q180.csv (Stata; not run here).
* In which states do dams make most of the electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q180.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_p; expected 1772606.93
quietly summarize value if role == "AK_p"
scalar f1 = r(sum)
display "AK_p = " %20.6f f1
* f2 = AK_a; expected 7537732.25
quietly summarize value if role == "AK_a"
scalar f2 = r(sum)
display "AK_a = " %20.6f f2
* f3 = AK_sh; expected 23.51644859765349
scalar f3 = f1/f2*100
display "AK_sh = " %20.6f f3
* f4 = AL_p; expected 8582855.84
quietly summarize value if role == "AL_p"
scalar f4 = r(sum)
display "AL_p = " %20.6f f4
* f5 = AL_a; expected 142994795.07
quietly summarize value if role == "AL_a"
scalar f5 = r(sum)
display "AL_a = " %20.6f f5
* f6 = AL_sh; expected 6.002215560222628
scalar f6 = f4/f5*100
display "AL_sh = " %20.6f f6
* f7 = AR_p; expected 3920304.0
quietly summarize value if role == "AR_p"
scalar f7 = r(sum)
display "AR_p = " %20.6f f7
* f8 = AR_a; expected 68607241.02
quietly summarize value if role == "AR_a"
scalar f8 = r(sum)
display "AR_a = " %20.6f f8
* f9 = AR_sh; expected 5.714125712848845
scalar f9 = f7/f8*100
display "AR_sh = " %20.6f f9
* f10 = AZ_p; expected 4782575.0
quietly summarize value if role == "AZ_p"
scalar f10 = r(sum)
display "AZ_p = " %20.6f f10
* f11 = AZ_a; expected 116470875.97
quietly summarize value if role == "AZ_a"
scalar f11 = r(sum)
display "AZ_a = " %20.6f f11
* f12 = AZ_sh; expected 4.106241118364966
scalar f12 = f10/f11*100
display "AZ_sh = " %20.6f f12
* f13 = CA_p; expected 28146479.74
quietly summarize value if role == "CA_p"
scalar f13 = r(sum)
display "CA_p = " %20.6f f13
* f14 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f14 = r(sum)
display "CA_a = " %20.6f f14
* f15 = CA_sh; expected 13.722906805101594
scalar f15 = f13/f14*100
display "CA_sh = " %20.6f f15
* f16 = CO_p; expected 1725375.28
quietly summarize value if role == "CO_p"
scalar f16 = r(sum)
display "CO_p = " %20.6f f16
* f17 = CO_a; expected 56644901.15
quietly summarize value if role == "CO_a"
scalar f17 = r(sum)
display "CO_a = " %20.6f f17
* f18 = CO_sh; expected 3.0459498471558373
scalar f18 = f16/f17*100
display "CO_sh = " %20.6f f18
* f19 = CT_p; expected 292042.66
quietly summarize value if role == "CT_p"
scalar f19 = r(sum)
display "CT_p = " %20.6f f19
* f20 = CT_a; expected 43773266.27
quietly summarize value if role == "CT_a"
scalar f20 = r(sum)
display "CT_a = " %20.6f f20
* f21 = CT_sh; expected 0.6671712780093619
scalar f21 = f19/f20*100
display "CT_sh = " %20.6f f21
* f22 = FL_p; expected 228459.0
quietly summarize value if role == "FL_p"
scalar f22 = r(sum)
display "FL_p = " %20.6f f22
* f23 = FL_a; expected 268262996.45
quietly summarize value if role == "FL_a"
scalar f23 = r(sum)
display "FL_a = " %20.6f f23
* f24 = FL_sh; expected 0.08516232317660746
scalar f24 = f22/f23*100
display "FL_sh = " %20.6f f24
* f25 = GA_p; expected 2740445.54
quietly summarize value if role == "GA_p"
scalar f25 = r(sum)
display "GA_p = " %20.6f f25
* f26 = GA_a; expected 145688390.72
quietly summarize value if role == "GA_a"
scalar f26 = r(sum)
display "GA_a = " %20.6f f26
* f27 = GA_sh; expected 1.8810321992415238
scalar f27 = f25/f26*100
display "GA_sh = " %20.6f f27
* f28 = HI_p; expected 70279.0
quietly summarize value if role == "HI_p"
scalar f28 = r(sum)
display "HI_p = " %20.6f f28
* f29 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f29 = r(sum)
display "HI_a = " %20.6f f29
* f30 = HI_sh; expected 0.7538129714946407
scalar f30 = f28/f29*100
display "HI_sh = " %20.6f f30
* f31 = IA_p; expected 1149742.0
quietly summarize value if role == "IA_p"
scalar f31 = r(sum)
display "IA_p = " %20.6f f31
* f32 = IA_a; expected 74504731.93
quietly summarize value if role == "IA_a"
scalar f32 = r(sum)
display "IA_a = " %20.6f f32
* f33 = IA_sh; expected 1.5431798359870965
scalar f33 = f31/f32*100
display "IA_sh = " %20.6f f33
* f34 = ID_p; expected 8850664.959999999
quietly summarize value if role == "ID_p"
scalar f34 = r(sum)
display "ID_p = " %20.6f f34
* f35 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f35 = r(sum)
display "ID_a = " %20.6f f35
* f36 = ID_sh; expected 43.63082355204995
scalar f36 = f34/f35*100
display "ID_sh = " %20.6f f36
* f37 = IL_p; expected 99231.0
quietly summarize value if role == "IL_p"
scalar f37 = r(sum)
display "IL_p = " %20.6f f37
* f38 = IL_a; expected 191820799.09
quietly summarize value if role == "IL_a"
scalar f38 = r(sum)
display "IL_a = " %20.6f f38
* f39 = IL_sh; expected 0.05173109510061108
scalar f39 = f37/f38*100
display "IL_sh = " %20.6f f39
* f40 = IN_p; expected 304997.95
quietly summarize value if role == "IN_p"
scalar f40 = r(sum)
display "IN_p = " %20.6f f40
* f41 = IN_a; expected 106896527.33
quietly summarize value if role == "IN_a"
scalar f41 = r(sum)
display "IN_a = " %20.6f f41
* f42 = IN_sh; expected 0.28532072801433633
scalar f42 = f40/f41*100
display "IN_sh = " %20.6f f42
* f43 = KS_p; expected 23330.0
quietly summarize value if role == "KS_p"
scalar f43 = r(sum)
display "KS_p = " %20.6f f43
* f44 = KS_a; expected 61984540.02
quietly summarize value if role == "KS_a"
scalar f44 = r(sum)
display "KS_a = " %20.6f f44
* f45 = KS_sh; expected 0.03763841756746491
scalar f45 = f43/f44*100
display "KS_sh = " %20.6f f45
* f46 = KY_p; expected 4441156.83
quietly summarize value if role == "KY_p"
scalar f46 = r(sum)
display "KY_p = " %20.6f f46
* f47 = KY_a; expected 74373406.58
quietly summarize value if role == "KY_a"
scalar f47 = r(sum)
display "KY_a = " %20.6f f47
* f48 = KY_sh; expected 5.9714312335859665
scalar f48 = f46/f47*100
display "KY_sh = " %20.6f f48
* f49 = LA_p; expected 989487.0
quietly summarize value if role == "LA_p"
scalar f49 = r(sum)
display "LA_p = " %20.6f f49
* f50 = LA_a; expected 102391851.00999999
quietly summarize value if role == "LA_a"
scalar f50 = r(sum)
display "LA_a = " %20.6f f50
* f51 = LA_sh; expected 0.9663728023662379
scalar f51 = f49/f50*100
display "LA_sh = " %20.6f f51
* f52 = MA_p; expected 764848.87
quietly summarize value if role == "MA_p"
scalar f52 = r(sum)
display "MA_p = " %20.6f f52
* f53 = MA_a; expected 22455567.38
quietly summarize value if role == "MA_a"
scalar f53 = r(sum)
display "MA_a = " %20.6f f53
* f54 = MA_sh; expected 3.406054530072622
scalar f54 = f52/f53*100
display "MA_sh = " %20.6f f54
* f55 = MD_p; expected 1563346.0
quietly summarize value if role == "MD_p"
scalar f55 = r(sum)
display "MD_p = " %20.6f f55
* f56 = MD_a; expected 37605845.97
quietly summarize value if role == "MD_a"
scalar f56 = r(sum)
display "MD_a = " %20.6f f56
* f57 = MD_sh; expected 4.15718875529926
scalar f57 = f55/f56*100
display "MD_sh = " %20.6f f57
* f58 = ME_p; expected 2548654.0
quietly summarize value if role == "ME_p"
scalar f58 = r(sum)
display "ME_p = " %20.6f f58
* f59 = ME_a; expected 14843055.42
quietly summarize value if role == "ME_a"
scalar f59 = r(sum)
display "ME_a = " %20.6f f59
* f60 = ME_sh; expected 17.170683042561866
scalar f60 = f58/f59*100
display "ME_sh = " %20.6f f60
* f61 = MI_p; expected 1285683.83
quietly summarize value if role == "MI_p"
scalar f61 = r(sum)
display "MI_p = " %20.6f f61
* f62 = MI_a; expected 128531694.39
quietly summarize value if role == "MI_a"
scalar f62 = r(sum)
display "MI_a = " %20.6f f62
* f63 = MI_sh; expected 1.0002854440702282
scalar f63 = f61/f62*100
display "MI_sh = " %20.6f f63
* f64 = MN_p; expected 774715.28
quietly summarize value if role == "MN_p"
scalar f64 = r(sum)
display "MN_p = " %20.6f f64
* f65 = MN_a; expected 58830394.84
quietly summarize value if role == "MN_a"
scalar f65 = r(sum)
display "MN_a = " %20.6f f65
* f66 = MN_sh; expected 1.3168622820006217
scalar f66 = f64/f65*100
display "MN_sh = " %20.6f f66
* f67 = MO_p; expected 1170100.0
quietly summarize value if role == "MO_p"
scalar f67 = r(sum)
display "MO_p = " %20.6f f67
* f68 = MO_a; expected 71526875.37
quietly summarize value if role == "MO_a"
scalar f68 = r(sum)
display "MO_a = " %20.6f f68
* f69 = MO_sh; expected 1.6358885998405663
scalar f69 = f67/f68*100
display "MO_sh = " %20.6f f69
* f70 = MT_p; expected 8441048.0
quietly summarize value if role == "MT_p"
scalar f70 = r(sum)
display "MT_p = " %20.6f f70
* f71 = MT_a; expected 26725203.009999998
quietly summarize value if role == "MT_a"
scalar f71 = r(sum)
display "MT_a = " %20.6f f71
* f72 = MT_sh; expected 31.58459824174784
scalar f72 = f70/f71*100
display "MT_sh = " %20.6f f72
* f73 = NC_p; expected 4153183.0100000002
quietly summarize value if role == "NC_p"
scalar f73 = r(sum)
display "NC_p = " %20.6f f73
* f74 = NC_a; expected 134695641.93
quietly summarize value if role == "NC_a"
scalar f74 = r(sum)
display "NC_a = " %20.6f f74
* f75 = NC_sh; expected 3.0833833600632516
scalar f75 = f73/f74*100
display "NC_sh = " %20.6f f75
* f76 = ND_p; expected 2004511.0
quietly summarize value if role == "ND_p"
scalar f76 = r(sum)
display "ND_p = " %20.6f f76
* f77 = ND_a; expected 42873330.01
quietly summarize value if role == "ND_a"
scalar f77 = r(sum)
display "ND_a = " %20.6f f77
* f78 = ND_sh; expected 4.675426423682176
scalar f78 = f76/f77*100
display "ND_sh = " %20.6f f78
* f79 = NE_p; expected 1151440.0
quietly summarize value if role == "NE_p"
scalar f79 = r(sum)
display "NE_p = " %20.6f f79
* f80 = NE_a; expected 39808303.87
quietly summarize value if role == "NE_a"
scalar f80 = r(sum)
display "NE_a = " %20.6f f80
* f81 = NE_sh; expected 2.89246184353948
scalar f81 = f79/f80*100
display "NE_sh = " %20.6f f81
* f82 = NH_p; expected 1097983.0
quietly summarize value if role == "NH_p"
scalar f82 = r(sum)
display "NH_p = " %20.6f f82
* f83 = NH_a; expected 19112245.580000002
quietly summarize value if role == "NH_a"
scalar f83 = r(sum)
display "NH_a = " %20.6f f83
* f84 = NH_sh; expected 5.74491885531747
scalar f84 = f82/f83*100
display "NH_sh = " %20.6f f84
* f85 = NJ_p; expected 6342.0
quietly summarize value if role == "NJ_p"
scalar f85 = r(sum)
display "NJ_p = " %20.6f f85
* f86 = NJ_a; expected 60963388.35
quietly summarize value if role == "NJ_a"
scalar f86 = r(sum)
display "NJ_a = " %20.6f f86
* f87 = NJ_sh; expected 0.01040296507731759
scalar f87 = f85/f86*100
display "NJ_sh = " %20.6f f87
* f88 = NM_p; expected 125049.0
quietly summarize value if role == "NM_p"
scalar f88 = r(sum)
display "NM_p = " %20.6f f88
* f89 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f89 = r(sum)
display "NM_a = " %20.6f f89
* f90 = NM_sh; expected 0.3170652756346764
scalar f90 = f88/f89*100
display "NM_sh = " %20.6f f90
* f91 = NV_p; expected 1880946.75
quietly summarize value if role == "NV_p"
scalar f91 = r(sum)
display "NV_p = " %20.6f f91
* f92 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f92 = r(sum)
display "NV_a = " %20.6f f92
* f93 = NV_sh; expected 4.16205097690659
scalar f93 = f91/f92*100
display "NV_sh = " %20.6f f93
* f94 = NY_p; expected 24935141.41
quietly summarize value if role == "NY_p"
scalar f94 = r(sum)
display "NY_p = " %20.6f f94
* f95 = NY_a; expected 130936043.14
quietly summarize value if role == "NY_a"
scalar f95 = r(sum)
display "NY_a = " %20.6f f95
* f96 = NY_sh; expected 19.04375664028486
scalar f96 = f94/f95*100
display "NY_sh = " %20.6f f96
* f97 = OH_p; expected 482809.94
quietly summarize value if role == "OH_p"
scalar f97 = r(sum)
display "OH_p = " %20.6f f97
* f98 = OH_a; expected 145331001.56
quietly summarize value if role == "OH_a"
scalar f98 = r(sum)
display "OH_a = " %20.6f f98
* f99 = OH_sh; expected 0.3322140044570405
scalar f99 = f97/f98*100
display "OH_sh = " %20.6f f99
* f100 = OK_p; expected 2455645.0
quietly summarize value if role == "OK_p"
scalar f100 = r(sum)
display "OK_p = " %20.6f f100
* f101 = OK_a; expected 89894620.03
quietly summarize value if role == "OK_a"
scalar f101 = r(sum)
display "OK_a = " %20.6f f101
* f102 = OK_sh; expected 2.7316929524597713
scalar f102 = f100/f101*100
display "OK_sh = " %20.6f f102
* f103 = OR_p; expected 28706260.0
quietly summarize value if role == "OR_p"
scalar f103 = r(sum)
display "OR_p = " %20.6f f103
* f104 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f104 = r(sum)
display "OR_a = " %20.6f f104
* f105 = OR_sh; expected 44.656383663845524
scalar f105 = f103/f104*100
display "OR_sh = " %20.6f f105
* f106 = PA_p; expected 2532698.0
quietly summarize value if role == "PA_p"
scalar f106 = r(sum)
display "PA_p = " %20.6f f106
* f107 = PA_a; expected 245720750.91
quietly summarize value if role == "PA_a"
scalar f107 = r(sum)
display "PA_a = " %20.6f f107
* f108 = PA_sh; expected 1.0307220658493144
scalar f108 = f106/f107*100
display "PA_sh = " %20.6f f108
* f109 = SC_p; expected 1782578.6
quietly summarize value if role == "SC_p"
scalar f109 = r(sum)
display "SC_p = " %20.6f f109
* f110 = SC_a; expected 103942989.53999999
quietly summarize value if role == "SC_a"
scalar f110 = r(sum)
display "SC_a = " %20.6f f110
* f111 = SC_sh; expected 1.7149579859967536
scalar f111 = f109/f110*100
display "SC_sh = " %20.6f f111
* f112 = SD_p; expected 4194374.0
quietly summarize value if role == "SD_p"
scalar f112 = r(sum)
display "SD_p = " %20.6f f112
* f113 = SD_a; expected 21865727.34
quietly summarize value if role == "SD_a"
scalar f113 = r(sum)
display "SD_a = " %20.6f f113
* f114 = SD_sh; expected 19.182412433758994
scalar f114 = f112/f113*100
display "SD_sh = " %20.6f f114
* f115 = TN_p; expected 8839988.0
quietly summarize value if role == "TN_p"
scalar f115 = r(sum)
display "TN_p = " %20.6f f115
* f116 = TN_a; expected 75446353.13
quietly summarize value if role == "TN_a"
scalar f116 = r(sum)
display "TN_a = " %20.6f f116
* f117 = TN_sh; expected 11.716918887740016
scalar f117 = f115/f116*100
display "TN_sh = " %20.6f f117
* f118 = TX_p; expected 884889.0
quietly summarize value if role == "TX_p"
scalar f118 = r(sum)
display "TX_p = " %20.6f f118
* f119 = TX_a; expected 600981979.53
quietly summarize value if role == "TX_a"
scalar f119 = r(sum)
display "TX_a = " %20.6f f119
* f120 = TX_sh; expected 0.1472405213700468
scalar f120 = f118/f119*100
display "TX_sh = " %20.6f f120
* f121 = UT_p; expected 527509.4400000001
quietly summarize value if role == "UT_p"
scalar f121 = r(sum)
display "UT_p = " %20.6f f121
* f122 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f122 = r(sum)
display "UT_a = " %20.6f f122
* f123 = UT_sh; expected 1.382940128002826
scalar f123 = f121/f122*100
display "UT_sh = " %20.6f f123
* f124 = VA_p; expected 1035572.37
quietly summarize value if role == "VA_p"
scalar f124 = r(sum)
display "VA_p = " %20.6f f124
* f125 = VA_a; expected 106388642.5
quietly summarize value if role == "VA_a"
scalar f125 = r(sum)
display "VA_a = " %20.6f f125
* f126 = VA_sh; expected 0.973386205205128
scalar f126 = f124/f125*100
display "VA_sh = " %20.6f f126
* f127 = VT_p; expected 1010947.0
quietly summarize value if role == "VT_p"
scalar f127 = r(sum)
display "VT_p = " %20.6f f127
* f128 = VT_a; expected 2033030.3699999999
quietly summarize value if role == "VT_a"
scalar f128 = r(sum)
display "VT_a = " %20.6f f128
* f129 = VT_sh; expected 49.72611402750467
scalar f129 = f127/f128*100
display "VT_sh = " %20.6f f129
* f130 = WA_p; expected 64661722.05
quietly summarize value if role == "WA_p"
scalar f130 = r(sum)
display "WA_p = " %20.6f f130
* f131 = WA_a; expected 101670382.0
quietly summarize value if role == "WA_a"
scalar f131 = r(sum)
display "WA_a = " %20.6f f131
* f132 = WA_sh; expected 63.59936962762666
scalar f132 = f130/f131*100
display "WA_sh = " %20.6f f132
* f133 = WI_p; expected 1898727.0
quietly summarize value if role == "WI_p"
scalar f133 = r(sum)
display "WI_p = " %20.6f f133
* f134 = WI_a; expected 66253086.199999996
quietly summarize value if role == "WI_a"
scalar f134 = r(sum)
display "WI_a = " %20.6f f134
* f135 = WI_sh; expected 2.8658695147698645
scalar f135 = f133/f134*100
display "WI_sh = " %20.6f f135
* f136 = WV_p; expected 1422753.0
quietly summarize value if role == "WV_p"
scalar f136 = r(sum)
display "WV_p = " %20.6f f136
* f137 = WV_a; expected 53389455.5
quietly summarize value if role == "WV_a"
scalar f137 = r(sum)
display "WV_a = " %20.6f f137
* f138 = WV_sh; expected 2.66485767025663
scalar f138 = f136/f137*100
display "WV_sh = " %20.6f f138
* f139 = WY_p; expected 829623.0
quietly summarize value if role == "WY_p"
scalar f139 = r(sum)
display "WY_p = " %20.6f f139
* f140 = WY_a; expected 45576516.81
quietly summarize value if role == "WY_a"
scalar f140 = r(sum)
display "WY_a = " %20.6f f140
* f141 = WY_sh; expected 1.820286099217594
scalar f141 = f139/f140*100
display "WY_sh = " %20.6f f141
* f142 = US_p; expected 241302575.78
quietly summarize value if role == "US_p"
scalar f142 = r(sum)
display "US_p = " %20.6f f142
* f143 = US_a; expected 4425028525.98
quietly summarize value if role == "US_a"
scalar f143 = r(sum)
display "US_a = " %20.6f f143
* f144 = US_sh; expected 5.4531304004771215
scalar f144 = f142/f143*100
display "US_sh = " %20.6f f144
