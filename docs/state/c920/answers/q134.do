* Reprint the figures of question q134 of chain 920 from q134.csv (Stata; not run here).
* Which state gets the largest share of its electricity from wind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q134.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_a; expected 7537732.25
quietly summarize value if role == "AK_a"
scalar f1 = r(sum)
display "AK_a = " %20.6f f1
* f2 = AK_w; expected 123812.0
quietly summarize value if role == "AK_w"
scalar f2 = r(sum)
display "AK_w = " %20.6f f2
* f3 = AK_wind_pct; expected 1.6425629870310134
scalar f3 = f2/f1*100
display "AK_wind_pct = " %20.6f f3
* f4 = AL_a; expected 142994795.07
quietly summarize value if role == "AL_a"
scalar f4 = r(sum)
display "AL_a = " %20.6f f4
* f5 = AR_a; expected 68607241.02
quietly summarize value if role == "AR_a"
scalar f5 = r(sum)
display "AR_a = " %20.6f f5
* f6 = AZ_a; expected 116470875.97
quietly summarize value if role == "AZ_a"
scalar f6 = r(sum)
display "AZ_a = " %20.6f f6
* f7 = AZ_w; expected 3149873.7199999997
quietly summarize value if role == "AZ_w"
scalar f7 = r(sum)
display "AZ_w = " %20.6f f7
* f8 = AZ_wind_pct; expected 2.704430351164637
scalar f8 = f7/f6*100
display "AZ_wind_pct = " %20.6f f8
* f9 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f9 = r(sum)
display "CA_a = " %20.6f f9
* f10 = CA_w; expected 15094716.290000001
quietly summarize value if role == "CA_w"
scalar f10 = r(sum)
display "CA_w = " %20.6f f10
* f11 = CA_wind_pct; expected 7.359477519412129
scalar f11 = f10/f9*100
display "CA_wind_pct = " %20.6f f11
* f12 = CO_a; expected 56644901.15
quietly summarize value if role == "CO_a"
scalar f12 = r(sum)
display "CO_a = " %20.6f f12
* f13 = CO_w; expected 17017088.0
quietly summarize value if role == "CO_w"
scalar f13 = r(sum)
display "CO_w = " %20.6f f13
* f14 = CO_wind_pct; expected 30.04169422934901
scalar f14 = f13/f12*100
display "CO_wind_pct = " %20.6f f14
* f15 = CT_a; expected 43773266.27
quietly summarize value if role == "CT_a"
scalar f15 = r(sum)
display "CT_a = " %20.6f f15
* f16 = CT_w; expected 12250.0
quietly summarize value if role == "CT_w"
scalar f16 = r(sum)
display "CT_w = " %20.6f f16
* f17 = CT_wind_pct; expected 0.02798511750171939
scalar f17 = f16/f15*100
display "CT_wind_pct = " %20.6f f17
* f18 = DC_a; expected 198158.72
quietly summarize value if role == "DC_a"
scalar f18 = r(sum)
display "DC_a = " %20.6f f18
* f19 = DE_a; expected 5461634.0200000005
quietly summarize value if role == "DE_a"
scalar f19 = r(sum)
display "DE_a = " %20.6f f19
* f20 = DE_w; expected 4952.0
quietly summarize value if role == "DE_w"
scalar f20 = r(sum)
display "DE_w = " %20.6f f20
* f21 = DE_wind_pct; expected 0.09066883613706507
scalar f21 = f20/f19*100
display "DE_wind_pct = " %20.6f f21
* f22 = FL_a; expected 268262996.45
quietly summarize value if role == "FL_a"
scalar f22 = r(sum)
display "FL_a = " %20.6f f22
* f23 = GA_a; expected 145688390.72
quietly summarize value if role == "GA_a"
scalar f23 = r(sum)
display "GA_a = " %20.6f f23
* f24 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f24 = r(sum)
display "HI_a = " %20.6f f24
* f25 = HI_w; expected 579268.13
quietly summarize value if role == "HI_w"
scalar f25 = r(sum)
display "HI_w = " %20.6f f25
* f26 = HI_wind_pct; expected 6.2132334035408
scalar f26 = f25/f24*100
display "HI_wind_pct = " %20.6f f26
* f27 = IA_a; expected 74504731.93
quietly summarize value if role == "IA_a"
scalar f27 = r(sum)
display "IA_a = " %20.6f f27
* f28 = IA_w; expected 43572980.0
quietly summarize value if role == "IA_w"
scalar f28 = r(sum)
display "IA_w = " %20.6f f28
* f29 = IA_wind_pct; expected 58.48350684750929
scalar f29 = f28/f27*100
display "IA_wind_pct = " %20.6f f29
* f30 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f30 = r(sum)
display "ID_a = " %20.6f f30
* f31 = ID_w; expected 2825418.0
quietly summarize value if role == "ID_w"
scalar f31 = r(sum)
display "ID_w = " %20.6f f31
* f32 = ID_wind_pct; expected 13.92836750412772
scalar f32 = f31/f30*100
display "ID_wind_pct = " %20.6f f32
* f33 = IL_a; expected 191820799.09
quietly summarize value if role == "IL_a"
scalar f33 = r(sum)
display "IL_a = " %20.6f f33
* f34 = IL_w; expected 25109430.0
quietly summarize value if role == "IL_w"
scalar f34 = r(sum)
display "IL_w = " %20.6f f34
* f35 = IL_wind_pct; expected 13.090045562900068
scalar f35 = f34/f33*100
display "IL_wind_pct = " %20.6f f35
* f36 = IN_a; expected 106896527.33
quietly summarize value if role == "IN_a"
scalar f36 = r(sum)
display "IN_a = " %20.6f f36
* f37 = IN_w; expected 10186258.0
quietly summarize value if role == "IN_w"
scalar f37 = r(sum)
display "IN_w = " %20.6f f37
* f38 = IN_wind_pct; expected 9.529082239083435
scalar f38 = f37/f36*100
display "IN_wind_pct = " %20.6f f38
* f39 = KS_a; expected 61984540.02
quietly summarize value if role == "KS_a"
scalar f39 = r(sum)
display "KS_a = " %20.6f f39
* f40 = KS_w; expected 29220852.0
quietly summarize value if role == "KS_w"
scalar f40 = r(sum)
display "KS_w = " %20.6f f40
* f41 = KS_wind_pct; expected 47.1421615624986
scalar f41 = f40/f39*100
display "KS_wind_pct = " %20.6f f41
* f42 = KY_a; expected 74373406.58
quietly summarize value if role == "KY_a"
scalar f42 = r(sum)
display "KY_a = " %20.6f f42
* f43 = LA_a; expected 102391851.00999999
quietly summarize value if role == "LA_a"
scalar f43 = r(sum)
display "LA_a = " %20.6f f43
* f44 = MA_a; expected 22455567.38
quietly summarize value if role == "MA_a"
scalar f44 = r(sum)
display "MA_a = " %20.6f f44
* f45 = MA_w; expected 194008.79
quietly summarize value if role == "MA_w"
scalar f45 = r(sum)
display "MA_w = " %20.6f f45
* f46 = MA_wind_pct; expected 0.8639674371924064
scalar f46 = f45/f44*100
display "MA_wind_pct = " %20.6f f46
* f47 = MD_a; expected 37605845.97
quietly summarize value if role == "MD_a"
scalar f47 = r(sum)
display "MD_a = " %20.6f f47
* f48 = MD_w; expected 684996.0
quietly summarize value if role == "MD_w"
scalar f48 = r(sum)
display "MD_w = " %20.6f f48
* f49 = MD_wind_pct; expected 1.8215146670186717
scalar f49 = f48/f47*100
display "MD_wind_pct = " %20.6f f49
* f50 = ME_a; expected 14843055.42
quietly summarize value if role == "ME_a"
scalar f50 = r(sum)
display "ME_a = " %20.6f f50
* f51 = ME_w; expected 2916095.27
quietly summarize value if role == "ME_w"
scalar f51 = r(sum)
display "ME_w = " %20.6f f51
* f52 = ME_wind_pct; expected 19.646192697433182
scalar f52 = f51/f50*100
display "ME_wind_pct = " %20.6f f52
* f53 = MI_a; expected 128531694.39
quietly summarize value if role == "MI_a"
scalar f53 = r(sum)
display "MI_a = " %20.6f f53
* f54 = MI_w; expected 10125161.0
quietly summarize value if role == "MI_w"
scalar f54 = r(sum)
display "MI_w = " %20.6f f54
* f55 = MI_wind_pct; expected 7.87755973190357
scalar f55 = f54/f53*100
display "MI_wind_pct = " %20.6f f55
* f56 = MN_a; expected 58830394.84
quietly summarize value if role == "MN_a"
scalar f56 = r(sum)
display "MN_a = " %20.6f f56
* f57 = MN_w; expected 14973567.49
quietly summarize value if role == "MN_w"
scalar f57 = r(sum)
display "MN_w = " %20.6f f57
* f58 = MN_wind_pct; expected 25.452094161059684
scalar f58 = f57/f56*100
display "MN_wind_pct = " %20.6f f58
* f59 = MO_a; expected 71526875.37
quietly summarize value if role == "MO_a"
scalar f59 = r(sum)
display "MO_a = " %20.6f f59
* f60 = MO_w; expected 6483476.0
quietly summarize value if role == "MO_w"
scalar f60 = r(sum)
display "MO_w = " %20.6f f60
* f61 = MO_wind_pct; expected 9.064391484266231
scalar f61 = f60/f59*100
display "MO_wind_pct = " %20.6f f61
* f62 = MS_a; expected 78429347.65
quietly summarize value if role == "MS_a"
scalar f62 = r(sum)
display "MS_a = " %20.6f f62
* f63 = MS_w; expected 500177.0
quietly summarize value if role == "MS_w"
scalar f63 = r(sum)
display "MS_w = " %20.6f f63
* f64 = MS_wind_pct; expected 0.637742139883781
scalar f64 = f63/f62*100
display "MS_wind_pct = " %20.6f f64
* f65 = MT_a; expected 26725203.009999998
quietly summarize value if role == "MT_a"
scalar f65 = r(sum)
display "MT_a = " %20.6f f65
* f66 = MT_w; expected 6231948.0
quietly summarize value if role == "MT_w"
scalar f66 = r(sum)
display "MT_w = " %20.6f f66
* f67 = MT_wind_pct; expected 23.318618001397926
scalar f67 = f66/f65*100
display "MT_wind_pct = " %20.6f f67
* f68 = NC_a; expected 134695641.93
quietly summarize value if role == "NC_a"
scalar f68 = r(sum)
display "NC_a = " %20.6f f68
* f69 = NC_w; expected 936254.0
quietly summarize value if role == "NC_w"
scalar f69 = r(sum)
display "NC_w = " %20.6f f69
* f70 = NC_wind_pct; expected 0.6950885615783783
scalar f70 = f69/f68*100
display "NC_wind_pct = " %20.6f f70
* f71 = ND_a; expected 42873330.01
quietly summarize value if role == "ND_a"
scalar f71 = r(sum)
display "ND_a = " %20.6f f71
* f72 = ND_w; expected 15394895.0
quietly summarize value if role == "ND_w"
scalar f72 = r(sum)
display "ND_w = " %20.6f f72
* f73 = ND_wind_pct; expected 35.90785925984573
scalar f73 = f72/f71*100
display "ND_wind_pct = " %20.6f f73
* f74 = NE_a; expected 39808303.87
quietly summarize value if role == "NE_a"
scalar f74 = r(sum)
display "NE_a = " %20.6f f74
* f75 = NE_w; expected 11676802.0
quietly summarize value if role == "NE_w"
scalar f75 = r(sum)
display "NE_w = " %20.6f f75
* f76 = NE_wind_pct; expected 29.33257854474874
scalar f76 = f75/f74*100
display "NE_wind_pct = " %20.6f f76
* f77 = NH_a; expected 19112245.580000002
quietly summarize value if role == "NH_a"
scalar f77 = r(sum)
display "NH_a = " %20.6f f77
* f78 = NH_w; expected 476038.0
quietly summarize value if role == "NH_w"
scalar f78 = r(sum)
display "NH_w = " %20.6f f78
* f79 = NH_wind_pct; expected 2.490748656443331
scalar f79 = f78/f77*100
display "NH_wind_pct = " %20.6f f79
* f80 = NJ_a; expected 60963388.35
quietly summarize value if role == "NJ_a"
scalar f80 = r(sum)
display "NJ_a = " %20.6f f80
* f81 = NJ_w; expected 20309.0
quietly summarize value if role == "NJ_w"
scalar f81 = r(sum)
display "NJ_w = " %20.6f f81
* f82 = NJ_wind_pct; expected 0.03331343704749967
scalar f82 = f81/f80*100
display "NJ_wind_pct = " %20.6f f82
* f83 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f83 = r(sum)
display "NM_a = " %20.6f f83
* f84 = NM_w; expected 14389284.0
quietly summarize value if role == "NM_w"
scalar f84 = r(sum)
display "NM_w = " %20.6f f84
* f85 = NM_wind_pct; expected 36.48443648206413
scalar f85 = f84/f83*100
display "NM_wind_pct = " %20.6f f85
* f86 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f86 = r(sum)
display "NV_a = " %20.6f f86
* f87 = NV_w; expected 350636.0
quietly summarize value if role == "NV_w"
scalar f87 = r(sum)
display "NV_w = " %20.6f f87
* f88 = NV_wind_pct; expected 0.7758672096052794
scalar f88 = f87/f86*100
display "NV_wind_pct = " %20.6f f88
* f89 = NY_a; expected 130936043.14
quietly summarize value if role == "NY_a"
scalar f89 = r(sum)
display "NY_a = " %20.6f f89
* f90 = NY_w; expected 7068160.1
quietly summarize value if role == "NY_w"
scalar f90 = r(sum)
display "NY_w = " %20.6f f90
* f91 = NY_wind_pct; expected 5.398177560965816
scalar f91 = f90/f89*100
display "NY_wind_pct = " %20.6f f91
* f92 = OH_a; expected 145331001.56
quietly summarize value if role == "OH_a"
scalar f92 = r(sum)
display "OH_a = " %20.6f f92
* f93 = OH_w; expected 2949851.52
quietly summarize value if role == "OH_w"
scalar f93 = r(sum)
display "OH_w = " %20.6f f93
* f94 = OH_wind_pct; expected 2.0297469145164815
scalar f94 = f93/f92*100
display "OH_wind_pct = " %20.6f f94
* f95 = OK_a; expected 89894620.03
quietly summarize value if role == "OK_a"
scalar f95 = r(sum)
display "OK_a = " %20.6f f95
* f96 = OK_w; expected 37273075.77
quietly summarize value if role == "OK_w"
scalar f96 = r(sum)
display "OK_w = " %20.6f f96
* f97 = OK_wind_pct; expected 41.46307727599392
scalar f97 = f96/f95*100
display "OK_wind_pct = " %20.6f f97
* f98 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f98 = r(sum)
display "OR_a = " %20.6f f98
* f99 = OR_w; expected 8965309.43
quietly summarize value if role == "OR_w"
scalar f99 = r(sum)
display "OR_w = " %20.6f f99
* f100 = OR_wind_pct; expected 13.946724427744059
scalar f100 = f99/f98*100
display "OR_wind_pct = " %20.6f f100
* f101 = PA_a; expected 245720750.91
quietly summarize value if role == "PA_a"
scalar f101 = r(sum)
display "PA_a = " %20.6f f101
* f102 = PA_w; expected 3852325.2199999997
quietly summarize value if role == "PA_w"
scalar f102 = r(sum)
display "PA_w = " %20.6f f102
* f103 = PA_wind_pct; expected 1.56776552478101
scalar f103 = f102/f101*100
display "PA_wind_pct = " %20.6f f103
* f104 = RI_a; expected 9812010.14
quietly summarize value if role == "RI_a"
scalar f104 = r(sum)
display "RI_a = " %20.6f f104
* f105 = RI_w; expected 192498.0
quietly summarize value if role == "RI_w"
scalar f105 = r(sum)
display "RI_w = " %20.6f f105
* f106 = RI_wind_pct; expected 1.9618609974245298
scalar f106 = f105/f104*100
display "RI_wind_pct = " %20.6f f106
* f107 = SC_a; expected 103942989.53999999
quietly summarize value if role == "SC_a"
scalar f107 = r(sum)
display "SC_a = " %20.6f f107
* f108 = SD_a; expected 21865727.34
quietly summarize value if role == "SD_a"
scalar f108 = r(sum)
display "SD_a = " %20.6f f108
* f109 = SD_w; expected 12727932.0
quietly summarize value if role == "SD_w"
scalar f109 = r(sum)
display "SD_w = " %20.6f f109
* f110 = SD_wind_pct; expected 58.209506604046034
scalar f110 = f109/f108*100
display "SD_wind_pct = " %20.6f f110
* f111 = TN_a; expected 75446353.13
quietly summarize value if role == "TN_a"
scalar f111 = r(sum)
display "TN_a = " %20.6f f111
* f112 = TN_w; expected 0.0
quietly summarize value if role == "TN_w"
scalar f112 = r(sum)
display "TN_w = " %20.6f f112
* f113 = TN_wind_pct; expected 0.0
scalar f113 = f112/f111*100
display "TN_wind_pct = " %20.6f f113
* f114 = TX_a; expected 600981979.53
quietly summarize value if role == "TX_a"
scalar f114 = r(sum)
display "TX_a = " %20.6f f114
* f115 = TX_w; expected 130135820.25
quietly summarize value if role == "TX_w"
scalar f115 = r(sum)
display "TX_w = " %20.6f f115
* f116 = TX_wind_pct; expected 21.65386395641566
scalar f116 = f115/f114*100
display "TX_wind_pct = " %20.6f f116
* f117 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f117 = r(sum)
display "UT_a = " %20.6f f117
* f118 = UT_w; expected 793706.0
quietly summarize value if role == "UT_w"
scalar f118 = r(sum)
display "UT_w = " %20.6f f118
* f119 = UT_wind_pct; expected 2.0808118187166675
scalar f119 = f118/f117*100
display "UT_wind_pct = " %20.6f f119
* f120 = VA_a; expected 106388642.5
quietly summarize value if role == "VA_a"
scalar f120 = r(sum)
display "VA_a = " %20.6f f120
* f121 = VA_w; expected 49933.0
quietly summarize value if role == "VA_w"
scalar f121 = r(sum)
display "VA_w = " %20.6f f121
* f122 = VA_wind_pct; expected 0.046934521229557
scalar f122 = f121/f120*100
display "VA_wind_pct = " %20.6f f122
* f123 = VT_a; expected 2033030.3699999999
quietly summarize value if role == "VT_a"
scalar f123 = r(sum)
display "VT_a = " %20.6f f123
* f124 = VT_w; expected 384315.0
quietly summarize value if role == "VT_w"
scalar f124 = r(sum)
display "VT_w = " %20.6f f124
* f125 = VT_wind_pct; expected 18.903554303519826
scalar f125 = f124/f123*100
display "VT_wind_pct = " %20.6f f125
* f126 = WA_a; expected 101670382.0
quietly summarize value if role == "WA_a"
scalar f126 = r(sum)
display "WA_a = " %20.6f f126
* f127 = WA_w; expected 8080924.100000001
quietly summarize value if role == "WA_w"
scalar f127 = r(sum)
display "WA_w = " %20.6f f127
* f128 = WA_wind_pct; expected 7.948159474801619
scalar f128 = f127/f126*100
display "WA_wind_pct = " %20.6f f128
* f129 = WI_a; expected 66253086.199999996
quietly summarize value if role == "WI_a"
scalar f129 = r(sum)
display "WI_a = " %20.6f f129
* f130 = WI_w; expected 1959761.0
quietly summarize value if role == "WI_w"
scalar f130 = r(sum)
display "WI_w = " %20.6f f130
* f131 = WI_wind_pct; expected 2.957992015774203
scalar f131 = f130/f129*100
display "WI_wind_pct = " %20.6f f131
* f132 = WV_a; expected 53389455.5
quietly summarize value if role == "WV_a"
scalar f132 = r(sum)
display "WV_a = " %20.6f f132
* f133 = WV_w; expected 1991205.0
quietly summarize value if role == "WV_w"
scalar f133 = r(sum)
display "WV_w = " %20.6f f133
* f134 = WV_wind_pct; expected 3.7295847679135816
scalar f134 = f133/f132*100
display "WV_wind_pct = " %20.6f f134
* f135 = WY_a; expected 45576516.81
quietly summarize value if role == "WY_a"
scalar f135 = r(sum)
display "WY_a = " %20.6f f135
* f136 = WY_w; expected 12725057.0
quietly summarize value if role == "WY_w"
scalar f136 = r(sum)
display "WY_w = " %20.6f f136
* f137 = WY_wind_pct; expected 27.920205164094458
scalar f137 = f136/f135*100
display "WY_wind_pct = " %20.6f f137
* f138 = US_a; expected 4425028525.98
quietly summarize value if role == "US_a"
scalar f138 = r(sum)
display "US_a = " %20.6f f138
* f139 = US_w; expected 461576632.02
quietly summarize value if role == "US_w"
scalar f139 = r(sum)
display "US_w = " %20.6f f139
* f140 = US_wind_pct; expected 10.43104308390364
scalar f140 = f139/f138*100
display "US_wind_pct = " %20.6f f140
