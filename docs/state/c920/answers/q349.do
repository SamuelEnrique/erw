* Reprint the figures of question q349 of chain 920 from q349.csv (Stata; not run here).
* How much do utilities spend helping homes use less electricity, for each home, and in which states most?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q349.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd; expected 3464449629.0
quietly summarize value if role == "us"
scalar f1 = r(sum)
display "usd = " %20.6f f1
* f2 = homes; expected 144800862.0
quietly summarize value if role == "hus"
scalar f2 = r(mean)
display "homes = " %20.6f f2
* f3 = usd_home; expected 23.925614676244123
scalar f3 = f1/f2
display "usd_home = " %20.6f f3
* f4 = usd_AL; expected 11625600.0
quietly summarize value if role == "s_AL"
scalar f4 = r(sum)
display "usd_AL = " %20.6f f4
* f5 = homes_AL; expected 2422978.9166666665
quietly summarize value if role == "h_AL"
scalar f5 = r(mean)
display "homes_AL = " %20.6f f5
* f6 = usd_home_AL; expected 4.7980607342607575
scalar f6 = f4/f5
display "usd_home_AL = " %20.6f f6
* f7 = usd_AR; expected 40365666.0
quietly summarize value if role == "s_AR"
scalar f7 = r(sum)
display "usd_AR = " %20.6f f7
* f8 = homes_AR; expected 1491029.0833333333
quietly summarize value if role == "h_AR"
scalar f8 = r(mean)
display "homes_AR = " %20.6f f8
* f9 = usd_home_AR; expected 27.072353216450228
scalar f9 = f7/f8
display "usd_home_AR = " %20.6f f9
* f10 = usd_AZ; expected 70526349.0
quietly summarize value if role == "s_AZ"
scalar f10 = r(sum)
display "usd_AZ = " %20.6f f10
* f11 = homes_AZ; expected 3203579.75
quietly summarize value if role == "h_AZ"
scalar f11 = r(mean)
display "homes_AZ = " %20.6f f11
* f12 = usd_home_AZ; expected 22.0148566615206
scalar f12 = f10/f11
display "usd_home_AZ = " %20.6f f12
* f13 = usd_CA; expected 324091605.0
quietly summarize value if role == "s_CA"
scalar f13 = r(sum)
display "usd_CA = " %20.6f f13
* f14 = homes_CA; expected 14371584.333333334
quietly summarize value if role == "h_CA"
scalar f14 = r(mean)
display "homes_CA = " %20.6f f14
* f15 = usd_home_CA; expected 22.550861302626505
scalar f15 = f13/f14
display "usd_home_CA = " %20.6f f15
* f16 = usd_CO; expected 89533726.0
quietly summarize value if role == "s_CO"
scalar f16 = r(sum)
display "usd_CO = " %20.6f f16
* f17 = homes_CO; expected 2601457.3333333335
quietly summarize value if role == "h_CO"
scalar f17 = r(mean)
display "homes_CO = " %20.6f f17
* f18 = usd_home_CO; expected 34.41675742775972
scalar f18 = f16/f17
display "usd_home_CO = " %20.6f f18
* f19 = usd_CT; expected 87749455.0
quietly summarize value if role == "s_CT"
scalar f19 = r(sum)
display "usd_CT = " %20.6f f19
* f20 = homes_CT; expected 1581524.1666666667
quietly summarize value if role == "h_CT"
scalar f20 = r(mean)
display "homes_CT = " %20.6f f20
* f21 = usd_home_CT; expected 55.4841063130556
scalar f21 = f19/f20
display "usd_home_CT = " %20.6f f21
* f22 = usd_DC; expected 8707300.0
quietly summarize value if role == "s_DC"
scalar f22 = r(sum)
display "usd_DC = " %20.6f f22
* f23 = homes_DC; expected 324762.25
quietly summarize value if role == "h_DC"
scalar f23 = r(mean)
display "homes_DC = " %20.6f f23
* f24 = usd_home_DC; expected 26.81130580909573
scalar f24 = f22/f23
display "usd_home_DC = " %20.6f f24
* f25 = usd_DE; expected 12913315.0
quietly summarize value if role == "s_DE"
scalar f25 = r(sum)
display "usd_DE = " %20.6f f25
* f26 = homes_DE; expected 481800.8333333333
quietly summarize value if role == "h_DE"
scalar f26 = r(mean)
display "homes_DE = " %20.6f f26
* f27 = usd_home_DE; expected 26.802184858542862
scalar f27 = f25/f26
display "usd_home_DE = " %20.6f f27
* f28 = usd_FL; expected 56229015.0
quietly summarize value if role == "s_FL"
scalar f28 = r(sum)
display "usd_FL = " %20.6f f28
* f29 = homes_FL; expected 10682968.5
quietly summarize value if role == "h_FL"
scalar f29 = r(mean)
display "homes_FL = " %20.6f f29
* f30 = usd_home_FL; expected 5.263426078622248
scalar f30 = f28/f29
display "usd_home_FL = " %20.6f f30
* f31 = usd_GA; expected 35813719.0
quietly summarize value if role == "s_GA"
scalar f31 = r(sum)
display "usd_GA = " %20.6f f31
* f32 = homes_GA; expected 4870225.583333333
quietly summarize value if role == "h_GA"
scalar f32 = r(mean)
display "homes_GA = " %20.6f f32
* f33 = usd_home_GA; expected 7.35360578010187
scalar f33 = f31/f32
display "usd_home_GA = " %20.6f f33
* f34 = usd_HI; expected 16798185.0
quietly summarize value if role == "s_HI"
scalar f34 = r(sum)
display "usd_HI = " %20.6f f34
* f35 = homes_HI; expected 448868.9166666667
quietly summarize value if role == "h_HI"
scalar f35 = r(mean)
display "homes_HI = " %20.6f f35
* f36 = usd_home_HI; expected 37.42336431924168
scalar f36 = f34/f35
display "usd_home_HI = " %20.6f f36
* f37 = usd_IA; expected 15619563.0
quietly summarize value if role == "s_IA"
scalar f37 = r(sum)
display "usd_IA = " %20.6f f37
* f38 = homes_IA; expected 1460587.1666666667
quietly summarize value if role == "h_IA"
scalar f38 = r(mean)
display "homes_IA = " %20.6f f38
* f39 = usd_home_IA; expected 10.694030015097809
scalar f39 = f37/f38
display "usd_home_IA = " %20.6f f39
* f40 = usd_ID; expected 10888484.0
quietly summarize value if role == "s_ID"
scalar f40 = r(sum)
display "usd_ID = " %20.6f f40
* f41 = homes_ID; expected 887744.6666666666
quietly summarize value if role == "h_ID"
scalar f41 = r(mean)
display "homes_ID = " %20.6f f41
* f42 = usd_home_ID; expected 12.265333049968573
scalar f42 = f40/f41
display "usd_home_ID = " %20.6f f42
* f43 = usd_IL; expected 235372766.0
quietly summarize value if role == "s_IL"
scalar f43 = r(sum)
display "usd_IL = " %20.6f f43
* f44 = homes_IL; expected 5423182.416666667
quietly summarize value if role == "h_IL"
scalar f44 = r(mean)
display "homes_IL = " %20.6f f44
* f45 = usd_home_IL; expected 43.401226054400496
scalar f45 = f43/f44
display "usd_home_IL = " %20.6f f45
* f46 = usd_IN; expected 44297514.0
quietly summarize value if role == "s_IN"
scalar f46 = r(sum)
display "usd_IN = " %20.6f f46
* f47 = homes_IN; expected 3084068.5
quietly summarize value if role == "h_IN"
scalar f47 = r(mean)
display "homes_IN = " %20.6f f47
* f48 = usd_home_IN; expected 14.36333661201105
scalar f48 = f46/f47
display "usd_home_IN = " %20.6f f48
* f49 = usd_KS; expected 7903285.0
quietly summarize value if role == "s_KS"
scalar f49 = r(sum)
display "usd_KS = " %20.6f f49
* f50 = homes_KS; expected 1326775.5
quietly summarize value if role == "h_KS"
scalar f50 = r(mean)
display "homes_KS = " %20.6f f50
* f51 = usd_home_KS; expected 5.956761336036127
scalar f51 = f49/f50
display "usd_home_KS = " %20.6f f51
* f52 = usd_KY; expected 23334843.0
quietly summarize value if role == "s_KY"
scalar f52 = r(sum)
display "usd_KY = " %20.6f f52
* f53 = homes_KY; expected 2088932.3333333333
quietly summarize value if role == "h_KY"
scalar f53 = r(mean)
display "homes_KY = " %20.6f f53
* f54 = usd_home_KY; expected 11.170703151865299
scalar f54 = f52/f53
display "usd_home_KY = " %20.6f f54
* f55 = usd_LA; expected 32273963.0
quietly summarize value if role == "s_LA"
scalar f55 = r(sum)
display "usd_LA = " %20.6f f55
* f56 = homes_LA; expected 2156710.75
quietly summarize value if role == "h_LA"
scalar f56 = r(mean)
display "homes_LA = " %20.6f f56
* f57 = usd_home_LA; expected 14.96443739615987
scalar f57 = f55/f56
display "usd_home_LA = " %20.6f f57
* f58 = usd_MA; expected 246280646.0
quietly summarize value if role == "s_MA"
scalar f58 = r(sum)
display "usd_MA = " %20.6f f58
* f59 = homes_MA; expected 2919186.5833333335
quietly summarize value if role == "h_MA"
scalar f59 = r(mean)
display "homes_MA = " %20.6f f59
* f60 = usd_home_MA; expected 84.3661886520386
scalar f60 = f58/f59
display "usd_home_MA = " %20.6f f60
* f61 = usd_MD; expected 175670421.0
quietly summarize value if role == "s_MD"
scalar f61 = r(sum)
display "usd_MD = " %20.6f f61
* f62 = homes_MD; expected 2471218.5
quietly summarize value if role == "h_MD"
scalar f62 = r(mean)
display "homes_MD = " %20.6f f62
* f63 = usd_home_MD; expected 71.0865595251897
scalar f63 = f61/f62
display "usd_home_MD = " %20.6f f63
* f64 = usd_ME; expected 18968423.0
quietly summarize value if role == "s_ME"
scalar f64 = r(sum)
display "usd_ME = " %20.6f f64
* f65 = homes_ME; expected 749230.1666666666
quietly summarize value if role == "h_ME"
scalar f65 = r(mean)
display "homes_ME = " %20.6f f65
* f66 = usd_home_ME; expected 25.31721738379906
scalar f66 = f64/f65
display "usd_home_ME = " %20.6f f66
* f67 = usd_MI; expected 158009075.0
quietly summarize value if role == "s_MI"
scalar f67 = r(sum)
display "usd_MI = " %20.6f f67
* f68 = homes_MI; expected 4538578.916666667
quietly summarize value if role == "h_MI"
scalar f68 = r(mean)
display "homes_MI = " %20.6f f68
* f69 = usd_home_MI; expected 34.81465848698932
scalar f69 = f67/f68
display "usd_home_MI = " %20.6f f69
* f70 = usd_MN; expected 64113123.0
quietly summarize value if role == "s_MN"
scalar f70 = r(sum)
display "usd_MN = " %20.6f f70
* f71 = homes_MN; expected 2605550.75
quietly summarize value if role == "h_MN"
scalar f71 = r(mean)
display "homes_MN = " %20.6f f71
* f72 = usd_home_MN; expected 24.60636124627394
scalar f72 = f70/f71
display "usd_home_MN = " %20.6f f72
* f73 = usd_MO; expected 25166158.0
quietly summarize value if role == "s_MO"
scalar f73 = r(sum)
display "usd_MO = " %20.6f f73
* f74 = homes_MO; expected 2953505.1666666665
quietly summarize value if role == "h_MO"
scalar f74 = r(mean)
display "homes_MO = " %20.6f f74
* f75 = usd_home_MO; expected 8.52077669747319
scalar f75 = f73/f74
display "usd_home_MO = " %20.6f f75
* f76 = usd_MS; expected 12122560.0
quietly summarize value if role == "s_MS"
scalar f76 = r(sum)
display "usd_MS = " %20.6f f76
* f77 = homes_MS; expected 1347949.25
quietly summarize value if role == "h_MS"
scalar f77 = r(mean)
display "homes_MS = " %20.6f f77
* f78 = usd_home_MS; expected 8.99333561704938
scalar f78 = f76/f77
display "usd_home_MS = " %20.6f f78
* f79 = usd_MT; expected 6713327.0
quietly summarize value if role == "s_MT"
scalar f79 = r(sum)
display "usd_MT = " %20.6f f79
* f80 = homes_MT; expected 565902.6666666666
quietly summarize value if role == "h_MT"
scalar f80 = r(mean)
display "homes_MT = " %20.6f f80
* f81 = usd_home_MT; expected 11.863041818734436
scalar f81 = f79/f80
display "usd_home_MT = " %20.6f f81
* f82 = usd_NC; expected 129669108.0
quietly summarize value if role == "s_NC"
scalar f82 = r(sum)
display "usd_NC = " %20.6f f82
* f83 = homes_NC; expected 5162891.416666667
quietly summarize value if role == "h_NC"
scalar f83 = r(mean)
display "homes_NC = " %20.6f f83
* f84 = usd_home_NC; expected 25.115598515476556
scalar f84 = f82/f83
display "usd_home_NC = " %20.6f f84
* f85 = usd_ND; expected 39071.0
quietly summarize value if role == "s_ND"
scalar f85 = r(sum)
display "usd_ND = " %20.6f f85
* f86 = homes_ND; expected 400160.3333333333
quietly summarize value if role == "h_ND"
scalar f86 = r(mean)
display "homes_ND = " %20.6f f86
* f87 = usd_home_ND; expected 0.09763836328938151
scalar f87 = f85/f86
display "usd_home_ND = " %20.6f f87
* f88 = usd_NE; expected 5056185.0
quietly summarize value if role == "s_NE"
scalar f88 = r(sum)
display "usd_NE = " %20.6f f88
* f89 = homes_NE; expected 915753.6666666666
quietly summarize value if role == "h_NE"
scalar f89 = r(mean)
display "homes_NE = " %20.6f f89
* f90 = usd_home_NE; expected 5.521337433902349
scalar f90 = f88/f89
display "usd_home_NE = " %20.6f f90
* f91 = usd_NH; expected 36850491.0
quietly summarize value if role == "s_NH"
scalar f91 = r(sum)
display "usd_NH = " %20.6f f91
* f92 = homes_NH; expected 658104.0833333334
quietly summarize value if role == "h_NH"
scalar f92 = r(mean)
display "homes_NH = " %20.6f f92
* f93 = usd_home_NH; expected 55.99492836049617
scalar f93 = f91/f92
display "usd_home_NH = " %20.6f f93
* f94 = usd_NJ; expected 399734622.0
quietly summarize value if role == "s_NJ"
scalar f94 = r(sum)
display "usd_NJ = " %20.6f f94
* f95 = homes_NJ; expected 3782912.25
quietly summarize value if role == "h_NJ"
scalar f95 = r(mean)
display "homes_NJ = " %20.6f f95
* f96 = usd_home_NJ; expected 105.66848913822942
scalar f96 = f94/f95
display "usd_home_NJ = " %20.6f f96
* f97 = usd_NM; expected 26955337.0
quietly summarize value if role == "s_NM"
scalar f97 = r(sum)
display "usd_NM = " %20.6f f97
* f98 = homes_NM; expected 946306.25
quietly summarize value if role == "h_NM"
scalar f98 = r(mean)
display "homes_NM = " %20.6f f98
* f99 = usd_home_NM; expected 28.48479231749764
scalar f99 = f97/f98
display "usd_home_NM = " %20.6f f99
* f100 = usd_NV; expected 13699008.0
quietly summarize value if role == "s_NV"
scalar f100 = r(sum)
display "usd_NV = " %20.6f f100
* f101 = homes_NV; expected 1335578.1666666667
quietly summarize value if role == "h_NV"
scalar f101 = r(mean)
display "homes_NV = " %20.6f f101
* f102 = usd_home_NV; expected 10.256987080127221
scalar f102 = f100/f101
display "usd_home_NV = " %20.6f f102
* f103 = usd_NY; expected 283457476.0
quietly summarize value if role == "s_NY"
scalar f103 = r(sum)
display "usd_NY = " %20.6f f103
* f104 = homes_NY; expected 7462706.916666667
quietly summarize value if role == "h_NY"
scalar f104 = r(mean)
display "homes_NY = " %20.6f f104
* f105 = usd_home_NY; expected 37.98319821014901
scalar f105 = f103/f104
display "usd_home_NY = " %20.6f f105
* f106 = usd_OH; expected 14772168.0
quietly summarize value if role == "s_OH"
scalar f106 = r(sum)
display "usd_OH = " %20.6f f106
* f107 = homes_OH; expected 5149875.583333333
quietly summarize value if role == "h_OH"
scalar f107 = r(mean)
display "homes_OH = " %20.6f f107
* f108 = usd_home_OH; expected 2.86845143362444
scalar f108 = f106/f107
display "usd_home_OH = " %20.6f f108
* f109 = usd_OK; expected 41192251.0
quietly summarize value if role == "s_OK"
scalar f109 = r(sum)
display "usd_OK = " %20.6f f109
* f110 = homes_OK; expected 1897460.3333333333
quietly summarize value if role == "h_OK"
scalar f110 = r(mean)
display "homes_OK = " %20.6f f110
* f111 = usd_home_OK; expected 21.709150002433077
scalar f111 = f109/f110
display "usd_home_OK = " %20.6f f111
* f112 = usd_OR; expected 45026950.0
quietly summarize value if role == "s_OR"
scalar f112 = r(sum)
display "usd_OR = " %20.6f f112
* f113 = homes_OR; expected 1889289.0833333333
quietly summarize value if role == "h_OR"
scalar f113 = r(mean)
display "homes_OR = " %20.6f f113
* f114 = usd_home_OR; expected 23.832747670651603
scalar f114 = f112/f113
display "usd_home_OR = " %20.6f f114
* f115 = usd_PA; expected 83787598.0
quietly summarize value if role == "s_PA"
scalar f115 = r(sum)
display "usd_PA = " %20.6f f115
* f116 = homes_PA; expected 5565990.0
quietly summarize value if role == "h_PA"
scalar f116 = r(mean)
display "homes_PA = " %20.6f f116
* f117 = usd_home_PA; expected 15.053494167255062
scalar f117 = f115/f116
display "usd_home_PA = " %20.6f f117
* f118 = usd_RI; expected 29296785.0
quietly summarize value if role == "s_RI"
scalar f118 = r(sum)
display "usd_RI = " %20.6f f118
* f119 = homes_RI; expected 464880.0
quietly summarize value if role == "h_RI"
scalar f119 = r(mean)
display "homes_RI = " %20.6f f119
* f120 = usd_home_RI; expected 63.02010196179659
scalar f120 = f118/f119
display "usd_home_RI = " %20.6f f120
* f121 = usd_SC; expected 49941511.0
quietly summarize value if role == "s_SC"
scalar f121 = r(sum)
display "usd_SC = " %20.6f f121
* f122 = homes_SC; expected 2629290.0
quietly summarize value if role == "h_SC"
scalar f122 = r(mean)
display "homes_SC = " %20.6f f122
* f123 = usd_home_SC; expected 18.99429541815471
scalar f123 = f121/f122
display "usd_home_SC = " %20.6f f123
* f124 = usd_SD; expected 929096.0
quietly summarize value if role == "s_SD"
scalar f124 = r(sum)
display "usd_SD = " %20.6f f124
* f125 = homes_SD; expected 446015.0
quietly summarize value if role == "h_SD"
scalar f125 = r(mean)
display "homes_SD = " %20.6f f125
* f126 = usd_home_SD; expected 2.083104828312949
scalar f126 = f124/f125
display "usd_home_SD = " %20.6f f126
* f127 = usd_TN; expected 38582000.0
quietly summarize value if role == "s_TN"
scalar f127 = r(sum)
display "usd_TN = " %20.6f f127
* f128 = homes_TN; expected 3199487.6666666665
quietly summarize value if role == "h_TN"
scalar f128 = r(mean)
display "homes_TN = " %20.6f f128
* f129 = usd_home_TN; expected 12.058805665031995
scalar f129 = f127/f128
display "usd_home_TN = " %20.6f f129
* f130 = usd_TX; expected 141975174.0
quietly summarize value if role == "s_TX"
scalar f130 = r(sum)
display "usd_TX = " %20.6f f130
* f131 = homes_TX; expected 12794150.333333334
quietly summarize value if role == "h_TX"
scalar f131 = r(mean)
display "homes_TX = " %20.6f f131
* f132 = usd_home_TX; expected 11.096881801529557
scalar f132 = f130/f131
display "usd_home_TX = " %20.6f f132
* f133 = usd_UT; expected 33066042.0
quietly summarize value if role == "s_UT"
scalar f133 = r(sum)
display "usd_UT = " %20.6f f133
* f134 = homes_UT; expected 1305509.9166666667
quietly summarize value if role == "h_UT"
scalar f134 = r(mean)
display "homes_UT = " %20.6f f134
* f135 = usd_home_UT; expected 25.328066510920795
scalar f135 = f133/f134
display "usd_home_UT = " %20.6f f135
* f136 = usd_VA; expected 57938170.0
quietly summarize value if role == "s_VA"
scalar f136 = r(sum)
display "usd_VA = " %20.6f f136
* f137 = homes_VA; expected 3684498.5
quietly summarize value if role == "h_VA"
scalar f137 = r(mean)
display "homes_VA = " %20.6f f137
* f138 = usd_home_VA; expected 15.724845592961973
scalar f138 = f136/f137
display "usd_home_VA = " %20.6f f138
* f139 = usd_VT; expected 23538959.0
quietly summarize value if role == "s_VT"
scalar f139 = r(sum)
display "usd_VT = " %20.6f f139
* f140 = homes_VT; expected 313954.25
quietly summarize value if role == "h_VT"
scalar f140 = r(mean)
display "homes_VT = " %20.6f f140
* f141 = usd_home_VT; expected 74.97576159583761
scalar f141 = f139/f140
display "usd_home_VT = " %20.6f f141
* f142 = usd_WA; expected 132566577.0
quietly summarize value if role == "s_WA"
scalar f142 = r(sum)
display "usd_WA = " %20.6f f142
* f143 = homes_WA; expected 3407720.5833333335
quietly summarize value if role == "h_WA"
scalar f143 = r(mean)
display "homes_WA = " %20.6f f143
* f144 = usd_home_WA; expected 38.90183298723606
scalar f144 = f142/f143
display "usd_home_WA = " %20.6f f144
* f145 = usd_WI; expected 40459965.0
quietly summarize value if role == "s_WI"
scalar f145 = r(sum)
display "usd_WI = " %20.6f f145
* f146 = homes_WI; expected 2867569.25
quietly summarize value if role == "h_WI"
scalar f146 = r(mean)
display "homes_WI = " %20.6f f146
* f147 = usd_home_WI; expected 14.109498837735131
scalar f147 = f145/f146
display "usd_home_WI = " %20.6f f147
* f148 = usd_WV; expected 800500.0
quietly summarize value if role == "s_WV"
scalar f148 = r(sum)
display "usd_WV = " %20.6f f148
* f149 = homes_WV; expected 866816.6666666666
quietly summarize value if role == "h_WV"
scalar f149 = r(mean)
display "homes_WV = " %20.6f f149
* f150 = usd_home_WV; expected 0.9234940106520025
scalar f150 = f148/f149
display "usd_home_WV = " %20.6f f150
* f151 = usd_WY; expected 1713176.0
quietly summarize value if role == "s_WY"
scalar f151 = r(sum)
display "usd_WY = " %20.6f f151
* f152 = homes_WY; expected 292566.1666666667
quietly summarize value if role == "h_WY"
scalar f152 = r(mean)
display "homes_WY = " %20.6f f152
* f153 = usd_home_WY; expected 5.855687345939408
scalar f153 = f151/f152
display "usd_home_WY = " %20.6f f153
