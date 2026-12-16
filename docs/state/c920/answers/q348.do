* Reprint the figures of question q348 of chain 920 from q348.csv (Stata; not run here).
* How many American homes pay a different price for electricity at different hours of the day?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q348.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = enrolled_2015; expected 5866858.0
quietly summarize value if role == "e2015"
scalar f1 = r(sum)
display "enrolled_2015 = " %20.6f f1
* f2 = enrolled_2020; expected 9978213.0
quietly summarize value if role == "e2020"
scalar f2 = r(sum)
display "enrolled_2020 = " %20.6f f2
* f3 = enrolled_2025; expected 18422966.0
quietly summarize value if role == "e2025"
scalar f3 = r(sum)
display "enrolled_2025 = " %20.6f f3
* f4 = homes_2015; expected 129811667.41666667
quietly summarize value if role == "h2015"
scalar f4 = r(mean)
display "homes_2015 = " %20.6f f4
* f5 = share_2015; expected 4.519515168978368
scalar f5 = f1/f4*100
display "share_2015 = " %20.6f f5
* f6 = homes_2025; expected 144800862.0
quietly summarize value if role == "h2025"
scalar f6 = r(mean)
display "homes_2025 = " %20.6f f6
* f7 = share_2025; expected 12.722967077364498
scalar f7 = f3/f6*100
display "share_2025 = " %20.6f f7
* f8 = en_AK; expected 411.0
quietly summarize value if role == "st2025_AK"
scalar f8 = r(sum)
display "en_AK = " %20.6f f8
* f9 = hm_AK; expected 301472.5833333333
quietly summarize value if role == "sh_AK"
scalar f9 = r(mean)
display "hm_AK = " %20.6f f9
* f10 = sh_AK; expected 0.1363308050953224
scalar f10 = f8/f9*100
display "sh_AK = " %20.6f f10
* f11 = en_AL; expected 6180.0
quietly summarize value if role == "st2025_AL"
scalar f11 = r(sum)
display "en_AL = " %20.6f f11
* f12 = hm_AL; expected 2422978.9166666665
quietly summarize value if role == "sh_AL"
scalar f12 = r(mean)
display "hm_AL = " %20.6f f12
* f13 = sh_AL; expected 0.2550579353988739
scalar f13 = f11/f12*100
display "sh_AL = " %20.6f f13
* f14 = en_AR; expected 116534.0
quietly summarize value if role == "st2025_AR"
scalar f14 = r(sum)
display "en_AR = " %20.6f f14
* f15 = hm_AR; expected 1491029.0833333333
quietly summarize value if role == "sh_AR"
scalar f15 = r(mean)
display "hm_AR = " %20.6f f15
* f16 = sh_AR; expected 7.815675851169682
scalar f16 = f14/f15*100
display "sh_AR = " %20.6f f16
* f17 = en_AZ; expected 1208178.0
quietly summarize value if role == "st2025_AZ"
scalar f17 = r(sum)
display "en_AZ = " %20.6f f17
* f18 = hm_AZ; expected 3203579.75
quietly summarize value if role == "sh_AZ"
scalar f18 = r(mean)
display "hm_AZ = " %20.6f f18
* f19 = sh_AZ; expected 37.71337360963154
scalar f19 = f17/f18*100
display "sh_AZ = " %20.6f f19
* f20 = en_CA; expected 7000315.0
quietly summarize value if role == "st2025_CA"
scalar f20 = r(sum)
display "en_CA = " %20.6f f20
* f21 = hm_CA; expected 14371584.333333334
quietly summarize value if role == "sh_CA"
scalar f21 = r(mean)
display "hm_CA = " %20.6f f21
* f22 = sh_CA; expected 48.70941740058212
scalar f22 = f20/f21*100
display "sh_CA = " %20.6f f22
* f23 = en_CO; expected 1515338.0
quietly summarize value if role == "st2025_CO"
scalar f23 = r(sum)
display "en_CO = " %20.6f f23
* f24 = hm_CO; expected 2601457.3333333335
quietly summarize value if role == "sh_CO"
scalar f24 = r(mean)
display "hm_CO = " %20.6f f24
* f25 = sh_CO; expected 58.249581132216655
scalar f25 = f23/f24*100
display "sh_CO = " %20.6f f25
* f26 = en_CT; expected 71671.0
quietly summarize value if role == "st2025_CT"
scalar f26 = r(sum)
display "en_CT = " %20.6f f26
* f27 = hm_CT; expected 1581524.1666666667
quietly summarize value if role == "sh_CT"
scalar f27 = r(mean)
display "hm_CT = " %20.6f f27
* f28 = sh_CT; expected 4.531767614468953
scalar f28 = f26/f27*100
display "sh_CT = " %20.6f f28
* f29 = en_DC; expected 0.0
quietly summarize value if role == "st2025_DC"
scalar f29 = r(sum)
display "en_DC = " %20.6f f29
* f30 = hm_DC; expected 324762.25
quietly summarize value if role == "sh_DC"
scalar f30 = r(mean)
display "hm_DC = " %20.6f f30
* f31 = sh_DC; expected 0.0
scalar f31 = f29/f30*100
display "sh_DC = " %20.6f f31
* f32 = en_DE; expected 262644.0
quietly summarize value if role == "st2025_DE"
scalar f32 = r(sum)
display "en_DE = " %20.6f f32
* f33 = hm_DE; expected 481800.8333333333
quietly summarize value if role == "sh_DE"
scalar f33 = r(mean)
display "hm_DE = " %20.6f f33
* f34 = sh_DE; expected 54.51298167811388
scalar f34 = f32/f33*100
display "sh_DE = " %20.6f f34
* f35 = en_FL; expected 9562.0
quietly summarize value if role == "st2025_FL"
scalar f35 = r(sum)
display "en_FL = " %20.6f f35
* f36 = hm_FL; expected 10682968.5
quietly summarize value if role == "sh_FL"
scalar f36 = r(mean)
display "hm_FL = " %20.6f f36
* f37 = sh_FL; expected 0.08950695679763541
scalar f37 = f35/f36*100
display "sh_FL = " %20.6f f37
* f38 = en_GA; expected 81864.0
quietly summarize value if role == "st2025_GA"
scalar f38 = r(sum)
display "en_GA = " %20.6f f38
* f39 = hm_GA; expected 4870225.583333333
quietly summarize value if role == "sh_GA"
scalar f39 = r(mean)
display "hm_GA = " %20.6f f39
* f40 = sh_GA; expected 1.6809077649329283
scalar f40 = f38/f39*100
display "sh_GA = " %20.6f f40
* f41 = en_HI; expected 19155.0
quietly summarize value if role == "st2025_HI"
scalar f41 = r(sum)
display "en_HI = " %20.6f f41
* f42 = hm_HI; expected 448868.9166666667
quietly summarize value if role == "sh_HI"
scalar f42 = r(mean)
display "hm_HI = " %20.6f f42
* f43 = sh_HI; expected 4.267392837589742
scalar f43 = f41/f42*100
display "sh_HI = " %20.6f f43
* f44 = en_IA; expected 87149.0
quietly summarize value if role == "st2025_IA"
scalar f44 = r(sum)
display "en_IA = " %20.6f f44
* f45 = hm_IA; expected 1460587.1666666667
quietly summarize value if role == "sh_IA"
scalar f45 = r(mean)
display "hm_IA = " %20.6f f45
* f46 = sh_IA; expected 5.966709963561458
scalar f46 = f44/f45*100
display "sh_IA = " %20.6f f46
* f47 = en_ID; expected 10514.0
quietly summarize value if role == "st2025_ID"
scalar f47 = r(sum)
display "en_ID = " %20.6f f47
* f48 = hm_ID; expected 887744.6666666666
quietly summarize value if role == "sh_ID"
scalar f48 = r(mean)
display "hm_ID = " %20.6f f48
* f49 = sh_ID; expected 1.1843495539633395
scalar f49 = f47/f48*100
display "sh_ID = " %20.6f f49
* f50 = en_IL; expected 551197.0
quietly summarize value if role == "st2025_IL"
scalar f50 = r(sum)
display "en_IL = " %20.6f f50
* f51 = hm_IL; expected 5423182.416666667
quietly summarize value if role == "sh_IL"
scalar f51 = r(mean)
display "hm_IL = " %20.6f f51
* f52 = sh_IL; expected 10.163718600098107
scalar f52 = f50/f51*100
display "sh_IL = " %20.6f f52
* f53 = en_IN; expected 120570.0
quietly summarize value if role == "st2025_IN"
scalar f53 = r(sum)
display "en_IN = " %20.6f f53
* f54 = hm_IN; expected 3084068.5
quietly summarize value if role == "sh_IN"
scalar f54 = r(mean)
display "hm_IN = " %20.6f f54
* f55 = sh_IN; expected 3.909446239602006
scalar f55 = f53/f54*100
display "sh_IN = " %20.6f f55
* f56 = en_KS; expected 28923.0
quietly summarize value if role == "st2025_KS"
scalar f56 = r(sum)
display "en_KS = " %20.6f f56
* f57 = hm_KS; expected 1326775.5
quietly summarize value if role == "sh_KS"
scalar f57 = r(mean)
display "hm_KS = " %20.6f f57
* f58 = sh_KS; expected 2.1799467958219005
scalar f58 = f56/f57*100
display "sh_KS = " %20.6f f58
* f59 = en_KY; expected 7130.0
quietly summarize value if role == "st2025_KY"
scalar f59 = r(sum)
display "en_KY = " %20.6f f59
* f60 = hm_KY; expected 2088932.3333333333
quietly summarize value if role == "sh_KY"
scalar f60 = r(mean)
display "hm_KY = " %20.6f f60
* f61 = sh_KY; expected 0.34132268844834135
scalar f61 = f59/f60*100
display "sh_KY = " %20.6f f61
* f62 = en_LA; expected 210727.0
quietly summarize value if role == "st2025_LA"
scalar f62 = r(sum)
display "en_LA = " %20.6f f62
* f63 = hm_LA; expected 2156710.75
quietly summarize value if role == "sh_LA"
scalar f63 = r(mean)
display "hm_LA = " %20.6f f63
* f64 = sh_LA; expected 9.770758549796257
scalar f64 = f62/f63*100
display "sh_LA = " %20.6f f64
* f65 = en_MA; expected 5782.0
quietly summarize value if role == "st2025_MA"
scalar f65 = r(sum)
display "en_MA = " %20.6f f65
* f66 = hm_MA; expected 2919186.5833333335
quietly summarize value if role == "sh_MA"
scalar f66 = r(mean)
display "hm_MA = " %20.6f f66
* f67 = sh_MA; expected 0.1980688741518435
scalar f67 = f65/f66*100
display "sh_MA = " %20.6f f67
* f68 = en_MD; expected 1706752.0
quietly summarize value if role == "st2025_MD"
scalar f68 = r(sum)
display "en_MD = " %20.6f f68
* f69 = hm_MD; expected 2471218.5
quietly summarize value if role == "sh_MD"
scalar f69 = r(mean)
display "hm_MD = " %20.6f f69
* f70 = sh_MD; expected 69.06520002177064
scalar f70 = f68/f69*100
display "sh_MD = " %20.6f f70
* f71 = en_ME; expected 9990.0
quietly summarize value if role == "st2025_ME"
scalar f71 = r(sum)
display "en_ME = " %20.6f f71
* f72 = hm_ME; expected 749230.1666666666
quietly summarize value if role == "sh_ME"
scalar f72 = r(mean)
display "hm_ME = " %20.6f f72
* f73 = sh_ME; expected 1.3333686288214504
scalar f73 = f71/f72*100
display "sh_ME = " %20.6f f73
* f74 = en_MI; expected 1771633.0
quietly summarize value if role == "st2025_MI"
scalar f74 = r(sum)
display "en_MI = " %20.6f f74
* f75 = hm_MI; expected 4538578.916666667
quietly summarize value if role == "sh_MI"
scalar f75 = r(mean)
display "hm_MI = " %20.6f f75
* f76 = sh_MI; expected 39.03497179467721
scalar f76 = f74/f75*100
display "sh_MI = " %20.6f f76
* f77 = en_MN; expected 82871.0
quietly summarize value if role == "st2025_MN"
scalar f77 = r(sum)
display "en_MN = " %20.6f f77
* f78 = hm_MN; expected 2605550.75
quietly summarize value if role == "sh_MN"
scalar f78 = r(mean)
display "hm_MN = " %20.6f f78
* f79 = sh_MN; expected 3.1805559726671992
scalar f79 = f77/f78*100
display "sh_MN = " %20.6f f79
* f80 = en_MO; expected 1572054.0
quietly summarize value if role == "st2025_MO"
scalar f80 = r(sum)
display "en_MO = " %20.6f f80
* f81 = hm_MO; expected 2953505.1666666665
quietly summarize value if role == "sh_MO"
scalar f81 = r(mean)
display "hm_MO = " %20.6f f81
* f82 = sh_MO; expected 53.226722530985924
scalar f82 = f80/f81*100
display "sh_MO = " %20.6f f82
* f83 = en_MS; expected 29076.0
quietly summarize value if role == "st2025_MS"
scalar f83 = r(sum)
display "en_MS = " %20.6f f83
* f84 = hm_MS; expected 1347949.25
quietly summarize value if role == "sh_MS"
scalar f84 = r(mean)
display "hm_MS = " %20.6f f84
* f85 = sh_MS; expected 2.157054503350182
scalar f85 = f83/f84*100
display "sh_MS = " %20.6f f85
* f86 = en_MT; expected 96040.0
quietly summarize value if role == "st2025_MT"
scalar f86 = r(sum)
display "en_MT = " %20.6f f86
* f87 = hm_MT; expected 565902.6666666666
quietly summarize value if role == "sh_MT"
scalar f87 = r(mean)
display "hm_MT = " %20.6f f87
* f88 = sh_MT; expected 16.971116352164213
scalar f88 = f86/f87*100
display "sh_MT = " %20.6f f88
* f89 = en_NC; expected 253278.0
quietly summarize value if role == "st2025_NC"
scalar f89 = r(sum)
display "en_NC = " %20.6f f89
* f90 = hm_NC; expected 5162891.416666667
quietly summarize value if role == "sh_NC"
scalar f90 = r(mean)
display "hm_NC = " %20.6f f90
* f91 = sh_NC; expected 4.905739430861876
scalar f91 = f89/f90*100
display "sh_NC = " %20.6f f91
* f92 = en_ND; expected 34948.0
quietly summarize value if role == "st2025_ND"
scalar f92 = r(sum)
display "en_ND = " %20.6f f92
* f93 = hm_ND; expected 400160.3333333333
quietly summarize value if role == "sh_ND"
scalar f93 = r(mean)
display "hm_ND = " %20.6f f93
* f94 = sh_ND; expected 8.733499322354957
scalar f94 = f92/f93*100
display "sh_ND = " %20.6f f94
* f95 = en_NE; expected 2506.0
quietly summarize value if role == "st2025_NE"
scalar f95 = r(sum)
display "en_NE = " %20.6f f95
* f96 = hm_NE; expected 915753.6666666666
quietly summarize value if role == "sh_NE"
scalar f96 = r(mean)
display "hm_NE = " %20.6f f96
* f97 = sh_NE; expected 0.27365437794224867
scalar f97 = f95/f96*100
display "sh_NE = " %20.6f f97
* f98 = en_NH; expected 819.0
quietly summarize value if role == "st2025_NH"
scalar f98 = r(sum)
display "en_NH = " %20.6f f98
* f99 = hm_NH; expected 658104.0833333334
quietly summarize value if role == "sh_NH"
scalar f99 = r(mean)
display "hm_NH = " %20.6f f99
* f100 = sh_NH; expected 0.12444839968956277
scalar f100 = f98/f99*100
display "sh_NH = " %20.6f f100
* f101 = en_NJ; expected 14445.0
quietly summarize value if role == "st2025_NJ"
scalar f101 = r(sum)
display "en_NJ = " %20.6f f101
* f102 = hm_NJ; expected 3782912.25
quietly summarize value if role == "sh_NJ"
scalar f102 = r(mean)
display "hm_NJ = " %20.6f f102
* f103 = sh_NJ; expected 0.3818486669893017
scalar f103 = f101/f102*100
display "sh_NJ = " %20.6f f103
* f104 = en_NM; expected 10849.0
quietly summarize value if role == "st2025_NM"
scalar f104 = r(sum)
display "en_NM = " %20.6f f104
* f105 = hm_NM; expected 946306.25
quietly summarize value if role == "sh_NM"
scalar f105 = r(mean)
display "hm_NM = " %20.6f f105
* f106 = sh_NM; expected 1.146457608200305
scalar f106 = f104/f105*100
display "sh_NM = " %20.6f f106
* f107 = en_NV; expected 21696.0
quietly summarize value if role == "st2025_NV"
scalar f107 = r(sum)
display "en_NV = " %20.6f f107
* f108 = hm_NV; expected 1335578.1666666667
quietly summarize value if role == "sh_NV"
scalar f108 = r(mean)
display "hm_NV = " %20.6f f108
* f109 = sh_NV; expected 1.6244650100973745
scalar f109 = f107/f108*100
display "sh_NV = " %20.6f f109
* f110 = en_NY; expected 142896.0
quietly summarize value if role == "st2025_NY"
scalar f110 = r(sum)
display "en_NY = " %20.6f f110
* f111 = hm_NY; expected 7462706.916666667
quietly summarize value if role == "sh_NY"
scalar f111 = r(mean)
display "hm_NY = " %20.6f f111
* f112 = sh_NY; expected 1.9148011786563193
scalar f112 = f110/f111*100
display "sh_NY = " %20.6f f112
* f113 = en_OH; expected 36905.0
quietly summarize value if role == "st2025_OH"
scalar f113 = r(sum)
display "en_OH = " %20.6f f113
* f114 = hm_OH; expected 5149875.583333333
quietly summarize value if role == "sh_OH"
scalar f114 = r(mean)
display "hm_OH = " %20.6f f114
* f115 = sh_OH; expected 0.7166192542483267
scalar f115 = f113/f114*100
display "sh_OH = " %20.6f f115
* f116 = en_OK; expected 627903.0
quietly summarize value if role == "st2025_OK"
scalar f116 = r(sum)
display "en_OK = " %20.6f f116
* f117 = hm_OK; expected 1897460.3333333333
quietly summarize value if role == "sh_OK"
scalar f117 = r(mean)
display "hm_OK = " %20.6f f117
* f118 = sh_OK; expected 33.09175896694195
scalar f118 = f116/f117*100
display "sh_OK = " %20.6f f118
* f119 = en_OR; expected 26497.0
quietly summarize value if role == "st2025_OR"
scalar f119 = r(sum)
display "en_OR = " %20.6f f119
* f120 = hm_OR; expected 1889289.0833333333
quietly summarize value if role == "sh_OR"
scalar f120 = r(mean)
display "hm_OR = " %20.6f f120
* f121 = sh_OR; expected 1.402485211699339
scalar f121 = f119/f120*100
display "sh_OR = " %20.6f f121
* f122 = en_PA; expected 8577.0
quietly summarize value if role == "st2025_PA"
scalar f122 = r(sum)
display "en_PA = " %20.6f f122
* f123 = hm_PA; expected 5565990.0
quietly summarize value if role == "sh_PA"
scalar f123 = r(mean)
display "hm_PA = " %20.6f f123
* f124 = sh_PA; expected 0.1540965758113112
scalar f124 = f122/f123*100
display "sh_PA = " %20.6f f124
* f125 = en_RI; expected 34.0
quietly summarize value if role == "st2025_RI"
scalar f125 = r(sum)
display "en_RI = " %20.6f f125
* f126 = hm_RI; expected 464880.0
quietly summarize value if role == "sh_RI"
scalar f126 = r(mean)
display "hm_RI = " %20.6f f126
* f127 = sh_RI; expected 0.007313715367406642
scalar f127 = f125/f126*100
display "sh_RI = " %20.6f f127
* f128 = en_SC; expected 201275.0
quietly summarize value if role == "st2025_SC"
scalar f128 = r(sum)
display "en_SC = " %20.6f f128
* f129 = hm_SC; expected 2629290.0
quietly summarize value if role == "sh_SC"
scalar f129 = r(mean)
display "hm_SC = " %20.6f f129
* f130 = sh_SC; expected 7.655108413297887
scalar f130 = f128/f129*100
display "sh_SC = " %20.6f f130
* f131 = en_SD; expected 13667.0
quietly summarize value if role == "st2025_SD"
scalar f131 = r(sum)
display "en_SD = " %20.6f f131
* f132 = hm_SD; expected 446015.0
quietly summarize value if role == "sh_SD"
scalar f132 = r(mean)
display "hm_SD = " %20.6f f132
* f133 = sh_SD; expected 3.064246718159703
scalar f133 = f131/f132*100
display "sh_SD = " %20.6f f133
* f134 = en_TN; expected 10152.0
quietly summarize value if role == "st2025_TN"
scalar f134 = r(sum)
display "en_TN = " %20.6f f134
* f135 = hm_TN; expected 3199487.6666666665
quietly summarize value if role == "sh_TN"
scalar f135 = r(mean)
display "hm_TN = " %20.6f f135
* f136 = sh_TN; expected 0.31730080118035564
scalar f136 = f134/f135*100
display "sh_TN = " %20.6f f136
* f137 = en_TX; expected 341818.0
quietly summarize value if role == "st2025_TX"
scalar f137 = r(sum)
display "en_TX = " %20.6f f137
* f138 = hm_TX; expected 12794150.333333334
quietly summarize value if role == "sh_TX"
scalar f138 = r(mean)
display "hm_TX = " %20.6f f138
* f139 = sh_TX; expected 2.6716740939759163
scalar f139 = f137/f138*100
display "sh_TX = " %20.6f f139
* f140 = en_UT; expected 5292.0
quietly summarize value if role == "st2025_UT"
scalar f140 = r(sum)
display "en_UT = " %20.6f f140
* f141 = hm_UT; expected 1305509.9166666667
quietly summarize value if role == "sh_UT"
scalar f141 = r(mean)
display "hm_UT = " %20.6f f141
* f142 = sh_UT; expected 0.40535885116154163
scalar f142 = f140/f141*100
display "sh_UT = " %20.6f f142
* f143 = en_VA; expected 21896.0
quietly summarize value if role == "st2025_VA"
scalar f143 = r(sum)
display "en_VA = " %20.6f f143
* f144 = hm_VA; expected 3684498.5
quietly summarize value if role == "sh_VA"
scalar f144 = r(mean)
display "hm_VA = " %20.6f f144
* f145 = sh_VA; expected 0.5942735490325209
scalar f145 = f143/f144*100
display "sh_VA = " %20.6f f145
* f146 = en_VT; expected 9282.0
quietly summarize value if role == "st2025_VT"
scalar f146 = r(sum)
display "en_VT = " %20.6f f146
* f147 = hm_VT; expected 313954.25
quietly summarize value if role == "sh_VT"
scalar f147 = r(mean)
display "hm_VT = " %20.6f f147
* f148 = sh_VT; expected 2.956481716683243
scalar f148 = f146/f147*100
display "sh_VT = " %20.6f f148
* f149 = en_WA; expected 344.0
quietly summarize value if role == "st2025_WA"
scalar f149 = r(sum)
display "en_WA = " %20.6f f149
* f150 = hm_WA; expected 3407720.5833333335
quietly summarize value if role == "sh_WA"
scalar f150 = r(mean)
display "hm_WA = " %20.6f f150
* f151 = sh_WA; expected 0.010094724364504943
scalar f151 = f149/f150*100
display "sh_WA = " %20.6f f151
* f152 = en_WI; expected 51137.0
quietly summarize value if role == "st2025_WI"
scalar f152 = r(sum)
display "en_WI = " %20.6f f152
* f153 = hm_WI; expected 2867569.25
quietly summarize value if role == "sh_WI"
scalar f153 = r(mean)
display "hm_WI = " %20.6f f153
* f154 = sh_WI; expected 1.7832873608893665
scalar f154 = f152/f153*100
display "sh_WI = " %20.6f f154
* f155 = en_WV; expected 2670.0
quietly summarize value if role == "st2025_WV"
scalar f155 = r(sum)
display "en_WV = " %20.6f f155
* f156 = hm_WV; expected 866816.6666666666
quietly summarize value if role == "sh_WV"
scalar f156 = r(mean)
display "hm_WV = " %20.6f f156
* f157 = sh_WV; expected 0.30802361129804456
scalar f157 = f155/f156*100
display "sh_WV = " %20.6f f157
* f158 = en_WY; expected 1820.0
quietly summarize value if role == "st2025_WY"
scalar f158 = r(sum)
display "en_WY = " %20.6f f158
* f159 = hm_WY; expected 292566.1666666667
quietly summarize value if role == "sh_WY"
scalar f159 = r(mean)
display "hm_WY = " %20.6f f159
* f160 = sh_WY; expected 0.6220815006519892
scalar f160 = f158/f159*100
display "sh_WY = " %20.6f f160
* f161 = pc_2015; expected 4409551.0
quietly summarize value if role == "pc2015"
scalar f161 = r(sum)
display "pc_2015 = " %20.6f f161
* f162 = rb_2015; expected 1457307.0
quietly summarize value if role == "rb2015"
scalar f162 = r(sum)
display "rb_2015 = " %20.6f f162
* f163 = hy_2015; expected 129811667.41666667
quietly summarize value if role == "hy2015"
scalar f163 = r(mean)
display "hy_2015 = " %20.6f f163
* f164 = pcshare_2015; expected 3.3968834140665636
scalar f164 = f161/f163*100
display "pcshare_2015 = " %20.6f f164
* f165 = pc_2016; expected 4587382.0
quietly summarize value if role == "pc2016"
scalar f165 = r(sum)
display "pc_2016 = " %20.6f f165
* f166 = rb_2016; expected 1491384.0
quietly summarize value if role == "rb2016"
scalar f166 = r(sum)
display "rb_2016 = " %20.6f f166
* f167 = hy_2016; expected 131068718.58333333
quietly summarize value if role == "hy2016"
scalar f167 = r(mean)
display "hy_2016 = " %20.6f f167
* f168 = pcshare_2016; expected 3.499982337191577
scalar f168 = f165/f167*100
display "pcshare_2016 = " %20.6f f168
* f169 = pc_2017; expected 5034725.0
quietly summarize value if role == "pc2017"
scalar f169 = r(sum)
display "pc_2017 = " %20.6f f169
* f170 = rb_2017; expected 1530827.0
quietly summarize value if role == "rb2017"
scalar f170 = r(sum)
display "rb_2017 = " %20.6f f170
* f171 = hy_2017; expected 132579660.75
quietly summarize value if role == "hy2017"
scalar f171 = r(mean)
display "hy_2017 = " %20.6f f171
* f172 = pcshare_2017; expected 3.7975093400591615
scalar f172 = f169/f171*100
display "pcshare_2017 = " %20.6f f172
* f173 = pc_2018; expected 5637207.0
quietly summarize value if role == "pc2018"
scalar f173 = r(sum)
display "pc_2018 = " %20.6f f173
* f174 = rb_2018; expected 1566463.0
quietly summarize value if role == "rb2018"
scalar f174 = r(sum)
display "rb_2018 = " %20.6f f174
* f175 = hy_2018; expected 133893219.5
quietly summarize value if role == "hy2018"
scalar f175 = r(mean)
display "hy_2018 = " %20.6f f175
* f176 = pcshare_2018; expected 4.210225895718342
scalar f176 = f173/f175*100
display "pcshare_2018 = " %20.6f f176
* f177 = pc_2019; expected 7204272.0
quietly summarize value if role == "pc2019"
scalar f177 = r(sum)
display "pc_2019 = " %20.6f f177
* f178 = rb_2019; expected 1588602.0
quietly summarize value if role == "rb2019"
scalar f178 = r(sum)
display "rb_2019 = " %20.6f f178
* f179 = hy_2019; expected 135249595.41666666
quietly summarize value if role == "hy2019"
scalar f179 = r(mean)
display "hy_2019 = " %20.6f f179
* f180 = pcshare_2019; expected 5.326649575405846
scalar f180 = f177/f179*100
display "pcshare_2019 = " %20.6f f180
* f181 = pc_2020; expected 8343274.0
quietly summarize value if role == "pc2020"
scalar f181 = r(sum)
display "pc_2020 = " %20.6f f181
* f182 = rb_2020; expected 1591991.0
quietly summarize value if role == "rb2020"
scalar f182 = r(sum)
display "rb_2020 = " %20.6f f182
* f183 = hy_2020; expected 136681866.33333334
quietly summarize value if role == "hy2020"
scalar f183 = r(mean)
display "hy_2020 = " %20.6f f183
* f184 = pcshare_2020; expected 6.104155747809891
scalar f184 = f181/f183*100
display "pcshare_2020 = " %20.6f f184
* f185 = pc_2021; expected 10752603.0
quietly summarize value if role == "pc2021"
scalar f185 = r(sum)
display "pc_2021 = " %20.6f f185
* f186 = rb_2021; expected 1537096.0
quietly summarize value if role == "rb2021"
scalar f186 = r(sum)
display "rb_2021 = " %20.6f f186
* f187 = hy_2021; expected 138308655.58333334
quietly summarize value if role == "hy2021"
scalar f187 = r(mean)
display "hy_2021 = " %20.6f f187
* f188 = pcshare_2021; expected 7.774352917140007
scalar f188 = f185/f187*100
display "pcshare_2021 = " %20.6f f188
* f189 = pc_2022; expected 11647774.0
quietly summarize value if role == "pc2022"
scalar f189 = r(sum)
display "pc_2022 = " %20.6f f189
* f190 = rb_2022; expected 1494891.0
quietly summarize value if role == "rb2022"
scalar f190 = r(sum)
display "rb_2022 = " %20.6f f190
* f191 = hy_2022; expected 139854079.91666666
quietly summarize value if role == "hy2022"
scalar f191 = r(mean)
display "hy_2022 = " %20.6f f191
* f192 = pcshare_2022; expected 8.328519273045472
scalar f192 = f189/f191*100
display "pcshare_2022 = " %20.6f f192
* f193 = pc_2023; expected 13931255.0
quietly summarize value if role == "pc2023"
scalar f193 = r(sum)
display "pc_2023 = " %20.6f f193
* f194 = rb_2023; expected 1612588.0
quietly summarize value if role == "rb2023"
scalar f194 = r(sum)
display "rb_2023 = " %20.6f f194
* f195 = hy_2023; expected 141282618.08333334
quietly summarize value if role == "hy2023"
scalar f195 = r(mean)
display "hy_2023 = " %20.6f f195
* f196 = pcshare_2023; expected 9.860558353882476
scalar f196 = f193/f195*100
display "pcshare_2023 = " %20.6f f196
* f197 = pc_2024; expected 13751430.0
quietly summarize value if role == "pc2024"
scalar f197 = r(sum)
display "pc_2024 = " %20.6f f197
* f198 = rb_2024; expected 2005006.0
quietly summarize value if role == "rb2024"
scalar f198 = r(sum)
display "rb_2024 = " %20.6f f198
* f199 = hy_2024; expected 143144073.08333334
quietly summarize value if role == "hy2024"
scalar f199 = r(mean)
display "hy_2024 = " %20.6f f199
* f200 = pcshare_2024; expected 9.606705820082688
scalar f200 = f197/f199*100
display "pcshare_2024 = " %20.6f f200
* f201 = pc_2025; expected 16366868.0
quietly summarize value if role == "pc2025"
scalar f201 = r(sum)
display "pc_2025 = " %20.6f f201
* f202 = rb_2025; expected 1975844.0
quietly summarize value if role == "rb2025"
scalar f202 = r(sum)
display "rb_2025 = " %20.6f f202
* f203 = hy_2025; expected 144800862.0
quietly summarize value if role == "hy2025"
scalar f203 = r(mean)
display "hy_2025 = " %20.6f f203
* f204 = pcshare_2025; expected 11.303018348053758
scalar f204 = f201/f203*100
display "pcshare_2025 = " %20.6f f204
* f205 = pcen_AK; expected 411.0
quietly summarize value if role == "pcs_AK"
scalar f205 = r(sum)
display "pcen_AK = " %20.6f f205
* f206 = pcsh_AK; expected 0.1363308050953224
scalar f206 = f205/f9*100
display "pcsh_AK = " %20.6f f206
* f207 = pcen_AL; expected 6041.0
quietly summarize value if role == "pcs_AL"
scalar f207 = r(sum)
display "pcen_AL = " %20.6f f207
* f208 = pcsh_AL; expected 0.24932119542792833
scalar f208 = f207/f12*100
display "pcsh_AL = " %20.6f f208
* f209 = pcen_AR; expected 116534.0
quietly summarize value if role == "pcs_AR"
scalar f209 = r(sum)
display "pcen_AR = " %20.6f f209
* f210 = pcsh_AR; expected 7.815675851169682
scalar f210 = f209/f15*100
display "pcsh_AR = " %20.6f f210
* f211 = pcen_AZ; expected 1208178.0
quietly summarize value if role == "pcs_AZ"
scalar f211 = r(sum)
display "pcen_AZ = " %20.6f f211
* f212 = pcsh_AZ; expected 37.71337360963154
scalar f212 = f211/f18*100
display "pcsh_AZ = " %20.6f f212
* f213 = pcen_CA; expected 7000136.0
quietly summarize value if role == "pcs_CA"
scalar f213 = r(sum)
display "pcen_CA = " %20.6f f213
* f214 = pcsh_CA; expected 48.7081718872424
scalar f214 = f213/f21*100
display "pcsh_CA = " %20.6f f214
* f215 = pcen_CO; expected 1514483.0
quietly summarize value if role == "pcs_CO"
scalar f215 = r(sum)
display "pcen_CO = " %20.6f f215
* f216 = pcsh_CO; expected 58.21671493875484
scalar f216 = f215/f24*100
display "pcsh_CO = " %20.6f f216
* f217 = pcen_CT; expected 71671.0
quietly summarize value if role == "pcs_CT"
scalar f217 = r(sum)
display "pcen_CT = " %20.6f f217
* f218 = pcsh_CT; expected 4.531767614468953
scalar f218 = f217/f27*100
display "pcsh_CT = " %20.6f f218
* f219 = pcen_DE; expected 6.0
quietly summarize value if role == "pcs_DE"
scalar f219 = r(sum)
display "pcen_DE = " %20.6f f219
* f220 = pcsh_DE; expected 0.0012453278585030812
scalar f220 = f219/f33*100
display "pcsh_DE = " %20.6f f220
* f221 = pcen_FL; expected 9562.0
quietly summarize value if role == "pcs_FL"
scalar f221 = r(sum)
display "pcen_FL = " %20.6f f221
* f222 = pcsh_FL; expected 0.08950695679763541
scalar f222 = f221/f36*100
display "pcsh_FL = " %20.6f f222
* f223 = pcen_GA; expected 81864.0
quietly summarize value if role == "pcs_GA"
scalar f223 = r(sum)
display "pcen_GA = " %20.6f f223
* f224 = pcsh_GA; expected 1.6809077649329283
scalar f224 = f223/f39*100
display "pcsh_GA = " %20.6f f224
* f225 = pcen_HI; expected 19155.0
quietly summarize value if role == "pcs_HI"
scalar f225 = r(sum)
display "pcen_HI = " %20.6f f225
* f226 = pcsh_HI; expected 4.267392837589742
scalar f226 = f225/f42*100
display "pcsh_HI = " %20.6f f226
* f227 = pcen_IA; expected 80121.0
quietly summarize value if role == "pcs_IA"
scalar f227 = r(sum)
display "pcen_IA = " %20.6f f227
* f228 = pcsh_IA; expected 5.485533614734622
scalar f228 = f227/f45*100
display "pcsh_IA = " %20.6f f228
* f229 = pcen_ID; expected 10514.0
quietly summarize value if role == "pcs_ID"
scalar f229 = r(sum)
display "pcen_ID = " %20.6f f229
* f230 = pcsh_ID; expected 1.1843495539633395
scalar f230 = f229/f48*100
display "pcsh_ID = " %20.6f f230
* f231 = pcen_IL; expected 551146.0
quietly summarize value if role == "pcs_IL"
scalar f231 = r(sum)
display "pcen_IL = " %20.6f f231
* f232 = pcsh_IL; expected 10.162778192859669
scalar f232 = f231/f51*100
display "pcsh_IL = " %20.6f f232
* f233 = pcen_IN; expected 120065.0
quietly summarize value if role == "pcs_IN"
scalar f233 = r(sum)
display "pcen_IN = " %20.6f f233
* f234 = pcsh_IN; expected 3.8930717654293345
scalar f234 = f233/f54*100
display "pcsh_IN = " %20.6f f234
* f235 = pcen_KS; expected 9273.0
quietly summarize value if role == "pcs_KS"
scalar f235 = r(sum)
display "pcen_KS = " %20.6f f235
* f236 = pcsh_KS; expected 0.6989125138352345
scalar f236 = f235/f57*100
display "pcsh_KS = " %20.6f f236
* f237 = pcen_KY; expected 6311.0
quietly summarize value if role == "pcs_KY"
scalar f237 = r(sum)
display "pcen_KY = " %20.6f f237
* f238 = pcsh_KY; expected 0.30211605705434535
scalar f238 = f237/f60*100
display "pcsh_KY = " %20.6f f238
* f239 = pcen_LA; expected 210727.0
quietly summarize value if role == "pcs_LA"
scalar f239 = r(sum)
display "pcen_LA = " %20.6f f239
* f240 = pcsh_LA; expected 9.770758549796257
scalar f240 = f239/f63*100
display "pcsh_LA = " %20.6f f240
* f241 = pcen_MA; expected 972.0
quietly summarize value if role == "pcs_MA"
scalar f241 = r(sum)
display "pcen_MA = " %20.6f f241
* f242 = pcsh_MA; expected 0.0332969466751283
scalar f242 = f241/f66*100
display "pcsh_MA = " %20.6f f242
* f243 = pcen_MD; expected 4100.0
quietly summarize value if role == "pcs_MD"
scalar f243 = r(sum)
display "pcen_MD = " %20.6f f243
* f244 = pcsh_MD; expected 0.16591005611199494
scalar f244 = f243/f69*100
display "pcsh_MD = " %20.6f f244
* f245 = pcen_ME; expected 9990.0
quietly summarize value if role == "pcs_ME"
scalar f245 = r(sum)
display "pcen_ME = " %20.6f f245
* f246 = pcsh_ME; expected 1.3333686288214504
scalar f246 = f245/f72*100
display "pcsh_ME = " %20.6f f246
* f247 = pcen_MI; expected 1771615.0
quietly summarize value if role == "pcs_MI"
scalar f247 = r(sum)
display "pcen_MI = " %20.6f f247
* f248 = pcsh_MI; expected 39.03457519476498
scalar f248 = f247/f75*100
display "pcsh_MI = " %20.6f f248
* f249 = pcen_MN; expected 76649.0
quietly summarize value if role == "pcs_MN"
scalar f249 = r(sum)
display "pcen_MN = " %20.6f f249
* f250 = pcsh_MN; expected 2.9417580908757968
scalar f250 = f249/f78*100
display "pcsh_MN = " %20.6f f250
* f251 = pcen_MO; expected 1568476.0
quietly summarize value if role == "pcs_MO"
scalar f251 = r(sum)
display "pcen_MO = " %20.6f f251
* f252 = pcsh_MO; expected 53.10557833796465
scalar f252 = f251/f81*100
display "pcsh_MO = " %20.6f f252
* f253 = pcen_MS; expected 29076.0
quietly summarize value if role == "pcs_MS"
scalar f253 = r(sum)
display "pcen_MS = " %20.6f f253
* f254 = pcsh_MS; expected 2.157054503350182
scalar f254 = f253/f84*100
display "pcsh_MS = " %20.6f f254
* f255 = pcen_MT; expected 79200.0
quietly summarize value if role == "pcs_MT"
scalar f255 = r(sum)
display "pcen_MT = " %20.6f f255
* f256 = pcsh_MT; expected 13.995339599035878
scalar f256 = f255/f87*100
display "pcsh_MT = " %20.6f f256
* f257 = pcen_NC; expected 250197.0
quietly summarize value if role == "pcs_NC"
scalar f257 = r(sum)
display "pcen_NC = " %20.6f f257
* f258 = pcsh_NC; expected 4.846063568029394
scalar f258 = f257/f90*100
display "pcsh_NC = " %20.6f f258
* f259 = pcen_ND; expected 34948.0
quietly summarize value if role == "pcs_ND"
scalar f259 = r(sum)
display "pcen_ND = " %20.6f f259
* f260 = pcsh_ND; expected 8.733499322354957
scalar f260 = f259/f93*100
display "pcsh_ND = " %20.6f f260
* f261 = pcen_NE; expected 389.0
quietly summarize value if role == "pcs_NE"
scalar f261 = r(sum)
display "pcen_NE = " %20.6f f261
* f262 = pcsh_NE; expected 0.04247867239406813
scalar f262 = f261/f96*100
display "pcsh_NE = " %20.6f f262
* f263 = pcen_NH; expected 819.0
quietly summarize value if role == "pcs_NH"
scalar f263 = r(sum)
display "pcen_NH = " %20.6f f263
* f264 = pcsh_NH; expected 0.12444839968956277
scalar f264 = f263/f99*100
display "pcsh_NH = " %20.6f f264
* f265 = pcen_NJ; expected 14385.0
quietly summarize value if role == "pcs_NJ"
scalar f265 = r(sum)
display "pcen_NJ = " %20.6f f265
* f266 = pcsh_NJ; expected 0.38026258737563895
scalar f266 = f265/f102*100
display "pcsh_NJ = " %20.6f f266
* f267 = pcen_NM; expected 10122.0
quietly summarize value if role == "pcs_NM"
scalar f267 = r(sum)
display "pcen_NM = " %20.6f f267
* f268 = pcsh_NM; expected 1.0696325845887629
scalar f268 = f267/f105*100
display "pcsh_NM = " %20.6f f268
* f269 = pcen_NV; expected 21696.0
quietly summarize value if role == "pcs_NV"
scalar f269 = r(sum)
display "pcen_NV = " %20.6f f269
* f270 = pcsh_NV; expected 1.6244650100973745
scalar f270 = f269/f108*100
display "pcsh_NV = " %20.6f f270
* f271 = pcen_NY; expected 131473.0
quietly summarize value if role == "pcs_NY"
scalar f271 = r(sum)
display "pcen_NY = " %20.6f f271
* f272 = pcsh_NY; expected 1.761733396046651
scalar f272 = f271/f111*100
display "pcsh_NY = " %20.6f f272
* f273 = pcen_OH; expected 36905.0
quietly summarize value if role == "pcs_OH"
scalar f273 = r(sum)
display "pcen_OH = " %20.6f f273
* f274 = pcsh_OH; expected 0.7166192542483267
scalar f274 = f273/f114*100
display "pcsh_OH = " %20.6f f274
* f275 = pcen_OK; expected 627903.0
quietly summarize value if role == "pcs_OK"
scalar f275 = r(sum)
display "pcen_OK = " %20.6f f275
* f276 = pcsh_OK; expected 33.09175896694195
scalar f276 = f275/f117*100
display "pcsh_OK = " %20.6f f276
* f277 = pcen_OR; expected 26497.0
quietly summarize value if role == "pcs_OR"
scalar f277 = r(sum)
display "pcen_OR = " %20.6f f277
* f278 = pcsh_OR; expected 1.402485211699339
scalar f278 = f277/f120*100
display "pcsh_OR = " %20.6f f278
* f279 = pcen_PA; expected 8529.0
quietly summarize value if role == "pcs_PA"
scalar f279 = r(sum)
display "pcen_PA = " %20.6f f279
* f280 = pcsh_PA; expected 0.15323419553394813
scalar f280 = f279/f123*100
display "pcsh_PA = " %20.6f f280
* f281 = pcen_RI; expected 34.0
quietly summarize value if role == "pcs_RI"
scalar f281 = r(sum)
display "pcen_RI = " %20.6f f281
* f282 = pcsh_RI; expected 0.007313715367406642
scalar f282 = f281/f126*100
display "pcsh_RI = " %20.6f f282
* f283 = pcen_SC; expected 201275.0
quietly summarize value if role == "pcs_SC"
scalar f283 = r(sum)
display "pcen_SC = " %20.6f f283
* f284 = pcsh_SC; expected 7.655108413297887
scalar f284 = f283/f129*100
display "pcsh_SC = " %20.6f f284
* f285 = pcen_SD; expected 11982.0
quietly summarize value if role == "pcs_SD"
scalar f285 = r(sum)
display "pcen_SD = " %20.6f f285
* f286 = pcsh_SD; expected 2.686456733517931
scalar f286 = f285/f132*100
display "pcsh_SD = " %20.6f f286
* f287 = pcen_TN; expected 10152.0
quietly summarize value if role == "pcs_TN"
scalar f287 = r(sum)
display "pcen_TN = " %20.6f f287
* f288 = pcsh_TN; expected 0.31730080118035564
scalar f288 = f287/f135*100
display "pcsh_TN = " %20.6f f288
* f289 = pcen_TX; expected 341818.0
quietly summarize value if role == "pcs_TX"
scalar f289 = r(sum)
display "pcen_TX = " %20.6f f289
* f290 = pcsh_TX; expected 2.6716740939759163
scalar f290 = f289/f138*100
display "pcsh_TX = " %20.6f f290
* f291 = pcen_UT; expected 5292.0
quietly summarize value if role == "pcs_UT"
scalar f291 = r(sum)
display "pcen_UT = " %20.6f f291
* f292 = pcsh_UT; expected 0.40535885116154163
scalar f292 = f291/f141*100
display "pcsh_UT = " %20.6f f292
* f293 = pcen_VA; expected 21894.0
quietly summarize value if role == "pcs_VA"
scalar f293 = r(sum)
display "pcen_VA = " %20.6f f293
* f294 = pcsh_VA; expected 0.5942192675611078
scalar f294 = f293/f144*100
display "pcsh_VA = " %20.6f f294
* f295 = pcen_VT; expected 9282.0
quietly summarize value if role == "pcs_VT"
scalar f295 = r(sum)
display "pcen_VT = " %20.6f f295
* f296 = pcsh_VT; expected 2.956481716683243
scalar f296 = f295/f147*100
display "pcsh_VT = " %20.6f f296
* f297 = pcen_WA; expected 344.0
quietly summarize value if role == "pcs_WA"
scalar f297 = r(sum)
display "pcen_WA = " %20.6f f297
* f298 = pcsh_WA; expected 0.010094724364504943
scalar f298 = f297/f150*100
display "pcsh_WA = " %20.6f f298
* f299 = pcen_WI; expected 41213.0
quietly summarize value if role == "pcs_WI"
scalar f299 = r(sum)
display "pcen_WI = " %20.6f f299
* f300 = pcsh_WI; expected 1.4372102783568348
scalar f300 = f299/f153*100
display "pcsh_WI = " %20.6f f300
* f301 = pcen_WV; expected 2670.0
quietly summarize value if role == "pcs_WV"
scalar f301 = r(sum)
display "pcen_WV = " %20.6f f301
* f302 = pcsh_WV; expected 0.30802361129804456
scalar f302 = f301/f156*100
display "pcsh_WV = " %20.6f f302
* f303 = pcen_WY; expected 773.0
quietly summarize value if role == "pcs_WY"
scalar f303 = r(sum)
display "pcen_WY = " %20.6f f303
* f304 = pcsh_WY; expected 0.2642137362659273
scalar f304 = f303/f159*100
display "pcsh_WY = " %20.6f f304
