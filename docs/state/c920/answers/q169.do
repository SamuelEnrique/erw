* Reprint the figures of question q169 of chain 920 from q169.csv (Stata; not run here).
* Which states make more electricity than they use, and which use more than they make?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q169.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_g; expected 7537732.25
quietly summarize value if role == "AK_g"
scalar f1 = r(sum)
display "AK_g = " %20.6f f1
* f2 = AK_u; expected 6052069.97
quietly summarize value if role == "AK_u"
scalar f2 = r(sum)
display "AK_u = " %20.6f f2
* f3 = AK_r; expected 1.2454800237545833
scalar f3 = f1/f2
display "AK_r = " %20.6f f3
* f4 = AL_g; expected 142994795.07
quietly summarize value if role == "AL_g"
scalar f4 = r(sum)
display "AL_g = " %20.6f f4
* f5 = AL_u; expected 88781780.99000001
quietly summarize value if role == "AL_u"
scalar f5 = r(sum)
display "AL_u = " %20.6f f5
* f6 = AL_r; expected 1.6106321981320277
scalar f6 = f4/f5
display "AL_r = " %20.6f f6
* f7 = AR_g; expected 68607241.02
quietly summarize value if role == "AR_g"
scalar f7 = r(sum)
display "AR_g = " %20.6f f7
* f8 = AR_u; expected 52936686.0
quietly summarize value if role == "AR_u"
scalar f8 = r(sum)
display "AR_u = " %20.6f f8
* f9 = AR_r; expected 1.296024481396512
scalar f9 = f7/f8
display "AR_r = " %20.6f f9
* f10 = AZ_g; expected 116470875.97
quietly summarize value if role == "AZ_g"
scalar f10 = r(sum)
display "AZ_g = " %20.6f f10
* f11 = AZ_u; expected 92082779.01
quietly summarize value if role == "AZ_u"
scalar f11 = r(sum)
display "AZ_u = " %20.6f f11
* f12 = AZ_r; expected 1.264849706125306
scalar f12 = f10/f11
display "AZ_r = " %20.6f f12
* f13 = CA_g; expected 205105814.24
quietly summarize value if role == "CA_g"
scalar f13 = r(sum)
display "CA_g = " %20.6f f13
* f14 = CA_u; expected 242973989.0
quietly summarize value if role == "CA_u"
scalar f14 = r(sum)
display "CA_u = " %20.6f f14
* f15 = CA_r; expected 0.8441472072140199
scalar f15 = f13/f14
display "CA_r = " %20.6f f15
* f16 = CO_g; expected 56644901.15
quietly summarize value if role == "CO_g"
scalar f16 = r(sum)
display "CO_g = " %20.6f f16
* f17 = CO_u; expected 56894225.98
quietly summarize value if role == "CO_u"
scalar f17 = r(sum)
display "CO_u = " %20.6f f17
* f18 = CO_r; expected 0.9956177480982403
scalar f18 = f16/f17
display "CO_r = " %20.6f f18
* f19 = CT_g; expected 43773266.27
quietly summarize value if role == "CT_g"
scalar f19 = r(sum)
display "CT_g = " %20.6f f19
* f20 = CT_u; expected 27719996.03
quietly summarize value if role == "CT_u"
scalar f20 = r(sum)
display "CT_u = " %20.6f f20
* f21 = CT_r; expected 1.579122385970991
scalar f21 = f19/f20
display "CT_r = " %20.6f f21
* f22 = DC_g; expected 198158.72
quietly summarize value if role == "DC_g"
scalar f22 = r(sum)
display "DC_g = " %20.6f f22
* f23 = DC_u; expected 10250948.01
quietly summarize value if role == "DC_u"
scalar f23 = r(sum)
display "DC_u = " %20.6f f23
* f24 = DC_r; expected 0.01933077016942163
scalar f24 = f22/f23
display "DC_r = " %20.6f f24
* f25 = DE_g; expected 5461634.0200000005
quietly summarize value if role == "DE_g"
scalar f25 = r(sum)
display "DE_g = " %20.6f f25
* f26 = DE_u; expected 11569836.98
quietly summarize value if role == "DE_u"
scalar f26 = r(sum)
display "DE_u = " %20.6f f26
* f27 = DE_r; expected 0.472057992644249
scalar f27 = f25/f26
display "DE_r = " %20.6f f27
* f28 = FL_g; expected 268262996.45
quietly summarize value if role == "FL_g"
scalar f28 = r(sum)
display "FL_g = " %20.6f f28
* f29 = FL_u; expected 259077420.01
quietly summarize value if role == "FL_u"
scalar f29 = r(sum)
display "FL_u = " %20.6f f29
* f30 = FL_r; expected 1.0354549479443074
scalar f30 = f28/f29
display "FL_r = " %20.6f f30
* f31 = GA_g; expected 145688390.72
quietly summarize value if role == "GA_g"
scalar f31 = r(sum)
display "GA_g = " %20.6f f31
* f32 = GA_u; expected 153163001.98
quietly summarize value if role == "GA_u"
scalar f32 = r(sum)
display "GA_u = " %20.6f f32
* f33 = GA_r; expected 0.9511983235939968
scalar f33 = f31/f32
display "GA_r = " %20.6f f33
* f34 = HI_g; expected 9323134.87
quietly summarize value if role == "HI_g"
scalar f34 = r(sum)
display "HI_g = " %20.6f f34
* f35 = HI_u; expected 9178678.02
quietly summarize value if role == "HI_u"
scalar f35 = r(sum)
display "HI_u = " %20.6f f35
* f36 = HI_r; expected 1.015738306724044
scalar f36 = f34/f35
display "HI_r = " %20.6f f36
* f37 = IA_g; expected 74504731.93
quietly summarize value if role == "IA_g"
scalar f37 = r(sum)
display "IA_g = " %20.6f f37
* f38 = IA_u; expected 58952691.99
quietly summarize value if role == "IA_u"
scalar f38 = r(sum)
display "IA_u = " %20.6f f38
* f39 = IA_r; expected 1.2638054245705703
scalar f39 = f37/f38
display "IA_r = " %20.6f f39
* f40 = ID_g; expected 20285349.3
quietly summarize value if role == "ID_g"
scalar f40 = r(sum)
display "ID_g = " %20.6f f40
* f41 = ID_u; expected 26808107.009999998
quietly summarize value if role == "ID_u"
scalar f41 = r(sum)
display "ID_u = " %20.6f f41
* f42 = ID_r; expected 0.7566871205204131
scalar f42 = f40/f41
display "ID_r = " %20.6f f42
* f43 = IL_g; expected 191820799.09
quietly summarize value if role == "IL_g"
scalar f43 = r(sum)
display "IL_g = " %20.6f f43
* f44 = IL_u; expected 136323455.98
quietly summarize value if role == "IL_u"
scalar f44 = r(sum)
display "IL_u = " %20.6f f44
* f45 = IL_r; expected 1.407100470796031
scalar f45 = f43/f44
display "IL_r = " %20.6f f45
* f46 = IN_g; expected 106896527.33
quietly summarize value if role == "IN_g"
scalar f46 = r(sum)
display "IN_g = " %20.6f f46
* f47 = IN_u; expected 103504028.98
quietly summarize value if role == "IN_u"
scalar f47 = r(sum)
display "IN_u = " %20.6f f47
* f48 = IN_r; expected 1.0327764859342385
scalar f48 = f46/f47
display "IN_r = " %20.6f f48
* f49 = KS_g; expected 61984540.02
quietly summarize value if role == "KS_g"
scalar f49 = r(sum)
display "KS_g = " %20.6f f49
* f50 = KS_u; expected 41529087.95
quietly summarize value if role == "KS_u"
scalar f50 = r(sum)
display "KS_u = " %20.6f f50
* f51 = KS_r; expected 1.4925572190419365
scalar f51 = f49/f50
display "KS_r = " %20.6f f51
* f52 = KY_g; expected 74373406.58
quietly summarize value if role == "KY_g"
scalar f52 = r(sum)
display "KY_g = " %20.6f f52
* f53 = KY_u; expected 76156122.98
quietly summarize value if role == "KY_u"
scalar f53 = r(sum)
display "KY_u = " %20.6f f53
* f54 = KY_r; expected 0.976591292594186
scalar f54 = f52/f53
display "KY_r = " %20.6f f54
* f55 = LA_g; expected 102391851.00999999
quietly summarize value if role == "LA_g"
scalar f55 = r(sum)
display "LA_g = " %20.6f f55
* f56 = LA_u; expected 97288589.01
quietly summarize value if role == "LA_u"
scalar f56 = r(sum)
display "LA_u = " %20.6f f56
* f57 = LA_r; expected 1.0524548875868212
scalar f57 = f55/f56
display "LA_r = " %20.6f f57
* f58 = MA_g; expected 22455567.38
quietly summarize value if role == "MA_g"
scalar f58 = r(sum)
display "MA_g = " %20.6f f58
* f59 = MA_u; expected 51640516.980000004
quietly summarize value if role == "MA_u"
scalar f59 = r(sum)
display "MA_u = " %20.6f f59
* f60 = MA_r; expected 0.43484396929443747
scalar f60 = f58/f59
display "MA_r = " %20.6f f60
* f61 = MD_g; expected 37605845.97
quietly summarize value if role == "MD_g"
scalar f61 = r(sum)
display "MD_g = " %20.6f f61
* f62 = MD_u; expected 59635939.02
quietly summarize value if role == "MD_u"
scalar f62 = r(sum)
display "MD_u = " %20.6f f62
* f63 = MD_r; expected 0.6305903216747906
scalar f63 = f61/f62
display "MD_r = " %20.6f f63
* f64 = ME_g; expected 14843055.42
quietly summarize value if role == "ME_g"
scalar f64 = r(sum)
display "ME_g = " %20.6f f64
* f65 = ME_u; expected 11220316.0
quietly summarize value if role == "ME_u"
scalar f65 = r(sum)
display "ME_u = " %20.6f f65
* f66 = ME_r; expected 1.3228732078490482
scalar f66 = f64/f65
display "ME_r = " %20.6f f66
* f67 = MI_g; expected 128531694.39
quietly summarize value if role == "MI_g"
scalar f67 = r(sum)
display "MI_g = " %20.6f f67
* f68 = MI_u; expected 100460616.02
quietly summarize value if role == "MI_u"
scalar f68 = r(sum)
display "MI_u = " %20.6f f68
* f69 = MI_r; expected 1.2794237133128024
scalar f69 = f67/f68
display "MI_r = " %20.6f f69
* f70 = MN_g; expected 58830394.84
quietly summarize value if role == "MN_g"
scalar f70 = r(sum)
display "MN_g = " %20.6f f70
* f71 = MN_u; expected 65061536.0
quietly summarize value if role == "MN_u"
scalar f71 = r(sum)
display "MN_u = " %20.6f f71
* f72 = MN_r; expected 0.9042269589208592
scalar f72 = f70/f71
display "MN_r = " %20.6f f72
* f73 = MO_g; expected 71526875.37
quietly summarize value if role == "MO_g"
scalar f73 = r(sum)
display "MO_g = " %20.6f f73
* f74 = MO_u; expected 80043851.98
quietly summarize value if role == "MO_u"
scalar f74 = r(sum)
display "MO_u = " %20.6f f74
* f75 = MO_r; expected 0.8935961176365166
scalar f75 = f73/f74
display "MO_r = " %20.6f f75
* f76 = MS_g; expected 78429347.65
quietly summarize value if role == "MS_g"
scalar f76 = r(sum)
display "MS_g = " %20.6f f76
* f77 = MS_u; expected 49466436.0
quietly summarize value if role == "MS_u"
scalar f77 = r(sum)
display "MS_u = " %20.6f f77
* f78 = MS_r; expected 1.585506335043018
scalar f78 = f76/f77
display "MS_r = " %20.6f f78
* f79 = MT_g; expected 26725203.009999998
quietly summarize value if role == "MT_g"
scalar f79 = r(sum)
display "MT_g = " %20.6f f79
* f80 = MT_u; expected 15352668.0
quietly summarize value if role == "MT_u"
scalar f80 = r(sum)
display "MT_u = " %20.6f f80
* f81 = MT_r; expected 1.7407530085324583
scalar f81 = f79/f80
display "MT_r = " %20.6f f81
* f82 = NC_g; expected 134695641.93
quietly summarize value if role == "NC_g"
scalar f82 = r(sum)
display "NC_g = " %20.6f f82
* f83 = NC_u; expected 140436905.01
quietly summarize value if role == "NC_u"
scalar f83 = r(sum)
display "NC_u = " %20.6f f83
* f84 = NC_r; expected 0.9591185587606679
scalar f84 = f82/f83
display "NC_r = " %20.6f f84
* f85 = ND_g; expected 42873330.01
quietly summarize value if role == "ND_g"
scalar f85 = r(sum)
display "ND_g = " %20.6f f85
* f86 = ND_u; expected 30276856.02
quietly summarize value if role == "ND_u"
scalar f86 = r(sum)
display "ND_u = " %20.6f f86
* f87 = ND_r; expected 1.4160429993682018
scalar f87 = f85/f86
display "ND_r = " %20.6f f87
* f88 = NE_g; expected 39808303.87
quietly summarize value if role == "NE_g"
scalar f88 = r(sum)
display "NE_g = " %20.6f f88
* f89 = NE_u; expected 37554507.99
quietly summarize value if role == "NE_u"
scalar f89 = r(sum)
display "NE_u = " %20.6f f89
* f90 = NE_r; expected 1.060013990347048
scalar f90 = f88/f89
display "NE_r = " %20.6f f90
* f91 = NH_g; expected 19112245.580000002
quietly summarize value if role == "NH_g"
scalar f91 = r(sum)
display "NH_g = " %20.6f f91
* f92 = NH_u; expected 11110327.01
quietly summarize value if role == "NH_u"
scalar f92 = r(sum)
display "NH_u = " %20.6f f92
* f93 = NH_r; expected 1.72022349682397
scalar f93 = f91/f92
display "NH_r = " %20.6f f93
* f94 = NJ_g; expected 60963388.35
quietly summarize value if role == "NJ_g"
scalar f94 = r(sum)
display "NJ_g = " %20.6f f94
* f95 = NJ_u; expected 74000549.01
quietly summarize value if role == "NJ_u"
scalar f95 = r(sum)
display "NJ_u = " %20.6f f95
* f96 = NJ_r; expected 0.8238234603065142
scalar f96 = f94/f95
display "NJ_r = " %20.6f f96
* f97 = NM_g; expected 39439512.81
quietly summarize value if role == "NM_g"
scalar f97 = r(sum)
display "NM_g = " %20.6f f97
* f98 = NM_u; expected 31509274.009999998
quietly summarize value if role == "NM_u"
scalar f98 = r(sum)
display "NM_u = " %20.6f f98
* f99 = NM_r; expected 1.2516795149733762
scalar f99 = f97/f98
display "NM_r = " %20.6f f99
* f100 = NV_g; expected 45192785.01
quietly summarize value if role == "NV_g"
scalar f100 = r(sum)
display "NV_g = " %20.6f f100
* f101 = NV_u; expected 39842342.03
quietly summarize value if role == "NV_u"
scalar f101 = r(sum)
display "NV_u = " %20.6f f101
* f102 = NV_r; expected 1.1342903731906946
scalar f102 = f100/f101
display "NV_r = " %20.6f f102
* f103 = NY_g; expected 130936043.14
quietly summarize value if role == "NY_g"
scalar f103 = r(sum)
display "NY_g = " %20.6f f103
* f104 = NY_u; expected 143761123.01
quietly summarize value if role == "NY_u"
scalar f104 = r(sum)
display "NY_u = " %20.6f f104
* f105 = NY_r; expected 0.910788956002327
scalar f105 = f103/f104
display "NY_r = " %20.6f f105
* f106 = OH_g; expected 145331001.56
quietly summarize value if role == "OH_g"
scalar f106 = r(sum)
display "OH_g = " %20.6f f106
* f107 = OH_u; expected 161909384.04
quietly summarize value if role == "OH_u"
scalar f107 = r(sum)
display "OH_u = " %20.6f f107
* f108 = OH_r; expected 0.8976070313756226
scalar f108 = f106/f107
display "OH_r = " %20.6f f108
* f109 = OK_g; expected 89894620.03
quietly summarize value if role == "OK_g"
scalar f109 = r(sum)
display "OK_g = " %20.6f f109
* f110 = OK_u; expected 74470647.0
quietly summarize value if role == "OK_u"
scalar f110 = r(sum)
display "OK_u = " %20.6f f110
* f111 = OK_r; expected 1.207114798264073
scalar f111 = f109/f110
display "OK_r = " %20.6f f111
* f112 = OR_g; expected 64282545.17
quietly summarize value if role == "OR_g"
scalar f112 = r(sum)
display "OR_g = " %20.6f f112
* f113 = OR_u; expected 61544832.99
quietly summarize value if role == "OR_u"
scalar f113 = r(sum)
display "OR_u = " %20.6f f113
* f114 = OR_r; expected 1.0444832173067207
scalar f114 = f112/f113
display "OR_r = " %20.6f f114
* f115 = PA_g; expected 245720750.91
quietly summarize value if role == "PA_g"
scalar f115 = r(sum)
display "PA_g = " %20.6f f115
* f116 = PA_u; expected 143390782.06
quietly summarize value if role == "PA_u"
scalar f116 = r(sum)
display "PA_u = " %20.6f f116
* f117 = PA_r; expected 1.71364398310612
scalar f117 = f115/f116
display "PA_r = " %20.6f f117
* f118 = RI_g; expected 9812010.14
quietly summarize value if role == "RI_g"
scalar f118 = r(sum)
display "RI_g = " %20.6f f118
* f119 = RI_u; expected 7438310.99
quietly summarize value if role == "RI_u"
scalar f119 = r(sum)
display "RI_u = " %20.6f f119
* f120 = RI_r; expected 1.319118030046227
scalar f120 = f118/f119
display "RI_r = " %20.6f f120
* f121 = SC_g; expected 103942989.53999999
quietly summarize value if role == "SC_g"
scalar f121 = r(sum)
display "SC_g = " %20.6f f121
* f122 = SC_u; expected 84955054.03
quietly summarize value if role == "SC_u"
scalar f122 = r(sum)
display "SC_u = " %20.6f f122
* f123 = SC_r; expected 1.223505661043954
scalar f123 = f121/f122
display "SC_r = " %20.6f f123
* f124 = SD_g; expected 21865727.34
quietly summarize value if role == "SD_g"
scalar f124 = r(sum)
display "SD_g = " %20.6f f124
* f125 = SD_u; expected 13852628.99
quietly summarize value if role == "SD_u"
scalar f125 = r(sum)
display "SD_u = " %20.6f f125
* f126 = SD_r; expected 1.5784532564746037
scalar f126 = f124/f125
display "SD_r = " %20.6f f126
* f127 = TN_g; expected 75446353.13
quietly summarize value if role == "TN_g"
scalar f127 = r(sum)
display "TN_g = " %20.6f f127
* f128 = TN_u; expected 107052930.98
quietly summarize value if role == "TN_u"
scalar f128 = r(sum)
display "TN_u = " %20.6f f128
* f129 = TN_r; expected 0.7047574731428432
scalar f129 = f127/f128
display "TN_r = " %20.6f f129
* f130 = TX_g; expected 600981979.53
quietly summarize value if role == "TX_g"
scalar f130 = r(sum)
display "TX_g = " %20.6f f130
* f131 = TX_u; expected 533260492.95
quietly summarize value if role == "TX_u"
scalar f131 = r(sum)
display "TX_u = " %20.6f f131
* f132 = TX_r; expected 1.1269951317889018
scalar f132 = f130/f131
display "TX_r = " %20.6f f132
* f133 = UT_g; expected 38144054.78
quietly summarize value if role == "UT_g"
scalar f133 = r(sum)
display "UT_g = " %20.6f f133
* f134 = UT_u; expected 35294350.01
quietly summarize value if role == "UT_u"
scalar f134 = r(sum)
display "UT_u = " %20.6f f134
* f135 = UT_r; expected 1.0807411035815249
scalar f135 = f133/f134
display "UT_r = " %20.6f f135
* f136 = VA_g; expected 106388642.5
quietly summarize value if role == "VA_g"
scalar f136 = r(sum)
display "VA_g = " %20.6f f136
* f137 = VA_u; expected 147590481.02
quietly summarize value if role == "VA_u"
scalar f137 = r(sum)
display "VA_u = " %20.6f f137
* f138 = VA_r; expected 0.7208367488522736
scalar f138 = f136/f137
display "VA_r = " %20.6f f138
* f139 = VT_g; expected 2033030.3699999999
quietly summarize value if role == "VT_g"
scalar f139 = r(sum)
display "VT_g = " %20.6f f139
* f140 = VT_u; expected 5486548.0
quietly summarize value if role == "VT_u"
scalar f140 = r(sum)
display "VT_u = " %20.6f f140
* f141 = VT_r; expected 0.37054817892780667
scalar f141 = f139/f140
display "VT_r = " %20.6f f141
* f142 = WA_g; expected 101670382.0
quietly summarize value if role == "WA_g"
scalar f142 = r(sum)
display "WA_g = " %20.6f f142
* f143 = WA_u; expected 90115305.01
quietly summarize value if role == "WA_u"
scalar f143 = r(sum)
display "WA_u = " %20.6f f143
* f144 = WA_r; expected 1.1282254661260676
scalar f144 = f142/f143
display "WA_r = " %20.6f f144
* f145 = WI_g; expected 66253086.199999996
quietly summarize value if role == "WI_g"
scalar f145 = r(sum)
display "WI_g = " %20.6f f145
* f146 = WI_u; expected 69937923.01
quietly summarize value if role == "WI_u"
scalar f146 = r(sum)
display "WI_u = " %20.6f f146
* f147 = WI_r; expected 0.9473127503447144
scalar f147 = f145/f146
display "WI_r = " %20.6f f147
* f148 = WV_g; expected 53389455.5
quietly summarize value if role == "WV_g"
scalar f148 = r(sum)
display "WV_g = " %20.6f f148
* f149 = WV_u; expected 33677743.019999996
quietly summarize value if role == "WV_u"
scalar f149 = r(sum)
display "WV_u = " %20.6f f149
* f150 = WV_r; expected 1.5853038449843249
scalar f150 = f148/f149
display "WV_r = " %20.6f f150
* f151 = WY_g; expected 45576516.81
quietly summarize value if role == "WY_g"
scalar f151 = r(sum)
display "WY_g = " %20.6f f151
* f152 = WY_u; expected 17314680.0
quietly summarize value if role == "WY_u"
scalar f152 = r(sum)
display "WY_u = " %20.6f f152
* f153 = WY_r; expected 2.632247134223676
scalar f153 = f151/f152
display "WY_r = " %20.6f f153
* f154 = US_g; expected 4425028525.98
quietly summarize value if role == "US_g"
scalar f154 = r(sum)
display "US_g = " %20.6f f154
* f155 = US_u; expected 4079909353.79
quietly summarize value if role == "US_u"
scalar f155 = r(sum)
display "US_u = " %20.6f f155
* f156 = US_r; expected 1.084589911751202
scalar f156 = f154/f155
display "US_r = " %20.6f f156
