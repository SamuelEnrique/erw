* Reprint the figures of question q286 of chain 920 from q286.csv (Stata; not run here).
* In which states has the number of homes buying electricity grown most since 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q286.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c2020_AK; expected 314674.8888888889
quietly summarize value if role == "c2020_AK"
scalar f1 = r(mean)
display "c2020_AK = " %20.6f f1
* f2 = c2026_AK; expected 304998.8888888889
quietly summarize value if role == "c2026_AK"
scalar f2 = r(mean)
display "c2026_AK = " %20.6f f2
* f3 = grow_AK; expected -3.0749196525232003
scalar f3 = (f2/f1-1)*100
display "grow_AK = " %20.6f f3
* f4 = add_AK; expected -9676.0
scalar f4 = f2-f1
display "add_AK = " %20.6f f4
* f5 = c2020_AL; expected 2276372.222222222
quietly summarize value if role == "c2020_AL"
scalar f5 = r(mean)
display "c2020_AL = " %20.6f f5
* f6 = c2026_AL; expected 2449342.222222222
quietly summarize value if role == "c2026_AL"
scalar f6 = r(mean)
display "c2026_AL = " %20.6f f6
* f7 = grow_AL; expected 7.5984937046518874
scalar f7 = (f6/f5-1)*100
display "grow_AL = " %20.6f f7
* f8 = add_AL; expected 172970.0
scalar f8 = f6-f5
display "add_AL = " %20.6f f8
* f9 = c2020_AR; expected 1410052.4444444445
quietly summarize value if role == "c2020_AR"
scalar f9 = r(mean)
display "c2020_AR = " %20.6f f9
* f10 = c2026_AR; expected 1506214.6666666667
quietly summarize value if role == "c2026_AR"
scalar f10 = r(mean)
display "c2026_AR = " %20.6f f10
* f11 = grow_AR; expected 6.819762101835147
scalar f11 = (f10/f9-1)*100
display "grow_AR = " %20.6f f11
* f12 = add_AR; expected 96162.22222222225
scalar f12 = f10-f9
display "add_AR = " %20.6f f12
* f13 = c2020_AZ; expected 2888710.4444444445
quietly summarize value if role == "c2020_AZ"
scalar f13 = r(mean)
display "c2020_AZ = " %20.6f f13
* f14 = c2026_AZ; expected 3206688.5555555555
quietly summarize value if role == "c2026_AZ"
scalar f14 = r(mean)
display "c2026_AZ = " %20.6f f14
* f15 = grow_AZ; expected 11.007614547267796
scalar f15 = (f14/f13-1)*100
display "grow_AZ = " %20.6f f15
* f16 = add_AZ; expected 317978.111111111
scalar f16 = f14-f13
display "add_AZ = " %20.6f f16
* f17 = c2020_CA; expected 13829660.0
quietly summarize value if role == "c2020_CA"
scalar f17 = r(mean)
display "c2020_CA = " %20.6f f17
* f18 = c2026_CA; expected 14303813.666666666
quietly summarize value if role == "c2026_CA"
scalar f18 = r(mean)
display "c2026_CA = " %20.6f f18
* f19 = grow_CA; expected 3.4285272860407723
scalar f19 = (f18/f17-1)*100
display "grow_CA = " %20.6f f19
* f20 = add_CA; expected 474153.66666666605
scalar f20 = f18-f17
display "add_CA = " %20.6f f20
* f21 = c2020_CO; expected 2395820.4444444445
quietly summarize value if role == "c2020_CO"
scalar f21 = r(mean)
display "c2020_CO = " %20.6f f21
* f22 = c2026_CO; expected 2539531.3333333335
quietly summarize value if role == "c2026_CO"
scalar f22 = r(mean)
display "c2026_CO = " %20.6f f22
* f23 = grow_CO; expected 5.998399805884169
scalar f23 = (f22/f21-1)*100
display "grow_CO = " %20.6f f23
* f24 = add_CO; expected 143710.888888889
scalar f24 = f22-f21
display "add_CO = " %20.6f f24
* f25 = c2020_CT; expected 1522091.5555555555
quietly summarize value if role == "c2020_CT"
scalar f25 = r(mean)
display "c2020_CT = " %20.6f f25
* f26 = c2026_CT; expected 1607822.0
quietly summarize value if role == "c2026_CT"
scalar f26 = r(mean)
display "c2026_CT = " %20.6f f26
* f27 = grow_CT; expected 5.632410490126749
scalar f27 = (f26/f25-1)*100
display "grow_CT = " %20.6f f27
* f28 = add_CT; expected 85730.4444444445
scalar f28 = f26-f25
display "add_CT = " %20.6f f28
* f29 = c2020_DC; expected 289282.22222222225
quietly summarize value if role == "c2020_DC"
scalar f29 = r(mean)
display "c2020_DC = " %20.6f f29
* f30 = c2026_DC; expected 326777.6666666667
quietly summarize value if role == "c2026_DC"
scalar f30 = r(mean)
display "c2026_DC = " %20.6f f30
* f31 = grow_DC; expected 12.961544666108459
scalar f31 = (f30/f29-1)*100
display "grow_DC = " %20.6f f31
* f32 = add_DC; expected 37495.44444444444
scalar f32 = f30-f29
display "add_DC = " %20.6f f32
* f33 = c2020_DE; expected 445307.3333333333
quietly summarize value if role == "c2020_DE"
scalar f33 = r(mean)
display "c2020_DE = " %20.6f f33
* f34 = c2026_DE; expected 482082.77777777775
quietly summarize value if role == "c2026_DE"
scalar f34 = r(mean)
display "c2026_DE = " %20.6f f34
* f35 = grow_DE; expected 8.258441236339653
scalar f35 = (f34/f33-1)*100
display "grow_DE = " %20.6f f35
* f36 = add_DE; expected 36775.44444444444
scalar f36 = f34-f33
display "add_DE = " %20.6f f36
* f37 = c2020_FL; expected 9699549.111111112
quietly summarize value if role == "c2020_FL"
scalar f37 = r(mean)
display "c2020_FL = " %20.6f f37
* f38 = c2026_FL; expected 10768701.333333334
quietly summarize value if role == "c2026_FL"
scalar f38 = r(mean)
display "c2026_FL = " %20.6f f38
* f39 = grow_FL; expected 11.022700230441407
scalar f39 = (f38/f37-1)*100
display "grow_FL = " %20.6f f39
* f40 = add_FL; expected 1069152.222222222
scalar f40 = f38-f37
display "add_FL = " %20.6f f40
* f41 = c2020_GA; expected 4475981.555555556
quietly summarize value if role == "c2020_GA"
scalar f41 = r(mean)
display "c2020_GA = " %20.6f f41
* f42 = c2026_GA; expected 4906851.777777778
quietly summarize value if role == "c2026_GA"
scalar f42 = r(mean)
display "c2026_GA = " %20.6f f42
* f43 = grow_GA; expected 9.62627340783897
scalar f43 = (f42/f41-1)*100
display "grow_GA = " %20.6f f43
* f44 = add_GA; expected 430870.222222222
scalar f44 = f42-f41
display "add_GA = " %20.6f f44
* f45 = c2020_HI; expected 441553.0
quietly summarize value if role == "c2020_HI"
scalar f45 = r(mean)
display "c2020_HI = " %20.6f f45
* f46 = c2026_HI; expected 451185.8888888889
quietly summarize value if role == "c2026_HI"
scalar f46 = r(mean)
display "c2026_HI = " %20.6f f46
* f47 = grow_HI; expected 2.181592897996132
scalar f47 = (f46/f45-1)*100
display "grow_HI = " %20.6f f47
* f48 = add_HI; expected 9632.888888888876
scalar f48 = f46-f45
display "add_HI = " %20.6f f48
* f49 = c2020_IA; expected 1401543.2222222222
quietly summarize value if role == "c2020_IA"
scalar f49 = r(mean)
display "c2020_IA = " %20.6f f49
* f50 = c2026_IA; expected 1485097.4444444445
quietly summarize value if role == "c2026_IA"
scalar f50 = r(mean)
display "c2026_IA = " %20.6f f50
* f51 = grow_IA; expected 5.961587263055823
scalar f51 = (f50/f49-1)*100
display "grow_IA = " %20.6f f51
* f52 = add_IA; expected 83554.22222222225
scalar f52 = f50-f49
display "add_IA = " %20.6f f52
* f53 = c2020_ID; expected 779848.4444444445
quietly summarize value if role == "c2020_ID"
scalar f53 = r(mean)
display "c2020_ID = " %20.6f f53
* f54 = c2026_ID; expected 905020.2222222222
quietly summarize value if role == "c2026_ID"
scalar f54 = r(mean)
display "c2026_ID = " %20.6f f54
* f55 = grow_ID; expected 16.05078251671692
scalar f55 = (f54/f53-1)*100
display "grow_ID = " %20.6f f55
* f56 = add_ID; expected 125171.77777777775
scalar f56 = f54-f53
display "add_ID = " %20.6f f56
* f57 = c2020_IL; expected 5334297.666666667
quietly summarize value if role == "c2020_IL"
scalar f57 = r(mean)
display "c2020_IL = " %20.6f f57
* f58 = c2026_IL; expected 5416957.888888889
quietly summarize value if role == "c2026_IL"
scalar f58 = r(mean)
display "c2026_IL = " %20.6f f58
* f59 = grow_IL; expected 1.5495989798011367
scalar f59 = (f58/f57-1)*100
display "grow_IL = " %20.6f f59
* f60 = add_IL; expected 82660.22222222202
scalar f60 = f58-f57
display "add_IL = " %20.6f f60
* f61 = c2020_IN; expected 2914808.5555555555
quietly summarize value if role == "c2020_IN"
scalar f61 = r(mean)
display "c2020_IN = " %20.6f f61
* f62 = c2026_IN; expected 3035720.222222222
quietly summarize value if role == "c2026_IN"
scalar f62 = r(mean)
display "c2026_IN = " %20.6f f62
* f63 = grow_IN; expected 4.1481855278697966
scalar f63 = (f62/f61-1)*100
display "grow_IN = " %20.6f f63
* f64 = add_IN; expected 120911.66666666651
scalar f64 = f62-f61
display "add_IN = " %20.6f f64
* f65 = c2020_KS; expected 1281222.6666666667
quietly summarize value if role == "c2020_KS"
scalar f65 = r(mean)
display "c2020_KS = " %20.6f f65
* f66 = c2026_KS; expected 1357588.6666666667
quietly summarize value if role == "c2026_KS"
scalar f66 = r(mean)
display "c2026_KS = " %20.6f f66
* f67 = grow_KS; expected 5.960400325938653
scalar f67 = (f66/f65-1)*100
display "grow_KS = " %20.6f f67
* f68 = add_KS; expected 76366.0
scalar f68 = f66-f65
display "add_KS = " %20.6f f68
* f69 = c2020_KY; expected 2008858.111111111
quietly summarize value if role == "c2020_KY"
scalar f69 = r(mean)
display "c2020_KY = " %20.6f f69
* f70 = c2026_KY; expected 2029650.0
quietly summarize value if role == "c2026_KY"
scalar f70 = r(mean)
display "c2026_KY = " %20.6f f70
* f71 = grow_KY; expected 1.035010326209096
scalar f71 = (f70/f69-1)*100
display "grow_KY = " %20.6f f71
* f72 = add_KY; expected 20791.888888888992
scalar f72 = f70-f69
display "add_KY = " %20.6f f72
* f73 = c2020_LA; expected 2110061.5555555555
quietly summarize value if role == "c2020_LA"
scalar f73 = r(mean)
display "c2020_LA = " %20.6f f73
* f74 = c2026_LA; expected 2176801.0
quietly summarize value if role == "c2026_LA"
scalar f74 = r(mean)
display "c2026_LA = " %20.6f f74
* f75 = grow_LA; expected 3.1629145732136044
scalar f75 = (f74/f73-1)*100
display "grow_LA = " %20.6f f75
* f76 = add_LA; expected 66739.4444444445
scalar f76 = f74-f73
display "add_LA = " %20.6f f76
* f77 = c2020_MA; expected 2819797.3333333335
quietly summarize value if role == "c2020_MA"
scalar f77 = r(mean)
display "c2020_MA = " %20.6f f77
* f78 = c2026_MA; expected 2939363.888888889
quietly summarize value if role == "c2026_MA"
scalar f78 = r(mean)
display "c2026_MA = " %20.6f f78
* f79 = grow_MA; expected 4.240253515461467
scalar f79 = (f78/f77-1)*100
display "grow_MA = " %20.6f f79
* f80 = add_MA; expected 119566.5555555555
scalar f80 = f78-f77
display "add_MA = " %20.6f f80
* f81 = c2020_MD; expected 2373558.5555555555
quietly summarize value if role == "c2020_MD"
scalar f81 = r(mean)
display "c2020_MD = " %20.6f f81
* f82 = c2026_MD; expected 2481959.888888889
quietly summarize value if role == "c2026_MD"
scalar f82 = r(mean)
display "c2026_MD = " %20.6f f82
* f83 = grow_MD; expected 4.567038511841592
scalar f83 = (f82/f81-1)*100
display "grow_MD = " %20.6f f83
* f84 = add_MD; expected 108401.33333333349
scalar f84 = f82-f81
display "add_MD = " %20.6f f84
* f85 = c2020_ME; expected 719478.4444444445
quietly summarize value if role == "c2020_ME"
scalar f85 = r(mean)
display "c2020_ME = " %20.6f f85
* f86 = c2026_ME; expected 756073.6666666666
quietly summarize value if role == "c2026_ME"
scalar f86 = r(mean)
display "c2026_ME = " %20.6f f86
* f87 = grow_ME; expected 5.0863542201712075
scalar f87 = (f86/f85-1)*100
display "grow_ME = " %20.6f f87
* f88 = add_ME; expected 36595.22222222213
scalar f88 = f86-f85
display "add_ME = " %20.6f f88
* f89 = c2020_MI; expected 4417534.555555556
quietly summarize value if role == "c2020_MI"
scalar f89 = r(mean)
display "c2020_MI = " %20.6f f89
* f90 = c2026_MI; expected 4558929.666666667
quietly summarize value if role == "c2026_MI"
scalar f90 = r(mean)
display "c2026_MI = " %20.6f f90
* f91 = grow_MI; expected 3.200769780811119
scalar f91 = (f90/f89-1)*100
display "grow_MI = " %20.6f f91
* f92 = add_MI; expected 141395.111111111
scalar f92 = f90-f89
display "add_MI = " %20.6f f92
* f93 = c2020_MN; expected 2460929.777777778
quietly summarize value if role == "c2020_MN"
scalar f93 = r(mean)
display "c2020_MN = " %20.6f f93
* f94 = c2026_MN; expected 2638849.777777778
quietly summarize value if role == "c2026_MN"
scalar f94 = r(mean)
display "c2026_MN = " %20.6f f94
* f95 = grow_MN; expected 7.229787765852547
scalar f95 = (f94/f93-1)*100
display "grow_MN = " %20.6f f95
* f96 = add_MN; expected 177920.0
scalar f96 = f94-f93
display "add_MN = " %20.6f f96
* f97 = c2020_MO; expected 2827765.6666666665
quietly summarize value if role == "c2020_MO"
scalar f97 = r(mean)
display "c2020_MO = " %20.6f f97
* f98 = c2026_MO; expected 2909998.3333333335
quietly summarize value if role == "c2026_MO"
scalar f98 = r(mean)
display "c2026_MO = " %20.6f f98
* f99 = grow_MO; expected 2.908043889068135
scalar f99 = (f98/f97-1)*100
display "grow_MO = " %20.6f f99
* f100 = add_MO; expected 82232.66666666698
scalar f100 = f98-f97
display "add_MO = " %20.6f f100
* f101 = c2020_MS; expected 1305131.0
quietly summarize value if role == "c2020_MS"
scalar f101 = r(mean)
display "c2020_MS = " %20.6f f101
* f102 = c2026_MS; expected 1358536.0
quietly summarize value if role == "c2026_MS"
scalar f102 = r(mean)
display "c2026_MS = " %20.6f f102
* f103 = grow_MS; expected 4.091926404322632
scalar f103 = (f102/f101-1)*100
display "grow_MS = " %20.6f f103
* f104 = add_MS; expected 53405.0
scalar f104 = f102-f101
display "add_MS = " %20.6f f104
* f105 = c2020_MT; expected 521413.44444444444
quietly summarize value if role == "c2020_MT"
scalar f105 = r(mean)
display "c2020_MT = " %20.6f f105
* f106 = c2026_MT; expected 573057.5555555555
quietly summarize value if role == "c2026_MT"
scalar f106 = r(mean)
display "c2026_MT = " %20.6f f106
* f107 = grow_MT; expected 9.904637416117424
scalar f107 = (f106/f105-1)*100
display "grow_MT = " %20.6f f107
* f108 = add_MT; expected 51644.111111111066
scalar f108 = f106-f105
display "add_MT = " %20.6f f108
* f109 = c2020_NC; expected 4682591.444444444
quietly summarize value if role == "c2020_NC"
scalar f109 = r(mean)
display "c2020_NC = " %20.6f f109
* f110 = c2026_NC; expected 5236271.111111111
quietly summarize value if role == "c2026_NC"
scalar f110 = r(mean)
display "c2026_NC = " %20.6f f110
* f111 = grow_NC; expected 11.824214716053593
scalar f111 = (f110/f109-1)*100
display "grow_NC = " %20.6f f111
* f112 = add_NC; expected 553679.666666667
scalar f112 = f110-f109
display "add_NC = " %20.6f f112
* f113 = c2020_ND; expected 387429.0
quietly summarize value if role == "c2020_ND"
scalar f113 = r(mean)
display "c2020_ND = " %20.6f f113
* f114 = c2026_ND; expected 401778.6666666667
quietly summarize value if role == "c2026_ND"
scalar f114 = r(mean)
display "c2026_ND = " %20.6f f114
* f115 = grow_ND; expected 3.7038184200631985
scalar f115 = (f114/f113-1)*100
display "grow_ND = " %20.6f f115
* f116 = add_ND; expected 14349.666666666686
scalar f116 = f114-f113
display "add_ND = " %20.6f f116
* f117 = c2020_NE; expected 863574.8888888889
quietly summarize value if role == "c2020_NE"
scalar f117 = r(mean)
display "c2020_NE = " %20.6f f117
* f118 = c2026_NE; expected 931855.1111111111
quietly summarize value if role == "c2026_NE"
scalar f118 = r(mean)
display "c2026_NE = " %20.6f f118
* f119 = grow_NE; expected 7.9066938027892775
scalar f119 = (f118/f117-1)*100
display "grow_NE = " %20.6f f119
* f120 = add_NE; expected 68280.22222222225
scalar f120 = f118-f117
display "add_NE = " %20.6f f120
* f121 = c2020_NH; expected 632555.6666666666
quietly summarize value if role == "c2020_NH"
scalar f121 = r(mean)
display "c2020_NH = " %20.6f f121
* f122 = c2026_NH; expected 663348.7777777778
quietly summarize value if role == "c2026_NH"
scalar f122 = r(mean)
display "c2026_NH = " %20.6f f122
* f123 = grow_NH; expected 4.868047625496641
scalar f123 = (f122/f121-1)*100
display "grow_NH = " %20.6f f123
* f124 = add_NH; expected 30793.111111111124
scalar f124 = f122-f121
display "add_NH = " %20.6f f124
* f125 = c2020_NJ; expected 3612861.4444444445
quietly summarize value if role == "c2020_NJ"
scalar f125 = r(mean)
display "c2020_NJ = " %20.6f f125
* f126 = c2026_NJ; expected 3811989.777777778
quietly summarize value if role == "c2026_NJ"
scalar f126 = r(mean)
display "c2026_NJ = " %20.6f f126
* f127 = grow_NJ; expected 5.511651537025775
scalar f127 = (f126/f125-1)*100
display "grow_NJ = " %20.6f f127
* f128 = add_NJ; expected 199128.3333333335
scalar f128 = f126-f125
display "add_NJ = " %20.6f f128
* f129 = c2020_NM; expected 904262.6666666666
quietly summarize value if role == "c2020_NM"
scalar f129 = r(mean)
display "c2020_NM = " %20.6f f129
* f130 = c2026_NM; expected 930022.3333333334
quietly summarize value if role == "c2026_NM"
scalar f130 = r(mean)
display "c2026_NM = " %20.6f f130
* f131 = grow_NM; expected 2.848692931404906
scalar f131 = (f130/f129-1)*100
display "grow_NM = " %20.6f f131
* f132 = add_NM; expected 25759.666666666744
scalar f132 = f130-f129
display "add_NM = " %20.6f f132
* f133 = c2020_NV; expected 1223832.2222222222
quietly summarize value if role == "c2020_NV"
scalar f133 = r(mean)
display "c2020_NV = " %20.6f f133
* f134 = c2026_NV; expected 1350749.2222222222
quietly summarize value if role == "c2026_NV"
scalar f134 = r(mean)
display "c2026_NV = " %20.6f f134
* f135 = grow_NV; expected 10.370457461035421
scalar f135 = (f134/f133-1)*100
display "grow_NV = " %20.6f f135
* f136 = add_NV; expected 126917.0
scalar f136 = f134-f133
display "add_NV = " %20.6f f136
* f137 = c2020_NY; expected 7245473.666666667
quietly summarize value if role == "c2020_NY"
scalar f137 = r(mean)
display "c2020_NY = " %20.6f f137
* f138 = c2026_NY; expected 7499126.0
quietly summarize value if role == "c2026_NY"
scalar f138 = r(mean)
display "c2026_NY = " %20.6f f138
* f139 = grow_NY; expected 3.5008385235085315
scalar f139 = (f138/f137-1)*100
display "grow_NY = " %20.6f f139
* f140 = add_NY; expected 253652.33333333302
scalar f140 = f138-f137
display "add_NY = " %20.6f f140
* f141 = c2020_OH; expected 5008755.333333333
quietly summarize value if role == "c2020_OH"
scalar f141 = r(mean)
display "c2020_OH = " %20.6f f141
* f142 = c2026_OH; expected 5126517.444444444
quietly summarize value if role == "c2026_OH"
scalar f142 = r(mean)
display "c2026_OH = " %20.6f f142
* f143 = grow_OH; expected 2.3511252451762443
scalar f143 = (f142/f141-1)*100
display "grow_OH = " %20.6f f143
* f144 = add_OH; expected 117762.11111111101
scalar f144 = f142-f141
display "add_OH = " %20.6f f144
* f145 = c2020_OK; expected 1792507.4444444445
quietly summarize value if role == "c2020_OK"
scalar f145 = r(mean)
display "c2020_OK = " %20.6f f145
* f146 = c2026_OK; expected 1921316.111111111
quietly summarize value if role == "c2026_OK"
scalar f146 = r(mean)
display "c2026_OK = " %20.6f f146
* f147 = grow_OK; expected 7.185948770583117
scalar f147 = (f146/f145-1)*100
display "grow_OK = " %20.6f f147
* f148 = add_OK; expected 128808.66666666651
scalar f148 = f146-f145
display "add_OK = " %20.6f f148
* f149 = c2020_OR; expected 1782644.6666666667
quietly summarize value if role == "c2020_OR"
scalar f149 = r(mean)
display "c2020_OR = " %20.6f f149
* f150 = c2026_OR; expected 1903891.6666666667
quietly summarize value if role == "c2026_OR"
scalar f150 = r(mean)
display "c2026_OR = " %20.6f f150
* f151 = grow_OR; expected 6.801523728602477
scalar f151 = (f150/f149-1)*100
display "grow_OR = " %20.6f f151
* f152 = add_OR; expected 121247.0
scalar f152 = f150-f149
display "add_OR = " %20.6f f152
* f153 = c2020_PA; expected 5442016.333333333
quietly summarize value if role == "c2020_PA"
scalar f153 = r(mean)
display "c2020_PA = " %20.6f f153
* f154 = c2026_PA; expected 5562472.777777778
quietly summarize value if role == "c2026_PA"
scalar f154 = r(mean)
display "c2026_PA = " %20.6f f154
* f155 = grow_PA; expected 2.213452460747445
scalar f155 = (f154/f153-1)*100
display "grow_PA = " %20.6f f155
* f156 = add_PA; expected 120456.44444444496
scalar f156 = f154-f153
display "add_PA = " %20.6f f156
* f157 = c2020_RI; expected 441633.3333333333
quietly summarize value if role == "c2020_RI"
scalar f157 = r(mean)
display "c2020_RI = " %20.6f f157
* f158 = c2026_RI; expected 483989.1111111111
quietly summarize value if role == "c2026_RI"
scalar f158 = r(mean)
display "c2026_RI = " %20.6f f158
* f159 = grow_RI; expected 9.590711248647699
scalar f159 = (f158/f157-1)*100
display "grow_RI = " %20.6f f159
* f160 = add_RI; expected 42355.77777777781
scalar f160 = f158-f157
display "add_RI = " %20.6f f160
* f161 = c2020_SC; expected 2370440.111111111
quietly summarize value if role == "c2020_SC"
scalar f161 = r(mean)
display "c2020_SC = " %20.6f f161
* f162 = c2026_SC; expected 2660575.6666666665
quietly summarize value if role == "c2026_SC"
scalar f162 = r(mean)
display "c2026_SC = " %20.6f f162
* f163 = grow_SC; expected 12.239733634086992
scalar f163 = (f162/f161-1)*100
display "grow_SC = " %20.6f f163
* f164 = add_SC; expected 290135.5555555555
scalar f164 = f162-f161
display "add_SC = " %20.6f f164
* f165 = c2020_SD; expected 406909.0
quietly summarize value if role == "c2020_SD"
scalar f165 = r(mean)
display "c2020_SD = " %20.6f f165
* f166 = c2026_SD; expected 448712.8888888889
quietly summarize value if role == "c2026_SD"
scalar f166 = r(mean)
display "c2026_SD = " %20.6f f166
* f167 = grow_SD; expected 10.273522799665002
scalar f167 = (f166/f165-1)*100
display "grow_SD = " %20.6f f167
* f168 = add_SD; expected 41803.888888888876
scalar f168 = f166-f165
display "add_SD = " %20.6f f168
* f169 = c2020_TN; expected 2913209.0
quietly summarize value if role == "c2020_TN"
scalar f169 = r(mean)
display "c2020_TN = " %20.6f f169
* f170 = c2026_TN; expected 3147596.777777778
quietly summarize value if role == "c2026_TN"
scalar f170 = r(mean)
display "c2026_TN = " %20.6f f170
* f171 = grow_TN; expected 8.045690432021125
scalar f171 = (f170/f169-1)*100
display "grow_TN = " %20.6f f171
* f172 = add_TN; expected 234387.77777777798
scalar f172 = f170-f169
display "add_TN = " %20.6f f172
* f173 = c2020_TX; expected 11487603.222222222
quietly summarize value if role == "c2020_TX"
scalar f173 = r(mean)
display "c2020_TX = " %20.6f f173
* f174 = c2026_TX; expected 12892143.333333334
quietly summarize value if role == "c2026_TX"
scalar f174 = r(mean)
display "c2026_TX = " %20.6f f174
* f175 = grow_TX; expected 12.22657227918611
scalar f175 = (f174/f173-1)*100
display "grow_TX = " %20.6f f175
* f176 = add_TX; expected 1404540.111111112
scalar f176 = f174-f173
display "add_TX = " %20.6f f176
* f177 = c2020_UT; expected 1139599.4444444445
quietly summarize value if role == "c2020_UT"
scalar f177 = r(mean)
display "c2020_UT = " %20.6f f177
* f178 = c2026_UT; expected 1282353.2222222222
quietly summarize value if role == "c2026_UT"
scalar f178 = r(mean)
display "c2026_UT = " %20.6f f178
* f179 = grow_UT; expected 12.526662633410668
scalar f179 = (f178/f177-1)*100
display "grow_UT = " %20.6f f179
* f180 = add_UT; expected 142753.77777777775
scalar f180 = f178-f177
display "add_UT = " %20.6f f180
* f181 = c2020_VA; expected 3500268.3333333335
quietly summarize value if role == "c2020_VA"
scalar f181 = r(mean)
display "c2020_VA = " %20.6f f181
* f182 = c2026_VA; expected 3719088.0
quietly summarize value if role == "c2026_VA"
scalar f182 = r(mean)
display "c2026_VA = " %20.6f f182
* f183 = grow_VA; expected 6.2515111936656265
scalar f183 = (f182/f181-1)*100
display "grow_VA = " %20.6f f183
* f184 = add_VA; expected 218819.6666666665
scalar f184 = f182-f181
display "add_VA = " %20.6f f184
* f185 = c2020_VT; expected 316417.1111111111
quietly summarize value if role == "c2020_VT"
scalar f185 = r(mean)
display "c2020_VT = " %20.6f f185
* f186 = c2026_VT; expected 313589.22222222225
quietly summarize value if role == "c2026_VT"
scalar f186 = r(mean)
display "c2026_VT = " %20.6f f186
* f187 = grow_VT; expected -0.8937218594021745
scalar f187 = (f186/f185-1)*100
display "grow_VT = " %20.6f f187
* f188 = add_VT; expected -2827.888888888876
scalar f188 = f186-f185
display "add_VT = " %20.6f f188
* f189 = c2020_WA; expected 3162909.111111111
quietly summarize value if role == "c2020_WA"
scalar f189 = r(mean)
display "c2020_WA = " %20.6f f189
* f190 = c2026_WA; expected 3433460.3333333335
quietly summarize value if role == "c2026_WA"
scalar f190 = r(mean)
display "c2026_WA = " %20.6f f190
* f191 = grow_WA; expected 8.553872802471375
scalar f191 = (f190/f189-1)*100
display "grow_WA = " %20.6f f191
* f192 = add_WA; expected 270551.2222222225
scalar f192 = f190-f189
display "add_WA = " %20.6f f192
* f193 = c2020_WI; expected 2739466.777777778
quietly summarize value if role == "c2020_WI"
scalar f193 = r(mean)
display "c2020_WI = " %20.6f f193
* f194 = c2026_WI; expected 2895082.222222222
quietly summarize value if role == "c2026_WI"
scalar f194 = r(mean)
display "c2026_WI = " %20.6f f194
* f195 = grow_WI; expected 5.6805012459642645
scalar f195 = (f194/f193-1)*100
display "grow_WI = " %20.6f f195
* f196 = add_WI; expected 155615.44444444403
scalar f196 = f194-f193
display "add_WI = " %20.6f f196
* f197 = c2020_WV; expected 861239.7777777778
quietly summarize value if role == "c2020_WV"
scalar f197 = r(mean)
display "c2020_WV = " %20.6f f197
* f198 = c2026_WV; expected 868326.1111111111
quietly summarize value if role == "c2026_WV"
scalar f198 = r(mean)
display "c2026_WV = " %20.6f f198
* f199 = grow_WV; expected 0.8228060891030786
scalar f199 = (f198/f197-1)*100
display "grow_WV = " %20.6f f199
* f200 = add_WV; expected 7086.333333333372
scalar f200 = f198-f197
display "add_WV = " %20.6f f200
* f201 = c2020_WY; expected 275732.1111111111
quietly summarize value if role == "c2020_WY"
scalar f201 = r(mean)
display "c2020_WY = " %20.6f f201
* f202 = c2026_WY; expected 292223.77777777775
quietly summarize value if role == "c2026_WY"
scalar f202 = r(mean)
display "c2026_WY = " %20.6f f202
* f203 = grow_WY; expected 5.981046821210101
scalar f203 = (f202/f201-1)*100
display "grow_WY = " %20.6f f203
* f204 = add_WY; expected 16491.666666666628
scalar f204 = f202-f201
display "add_WY = " %20.6f f204
* f205 = c2020_US; expected 136459236.33333334
quietly summarize value if role == "c2020_US"
scalar f205 = r(mean)
display "c2020_US = " %20.6f f205
* f206 = c2026_US; expected 145254094.66666666
quietly summarize value if role == "c2026_US"
scalar f206 = r(mean)
display "c2026_US = " %20.6f f206
* f207 = grow_US; expected 6.445044373434583
scalar f207 = (f206/f205-1)*100
display "grow_US = " %20.6f f207
* f208 = add_US; expected 8794858.333333313
scalar f208 = f206-f205
display "add_US = " %20.6f f208
