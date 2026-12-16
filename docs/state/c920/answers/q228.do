* Reprint the figures of question q228 of chain 920 from q228.csv (Stata; not run here).
* Which part of the country leans most on natural gas for its power in winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q228.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_gas_w; expected 433142701.8
quietly summarize value if role == "US_gas_w"
scalar f1 = r(sum)
display "US_gas_w = " %20.6f f1
* f2 = US_all_w; expected 1122036182.85
quietly summarize value if role == "US_all_w"
scalar f2 = r(sum)
display "US_all_w = " %20.6f f2
* f3 = US_gas_w_pct; expected 38.60327397818907
scalar f3 = f1/f2*100
display "US_gas_w_pct = " %20.6f f3
* f4 = US_gas_s; expected 560118270.98
quietly summarize value if role == "US_gas_s"
scalar f4 = r(sum)
display "US_gas_s = " %20.6f f4
* f5 = US_all_s; expected 1262003956.83
quietly summarize value if role == "US_all_s"
scalar f5 = r(sum)
display "US_all_s = " %20.6f f5
* f6 = US_gas_s_pct; expected 44.383242061058894
scalar f6 = f4/f5*100
display "US_gas_s_pct = " %20.6f f6
* f7 = US_pts; expected -5.7799680828698214
scalar f7 = f3-f6
display "US_pts = " %20.6f f7
* f8 = AK_gas_w; expected 890635.94
quietly summarize value if role == "AK_gas_w"
scalar f8 = r(sum)
display "AK_gas_w = " %20.6f f8
* f9 = AK_all_w; expected 2101479.01
quietly summarize value if role == "AK_all_w"
scalar f9 = r(sum)
display "AK_all_w = " %20.6f f9
* f10 = AK_gas_w_pct; expected 42.38138643126395
scalar f10 = f8/f9*100
display "AK_gas_w_pct = " %20.6f f10
* f11 = AK_gas_s; expected 932377.27
quietly summarize value if role == "AK_gas_s"
scalar f11 = r(sum)
display "AK_gas_s = " %20.6f f11
* f12 = AK_all_s; expected 1842091.26
quietly summarize value if role == "AK_all_s"
scalar f12 = r(sum)
display "AK_all_s = " %20.6f f12
* f13 = AK_gas_s_pct; expected 50.61515084762955
scalar f13 = f11/f12*100
display "AK_gas_s_pct = " %20.6f f13
* f14 = AK_pts; expected -8.233764416365602
scalar f14 = f10-f13
display "AK_pts = " %20.6f f14
* f15 = AL_gas_w; expected 16240294.5
quietly summarize value if role == "AL_gas_w"
scalar f15 = r(sum)
display "AL_gas_w = " %20.6f f15
* f16 = AL_all_w; expected 36476804.47
quietly summarize value if role == "AL_all_w"
scalar f16 = r(sum)
display "AL_all_w = " %20.6f f16
* f17 = AL_gas_w_pct; expected 44.52225115650324
scalar f17 = f15/f16*100
display "AL_gas_w_pct = " %20.6f f17
* f18 = AL_gas_s; expected 18564393.3
quietly summarize value if role == "AL_gas_s"
scalar f18 = r(sum)
display "AL_gas_s = " %20.6f f18
* f19 = AL_all_s; expected 38646200.54
quietly summarize value if role == "AL_all_s"
scalar f19 = r(sum)
display "AL_all_s = " %20.6f f19
* f20 = AL_gas_s_pct; expected 48.03678768055164
scalar f20 = f18/f19*100
display "AL_gas_s_pct = " %20.6f f20
* f21 = AL_pts; expected -3.5145365240484026
scalar f21 = f17-f20
display "AL_pts = " %20.6f f21
* f22 = AR_gas_w; expected 5232231.96
quietly summarize value if role == "AR_gas_w"
scalar f22 = r(sum)
display "AR_gas_w = " %20.6f f22
* f23 = AR_all_w; expected 16721684.06
quietly summarize value if role == "AR_all_w"
scalar f23 = r(sum)
display "AR_all_w = " %20.6f f23
* f24 = AR_gas_w_pct; expected 31.290101769809418
scalar f24 = f22/f23*100
display "AR_gas_w_pct = " %20.6f f24
* f25 = AR_gas_s; expected 8135269.34
quietly summarize value if role == "AR_gas_s"
scalar f25 = r(sum)
display "AR_gas_s = " %20.6f f25
* f26 = AR_all_s; expected 21763194.15
quietly summarize value if role == "AR_all_s"
scalar f26 = r(sum)
display "AR_all_s = " %20.6f f26
* f27 = AR_gas_s_pct; expected 37.380860933963596
scalar f27 = f25/f26*100
display "AR_gas_s_pct = " %20.6f f27
* f28 = AR_pts; expected -6.0907591641541785
scalar f28 = f24-f27
display "AR_pts = " %20.6f f28
* f29 = AZ_gas_w; expected 10242168.120000001
quietly summarize value if role == "AZ_gas_w"
scalar f29 = r(sum)
display "AZ_gas_w = " %20.6f f29
* f30 = AZ_all_w; expected 25934696.99
quietly summarize value if role == "AZ_all_w"
scalar f30 = r(sum)
display "AZ_all_w = " %20.6f f30
* f31 = AZ_gas_w_pct; expected 39.4921449205642
scalar f31 = f29/f30*100
display "AZ_gas_w_pct = " %20.6f f31
* f32 = AZ_gas_s; expected 17729926.27
quietly summarize value if role == "AZ_gas_s"
scalar f32 = r(sum)
display "AZ_gas_s = " %20.6f f32
* f33 = AZ_all_s; expected 36683807.33
quietly summarize value if role == "AZ_all_s"
scalar f33 = r(sum)
display "AZ_all_s = " %20.6f f33
* f34 = AZ_gas_s_pct; expected 48.33175060185336
scalar f34 = f32/f33*100
display "AZ_gas_s_pct = " %20.6f f34
* f35 = AZ_pts; expected -8.839605681289157
scalar f35 = f31-f34
display "AZ_pts = " %20.6f f35
* f36 = CA_gas_w; expected 14775554.77
quietly summarize value if role == "CA_gas_w"
scalar f36 = r(sum)
display "CA_gas_w = " %20.6f f36
* f37 = CA_all_w; expected 41428389.6
quietly summarize value if role == "CA_all_w"
scalar f37 = r(sum)
display "CA_all_w = " %20.6f f37
* f38 = CA_gas_w_pct; expected 35.665288737170705
scalar f38 = f36/f37*100
display "CA_gas_w_pct = " %20.6f f38
* f39 = CA_gas_s; expected 21038361.72
quietly summarize value if role == "CA_gas_s"
scalar f39 = r(sum)
display "CA_gas_s = " %20.6f f39
* f40 = CA_all_s; expected 62526677.67
quietly summarize value if role == "CA_all_s"
scalar f40 = r(sum)
display "CA_all_s = " %20.6f f40
* f41 = CA_gas_s_pct; expected 33.64701676784293
scalar f41 = f39/f40*100
display "CA_gas_s_pct = " %20.6f f41
* f42 = CA_pts; expected 2.0182719693277775
scalar f42 = f38-f41
display "CA_pts = " %20.6f f42
* f43 = CO_gas_w; expected 4789431.23
quietly summarize value if role == "CO_gas_w"
scalar f43 = r(sum)
display "CO_gas_w = " %20.6f f43
* f44 = CO_all_w; expected 13396376.98
quietly summarize value if role == "CO_all_w"
scalar f44 = r(sum)
display "CO_all_w = " %20.6f f44
* f45 = CO_gas_w_pct; expected 35.75169045444405
scalar f45 = f43/f44*100
display "CO_gas_w_pct = " %20.6f f45
* f46 = CO_gas_s; expected 5658477.42
quietly summarize value if role == "CO_gas_s"
scalar f46 = r(sum)
display "CO_gas_s = " %20.6f f46
* f47 = CO_all_s; expected 16056757.24
quietly summarize value if role == "CO_all_s"
scalar f47 = r(sum)
display "CO_all_s = " %20.6f f47
* f48 = CO_gas_s_pct; expected 35.24047437115017
scalar f48 = f46/f47*100
display "CO_gas_s_pct = " %20.6f f48
* f49 = CO_pts; expected 0.5112160832938812
scalar f49 = f45-f48
display "CO_pts = " %20.6f f49
* f50 = CT_gas_w; expected 6107859.01
quietly summarize value if role == "CT_gas_w"
scalar f50 = r(sum)
display "CT_gas_w = " %20.6f f50
* f51 = CT_all_w; expected 12006794.18
quietly summarize value if role == "CT_all_w"
scalar f51 = r(sum)
display "CT_all_w = " %20.6f f51
* f52 = CT_gas_w_pct; expected 50.87002340869643
scalar f52 = f50/f51*100
display "CT_gas_w_pct = " %20.6f f52
* f53 = CT_gas_s; expected 7194583.57
quietly summarize value if role == "CT_gas_s"
scalar f53 = r(sum)
display "CT_gas_s = " %20.6f f53
* f54 = CT_all_s; expected 12302710.39
quietly summarize value if role == "CT_all_s"
scalar f54 = r(sum)
display "CT_all_s = " %20.6f f54
* f55 = CT_gas_s_pct; expected 58.479662951734326
scalar f55 = f53/f54*100
display "CT_gas_s_pct = " %20.6f f55
* f56 = CT_pts; expected -7.609639543037893
scalar f56 = f52-f55
display "CT_pts = " %20.6f f56
* f57 = DC_gas_w; expected 26175.440000000002
quietly summarize value if role == "DC_gas_w"
scalar f57 = r(sum)
display "DC_gas_w = " %20.6f f57
* f58 = DC_all_w; expected 56756.13
quietly summarize value if role == "DC_all_w"
scalar f58 = r(sum)
display "DC_all_w = " %20.6f f58
* f59 = DC_gas_w_pct; expected 46.11914166804538
scalar f59 = f57/f58*100
display "DC_gas_w_pct = " %20.6f f59
* f60 = DC_gas_s; expected 34293.93
quietly summarize value if role == "DC_gas_s"
scalar f60 = r(sum)
display "DC_gas_s = " %20.6f f60
* f61 = DC_all_s; expected 59377.049999999996
quietly summarize value if role == "DC_all_s"
scalar f61 = r(sum)
display "DC_all_s = " %20.6f f61
* f62 = DC_gas_s_pct; expected 57.756203785806136
scalar f62 = f60/f61*100
display "DC_gas_s_pct = " %20.6f f62
* f63 = DC_pts; expected -11.637062117760756
scalar f63 = f59-f62
display "DC_pts = " %20.6f f63
* f64 = DE_gas_w; expected 1235622.69
quietly summarize value if role == "DE_gas_w"
scalar f64 = r(sum)
display "DE_gas_w = " %20.6f f64
* f65 = DE_all_w; expected 1634083.52
quietly summarize value if role == "DE_all_w"
scalar f65 = r(sum)
display "DE_all_w = " %20.6f f65
* f66 = DE_gas_w_pct; expected 75.61563866698808
scalar f66 = f64/f65*100
display "DE_gas_w_pct = " %20.6f f66
* f67 = DE_gas_s; expected 1647106.4700000002
quietly summarize value if role == "DE_gas_s"
scalar f67 = r(sum)
display "DE_gas_s = " %20.6f f67
* f68 = DE_all_s; expected 1795732.4100000001
quietly summarize value if role == "DE_all_s"
scalar f68 = r(sum)
display "DE_all_s = " %20.6f f68
* f69 = DE_gas_s_pct; expected 91.72338043394784
scalar f69 = f67/f68*100
display "DE_gas_s_pct = " %20.6f f69
* f70 = DE_pts; expected -16.107741766959762
scalar f70 = f66-f69
display "DE_pts = " %20.6f f70
* f71 = FL_gas_w; expected 40283306.98
quietly summarize value if role == "FL_gas_w"
scalar f71 = r(sum)
display "FL_gas_w = " %20.6f f71
* f72 = FL_all_w; expected 58015792.0
quietly summarize value if role == "FL_all_w"
scalar f72 = r(sum)
display "FL_all_w = " %20.6f f72
* f73 = FL_gas_w_pct; expected 69.43507205762182
scalar f73 = f71/f72*100
display "FL_gas_w_pct = " %20.6f f73
* f74 = FL_gas_s; expected 60853404.980000004
quietly summarize value if role == "FL_gas_s"
scalar f74 = r(sum)
display "FL_gas_s = " %20.6f f74
* f75 = FL_all_s; expected 80696734.08
quietly summarize value if role == "FL_all_s"
scalar f75 = r(sum)
display "FL_all_s = " %20.6f f75
* f76 = FL_gas_s_pct; expected 75.4099972864726
scalar f76 = f74/f75*100
display "FL_gas_s_pct = " %20.6f f76
* f77 = FL_pts; expected -5.974925228850779
scalar f77 = f73-f76
display "FL_pts = " %20.6f f77
* f78 = GA_gas_w; expected 13252336.26
quietly summarize value if role == "GA_gas_w"
scalar f78 = r(sum)
display "GA_gas_w = " %20.6f f78
* f79 = GA_all_w; expected 35788293.51
quietly summarize value if role == "GA_all_w"
scalar f79 = r(sum)
display "GA_all_w = " %20.6f f79
* f80 = GA_gas_w_pct; expected 37.029807683613136
scalar f80 = f78/f79*100
display "GA_gas_w_pct = " %20.6f f80
* f81 = GA_gas_s; expected 17398751.8
quietly summarize value if role == "GA_gas_s"
scalar f81 = r(sum)
display "GA_gas_s = " %20.6f f81
* f82 = GA_all_s; expected 42875304.14
quietly summarize value if role == "GA_all_s"
scalar f82 = r(sum)
display "GA_all_s = " %20.6f f82
* f83 = GA_gas_s_pct; expected 40.57989126604946
scalar f83 = f81/f82*100
display "GA_gas_s_pct = " %20.6f f83
* f84 = GA_pts; expected -3.550083582436322
scalar f84 = f80-f83
display "GA_pts = " %20.6f f84
* f85 = IA_gas_w; expected 1853818.52
quietly summarize value if role == "IA_gas_w"
scalar f85 = r(sum)
display "IA_gas_w = " %20.6f f85
* f86 = IA_all_w; expected 20505259.4
quietly summarize value if role == "IA_all_w"
scalar f86 = r(sum)
display "IA_all_w = " %20.6f f86
* f87 = IA_gas_w_pct; expected 9.040697724604255
scalar f87 = f85/f86*100
display "IA_gas_w_pct = " %20.6f f87
* f88 = IA_gas_s; expected 3341813.83
quietly summarize value if role == "IA_gas_s"
scalar f88 = r(sum)
display "IA_gas_s = " %20.6f f88
* f89 = IA_all_s; expected 17585979.02
quietly summarize value if role == "IA_all_s"
scalar f89 = r(sum)
display "IA_all_s = " %20.6f f89
* f90 = IA_gas_s_pct; expected 19.002717029284845
scalar f90 = f88/f89*100
display "IA_gas_s_pct = " %20.6f f90
* f91 = IA_pts; expected -9.96201930468059
scalar f91 = f87-f90
display "IA_pts = " %20.6f f91
* f92 = ID_gas_w; expected 1672235.48
quietly summarize value if role == "ID_gas_w"
scalar f92 = r(sum)
display "ID_gas_w = " %20.6f f92
* f93 = ID_all_w; expected 5585851.54
quietly summarize value if role == "ID_all_w"
scalar f93 = r(sum)
display "ID_all_w = " %20.6f f93
* f94 = ID_gas_w_pct; expected 29.936983967891134
scalar f94 = f92/f93*100
display "ID_gas_w_pct = " %20.6f f94
* f95 = ID_gas_s; expected 2058397.58
quietly summarize value if role == "ID_gas_s"
scalar f95 = r(sum)
display "ID_gas_s = " %20.6f f95
* f96 = ID_all_s; expected 6458368.08
quietly summarize value if role == "ID_all_s"
scalar f96 = r(sum)
display "ID_all_s = " %20.6f f96
* f97 = ID_gas_s_pct; expected 31.871791054683897
scalar f97 = f95/f96*100
display "ID_gas_s_pct = " %20.6f f97
* f98 = ID_pts; expected -1.9348070867927625
scalar f98 = f94-f97
display "ID_pts = " %20.6f f98
* f99 = IL_gas_w; expected 8013344.290000001
quietly summarize value if role == "IL_gas_w"
scalar f99 = r(sum)
display "IL_gas_w = " %20.6f f99
* f100 = IL_all_w; expected 50642259.36
quietly summarize value if role == "IL_all_w"
scalar f100 = r(sum)
display "IL_all_w = " %20.6f f100
* f101 = IL_gas_w_pct; expected 15.82343361309305
scalar f101 = f99/f100*100
display "IL_gas_w_pct = " %20.6f f101
* f102 = IL_gas_s; expected 10689134.28
quietly summarize value if role == "IL_gas_s"
scalar f102 = r(sum)
display "IL_gas_s = " %20.6f f102
* f103 = IL_all_s; expected 50844500.03
quietly summarize value if role == "IL_all_s"
scalar f103 = r(sum)
display "IL_all_s = " %20.6f f103
* f104 = IL_gas_s_pct; expected 21.02318692030218
scalar f104 = f102/f103*100
display "IL_gas_s_pct = " %20.6f f104
* f105 = IL_pts; expected -5.19975330720913
scalar f105 = f101-f104
display "IL_pts = " %20.6f f105
* f106 = IN_gas_w; expected 10330070.32
quietly summarize value if role == "IN_gas_w"
scalar f106 = r(sum)
display "IN_gas_w = " %20.6f f106
* f107 = IN_all_w; expected 30255139.75
quietly summarize value if role == "IN_all_w"
scalar f107 = r(sum)
display "IN_all_w = " %20.6f f107
* f108 = IN_gas_w_pct; expected 34.14319155475063
scalar f108 = f106/f107*100
display "IN_gas_w_pct = " %20.6f f108
* f109 = IN_gas_s; expected 10875733.59
quietly summarize value if role == "IN_gas_s"
scalar f109 = r(sum)
display "IN_gas_s = " %20.6f f109
* f110 = IN_all_s; expected 28393281.45
quietly summarize value if role == "IN_all_s"
scalar f110 = r(sum)
display "IN_all_s = " %20.6f f110
* f111 = IN_gas_s_pct; expected 38.303898086425654
scalar f111 = f109/f110*100
display "IN_gas_s_pct = " %20.6f f111
* f112 = IN_pts; expected -4.160706531675025
scalar f112 = f108-f111
display "IN_pts = " %20.6f f112
* f113 = KS_gas_w; expected 622411.28
quietly summarize value if role == "KS_gas_w"
scalar f113 = r(sum)
display "KS_gas_w = " %20.6f f113
* f114 = KS_all_w; expected 16144623.54
quietly summarize value if role == "KS_all_w"
scalar f114 = r(sum)
display "KS_all_w = " %20.6f f114
* f115 = KS_gas_w_pct; expected 3.855223247899901
scalar f115 = f113/f114*100
display "KS_gas_w_pct = " %20.6f f115
* f116 = KS_gas_s; expected 1228877.1099999999
quietly summarize value if role == "KS_gas_s"
scalar f116 = r(sum)
display "KS_gas_s = " %20.6f f116
* f117 = KS_all_s; expected 17554853.88
quietly summarize value if role == "KS_all_s"
scalar f117 = r(sum)
display "KS_all_s = " %20.6f f117
* f118 = KS_gas_s_pct; expected 7.000212695589808
scalar f118 = f116/f117*100
display "KS_gas_s_pct = " %20.6f f118
* f119 = KS_pts; expected -3.144989447689907
scalar f119 = f115-f118
display "KS_pts = " %20.6f f119
* f120 = KY_gas_w; expected 5480668.37
quietly summarize value if role == "KY_gas_w"
scalar f120 = r(sum)
display "KY_gas_w = " %20.6f f120
* f121 = KY_all_w; expected 20196321.04
quietly summarize value if role == "KY_all_w"
scalar f121 = r(sum)
display "KY_all_w = " %20.6f f121
* f122 = KY_gas_w_pct; expected 27.136964000251407
scalar f122 = f120/f121*100
display "KY_gas_w_pct = " %20.6f f122
* f123 = KY_gas_s; expected 6193235.8
quietly summarize value if role == "KY_gas_s"
scalar f123 = r(sum)
display "KY_gas_s = " %20.6f f123
* f124 = KY_all_s; expected 21712837.419999998
quietly summarize value if role == "KY_all_s"
scalar f124 = r(sum)
display "KY_all_s = " %20.6f f124
* f125 = KY_gas_s_pct; expected 28.523383103745452
scalar f125 = f123/f124*100
display "KY_gas_s_pct = " %20.6f f125
* f126 = KY_pts; expected -1.3864191034940454
scalar f126 = f122-f125
display "KY_pts = " %20.6f f126
* f127 = LA_gas_w; expected 17333539.060000002
quietly summarize value if role == "LA_gas_w"
scalar f127 = r(sum)
display "LA_gas_w = " %20.6f f127
* f128 = LA_all_w; expected 25346701.67
quietly summarize value if role == "LA_all_w"
scalar f128 = r(sum)
display "LA_all_w = " %20.6f f128
* f129 = LA_gas_w_pct; expected 68.385777706595
scalar f129 = f127/f128*100
display "LA_gas_w_pct = " %20.6f f129
* f130 = LA_gas_s; expected 21103325.19
quietly summarize value if role == "LA_gas_s"
scalar f130 = r(sum)
display "LA_gas_s = " %20.6f f130
* f131 = LA_all_s; expected 29151320.48
quietly summarize value if role == "LA_all_s"
scalar f131 = r(sum)
display "LA_all_s = " %20.6f f131
* f132 = LA_gas_s_pct; expected 72.39234738775717
scalar f132 = f130/f131*100
display "LA_gas_s_pct = " %20.6f f132
* f133 = LA_pts; expected -4.006569681162176
scalar f133 = f129-f132
display "LA_pts = " %20.6f f133
* f134 = MA_gas_w; expected 4169770.84
quietly summarize value if role == "MA_gas_w"
scalar f134 = r(sum)
display "MA_gas_w = " %20.6f f134
* f135 = MA_all_w; expected 5985805.55
quietly summarize value if role == "MA_all_w"
scalar f135 = r(sum)
display "MA_all_w = " %20.6f f135
* f136 = MA_gas_w_pct; expected 69.66098055089678
scalar f136 = f134/f135*100
display "MA_gas_w_pct = " %20.6f f136
* f137 = MA_gas_s; expected 5851429.96
quietly summarize value if role == "MA_gas_s"
scalar f137 = r(sum)
display "MA_gas_s = " %20.6f f137
* f138 = MA_all_s; expected 7194692.399999999
quietly summarize value if role == "MA_all_s"
scalar f138 = r(sum)
display "MA_all_s = " %20.6f f138
* f139 = MA_gas_s_pct; expected 81.32981418357788
scalar f139 = f137/f138*100
display "MA_gas_s_pct = " %20.6f f139
* f140 = MA_pts; expected -11.6688336326811
scalar f140 = f136-f139
display "MA_pts = " %20.6f f140
* f141 = MD_gas_w; expected 4145396.02
quietly summarize value if role == "MD_gas_w"
scalar f141 = r(sum)
display "MD_gas_w = " %20.6f f141
* f142 = MD_all_w; expected 9890484.76
quietly summarize value if role == "MD_all_w"
scalar f142 = r(sum)
display "MD_all_w = " %20.6f f142
* f143 = MD_gas_w_pct; expected 41.91297110901165
scalar f143 = f141/f142*100
display "MD_gas_w_pct = " %20.6f f143
* f144 = MD_gas_s; expected 4889003.86
quietly summarize value if role == "MD_gas_s"
scalar f144 = r(sum)
display "MD_gas_s = " %20.6f f144
* f145 = MD_all_s; expected 10759183.69
quietly summarize value if role == "MD_all_s"
scalar f145 = r(sum)
display "MD_all_s = " %20.6f f145
* f146 = MD_gas_s_pct; expected 45.44028618587513
scalar f146 = f144/f145*100
display "MD_gas_s_pct = " %20.6f f146
* f147 = MD_pts; expected -3.5273150768634807
scalar f147 = f143-f146
display "MD_pts = " %20.6f f147
* f148 = ME_gas_w; expected 1495205.31
quietly summarize value if role == "ME_gas_w"
scalar f148 = r(sum)
display "ME_gas_w = " %20.6f f148
* f149 = ME_all_w; expected 4102232.06
quietly summarize value if role == "ME_all_w"
scalar f149 = r(sum)
display "ME_all_w = " %20.6f f149
* f150 = ME_gas_w_pct; expected 36.44857941069282
scalar f150 = f148/f149*100
display "ME_gas_w_pct = " %20.6f f150
* f151 = ME_gas_s; expected 1885375.47
quietly summarize value if role == "ME_gas_s"
scalar f151 = r(sum)
display "ME_gas_s = " %20.6f f151
* f152 = ME_all_s; expected 4051936.56
quietly summarize value if role == "ME_all_s"
scalar f152 = r(sum)
display "ME_all_s = " %20.6f f152
* f153 = ME_gas_s_pct; expected 46.53023170728024
scalar f153 = f151/f152*100
display "ME_gas_s_pct = " %20.6f f153
* f154 = ME_pts; expected -10.081652296587414
scalar f154 = f150-f153
display "ME_pts = " %20.6f f154
* f155 = MI_gas_w; expected 15197128.65
quietly summarize value if role == "MI_gas_w"
scalar f155 = r(sum)
display "MI_gas_w = " %20.6f f155
* f156 = MI_all_w; expected 33973182.72
quietly summarize value if role == "MI_all_w"
scalar f156 = r(sum)
display "MI_all_w = " %20.6f f156
* f157 = MI_gas_w_pct; expected 44.732719849216416
scalar f157 = f155/f156*100
display "MI_gas_w_pct = " %20.6f f157
* f158 = MI_gas_s; expected 16095465.5
quietly summarize value if role == "MI_gas_s"
scalar f158 = r(sum)
display "MI_gas_s = " %20.6f f158
* f159 = MI_all_s; expected 34823750.68
quietly summarize value if role == "MI_all_s"
scalar f159 = r(sum)
display "MI_all_s = " %20.6f f159
* f160 = MI_gas_s_pct; expected 46.21979305992435
scalar f160 = f158/f159*100
display "MI_gas_s_pct = " %20.6f f160
* f161 = MI_pts; expected -1.4870732107079334
scalar f161 = f157-f160
display "MI_pts = " %20.6f f161
* f162 = MN_gas_w; expected 2539951.06
quietly summarize value if role == "MN_gas_w"
scalar f162 = r(sum)
display "MN_gas_w = " %20.6f f162
* f163 = MN_all_w; expected 15481753.77
quietly summarize value if role == "MN_all_w"
scalar f163 = r(sum)
display "MN_all_w = " %20.6f f163
* f164 = MN_gas_w_pct; expected 16.406093894361167
scalar f164 = f162/f163*100
display "MN_gas_w_pct = " %20.6f f164
* f165 = MN_gas_s; expected 4341124.92
quietly summarize value if role == "MN_gas_s"
scalar f165 = r(sum)
display "MN_gas_s = " %20.6f f165
* f166 = MN_all_s; expected 16114894.16
quietly summarize value if role == "MN_all_s"
scalar f166 = r(sum)
display "MN_all_s = " %20.6f f166
* f167 = MN_gas_s_pct; expected 26.93858784859683
scalar f167 = f165/f166*100
display "MN_gas_s_pct = " %20.6f f167
* f168 = MN_pts; expected -10.532493954235662
scalar f168 = f164-f167
display "MN_pts = " %20.6f f168
* f169 = MO_gas_w; expected 1758649.93
quietly summarize value if role == "MO_gas_w"
scalar f169 = r(sum)
display "MO_gas_w = " %20.6f f169
* f170 = MO_all_w; expected 19131899.81
quietly summarize value if role == "MO_all_w"
scalar f170 = r(sum)
display "MO_all_w = " %20.6f f170
* f171 = MO_gas_w_pct; expected 9.192238865273463
scalar f171 = f169/f170*100
display "MO_gas_w_pct = " %20.6f f171
* f172 = MO_gas_s; expected 3662820.45
quietly summarize value if role == "MO_gas_s"
scalar f172 = r(sum)
display "MO_gas_s = " %20.6f f172
* f173 = MO_all_s; expected 20049947.39
quietly summarize value if role == "MO_all_s"
scalar f173 = r(sum)
display "MO_all_s = " %20.6f f173
* f174 = MO_gas_s_pct; expected 18.26847910746563
scalar f174 = f172/f173*100
display "MO_gas_s_pct = " %20.6f f174
* f175 = MO_pts; expected -9.076240242192167
scalar f175 = f171-f174
display "MO_pts = " %20.6f f175
* f176 = MS_gas_w; expected 14409181.91
quietly summarize value if role == "MS_gas_w"
scalar f176 = r(sum)
display "MS_gas_w = " %20.6f f176
* f177 = MS_all_w; expected 18816037.64
quietly summarize value if role == "MS_all_w"
scalar f177 = r(sum)
display "MS_all_w = " %20.6f f177
* f178 = MS_gas_w_pct; expected 76.57925747006531
scalar f178 = f176/f177*100
display "MS_gas_w_pct = " %20.6f f178
* f179 = MS_gas_s; expected 17642867.61
quietly summarize value if role == "MS_gas_s"
scalar f179 = r(sum)
display "MS_gas_s = " %20.6f f179
* f180 = MS_all_s; expected 23308192.0
quietly summarize value if role == "MS_all_s"
scalar f180 = r(sum)
display "MS_all_s = " %20.6f f180
* f181 = MS_gas_s_pct; expected 75.69384879788188
scalar f181 = f179/f180*100
display "MS_gas_s_pct = " %20.6f f181
* f182 = MS_pts; expected 0.8854086721834307
scalar f182 = f178-f181
display "MS_pts = " %20.6f f182
* f183 = MT_gas_w; expected 260008.75
quietly summarize value if role == "MT_gas_w"
scalar f183 = r(sum)
display "MT_gas_w = " %20.6f f183
* f184 = MT_all_w; expected 7659419.46
quietly summarize value if role == "MT_all_w"
scalar f184 = r(sum)
display "MT_all_w = " %20.6f f184
* f185 = MT_gas_w_pct; expected 3.394627378195579
scalar f185 = f183/f184*100
display "MT_gas_w_pct = " %20.6f f185
* f186 = MT_gas_s; expected 403879.04
quietly summarize value if role == "MT_gas_s"
scalar f186 = r(sum)
display "MT_gas_s = " %20.6f f186
* f187 = MT_all_s; expected 6744431.53
quietly summarize value if role == "MT_all_s"
scalar f187 = r(sum)
display "MT_all_s = " %20.6f f187
* f188 = MT_gas_s_pct; expected 5.988333311762451
scalar f188 = f186/f187*100
display "MT_gas_s_pct = " %20.6f f188
* f189 = MT_pts; expected -2.593705933566872
scalar f189 = f185-f188
display "MT_pts = " %20.6f f189
* f190 = NC_gas_w; expected 15180850.350000001
quietly summarize value if role == "NC_gas_w"
scalar f190 = r(sum)
display "NC_gas_w = " %20.6f f190
* f191 = NC_all_w; expected 36188088.84
quietly summarize value if role == "NC_all_w"
scalar f191 = r(sum)
display "NC_all_w = " %20.6f f191
* f192 = NC_gas_w_pct; expected 41.94985376851418
scalar f192 = f190/f191*100
display "NC_gas_w_pct = " %20.6f f192
* f193 = NC_gas_s; expected 17047597.310000002
quietly summarize value if role == "NC_gas_s"
scalar f193 = r(sum)
display "NC_gas_s = " %20.6f f193
* f194 = NC_all_s; expected 39426212.36
quietly summarize value if role == "NC_all_s"
scalar f194 = r(sum)
display "NC_all_s = " %20.6f f194
* f195 = NC_gas_s_pct; expected 43.239246911011165
scalar f195 = f193/f194*100
display "NC_gas_s_pct = " %20.6f f195
* f196 = NC_pts; expected -1.2893931424969836
scalar f196 = f192-f195
display "NC_pts = " %20.6f f196
* f197 = ND_gas_w; expected 579506.44
quietly summarize value if role == "ND_gas_w"
scalar f197 = r(sum)
display "ND_gas_w = " %20.6f f197
* f198 = ND_all_w; expected 11995431.08
quietly summarize value if role == "ND_all_w"
scalar f198 = r(sum)
display "ND_all_w = " %20.6f f198
* f199 = ND_gas_w_pct; expected 4.831059727117368
scalar f199 = f197/f198*100
display "ND_gas_w_pct = " %20.6f f199
* f200 = ND_gas_s; expected 1012531.37
quietly summarize value if role == "ND_gas_s"
scalar f200 = r(sum)
display "ND_gas_s = " %20.6f f200
* f201 = ND_all_s; expected 10294983.23
quietly summarize value if role == "ND_all_s"
scalar f201 = r(sum)
display "ND_all_s = " %20.6f f201
* f202 = ND_gas_s_pct; expected 9.835192028768365
scalar f202 = f200/f201*100
display "ND_gas_s_pct = " %20.6f f202
* f203 = ND_pts; expected -5.004132301650997
scalar f203 = f199-f202
display "ND_pts = " %20.6f f203
* f204 = NH_gas_w; expected 1580120.07
quietly summarize value if role == "NH_gas_w"
scalar f204 = r(sum)
display "NH_gas_w = " %20.6f f204
* f205 = NH_all_w; expected 5171872.68
quietly summarize value if role == "NH_all_w"
scalar f205 = r(sum)
display "NH_all_w = " %20.6f f205
* f206 = NH_gas_w_pct; expected 30.552184242865003
scalar f206 = f204/f205*100
display "NH_gas_w_pct = " %20.6f f206
* f207 = NH_gas_s; expected 1804146.96
quietly summarize value if role == "NH_gas_s"
scalar f207 = r(sum)
display "NH_gas_s = " %20.6f f207
* f208 = NH_all_s; expected 5213987.58
quietly summarize value if role == "NH_all_s"
scalar f208 = r(sum)
display "NH_all_s = " %20.6f f208
* f209 = NH_gas_s_pct; expected 34.602057107316696
scalar f209 = f207/f208*100
display "NH_gas_s_pct = " %20.6f f209
* f210 = NH_pts; expected -4.049872864451693
scalar f210 = f206-f209
display "NH_pts = " %20.6f f210
* f211 = NJ_gas_w; expected 6798667.95
quietly summarize value if role == "NJ_gas_w"
scalar f211 = r(sum)
display "NJ_gas_w = " %20.6f f211
* f212 = NJ_all_w; expected 15186313.19
quietly summarize value if role == "NJ_all_w"
scalar f212 = r(sum)
display "NJ_all_w = " %20.6f f212
* f213 = NJ_gas_w_pct; expected 44.76839022704233
scalar f213 = f211/f212*100
display "NJ_gas_w_pct = " %20.6f f213
* f214 = NJ_gas_s; expected 10346808.75
quietly summarize value if role == "NJ_gas_s"
scalar f214 = r(sum)
display "NJ_gas_s = " %20.6f f214
* f215 = NJ_all_s; expected 18723734.25
quietly summarize value if role == "NJ_all_s"
scalar f215 = r(sum)
display "NJ_all_s = " %20.6f f215
* f216 = NJ_gas_s_pct; expected 55.260390966080934
scalar f216 = f214/f215*100
display "NJ_gas_s_pct = " %20.6f f216
* f217 = NJ_pts; expected -10.492000739038602
scalar f217 = f213-f216
display "NJ_pts = " %20.6f f217
* f218 = NM_gas_w; expected 2483462.58
quietly summarize value if role == "NM_gas_w"
scalar f218 = r(sum)
display "NM_gas_w = " %20.6f f218
* f219 = NM_all_w; expected 10687389.23
quietly summarize value if role == "NM_all_w"
scalar f219 = r(sum)
display "NM_all_w = " %20.6f f219
* f220 = NM_gas_w_pct; expected 23.23731761381727
scalar f220 = f218/f219*100
display "NM_gas_w_pct = " %20.6f f220
* f221 = NM_gas_s; expected 2957166.32
quietly summarize value if role == "NM_gas_s"
scalar f221 = r(sum)
display "NM_gas_s = " %20.6f f221
* f222 = NM_all_s; expected 10294715.56
quietly summarize value if role == "NM_all_s"
scalar f222 = r(sum)
display "NM_all_s = " %20.6f f222
* f223 = NM_gas_s_pct; expected 28.725090098555377
scalar f223 = f221/f222*100
display "NM_gas_s_pct = " %20.6f f223
* f224 = NM_pts; expected -5.487772484738105
scalar f224 = f220-f223
display "NM_pts = " %20.6f f224
* f225 = NV_gas_w; expected 5673241.23
quietly summarize value if role == "NV_gas_w"
scalar f225 = r(sum)
display "NV_gas_w = " %20.6f f225
* f226 = NV_all_w; expected 9650405.34
quietly summarize value if role == "NV_all_w"
scalar f226 = r(sum)
display "NV_all_w = " %20.6f f226
* f227 = NV_gas_w_pct; expected 58.7875952369064
scalar f227 = f225/f226*100
display "NV_gas_w_pct = " %20.6f f227
* f228 = NV_gas_s; expected 7162770.869999999
quietly summarize value if role == "NV_gas_s"
scalar f228 = r(sum)
display "NV_gas_s = " %20.6f f228
* f229 = NV_all_s; expected 13800972.32
quietly summarize value if role == "NV_all_s"
scalar f229 = r(sum)
display "NV_all_s = " %20.6f f229
* f230 = NV_gas_s_pct; expected 51.90047993661941
scalar f230 = f228/f229*100
display "NV_gas_s_pct = " %20.6f f230
* f231 = NV_pts; expected 6.887115300286986
scalar f231 = f227-f230
display "NV_pts = " %20.6f f231
* f232 = NY_gas_w; expected 16247841.18
quietly summarize value if role == "NY_gas_w"
scalar f232 = r(sum)
display "NY_gas_w = " %20.6f f232
* f233 = NY_all_w; expected 34757895.14
quietly summarize value if role == "NY_all_w"
scalar f233 = r(sum)
display "NY_all_w = " %20.6f f233
* f234 = NY_gas_w_pct; expected 46.74575694113795
scalar f234 = f232/f233*100
display "NY_gas_w_pct = " %20.6f f234
* f235 = NY_gas_s; expected 20738885.02
quietly summarize value if role == "NY_gas_s"
scalar f235 = r(sum)
display "NY_gas_s = " %20.6f f235
* f236 = NY_all_s; expected 37407583.08
quietly summarize value if role == "NY_all_s"
scalar f236 = r(sum)
display "NY_all_s = " %20.6f f236
* f237 = NY_gas_s_pct; expected 55.440323358094915
scalar f237 = f235/f236*100
display "NY_gas_s_pct = " %20.6f f237
* f238 = NY_pts; expected -8.694566416956967
scalar f238 = f234-f237
display "NY_pts = " %20.6f f238
* f239 = OH_gas_w; expected 22918192.8
quietly summarize value if role == "OH_gas_w"
scalar f239 = r(sum)
display "OH_gas_w = " %20.6f f239
* f240 = OH_all_w; expected 40396503.28
quietly summarize value if role == "OH_all_w"
scalar f240 = r(sum)
display "OH_all_w = " %20.6f f240
* f241 = OH_gas_w_pct; expected 56.73311039113285
scalar f241 = f239/f240*100
display "OH_gas_w_pct = " %20.6f f241
* f242 = OH_gas_s; expected 22422383.07
quietly summarize value if role == "OH_gas_s"
scalar f242 = r(sum)
display "OH_gas_s = " %20.6f f242
* f243 = OH_all_s; expected 41371843.94
quietly summarize value if role == "OH_all_s"
scalar f243 = r(sum)
display "OH_all_s = " %20.6f f243
* f244 = OH_gas_s_pct; expected 54.19720499409774
scalar f244 = f242/f243*100
display "OH_gas_s_pct = " %20.6f f244
* f245 = OH_pts; expected 2.5359053970351084
scalar f245 = f241-f244
display "OH_pts = " %20.6f f245
* f246 = OK_gas_w; expected 8202114.279999999
quietly summarize value if role == "OK_gas_w"
scalar f246 = r(sum)
display "OK_gas_w = " %20.6f f246
* f247 = OK_all_w; expected 21877651.919999998
quietly summarize value if role == "OK_all_w"
scalar f247 = r(sum)
display "OK_all_w = " %20.6f f247
* f248 = OK_gas_w_pct; expected 37.490834528278754
scalar f248 = f246/f247*100
display "OK_gas_w_pct = " %20.6f f248
* f249 = OK_gas_s; expected 13983428.19
quietly summarize value if role == "OK_gas_s"
scalar f249 = r(sum)
display "OK_gas_s = " %20.6f f249
* f250 = OK_all_s; expected 27310257.68
quietly summarize value if role == "OK_all_s"
scalar f250 = r(sum)
display "OK_all_s = " %20.6f f250
* f251 = OK_gas_s_pct; expected 51.20211004175337
scalar f251 = f249/f250*100
display "OK_gas_s_pct = " %20.6f f251
* f252 = OK_pts; expected -13.711275513474618
scalar f252 = f248-f251
display "OK_pts = " %20.6f f252
* f253 = OR_gas_w; expected 6214314.02
quietly summarize value if role == "OR_gas_w"
scalar f253 = r(sum)
display "OR_gas_w = " %20.6f f253
* f254 = OR_all_w; expected 19714195.08
quietly summarize value if role == "OR_all_w"
scalar f254 = r(sum)
display "OR_all_w = " %20.6f f254
* f255 = OR_gas_w_pct; expected 31.522027629240647
scalar f255 = f253/f254*100
display "OR_gas_w_pct = " %20.6f f255
* f256 = OR_gas_s; expected 6014204.3
quietly summarize value if role == "OR_gas_s"
scalar f256 = r(sum)
display "OR_gas_s = " %20.6f f256
* f257 = OR_all_s; expected 15518312.01
quietly summarize value if role == "OR_all_s"
scalar f257 = r(sum)
display "OR_all_s = " %20.6f f257
* f258 = OR_gas_s_pct; expected 38.75553150448609
scalar f258 = f256/f257*100
display "OR_gas_s_pct = " %20.6f f258
* f259 = OR_pts; expected -7.233503875245447
scalar f259 = f255-f258
display "OR_pts = " %20.6f f259
* f260 = PA_gas_w; expected 36747118.56
quietly summarize value if role == "PA_gas_w"
scalar f260 = r(sum)
display "PA_gas_w = " %20.6f f260
* f261 = PA_all_w; expected 67075239.26
quietly summarize value if role == "PA_all_w"
scalar f261 = r(sum)
display "PA_all_w = " %20.6f f261
* f262 = PA_gas_w_pct; expected 54.78492356554884
scalar f262 = f260/f261*100
display "PA_gas_w_pct = " %20.6f f262
* f263 = PA_gas_s; expected 41592152.089999996
quietly summarize value if role == "PA_gas_s"
scalar f263 = r(sum)
display "PA_gas_s = " %20.6f f263
* f264 = PA_all_s; expected 68966293.53999999
quietly summarize value if role == "PA_all_s"
scalar f264 = r(sum)
display "PA_all_s = " %20.6f f264
* f265 = PA_gas_s_pct; expected 60.307941684406785
scalar f265 = f263/f264*100
display "PA_gas_s_pct = " %20.6f f265
* f266 = PA_pts; expected -5.523018118857948
scalar f266 = f262-f265
display "PA_pts = " %20.6f f266
* f267 = RI_gas_w; expected 1776860.72
quietly summarize value if role == "RI_gas_w"
scalar f267 = r(sum)
display "RI_gas_w = " %20.6f f267
* f268 = RI_all_w; expected 2176502.4
quietly summarize value if role == "RI_all_w"
scalar f268 = r(sum)
display "RI_all_w = " %20.6f f268
* f269 = RI_gas_w_pct; expected 81.63835335077049
scalar f269 = f267/f268*100
display "RI_gas_w_pct = " %20.6f f269
* f270 = RI_gas_s; expected 2913548.87
quietly summarize value if role == "RI_gas_s"
scalar f270 = r(sum)
display "RI_gas_s = " %20.6f f270
* f271 = RI_all_s; expected 3216106.5
quietly summarize value if role == "RI_all_s"
scalar f271 = r(sum)
display "RI_all_s = " %20.6f f271
* f272 = RI_gas_s_pct; expected 90.59242503318843
scalar f272 = f270/f271*100
display "RI_gas_s_pct = " %20.6f f272
* f273 = RI_pts; expected -8.954071682417947
scalar f273 = f269-f272
display "RI_pts = " %20.6f f273
* f274 = SC_gas_w; expected 5428332.6
quietly summarize value if role == "SC_gas_w"
scalar f274 = r(sum)
display "SC_gas_w = " %20.6f f274
* f275 = SC_all_w; expected 26265588.73
quietly summarize value if role == "SC_all_w"
scalar f275 = r(sum)
display "SC_all_w = " %20.6f f275
* f276 = SC_gas_w_pct; expected 20.66708900303412
scalar f276 = f274/f275*100
display "SC_gas_w_pct = " %20.6f f276
* f277 = SC_gas_s; expected 6487655.79
quietly summarize value if role == "SC_gas_s"
scalar f277 = r(sum)
display "SC_gas_s = " %20.6f f277
* f278 = SC_all_s; expected 28669635.28
quietly summarize value if role == "SC_all_s"
scalar f278 = r(sum)
display "SC_all_s = " %20.6f f278
* f279 = SC_gas_s_pct; expected 22.62901403048473
scalar f279 = f277/f278*100
display "SC_gas_s_pct = " %20.6f f279
* f280 = SC_pts; expected -1.961925027450608
scalar f280 = f276-f279
display "SC_pts = " %20.6f f280
* f281 = SD_gas_w; expected 464445.08
quietly summarize value if role == "SD_gas_w"
scalar f281 = r(sum)
display "SD_gas_w = " %20.6f f281
* f282 = SD_all_w; expected 5673430.640000001
quietly summarize value if role == "SD_all_w"
scalar f282 = r(sum)
display "SD_all_w = " %20.6f f282
* f283 = SD_gas_w_pct; expected 8.186318111046829
scalar f283 = f281/f282*100
display "SD_gas_w_pct = " %20.6f f283
* f284 = SD_gas_s; expected 1046653.0
quietly summarize value if role == "SD_gas_s"
scalar f284 = r(sum)
display "SD_gas_s = " %20.6f f284
* f285 = SD_all_s; expected 5527463.71
quietly summarize value if role == "SD_all_s"
scalar f285 = r(sum)
display "SD_all_s = " %20.6f f285
* f286 = SD_gas_s_pct; expected 18.93550197546209
scalar f286 = f284/f285*100
display "SD_gas_s_pct = " %20.6f f286
* f287 = SD_pts; expected -10.74918386441526
scalar f287 = f283-f286
display "SD_pts = " %20.6f f287
* f288 = TN_gas_w; expected 5133301.59
quietly summarize value if role == "TN_gas_w"
scalar f288 = r(sum)
display "TN_gas_w = " %20.6f f288
* f289 = TN_all_w; expected 22029978.66
quietly summarize value if role == "TN_all_w"
scalar f289 = r(sum)
display "TN_all_w = " %20.6f f289
* f290 = TN_gas_w_pct; expected 23.301436961083283
scalar f290 = f288/f289*100
display "TN_gas_w_pct = " %20.6f f290
* f291 = TN_gas_s; expected 4961719.3100000005
quietly summarize value if role == "TN_gas_s"
scalar f291 = r(sum)
display "TN_gas_s = " %20.6f f291
* f292 = TN_all_s; expected 22669183.13
quietly summarize value if role == "TN_all_s"
scalar f292 = r(sum)
display "TN_all_s = " %20.6f f292
* f293 = TN_gas_s_pct; expected 21.887508171539487
scalar f293 = f291/f292*100
display "TN_gas_s_pct = " %20.6f f293
* f294 = TN_pts; expected 1.413928789543796
scalar f294 = f290-f293
display "TN_pts = " %20.6f f294
* f295 = TX_gas_w; expected 63684554.4
quietly summarize value if role == "TX_gas_w"
scalar f295 = r(sum)
display "TX_gas_w = " %20.6f f295
* f296 = TX_all_w; expected 139374960.87
quietly summarize value if role == "TX_all_w"
scalar f296 = r(sum)
display "TX_all_w = " %20.6f f296
* f297 = TX_gas_w_pct; expected 45.69296665805048
scalar f297 = f295/f296*100
display "TX_gas_w_pct = " %20.6f f297
* f298 = TX_gas_s; expected 90478235.63
quietly summarize value if role == "TX_gas_s"
scalar f298 = r(sum)
display "TX_gas_s = " %20.6f f298
* f299 = TX_all_s; expected 173752284.29
quietly summarize value if role == "TX_all_s"
scalar f299 = r(sum)
display "TX_all_s = " %20.6f f299
* f300 = TX_gas_s_pct; expected 52.073120074201704
scalar f300 = f298/f299*100
display "TX_gas_s_pct = " %20.6f f300
* f301 = TX_pts; expected -6.380153416151224
scalar f301 = f297-f300
display "TX_pts = " %20.6f f301
* f302 = UT_gas_w; expected 4054399.5700000003
quietly summarize value if role == "UT_gas_w"
scalar f302 = r(sum)
display "UT_gas_w = " %20.6f f302
* f303 = UT_all_w; expected 9315483.21
quietly summarize value if role == "UT_all_w"
scalar f303 = r(sum)
display "UT_all_w = " %20.6f f303
* f304 = UT_gas_w_pct; expected 43.52323415330378
scalar f304 = f302/f303*100
display "UT_gas_w_pct = " %20.6f f304
* f305 = UT_gas_s; expected 3261974.33
quietly summarize value if role == "UT_gas_s"
scalar f305 = r(sum)
display "UT_gas_s = " %20.6f f305
* f306 = UT_all_s; expected 10614577.7
quietly summarize value if role == "UT_all_s"
scalar f306 = r(sum)
display "UT_all_s = " %20.6f f306
* f307 = UT_gas_s_pct; expected 30.73107967357006
scalar f307 = f305/f306*100
display "UT_gas_s_pct = " %20.6f f307
* f308 = UT_pts; expected 12.792154479733721
scalar f308 = f304-f307
display "UT_pts = " %20.6f f308
* f309 = VA_gas_w; expected 17651081.19
quietly summarize value if role == "VA_gas_w"
scalar f309 = r(sum)
display "VA_gas_w = " %20.6f f309
* f310 = VA_all_w; expected 29323785.28
quietly summarize value if role == "VA_all_w"
scalar f310 = r(sum)
display "VA_all_w = " %20.6f f310
* f311 = VA_gas_w_pct; expected 60.19373359018131
scalar f311 = f309/f310*100
display "VA_gas_w_pct = " %20.6f f311
* f312 = VA_gas_s; expected 19671187.490000002
quietly summarize value if role == "VA_gas_s"
scalar f312 = r(sum)
display "VA_gas_s = " %20.6f f312
* f313 = VA_all_s; expected 32489424.04
quietly summarize value if role == "VA_all_s"
scalar f313 = r(sum)
display "VA_all_s = " %20.6f f313
* f314 = VA_gas_s_pct; expected 60.546433404856394
scalar f314 = f312/f313*100
display "VA_gas_s_pct = " %20.6f f314
* f315 = VA_pts; expected -0.35269981467508416
scalar f315 = f311-f314
display "VA_pts = " %20.6f f315
* f316 = VT_gas_w; expected 523.87
quietly summarize value if role == "VT_gas_w"
scalar f316 = r(sum)
display "VT_gas_w = " %20.6f f316
* f317 = VT_all_w; expected 472842.33
quietly summarize value if role == "VT_all_w"
scalar f317 = r(sum)
display "VT_all_w = " %20.6f f317
* f318 = VT_gas_w_pct; expected 0.11079168821454713
scalar f318 = f316/f317*100
display "VT_gas_w_pct = " %20.6f f318
* f319 = VT_gas_s; expected 76.97999999999999
quietly summarize value if role == "VT_gas_s"
scalar f319 = r(sum)
display "VT_gas_s = " %20.6f f319
* f320 = VT_all_s; expected 443503.19
quietly summarize value if role == "VT_all_s"
scalar f320 = r(sum)
display "VT_all_s = " %20.6f f320
* f321 = VT_gas_s_pct; expected 0.017357259594908435
scalar f321 = f319/f320*100
display "VT_gas_s_pct = " %20.6f f321
* f322 = VT_pts; expected 0.09343442861963869
scalar f322 = f318-f321
display "VT_pts = " %20.6f f322
* f323 = WA_gas_w; expected 2549948.71
quietly summarize value if role == "WA_gas_w"
scalar f323 = r(sum)
display "WA_gas_w = " %20.6f f323
* f324 = WA_all_w; expected 31354649.0
quietly summarize value if role == "WA_all_w"
scalar f324 = r(sum)
display "WA_all_w = " %20.6f f324
* f325 = WA_gas_w_pct; expected 8.132601675751497
scalar f325 = f323/f324*100
display "WA_gas_w_pct = " %20.6f f325
* f326 = WA_gas_s; expected 4753865.77
quietly summarize value if role == "WA_gas_s"
scalar f326 = r(sum)
display "WA_gas_s = " %20.6f f326
* f327 = WA_all_s; expected 26151502.46
quietly summarize value if role == "WA_all_s"
scalar f327 = r(sum)
display "WA_all_s = " %20.6f f327
* f328 = WA_gas_s_pct; expected 18.178174570548173
scalar f328 = f326/f327*100
display "WA_gas_s_pct = " %20.6f f328
* f329 = WA_pts; expected -10.045572894796676
scalar f329 = f325-f328
display "WA_pts = " %20.6f f329
* f330 = WI_gas_w; expected 5672029.5
quietly summarize value if role == "WI_gas_w"
scalar f330 = r(sum)
display "WI_gas_w = " %20.6f f330
* f331 = WI_all_w; expected 16505157.34
quietly summarize value if role == "WI_all_w"
scalar f331 = r(sum)
display "WI_all_w = " %20.6f f331
* f332 = WI_gas_w_pct; expected 34.36519497002262
scalar f332 = f330/f331*100
display "WI_gas_w_pct = " %20.6f f332
* f333 = WI_gas_s; expected 8549804.129999999
quietly summarize value if role == "WI_gas_s"
scalar f333 = r(sum)
display "WI_gas_s = " %20.6f f333
* f334 = WI_all_s; expected 20107847.62
quietly summarize value if role == "WI_all_s"
scalar f334 = r(sum)
display "WI_all_s = " %20.6f f334
* f335 = WI_gas_s_pct; expected 42.51973802256215
scalar f335 = f333/f334*100
display "WI_gas_s_pct = " %20.6f f335
* f336 = WI_pts; expected -8.15454305253953
scalar f336 = f332-f335
display "WI_pts = " %20.6f f336
* f337 = WV_gas_w; expected 767304.8
quietly summarize value if role == "WV_gas_w"
scalar f337 = r(sum)
display "WV_gas_w = " %20.6f f337
* f338 = WV_all_w; expected 16051275.61
quietly summarize value if role == "WV_all_w"
scalar f338 = r(sum)
display "WV_all_w = " %20.6f f338
* f339 = WV_gas_w_pct; expected 4.780335336849904
scalar f339 = f337/f338*100
display "WV_gas_w_pct = " %20.6f f339
* f340 = WV_gas_s; expected 1046818.57
quietly summarize value if role == "WV_gas_s"
scalar f340 = r(sum)
display "WV_gas_s = " %20.6f f340
* f341 = WV_all_s; expected 15730567.4
quietly summarize value if role == "WV_all_s"
scalar f341 = r(sum)
display "WV_all_s = " %20.6f f341
* f342 = WV_gas_s_pct; expected 6.654677758158933
scalar f342 = f340/f341*100
display "WV_gas_s_pct = " %20.6f f342
* f343 = WV_pts; expected -1.874342421309029
scalar f343 = f339-f342
display "WV_pts = " %20.6f f343
* f344 = WY_gas_w; expected 801397.1799999999
quietly summarize value if role == "WY_gas_w"
scalar f344 = r(sum)
display "WY_gas_w = " %20.6f f344
* f345 = WY_all_w; expected 11593653.56
quietly summarize value if role == "WY_all_w"
scalar f345 = r(sum)
display "WY_all_w = " %20.6f f345
* f346 = WY_gas_w_pct; expected 6.912378189089169
scalar f346 = f344/f345*100
display "WY_gas_w_pct = " %20.6f f346
* f347 = WY_gas_s; expected 1686504.8399999999
quietly summarize value if role == "WY_gas_s"
scalar f347 = r(sum)
display "WY_gas_s = " %20.6f f347
* f348 = WY_all_s; expected 11476484.629999999
quietly summarize value if role == "WY_all_s"
scalar f348 = r(sum)
display "WY_all_s = " %20.6f f348
* f349 = WY_gas_s_pct; expected 14.695308662649254
scalar f349 = f347/f348*100
display "WY_gas_s_pct = " %20.6f f349
* f350 = WY_pts; expected -7.782930473560085
scalar f350 = f346-f349
display "WY_pts = " %20.6f f350
