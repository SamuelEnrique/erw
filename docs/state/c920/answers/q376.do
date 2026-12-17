* Reprint the figures of question q376 of chain 920 from q376.csv (Stata; not run here).
* How many American homes have a smart meter, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q376.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ami_2013; expected 47321995.0
quietly summarize value if role == "ami2013"
scalar f1 = r(sum)
display "ami_2013 = " %20.6f f1
* f2 = all_2013; expected 121872759.0
quietly summarize value if role == "all2013"
scalar f2 = r(sum)
display "all_2013 = " %20.6f f2
* f3 = share_2013; expected 38.8290175657712
scalar f3 = f1/f2*100
display "share_2013 = " %20.6f f3
* f4 = ami_2019; expected 83539594.0
quietly summarize value if role == "ami2019"
scalar f4 = r(sum)
display "ami_2019 = " %20.6f f4
* f5 = all_2019; expected 137069095.0
quietly summarize value if role == "all2019"
scalar f5 = r(sum)
display "all_2019 = " %20.6f f5
* f6 = share_2019; expected 60.94706760849336
scalar f6 = f4/f5*100
display "share_2019 = " %20.6f f6
* f7 = ami_AK; expected 197206.0
quietly summarize value if role == "ami_AK"
scalar f7 = r(sum)
display "ami_AK = " %20.6f f7
* f8 = all_AK; expected 287026.0
quietly summarize value if role == "all_AK"
scalar f8 = r(sum)
display "all_AK = " %20.6f f8
* f9 = sh_AK; expected 68.70666768864145
scalar f9 = f7/f8*100
display "sh_AK = " %20.6f f9
* f10 = ami_AL; expected 1782479.0
quietly summarize value if role == "ami_AL"
scalar f10 = r(sum)
display "ami_AL = " %20.6f f10
* f11 = all_AL; expected 2249848.0
quietly summarize value if role == "all_AL"
scalar f11 = r(sum)
display "all_AL = " %20.6f f11
* f12 = sh_AL; expected 79.22664108864244
scalar f12 = f10/f11*100
display "sh_AL = " %20.6f f12
* f13 = ami_AR; expected 645497.0
quietly summarize value if role == "ami_AR"
scalar f13 = r(sum)
display "ami_AR = " %20.6f f13
* f14 = all_AR; expected 1429122.0
quietly summarize value if role == "all_AR"
scalar f14 = r(sum)
display "all_AR = " %20.6f f14
* f15 = sh_AR; expected 45.16738249078805
scalar f15 = f13/f14*100
display "sh_AR = " %20.6f f15
* f16 = ami_AZ; expected 2453258.0
quietly summarize value if role == "ami_AZ"
scalar f16 = r(sum)
display "ami_AZ = " %20.6f f16
* f17 = all_AZ; expected 2938084.0
quietly summarize value if role == "all_AZ"
scalar f17 = r(sum)
display "all_AZ = " %20.6f f17
* f18 = sh_AZ; expected 83.4985657319532
scalar f18 = f16/f17*100
display "sh_AZ = " %20.6f f18
* f19 = ami_CA; expected 11615373.0
quietly summarize value if role == "ami_CA"
scalar f19 = r(sum)
display "ami_CA = " %20.6f f19
* f20 = all_CA; expected 13784218.0
quietly summarize value if role == "all_CA"
scalar f20 = r(sum)
display "all_CA = " %20.6f f20
* f21 = sh_CA; expected 84.265737816973
scalar f21 = f19/f20*100
display "sh_CA = " %20.6f f21
* f22 = ami_CO; expected 730278.0
quietly summarize value if role == "ami_CO"
scalar f22 = r(sum)
display "ami_CO = " %20.6f f22
* f23 = all_CO; expected 2519633.0
quietly summarize value if role == "all_CO"
scalar f23 = r(sum)
display "all_CO = " %20.6f f23
* f24 = sh_CO; expected 28.98350672498733
scalar f24 = f22/f23*100
display "sh_CO = " %20.6f f24
* f25 = ami_CT; expected 271418.0
quietly summarize value if role == "ami_CT"
scalar f25 = r(sum)
display "ami_CT = " %20.6f f25
* f26 = all_CT; expected 1533830.0
quietly summarize value if role == "all_CT"
scalar f26 = r(sum)
display "all_CT = " %20.6f f26
* f27 = sh_CT; expected 17.695442128527933
scalar f27 = f25/f26*100
display "sh_CT = " %20.6f f27
* f28 = ami_DC; expected 288218.0
quietly summarize value if role == "ami_DC"
scalar f28 = r(sum)
display "ami_DC = " %20.6f f28
* f29 = all_DC; expected 289415.0
quietly summarize value if role == "all_DC"
scalar f29 = r(sum)
display "all_DC = " %20.6f f29
* f30 = sh_DC; expected 99.58640706252268
scalar f30 = f28/f29*100
display "sh_DC = " %20.6f f30
* f31 = ami_DE; expected 343168.0
quietly summarize value if role == "ami_DE"
scalar f31 = r(sum)
display "ami_DE = " %20.6f f31
* f32 = all_DE; expected 444233.0
quietly summarize value if role == "all_DE"
scalar f32 = r(sum)
display "all_DE = " %20.6f f32
* f33 = sh_DE; expected 77.24955147411382
scalar f33 = f31/f32*100
display "sh_DE = " %20.6f f33
* f34 = ami_FL; expected 7176534.0
quietly summarize value if role == "ami_FL"
scalar f34 = r(sum)
display "ami_FL = " %20.6f f34
* f35 = all_FL; expected 9677371.0
quietly summarize value if role == "all_FL"
scalar f35 = r(sum)
display "all_FL = " %20.6f f35
* f36 = sh_FL; expected 74.15788854224975
scalar f36 = f34/f35*100
display "sh_FL = " %20.6f f36
* f37 = ami_GA; expected 3944074.0
quietly summarize value if role == "ami_GA"
scalar f37 = r(sum)
display "ami_GA = " %20.6f f37
* f38 = all_GA; expected 4421032.0
quietly summarize value if role == "all_GA"
scalar f38 = r(sum)
display "all_GA = " %20.6f f38
* f39 = sh_GA; expected 89.21161393991267
scalar f39 = f37/f38*100
display "sh_GA = " %20.6f f39
* f40 = ami_HI; expected 27676.0
quietly summarize value if role == "ami_HI"
scalar f40 = r(sum)
display "ami_HI = " %20.6f f40
* f41 = all_HI; expected 439019.0
quietly summarize value if role == "all_HI"
scalar f41 = r(sum)
display "all_HI = " %20.6f f41
* f42 = sh_HI; expected 6.3040551775663465
scalar f42 = f40/f41*100
display "sh_HI = " %20.6f f42
* f43 = ami_IA; expected 618055.0
quietly summarize value if role == "ami_IA"
scalar f43 = r(sum)
display "ami_IA = " %20.6f f43
* f44 = all_IA; expected 1403979.0
quietly summarize value if role == "all_IA"
scalar f44 = r(sum)
display "all_IA = " %20.6f f44
* f45 = sh_IA; expected 44.02166983979105
scalar f45 = f43/f44*100
display "sh_IA = " %20.6f f45
* f46 = ami_ID; expected 543246.0
quietly summarize value if role == "ami_ID"
scalar f46 = r(sum)
display "ami_ID = " %20.6f f46
* f47 = all_ID; expected 766074.0
quietly summarize value if role == "all_ID"
scalar f47 = r(sum)
display "all_ID = " %20.6f f47
* f48 = sh_ID; expected 70.91299273960479
scalar f48 = f46/f47*100
display "sh_ID = " %20.6f f48
* f49 = ami_IL; expected 4971193.0
quietly summarize value if role == "ami_IL"
scalar f49 = r(sum)
display "ami_IL = " %20.6f f49
* f50 = all_IL; expected 5355307.0
quietly summarize value if role == "all_IL"
scalar f50 = r(sum)
display "all_IL = " %20.6f f50
* f51 = sh_IL; expected 92.82741400259593
scalar f51 = f49/f50*100
display "sh_IL = " %20.6f f51
* f52 = ami_IN; expected 1587745.0
quietly summarize value if role == "ami_IN"
scalar f52 = r(sum)
display "ami_IN = " %20.6f f52
* f53 = all_IN; expected 2923629.0
quietly summarize value if role == "all_IN"
scalar f53 = r(sum)
display "all_IN = " %20.6f f53
* f54 = sh_IN; expected 54.30733516461904
scalar f54 = f52/f53*100
display "sh_IN = " %20.6f f54
* f55 = ami_KS; expected 1111103.0
quietly summarize value if role == "ami_KS"
scalar f55 = r(sum)
display "ami_KS = " %20.6f f55
* f56 = all_KS; expected 1286223.0
quietly summarize value if role == "all_KS"
scalar f56 = r(sum)
display "all_KS = " %20.6f f56
* f57 = sh_KS; expected 86.38494257994142
scalar f57 = f55/f56*100
display "sh_KS = " %20.6f f57
* f58 = ami_KY; expected 869026.0
quietly summarize value if role == "ami_KY"
scalar f58 = r(sum)
display "ami_KY = " %20.6f f58
* f59 = all_KY; expected 2009073.0
quietly summarize value if role == "all_KY"
scalar f59 = r(sum)
display "all_KY = " %20.6f f59
* f60 = sh_KY; expected 43.25507335970371
scalar f60 = f58/f59*100
display "sh_KY = " %20.6f f60
* f61 = ami_LA; expected 744878.0
quietly summarize value if role == "ami_LA"
scalar f61 = r(sum)
display "ami_LA = " %20.6f f61
* f62 = all_LA; expected 2109989.0
quietly summarize value if role == "all_LA"
scalar f62 = r(sum)
display "all_LA = " %20.6f f62
* f63 = sh_LA; expected 35.302458922771635
scalar f63 = f61/f62*100
display "sh_LA = " %20.6f f63
* f64 = ami_MA; expected 153289.0
quietly summarize value if role == "ami_MA"
scalar f64 = r(sum)
display "ami_MA = " %20.6f f64
* f65 = all_MA; expected 3002152.0
quietly summarize value if role == "all_MA"
scalar f65 = r(sum)
display "all_MA = " %20.6f f65
* f66 = sh_MA; expected 5.10597065038679
scalar f66 = f64/f65*100
display "sh_MA = " %20.6f f66
* f67 = ami_MD; expected 2077050.0
quietly summarize value if role == "ami_MD"
scalar f67 = r(sum)
display "ami_MD = " %20.6f f67
* f68 = all_MD; expected 2386875.0
quietly summarize value if role == "all_MD"
scalar f68 = r(sum)
display "all_MD = " %20.6f f68
* f69 = sh_MD; expected 87.01963864886095
scalar f69 = f67/f68*100
display "sh_MD = " %20.6f f69
* f70 = ami_ME; expected 668929.0
quietly summarize value if role == "ami_ME"
scalar f70 = r(sum)
display "ami_ME = " %20.6f f70
* f71 = all_ME; expected 722349.0
quietly summarize value if role == "all_ME"
scalar f71 = r(sum)
display "all_ME = " %20.6f f71
* f72 = sh_ME; expected 92.60468277799235
scalar f72 = f70/f71*100
display "sh_ME = " %20.6f f72
* f73 = ami_MI; expected 4336436.0
quietly summarize value if role == "ami_MI"
scalar f73 = r(sum)
display "ami_MI = " %20.6f f73
* f74 = all_MI; expected 4764134.0
quietly summarize value if role == "all_MI"
scalar f74 = r(sum)
display "all_MI = " %20.6f f74
* f75 = sh_MI; expected 91.02254470592138
scalar f75 = f73/f74*100
display "sh_MI = " %20.6f f75
* f76 = ami_MN; expected 835209.0
quietly summarize value if role == "ami_MN"
scalar f76 = r(sum)
display "ami_MN = " %20.6f f76
* f77 = all_MN; expected 2577784.0
quietly summarize value if role == "all_MN"
scalar f77 = r(sum)
display "all_MN = " %20.6f f77
* f78 = sh_MN; expected 32.400270930380515
scalar f78 = f76/f77*100
display "sh_MN = " %20.6f f78
* f79 = ami_MO; expected 1164668.0
quietly summarize value if role == "ami_MO"
scalar f79 = r(sum)
display "ami_MO = " %20.6f f79
* f80 = all_MO; expected 2837416.0
quietly summarize value if role == "all_MO"
scalar f80 = r(sum)
display "all_MO = " %20.6f f80
* f81 = sh_MO; expected 41.04678341138557
scalar f81 = f79/f80*100
display "sh_MO = " %20.6f f81
* f82 = ami_MS; expected 654202.0
quietly summarize value if role == "ami_MS"
scalar f82 = r(sum)
display "ami_MS = " %20.6f f82
* f83 = all_MS; expected 1295514.0
quietly summarize value if role == "all_MS"
scalar f83 = r(sum)
display "all_MS = " %20.6f f83
* f84 = sh_MS; expected 50.49748593994353
scalar f84 = f82/f83*100
display "sh_MS = " %20.6f f84
* f85 = ami_MT; expected 131060.0
quietly summarize value if role == "ami_MT"
scalar f85 = r(sum)
display "ami_MT = " %20.6f f85
* f86 = all_MT; expected 516890.0
quietly summarize value if role == "all_MT"
scalar f86 = r(sum)
display "all_MT = " %20.6f f86
* f87 = sh_MT; expected 25.35549149722378
scalar f87 = f85/f86*100
display "sh_MT = " %20.6f f87
* f88 = ami_NC; expected 2843840.0
quietly summarize value if role == "ami_NC"
scalar f88 = r(sum)
display "ami_NC = " %20.6f f88
* f89 = all_NC; expected 4660748.0
quietly summarize value if role == "all_NC"
scalar f89 = r(sum)
display "all_NC = " %20.6f f89
* f90 = sh_NC; expected 61.01681532663855
scalar f90 = f88/f89*100
display "sh_NC = " %20.6f f90
* f91 = ami_ND; expected 109720.0
quietly summarize value if role == "ami_ND"
scalar f91 = r(sum)
display "ami_ND = " %20.6f f91
* f92 = all_ND; expected 417083.0
quietly summarize value if role == "all_ND"
scalar f92 = r(sum)
display "all_ND = " %20.6f f92
* f93 = sh_ND; expected 26.306514530680943
scalar f93 = f91/f92*100
display "sh_ND = " %20.6f f93
* f94 = ami_NE; expected 215892.0
quietly summarize value if role == "ami_NE"
scalar f94 = r(sum)
display "ami_NE = " %20.6f f94
* f95 = all_NE; expected 865542.0
quietly summarize value if role == "all_NE"
scalar f95 = r(sum)
display "all_NE = " %20.6f f95
* f96 = sh_NE; expected 24.94298370269727
scalar f96 = f94/f95*100
display "sh_NE = " %20.6f f96
* f97 = ami_NH; expected 140676.0
quietly summarize value if role == "ami_NH"
scalar f97 = r(sum)
display "ami_NH = " %20.6f f97
* f98 = all_NH; expected 638016.0
quietly summarize value if role == "all_NH"
scalar f98 = r(sum)
display "all_NH = " %20.6f f98
* f99 = sh_NH; expected 22.04897682816732
scalar f99 = f97/f98*100
display "sh_NH = " %20.6f f99
* f100 = ami_NJ; expected 87369.0
quietly summarize value if role == "ami_NJ"
scalar f100 = r(sum)
display "ami_NJ = " %20.6f f100
* f101 = all_NJ; expected 3109693.0
quietly summarize value if role == "all_NJ"
scalar f101 = r(sum)
display "all_NJ = " %20.6f f101
* f102 = sh_NJ; expected 2.8095699479016094
scalar f102 = f100/f101*100
display "sh_NJ = " %20.6f f102
* f103 = ami_NM; expected 108834.0
quietly summarize value if role == "ami_NM"
scalar f103 = r(sum)
display "ami_NM = " %20.6f f103
* f104 = all_NM; expected 921854.0
quietly summarize value if role == "all_NM"
scalar f104 = r(sum)
display "all_NM = " %20.6f f104
* f105 = sh_NM; expected 11.80599097037058
scalar f105 = f103/f104*100
display "sh_NM = " %20.6f f105
* f106 = ami_NV; expected 1176552.0
quietly summarize value if role == "ami_NV"
scalar f106 = r(sum)
display "ami_NV = " %20.6f f106
* f107 = all_NV; expected 1223221.0
quietly summarize value if role == "all_NV"
scalar f107 = r(sum)
display "all_NV = " %20.6f f107
* f108 = sh_NV; expected 96.1847450297207
scalar f108 = f106/f107*100
display "sh_NV = " %20.6f f108
* f109 = ami_NY; expected 564270.0
quietly summarize value if role == "ami_NY"
scalar f109 = r(sum)
display "ami_NY = " %20.6f f109
* f110 = all_NY; expected 7246970.0
quietly summarize value if role == "all_NY"
scalar f110 = r(sum)
display "all_NY = " %20.6f f110
* f111 = sh_NY; expected 7.786288614414024
scalar f111 = f109/f110*100
display "sh_NY = " %20.6f f111
* f112 = ami_OH; expected 1912945.0
quietly summarize value if role == "ami_OH"
scalar f112 = r(sum)
display "ami_OH = " %20.6f f112
* f113 = all_OH; expected 5029346.0
quietly summarize value if role == "all_OH"
scalar f113 = r(sum)
display "all_OH = " %20.6f f113
* f114 = sh_OH; expected 38.0356610978843
scalar f114 = f112/f113*100
display "sh_OH = " %20.6f f114
* f115 = ami_OK; expected 1554176.0
quietly summarize value if role == "ami_OK"
scalar f115 = r(sum)
display "ami_OK = " %20.6f f115
* f116 = all_OK; expected 1796414.0
quietly summarize value if role == "all_OK"
scalar f116 = r(sum)
display "all_OK = " %20.6f f116
* f117 = sh_OK; expected 86.51546915132036
scalar f117 = f115/f116*100
display "sh_OK = " %20.6f f117
* f118 = ami_OR; expected 1594364.0
quietly summarize value if role == "ami_OR"
scalar f118 = r(sum)
display "ami_OR = " %20.6f f118
* f119 = all_OR; expected 1787064.0
quietly summarize value if role == "all_OR"
scalar f119 = r(sum)
display "all_OR = " %20.6f f119
* f120 = sh_OR; expected 89.21695026031524
scalar f120 = f118/f119*100
display "sh_OR = " %20.6f f120
* f121 = ami_PA; expected 5369299.0
quietly summarize value if role == "ami_PA"
scalar f121 = r(sum)
display "ami_PA = " %20.6f f121
* f122 = all_PA; expected 5493944.0
quietly summarize value if role == "all_PA"
scalar f122 = r(sum)
display "all_PA = " %20.6f f122
* f123 = sh_PA; expected 97.73122914976928
scalar f123 = f121/f122*100
display "sh_PA = " %20.6f f123
* f124 = ami_RI; expected 1278.0
quietly summarize value if role == "ami_RI"
scalar f124 = r(sum)
display "ami_RI = " %20.6f f124
* f125 = all_RI; expected 502187.0
quietly summarize value if role == "all_RI"
scalar f125 = r(sum)
display "all_RI = " %20.6f f125
* f126 = sh_RI; expected 0.25448687441132484
scalar f126 = f124/f125*100
display "sh_RI = " %20.6f f126
* f127 = ami_SC; expected 1117886.0
quietly summarize value if role == "ami_SC"
scalar f127 = r(sum)
display "ami_SC = " %20.6f f127
* f128 = all_SC; expected 2344282.0
quietly summarize value if role == "all_SC"
scalar f128 = r(sum)
display "all_SC = " %20.6f f128
* f129 = sh_SC; expected 47.68564532765256
scalar f129 = f127/f128*100
display "sh_SC = " %20.6f f129
* f130 = ami_SD; expected 214398.0
quietly summarize value if role == "ami_SD"
scalar f130 = r(sum)
display "ami_SD = " %20.6f f130
* f131 = all_SD; expected 418029.0
quietly summarize value if role == "all_SD"
scalar f131 = r(sum)
display "all_SD = " %20.6f f131
* f132 = sh_SD; expected 51.287829313277314
scalar f132 = f130/f131*100
display "sh_SD = " %20.6f f132
* f133 = ami_TN; expected 2530536.0
quietly summarize value if role == "ami_TN"
scalar f133 = r(sum)
display "ami_TN = " %20.6f f133
* f134 = all_TN; expected 2929154.0
quietly summarize value if role == "all_TN"
scalar f134 = r(sum)
display "all_TN = " %20.6f f134
* f135 = sh_TN; expected 86.39136078198688
scalar f135 = f133/f134*100
display "sh_TN = " %20.6f f135
* f136 = ami_TX; expected 9713074.0
quietly summarize value if role == "ami_TX"
scalar f136 = r(sum)
display "ami_TX = " %20.6f f136
* f137 = all_TX; expected 11487657.0
quietly summarize value if role == "all_TX"
scalar f137 = r(sum)
display "all_TX = " %20.6f f137
* f138 = sh_TX; expected 84.5522633553561
scalar f138 = f136/f137*100
display "sh_TX = " %20.6f f138
* f139 = ami_UT; expected 118274.0
quietly summarize value if role == "ami_UT"
scalar f139 = r(sum)
display "ami_UT = " %20.6f f139
* f140 = all_UT; expected 1124046.0
quietly summarize value if role == "all_UT"
scalar f140 = r(sum)
display "all_UT = " %20.6f f140
* f141 = sh_UT; expected 10.522167242265885
scalar f141 = f139/f140*100
display "sh_UT = " %20.6f f141
* f142 = ami_VA; expected 1161913.0
quietly summarize value if role == "ami_VA"
scalar f142 = r(sum)
display "ami_VA = " %20.6f f142
* f143 = all_VA; expected 3482622.0
quietly summarize value if role == "all_VA"
scalar f143 = r(sum)
display "all_VA = " %20.6f f143
* f144 = sh_VA; expected 33.3631671769144
scalar f144 = f142/f143*100
display "sh_VA = " %20.6f f144
* f145 = ami_VT; expected 258355.0
quietly summarize value if role == "ami_VT"
scalar f145 = r(sum)
display "ami_VT = " %20.6f f145
* f146 = all_VT; expected 332796.0
quietly summarize value if role == "all_VT"
scalar f146 = r(sum)
display "all_VT = " %20.6f f146
* f147 = sh_VT; expected 77.63164220723807
scalar f147 = f145/f146*100
display "sh_VT = " %20.6f f147
* f148 = ami_WA; expected 1190537.0
quietly summarize value if role == "ami_WA"
scalar f148 = r(sum)
display "ami_WA = " %20.6f f148
* f149 = all_WA; expected 3184689.0
quietly summarize value if role == "all_WA"
scalar f149 = r(sum)
display "all_WA = " %20.6f f149
* f150 = sh_WA; expected 37.383147930614264
scalar f150 = f148/f149*100
display "sh_WA = " %20.6f f150
* f151 = ami_WI; expected 1507432.0
quietly summarize value if role == "ami_WI"
scalar f151 = r(sum)
display "ami_WI = " %20.6f f151
* f152 = all_WI; expected 2962926.0
quietly summarize value if role == "all_WI"
scalar f152 = r(sum)
display "all_WI = " %20.6f f152
* f153 = sh_WI; expected 50.87646468389693
scalar f153 = f151/f152*100
display "sh_WI = " %20.6f f153
* f154 = ami_WV; expected 15862.0
quietly summarize value if role == "ami_WV"
scalar f154 = r(sum)
display "ami_WV = " %20.6f f154
* f155 = all_WV; expected 864398.0
quietly summarize value if role == "all_WV"
scalar f155 = r(sum)
display "all_WV = " %20.6f f155
* f156 = sh_WV; expected 1.8350343244662761
scalar f156 = f154/f155*100
display "sh_WV = " %20.6f f156
* f157 = ami_WY; expected 90844.0
quietly summarize value if role == "ami_WY"
scalar f157 = r(sum)
display "ami_WY = " %20.6f f157
* f158 = all_WY; expected 276195.0
quietly summarize value if role == "all_WY"
scalar f158 = r(sum)
display "all_WY = " %20.6f f158
* f159 = sh_WY; expected 32.891254367385365
scalar f159 = f157/f158*100
display "sh_WY = " %20.6f f159
