* Reprint the figures of question q359 of chain 920 from q359.csv (Stata; not run here).
* In which state does each person buy the most gasoline in a year, and the least?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q359.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gal_AK; expected 274895746.0
quietly summarize value if role == "g_AK"
scalar f1 = r(sum)
display "gal_AK = " %20.6f f1
* f2 = pop_AK; expected 737270.0
quietly summarize value if role == "p_AK"
scalar f2 = r(sum)
display "pop_AK = " %20.6f f2
* f3 = gal_person_AK; expected 372.85627517734343
scalar f3 = f1/f2
display "gal_person_AK = " %20.6f f3
* f4 = gal_AL; expected 3486123917.0
quietly summarize value if role == "g_AL"
scalar f4 = r(sum)
display "gal_AL = " %20.6f f4
* f5 = pop_AL; expected 5193088.0
quietly summarize value if role == "p_AL"
scalar f5 = r(sum)
display "pop_AL = " %20.6f f5
* f6 = gal_person_AL; expected 671.3007592014617
scalar f6 = f4/f5
display "gal_person_AL = " %20.6f f6
* f7 = gal_AR; expected 1545681906.0
quietly summarize value if role == "g_AR"
scalar f7 = r(sum)
display "gal_AR = " %20.6f f7
* f8 = pop_AR; expected 3114791.0
quietly summarize value if role == "p_AR"
scalar f8 = r(sum)
display "pop_AR = " %20.6f f8
* f9 = gal_person_AR; expected 496.23936437468836
scalar f9 = f7/f8
display "gal_person_AR = " %20.6f f9
* f10 = gal_AZ; expected 3036173524.0
quietly summarize value if role == "g_AZ"
scalar f10 = r(sum)
display "gal_AZ = " %20.6f f10
* f11 = pop_AZ; expected 7623818.0
quietly summarize value if role == "p_AZ"
scalar f11 = r(sum)
display "pop_AZ = " %20.6f f11
* f12 = gal_person_AZ; expected 398.24842670693346
scalar f12 = f10/f11
display "gal_person_AZ = " %20.6f f12
* f13 = gal_CA; expected 13183744712.0
quietly summarize value if role == "g_CA"
scalar f13 = r(sum)
display "gal_CA = " %20.6f f13
* f14 = pop_CA; expected 39355309.0
quietly summarize value if role == "p_CA"
scalar f14 = r(sum)
display "pop_CA = " %20.6f f14
* f15 = gal_person_CA; expected 334.9927886984701
scalar f15 = f13/f14
display "gal_person_CA = " %20.6f f15
* f16 = gal_CO; expected 2349684982.0
quietly summarize value if role == "g_CO"
scalar f16 = r(sum)
display "gal_CO = " %20.6f f16
* f17 = pop_CO; expected 6012561.0
quietly summarize value if role == "p_CO"
scalar f17 = r(sum)
display "pop_CO = " %20.6f f17
* f18 = gal_person_CO; expected 390.79603217331186
scalar f18 = f16/f17
display "gal_person_CO = " %20.6f f18
* f19 = gal_CT; expected 1581628574.0
quietly summarize value if role == "g_CT"
scalar f19 = r(sum)
display "gal_CT = " %20.6f f19
* f20 = pop_CT; expected 3688496.0
quietly summarize value if role == "p_CT"
scalar f20 = r(sum)
display "pop_CT = " %20.6f f20
* f21 = gal_person_CT; expected 428.8004037417961
scalar f21 = f19/f20
display "gal_person_CT = " %20.6f f21
* f22 = gal_DC; expected 102487511.0
quietly summarize value if role == "g_DC"
scalar f22 = r(sum)
display "gal_DC = " %20.6f f22
* f23 = pop_DC; expected 693645.0
quietly summarize value if role == "p_DC"
scalar f23 = r(sum)
display "pop_DC = " %20.6f f23
* f24 = gal_person_DC; expected 147.7521080668065
scalar f24 = f22/f23
display "gal_person_DC = " %20.6f f24
* f25 = gal_DE; expected 493784197.0
quietly summarize value if role == "g_DE"
scalar f25 = r(sum)
display "gal_DE = " %20.6f f25
* f26 = pop_DE; expected 1059952.0
quietly summarize value if role == "p_DE"
scalar f26 = r(sum)
display "pop_DE = " %20.6f f26
* f27 = gal_person_DE; expected 465.8552434449862
scalar f27 = f25/f26
display "gal_person_DE = " %20.6f f27
* f28 = gal_FL; expected 9627686915.0
quietly summarize value if role == "g_FL"
scalar f28 = r(sum)
display "gal_FL = " %20.6f f28
* f29 = pop_FL; expected 23462518.0
quietly summarize value if role == "p_FL"
scalar f29 = r(sum)
display "pop_FL = " %20.6f f29
* f30 = gal_person_FL; expected 410.34329371638626
scalar f30 = f28/f29
display "gal_person_FL = " %20.6f f30
* f31 = gal_GA; expected 5243239268.0
quietly summarize value if role == "g_GA"
scalar f31 = r(sum)
display "gal_GA = " %20.6f f31
* f32 = pop_GA; expected 11302748.0
quietly summarize value if role == "p_GA"
scalar f32 = r(sum)
display "pop_GA = " %20.6f f32
* f33 = gal_person_GA; expected 463.8906634032715
scalar f33 = f31/f32
display "gal_person_GA = " %20.6f f33
* f34 = gal_HI; expected 434866495.0
quietly summarize value if role == "g_HI"
scalar f34 = r(sum)
display "gal_HI = " %20.6f f34
* f35 = pop_HI; expected 1432820.0
quietly summarize value if role == "p_HI"
scalar f35 = r(sum)
display "pop_HI = " %20.6f f35
* f36 = gal_person_HI; expected 303.5039258245977
scalar f36 = f34/f35
display "gal_person_HI = " %20.6f f36
* f37 = gal_IA; expected 1668796024.0
quietly summarize value if role == "g_IA"
scalar f37 = r(sum)
display "gal_IA = " %20.6f f37
* f38 = pop_IA; expected 3238387.0
quietly summarize value if role == "p_IA"
scalar f38 = r(sum)
display "pop_IA = " %20.6f f38
* f39 = gal_person_IA; expected 515.3170464184793
scalar f39 = f37/f38
display "gal_person_IA = " %20.6f f39
* f40 = gal_ID; expected 841687401.0
quietly summarize value if role == "g_ID"
scalar f40 = r(sum)
display "gal_ID = " %20.6f f40
* f41 = pop_ID; expected 2029733.0
quietly summarize value if role == "p_ID"
scalar f41 = r(sum)
display "pop_ID = " %20.6f f41
* f42 = gal_person_ID; expected 414.67887697544455
scalar f42 = f40/f41
display "gal_person_ID = " %20.6f f42
* f43 = gal_IL; expected 4304696891.0
quietly summarize value if role == "g_IL"
scalar f43 = r(sum)
display "gal_IL = " %20.6f f43
* f44 = pop_IL; expected 12719141.0
quietly summarize value if role == "p_IL"
scalar f44 = r(sum)
display "pop_IL = " %20.6f f44
* f45 = gal_person_IL; expected 338.4424224088718
scalar f45 = f43/f44
display "gal_person_IL = " %20.6f f45
* f46 = gal_IN; expected 3144598167.0
quietly summarize value if role == "g_IN"
scalar f46 = r(sum)
display "gal_IN = " %20.6f f46
* f47 = pop_IN; expected 6973333.0
quietly summarize value if role == "p_IN"
scalar f47 = r(sum)
display "pop_IN = " %20.6f f47
* f48 = gal_person_IN; expected 450.9462214123433
scalar f48 = f46/f47
display "gal_person_IN = " %20.6f f48
* f49 = gal_KS; expected 1347215981.0
quietly summarize value if role == "g_KS"
scalar f49 = r(sum)
display "gal_KS = " %20.6f f49
* f50 = pop_KS; expected 2977220.0
quietly summarize value if role == "p_KS"
scalar f50 = r(sum)
display "pop_KS = " %20.6f f50
* f51 = gal_person_KS; expected 452.50803803548274
scalar f51 = f49/f50
display "gal_person_KS = " %20.6f f51
* f52 = gal_KY; expected 2226552642.0
quietly summarize value if role == "g_KY"
scalar f52 = r(sum)
display "gal_KY = " %20.6f f52
* f53 = pop_KY; expected 4606864.0
quietly summarize value if role == "p_KY"
scalar f53 = r(sum)
display "pop_KY = " %20.6f f53
* f54 = gal_person_KY; expected 483.31199748896427
scalar f54 = f52/f53
display "gal_person_KY = " %20.6f f54
* f55 = gal_LA; expected 2215616375.0
quietly summarize value if role == "g_LA"
scalar f55 = r(sum)
display "gal_LA = " %20.6f f55
* f56 = pop_LA; expected 4618189.0
quietly summarize value if role == "p_LA"
scalar f56 = r(sum)
display "pop_LA = " %20.6f f56
* f57 = gal_person_LA; expected 479.75870519807654
scalar f57 = f55/f56
display "gal_person_LA = " %20.6f f57
* f58 = gal_MA; expected 2583905906.0
quietly summarize value if role == "g_MA"
scalar f58 = r(sum)
display "gal_MA = " %20.6f f58
* f59 = pop_MA; expected 7154084.0
quietly summarize value if role == "p_MA"
scalar f59 = r(sum)
display "pop_MA = " %20.6f f59
* f60 = gal_person_MA; expected 361.17913991504713
scalar f60 = f58/f59
display "gal_person_MA = " %20.6f f60
* f61 = gal_MD; expected 2398767119.0
quietly summarize value if role == "g_MD"
scalar f61 = r(sum)
display "gal_MD = " %20.6f f61
* f62 = pop_MD; expected 6265347.0
quietly summarize value if role == "p_MD"
scalar f62 = r(sum)
display "pop_MD = " %20.6f f62
* f63 = gal_person_MD; expected 382.86261223839637
scalar f63 = f61/f62
display "gal_person_MD = " %20.6f f63
* f64 = gal_ME; expected 682800919.0
quietly summarize value if role == "g_ME"
scalar f64 = r(sum)
display "gal_ME = " %20.6f f64
* f65 = pop_ME; expected 1414874.0
quietly summarize value if role == "p_ME"
scalar f65 = r(sum)
display "pop_ME = " %20.6f f65
* f66 = gal_person_ME; expected 482.58779156306497
scalar f66 = f64/f65
display "gal_person_ME = " %20.6f f66
* f67 = gal_MI; expected 4490788485.0
quietly summarize value if role == "g_MI"
scalar f67 = r(sum)
display "gal_MI = " %20.6f f67
* f68 = pop_MI; expected 10127884.0
quietly summarize value if role == "p_MI"
scalar f68 = r(sum)
display "pop_MI = " %20.6f f68
* f69 = gal_person_MI; expected 443.4083649654755
scalar f69 = f67/f68
display "gal_person_MI = " %20.6f f69
* f70 = gal_MN; expected 2567043518.0
quietly summarize value if role == "g_MN"
scalar f70 = r(sum)
display "gal_MN = " %20.6f f70
* f71 = pop_MN; expected 5830405.0
quietly summarize value if role == "p_MN"
scalar f71 = r(sum)
display "pop_MN = " %20.6f f71
* f72 = gal_person_MN; expected 440.2856264702023
scalar f72 = f70/f71
display "gal_person_MN = " %20.6f f72
* f73 = gal_MO; expected 3426249994.0
quietly summarize value if role == "g_MO"
scalar f73 = r(sum)
display "gal_MO = " %20.6f f73
* f74 = pop_MO; expected 6270541.0
quietly summarize value if role == "p_MO"
scalar f74 = r(sum)
display "pop_MO = " %20.6f f74
* f75 = gal_person_MO; expected 546.4042088234492
scalar f75 = f73/f74
display "gal_person_MO = " %20.6f f75
* f76 = gal_MS; expected 1709624336.0
quietly summarize value if role == "g_MS"
scalar f76 = r(sum)
display "gal_MS = " %20.6f f76
* f77 = pop_MS; expected 2954160.0
quietly summarize value if role == "p_MS"
scalar f77 = r(sum)
display "pop_MS = " %20.6f f77
* f78 = gal_person_MS; expected 578.7175833401035
scalar f78 = f76/f77
display "gal_person_MS = " %20.6f f78
* f79 = gal_MT; expected 575486518.0
quietly summarize value if role == "g_MT"
scalar f79 = r(sum)
display "gal_MT = " %20.6f f79
* f80 = pop_MT; expected 1144694.0
quietly summarize value if role == "p_MT"
scalar f80 = r(sum)
display "pop_MT = " %20.6f f80
* f81 = gal_person_MT; expected 502.7426700934922
scalar f81 = f79/f80
display "gal_person_MT = " %20.6f f81
* f82 = gal_NC; expected 5388746690.0
quietly summarize value if role == "g_NC"
scalar f82 = r(sum)
display "gal_NC = " %20.6f f82
* f83 = pop_NC; expected 11197968.0
quietly summarize value if role == "p_NC"
scalar f83 = r(sum)
display "pop_NC = " %20.6f f83
* f84 = gal_person_NC; expected 481.22540535925805
scalar f84 = f82/f83
display "gal_person_NC = " %20.6f f84
* f85 = gal_ND; expected 441002696.0
quietly summarize value if role == "g_ND"
scalar f85 = r(sum)
display "gal_ND = " %20.6f f85
* f86 = pop_ND; expected 799358.0
quietly summarize value if role == "p_ND"
scalar f86 = r(sum)
display "pop_ND = " %20.6f f86
* f87 = gal_person_ND; expected 551.6961061251654
scalar f87 = f85/f86
display "gal_person_ND = " %20.6f f87
* f88 = gal_NE; expected 933504606.0
quietly summarize value if role == "g_NE"
scalar f88 = r(sum)
display "gal_NE = " %20.6f f88
* f89 = pop_NE; expected 2018006.0
quietly summarize value if role == "p_NE"
scalar f89 = r(sum)
display "pop_NE = " %20.6f f89
* f90 = gal_person_NE; expected 462.58762659774055
scalar f90 = f88/f89
display "gal_person_NE = " %20.6f f90
* f91 = gal_NH; expected 717611800.0
quietly summarize value if role == "g_NH"
scalar f91 = r(sum)
display "gal_NH = " %20.6f f91
* f92 = pop_NH; expected 1415342.0
quietly summarize value if role == "p_NH"
scalar f92 = r(sum)
display "pop_NH = " %20.6f f92
* f93 = gal_person_NH; expected 507.0236027758662
scalar f93 = f91/f92
display "gal_person_NH = " %20.6f f93
* f94 = gal_NJ; expected 3873488654.0
quietly summarize value if role == "g_NJ"
scalar f94 = r(sum)
display "gal_NJ = " %20.6f f94
* f95 = pop_NJ; expected 9548215.0
quietly summarize value if role == "p_NJ"
scalar f95 = r(sum)
display "pop_NJ = " %20.6f f95
* f96 = gal_person_NJ; expected 405.6767316194702
scalar f96 = f94/f95
display "gal_person_NJ = " %20.6f f96
* f97 = gal_NM; expected 983026806.0
quietly summarize value if role == "g_NM"
scalar f97 = r(sum)
display "gal_NM = " %20.6f f97
* f98 = pop_NM; expected 2125498.0
quietly summarize value if role == "p_NM"
scalar f98 = r(sum)
display "pop_NM = " %20.6f f98
* f99 = gal_person_NM; expected 462.49246341328006
scalar f99 = f97/f98
display "gal_person_NM = " %20.6f f99
* f100 = gal_NV; expected 1199356294.0
quietly summarize value if role == "g_NV"
scalar f100 = r(sum)
display "gal_NV = " %20.6f f100
* f101 = pop_NV; expected 3282188.0
quietly summarize value if role == "p_NV"
scalar f101 = r(sum)
display "pop_NV = " %20.6f f101
* f102 = gal_person_NV; expected 365.4136490658061
scalar f102 = f100/f101
display "gal_person_NV = " %20.6f f102
* f103 = gal_NY; expected 5358330606.0
quietly summarize value if role == "g_NY"
scalar f103 = r(sum)
display "gal_NY = " %20.6f f103
* f104 = pop_NY; expected 20002427.0
quietly summarize value if role == "p_NY"
scalar f104 = r(sum)
display "pop_NY = " %20.6f f104
* f105 = gal_person_NY; expected 267.88402257386065
scalar f105 = f103/f104
display "gal_person_NY = " %20.6f f105
* f106 = gal_OH; expected 4916867549.0
quietly summarize value if role == "g_OH"
scalar f106 = r(sum)
display "gal_OH = " %20.6f f106
* f107 = pop_OH; expected 11900510.0
quietly summarize value if role == "p_OH"
scalar f107 = r(sum)
display "pop_OH = " %20.6f f107
* f108 = gal_person_OH; expected 413.16443992736447
scalar f108 = f106/f107
display "gal_person_OH = " %20.6f f108
* f109 = gal_OK; expected 1984871928.0
quietly summarize value if role == "g_OK"
scalar f109 = r(sum)
display "gal_OK = " %20.6f f109
* f110 = pop_OK; expected 4123288.0
quietly summarize value if role == "p_OK"
scalar f110 = r(sum)
display "pop_OK = " %20.6f f110
* f111 = gal_person_OK; expected 481.38086109920044
scalar f111 = f109/f110
display "gal_person_OK = " %20.6f f111
* f112 = gal_OR; expected 1490198983.0
quietly summarize value if role == "g_OR"
scalar f112 = r(sum)
display "gal_OR = " %20.6f f112
* f113 = pop_OR; expected 4273586.0
quietly summarize value if role == "p_OR"
scalar f113 = r(sum)
display "pop_OR = " %20.6f f113
* f114 = gal_person_OR; expected 348.699893485237
scalar f114 = f112/f113
display "gal_person_OR = " %20.6f f114
* f115 = gal_PA; expected 4575695292.0
quietly summarize value if role == "g_PA"
scalar f115 = r(sum)
display "gal_PA = " %20.6f f115
* f116 = pop_PA; expected 13059432.0
quietly summarize value if role == "p_PA"
scalar f116 = r(sum)
display "pop_PA = " %20.6f f116
* f117 = gal_person_PA; expected 350.37475534923726
scalar f117 = f115/f116
display "gal_person_PA = " %20.6f f117
* f118 = gal_RI; expected 370983579.0
quietly summarize value if role == "g_RI"
scalar f118 = r(sum)
display "gal_RI = " %20.6f f118
* f119 = pop_RI; expected 1114521.0
quietly summarize value if role == "p_RI"
scalar f119 = r(sum)
display "pop_RI = " %20.6f f119
* f120 = gal_person_RI; expected 332.8636957042532
scalar f120 = f118/f119
display "gal_person_RI = " %20.6f f120
* f121 = gal_SC; expected 2876297345.0
quietly summarize value if role == "g_SC"
scalar f121 = r(sum)
display "gal_SC = " %20.6f f121
* f122 = pop_SC; expected 5570274.0
quietly summarize value if role == "p_SC"
scalar f122 = r(sum)
display "pop_SC = " %20.6f f122
* f123 = gal_person_SC; expected 516.3655046412439
scalar f123 = f121/f122
display "gal_person_SC = " %20.6f f123
* f124 = gal_SD; expected 504049892.0
quietly summarize value if role == "g_SD"
scalar f124 = r(sum)
display "gal_SD = " %20.6f f124
* f125 = pop_SD; expected 935094.0
quietly summarize value if role == "p_SD"
scalar f125 = r(sum)
display "pop_SD = " %20.6f f125
* f126 = gal_person_SD; expected 539.0366016678537
scalar f126 = f124/f125
display "gal_person_SD = " %20.6f f126
* f127 = gal_TN; expected 3514608469.0
quietly summarize value if role == "g_TN"
scalar f127 = r(sum)
display "gal_TN = " %20.6f f127
* f128 = pop_TN; expected 7315076.0
quietly summarize value if role == "p_TN"
scalar f128 = r(sum)
display "pop_TN = " %20.6f f128
* f129 = gal_person_TN; expected 480.46096431534
scalar f129 = f127/f128
display "gal_person_TN = " %20.6f f129
* f130 = gal_TX; expected 15121194159.0
quietly summarize value if role == "g_TX"
scalar f130 = r(sum)
display "gal_TX = " %20.6f f130
* f131 = pop_TX; expected 31709821.0
quietly summarize value if role == "p_TX"
scalar f131 = r(sum)
display "pop_TX = " %20.6f f131
* f132 = gal_person_TX; expected 476.8615426432082
scalar f132 = f130/f131
display "gal_person_TX = " %20.6f f132
* f133 = gal_UT; expected 1360733594.0
quietly summarize value if role == "g_UT"
scalar f133 = r(sum)
display "gal_UT = " %20.6f f133
* f134 = pop_UT; expected 3538904.0
quietly summarize value if role == "p_UT"
scalar f134 = r(sum)
display "pop_UT = " %20.6f f134
* f135 = gal_person_UT; expected 384.5070660294826
scalar f135 = f133/f134
display "gal_person_UT = " %20.6f f135
* f136 = gal_VA; expected 3730344191.0
quietly summarize value if role == "g_VA"
scalar f136 = r(sum)
display "gal_VA = " %20.6f f136
* f137 = pop_VA; expected 8880107.0
quietly summarize value if role == "p_VA"
scalar f137 = r(sum)
display "pop_VA = " %20.6f f137
* f138 = gal_person_VA; expected 420.0787435331579
scalar f138 = f136/f137
display "gal_person_VA = " %20.6f f138
* f139 = gal_VT; expected 287141359.0
quietly summarize value if role == "g_VT"
scalar f139 = r(sum)
display "gal_VT = " %20.6f f139
* f140 = pop_VT; expected 644663.0
quietly summarize value if role == "p_VT"
scalar f140 = r(sum)
display "pop_VT = " %20.6f f140
* f141 = gal_person_VT; expected 445.41312127421617
scalar f141 = f139/f140
display "gal_person_VT = " %20.6f f141
* f142 = gal_WA; expected 2166706017.0
quietly summarize value if role == "g_WA"
scalar f142 = r(sum)
display "gal_WA = " %20.6f f142
* f143 = pop_WA; expected 8001020.0
quietly summarize value if role == "p_WA"
scalar f143 = r(sum)
display "pop_WA = " %20.6f f143
* f144 = gal_person_WA; expected 270.8037246501071
scalar f144 = f142/f143
display "gal_person_WA = " %20.6f f144
* f145 = gal_WI; expected 2818428081.0
quietly summarize value if role == "g_WI"
scalar f145 = r(sum)
display "gal_WI = " %20.6f f145
* f146 = pop_WI; expected 5972787.0
quietly summarize value if role == "p_WI"
scalar f146 = r(sum)
display "pop_WI = " %20.6f f146
* f147 = gal_person_WI; expected 471.8782171539015
scalar f147 = f145/f146
display "gal_person_WI = " %20.6f f147
* f148 = gal_WV; expected 824430093.0
quietly summarize value if role == "g_WV"
scalar f148 = r(sum)
display "gal_WV = " %20.6f f148
* f149 = pop_WV; expected 1766147.0
quietly summarize value if role == "p_WV"
scalar f149 = r(sum)
display "pop_WV = " %20.6f f149
* f150 = gal_person_WV; expected 466.79585164768275
scalar f150 = f148/f149
display "gal_person_WV = " %20.6f f150
* f151 = gal_WY; expected 370518251.0
quietly summarize value if role == "g_WY"
scalar f151 = r(sum)
display "gal_WY = " %20.6f f151
* f152 = pop_WY; expected 588753.0
quietly summarize value if role == "p_WY"
scalar f152 = r(sum)
display "pop_WY = " %20.6f f152
* f153 = gal_person_WY; expected 629.3271558701188
scalar f153 = f151/f152
display "gal_person_WY = " %20.6f f153
* f154 = gal_us; expected 141351964957.0
quietly summarize value if role == "g_us"
scalar f154 = r(sum)
display "gal_us = " %20.6f f154
* f155 = pop_us; expected 341784857.0
quietly summarize value if role == "p_us"
scalar f155 = r(sum)
display "pop_us = " %20.6f f155
* f156 = gal_person_us; expected 413.57000482031305
scalar f156 = f154/f155
display "gal_person_us = " %20.6f f156
