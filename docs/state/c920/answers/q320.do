* Reprint the figures of question q320 of chain 920 from q320.csv (Stata; not run here).
* How much of what American homes use do their own rooftop panels make, state by state?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q320.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dpv_AK; expected 21185.96
quietly summarize value if role == "dpv_AK"
scalar f1 = r(sum)
display "dpv_AK = " %20.6f f1
* f2 = res_AK; expected 2039337.02
quietly summarize value if role == "res_AK"
scalar f2 = r(sum)
display "res_AK = " %20.6f f2
* f3 = share_AK; expected 1.0388650719438222
scalar f3 = f1/f2*100
display "share_AK = " %20.6f f3
* f4 = dpv_AR; expected 579181.61
quietly summarize value if role == "dpv_AR"
scalar f4 = r(sum)
display "dpv_AR = " %20.6f f4
* f5 = res_AR; expected 19246458.01
quietly summarize value if role == "res_AR"
scalar f5 = r(sum)
display "res_AR = " %20.6f f5
* f6 = share_AR; expected 3.009289344039672
scalar f6 = f4/f5*100
display "share_AR = " %20.6f f6
* f7 = dpv_AZ; expected 5796645.53
quietly summarize value if role == "dpv_AZ"
scalar f7 = r(sum)
display "dpv_AZ = " %20.6f f7
* f8 = res_AZ; expected 39595028.01
quietly summarize value if role == "res_AZ"
scalar f8 = r(sum)
display "res_AZ = " %20.6f f8
* f9 = share_AZ; expected 14.639831871153158
scalar f9 = f7/f8*100
display "share_AZ = " %20.6f f9
* f10 = dpv_CA; expected 34406514.98
quietly summarize value if role == "dpv_CA"
scalar f10 = r(sum)
display "dpv_CA = " %20.6f f10
* f11 = res_CA; expected 85113825.0
quietly summarize value if role == "res_CA"
scalar f11 = r(sum)
display "res_CA = " %20.6f f11
* f12 = share_CA; expected 40.42412026483359
scalar f12 = f10/f11*100
display "share_CA = " %20.6f f12
* f13 = dpv_CO; expected 2233892.72
quietly summarize value if role == "dpv_CO"
scalar f13 = r(sum)
display "dpv_CO = " %20.6f f13
* f14 = res_CO; expected 20548680.990000002
quietly summarize value if role == "res_CO"
scalar f14 = r(sum)
display "res_CO = " %20.6f f14
* f15 = share_CO; expected 10.871221958660618
scalar f15 = f13/f14*100
display "share_CO = " %20.6f f15
* f16 = dpv_CT; expected 1745997.08
quietly summarize value if role == "dpv_CT"
scalar f16 = r(sum)
display "dpv_CT = " %20.6f f16
* f17 = res_CT; expected 13367238.02
quietly summarize value if role == "res_CT"
scalar f17 = r(sum)
display "res_CT = " %20.6f f17
* f18 = share_CT; expected 13.06176397388636
scalar f18 = f16/f17*100
display "share_CT = " %20.6f f18
* f19 = dpv_DC; expected 391182.03
quietly summarize value if role == "dpv_DC"
scalar f19 = r(sum)
display "dpv_DC = " %20.6f f19
* f20 = res_DC; expected 2489890.02
quietly summarize value if role == "res_DC"
scalar f20 = r(sum)
display "res_DC = " %20.6f f20
* f21 = share_DC; expected 15.710815612651036
scalar f21 = f19/f20*100
display "share_DC = " %20.6f f21
* f22 = dpv_DE; expected 225170.84
quietly summarize value if role == "dpv_DE"
scalar f22 = r(sum)
display "dpv_DE = " %20.6f f22
* f23 = res_DE; expected 5320069.01
quietly summarize value if role == "res_DE"
scalar f23 = r(sum)
display "res_DE = " %20.6f f23
* f24 = share_DE; expected 4.232479683567112
scalar f24 = f22/f23*100
display "share_DE = " %20.6f f24
* f25 = dpv_FL; expected 5214317.45
quietly summarize value if role == "dpv_FL"
scalar f25 = r(sum)
display "dpv_FL = " %20.6f f25
* f26 = res_FL; expected 141435638.99
quietly summarize value if role == "res_FL"
scalar f26 = r(sum)
display "res_FL = " %20.6f f26
* f27 = share_FL; expected 3.686706891725268
scalar f27 = f25/f26*100
display "share_FL = " %20.6f f27
* f28 = dpv_GA; expected 613362.34
quietly summarize value if role == "dpv_GA"
scalar f28 = r(sum)
display "dpv_GA = " %20.6f f28
* f29 = res_GA; expected 62917702.99
quietly summarize value if role == "res_GA"
scalar f29 = r(sum)
display "res_GA = " %20.6f f29
* f30 = share_GA; expected 0.9748644830493675
scalar f30 = f28/f29*100
display "share_GA = " %20.6f f30
* f31 = dpv_HI; expected 1640777.5999999999
quietly summarize value if role == "dpv_HI"
scalar f31 = r(sum)
display "dpv_HI = " %20.6f f31
* f32 = res_HI; expected 2772081.0
quietly summarize value if role == "res_HI"
scalar f32 = r(sum)
display "res_HI = " %20.6f f32
* f33 = share_HI; expected 59.18938155126058
scalar f33 = f31/f32*100
display "share_HI = " %20.6f f33
* f34 = dpv_IA; expected 552268.58
quietly summarize value if role == "dpv_IA"
scalar f34 = r(sum)
display "dpv_IA = " %20.6f f34
* f35 = res_IA; expected 15089329.0
quietly summarize value if role == "res_IA"
scalar f35 = r(sum)
display "res_IA = " %20.6f f35
* f36 = share_IA; expected 3.6599942913299857
scalar f36 = f34/f35*100
display "share_IA = " %20.6f f36
* f37 = dpv_ID; expected 310384.23
quietly summarize value if role == "dpv_ID"
scalar f37 = r(sum)
display "dpv_ID = " %20.6f f37
* f38 = res_ID; expected 9936216.01
quietly summarize value if role == "res_ID"
scalar f38 = r(sum)
display "res_ID = " %20.6f f38
* f39 = share_ID; expected 3.1237669318745014
scalar f39 = f37/f38*100
display "share_ID = " %20.6f f39
* f40 = dpv_IL; expected 2224917.76
quietly summarize value if role == "dpv_IL"
scalar f40 = r(sum)
display "dpv_IL = " %20.6f f40
* f41 = res_IL; expected 46625606.0
quietly summarize value if role == "res_IL"
scalar f41 = r(sum)
display "res_IL = " %20.6f f41
* f42 = share_IL; expected 4.771879554766537
scalar f42 = f40/f41*100
display "share_IL = " %20.6f f42
* f43 = dpv_IN; expected 424650.14
quietly summarize value if role == "dpv_IN"
scalar f43 = r(sum)
display "dpv_IN = " %20.6f f43
* f44 = res_IN; expected 34713250.0
quietly summarize value if role == "res_IN"
scalar f44 = r(sum)
display "res_IN = " %20.6f f44
* f45 = share_IN; expected 1.223308506117981
scalar f45 = f43/f44*100
display "share_IN = " %20.6f f45
* f46 = dpv_KS; expected 200604.94
quietly summarize value if role == "dpv_KS"
scalar f46 = r(sum)
display "dpv_KS = " %20.6f f46
* f47 = res_KS; expected 13943811.98
quietly summarize value if role == "res_KS"
scalar f47 = r(sum)
display "res_KS = " %20.6f f47
* f48 = share_KS; expected 1.438666415523483
scalar f48 = f46/f47*100
display "share_KS = " %20.6f f48
* f49 = dpv_KY; expected 181173.05
quietly summarize value if role == "dpv_KY"
scalar f49 = r(sum)
display "dpv_KY = " %20.6f f49
* f50 = res_KY; expected 27428973.0
quietly summarize value if role == "res_KY"
scalar f50 = r(sum)
display "res_KY = " %20.6f f50
* f51 = share_KY; expected 0.6605170744088741
scalar f51 = f49/f50*100
display "share_KY = " %20.6f f51
* f52 = dpv_LA; expected 390334.03
quietly summarize value if role == "dpv_LA"
scalar f52 = r(sum)
display "dpv_LA = " %20.6f f52
* f53 = res_LA; expected 31699833.03
quietly summarize value if role == "res_LA"
scalar f53 = r(sum)
display "res_LA = " %20.6f f53
* f54 = share_LA; expected 1.2313441197958261
scalar f54 = f52/f53*100
display "share_LA = " %20.6f f54
* f55 = dpv_MA; expected 4201897.99
quietly summarize value if role == "dpv_MA"
scalar f55 = r(sum)
display "dpv_MA = " %20.6f f55
* f56 = res_MA; expected 20861216.0
quietly summarize value if role == "res_MA"
scalar f56 = r(sum)
display "res_MA = " %20.6f f56
* f57 = share_MA; expected 20.14215273932258
scalar f57 = f55/f56*100
display "share_MA = " %20.6f f57
* f58 = dpv_MD; expected 1722908.93
quietly summarize value if role == "dpv_MD"
scalar f58 = r(sum)
display "dpv_MD = " %20.6f f58
* f59 = res_MD; expected 28008354.01
quietly summarize value if role == "res_MD"
scalar f59 = r(sum)
display "res_MD = " %20.6f f59
* f60 = share_MD; expected 6.151410859006062
scalar f60 = f58/f59*100
display "share_MD = " %20.6f f60
* f61 = dpv_ME; expected 1339417.92
quietly summarize value if role == "dpv_ME"
scalar f61 = r(sum)
display "dpv_ME = " %20.6f f61
* f62 = res_ME; expected 4793977.02
quietly summarize value if role == "res_ME"
scalar f62 = r(sum)
display "res_ME = " %20.6f f62
* f63 = share_ME; expected 27.93959825864998
scalar f63 = f61/f62*100
display "share_ME = " %20.6f f63
* f64 = dpv_MI; expected 415017.74
quietly summarize value if role == "dpv_MI"
scalar f64 = r(sum)
display "dpv_MI = " %20.6f f64
* f65 = res_MI; expected 34574788.01
quietly summarize value if role == "res_MI"
scalar f65 = r(sum)
display "res_MI = " %20.6f f65
* f66 = share_MI; expected 1.2003478947722406
scalar f66 = f64/f65*100
display "share_MI = " %20.6f f66
* f67 = dpv_MN; expected 483855.23
quietly summarize value if role == "dpv_MN"
scalar f67 = r(sum)
display "dpv_MN = " %20.6f f67
* f68 = res_MN; expected 23246776.0
quietly summarize value if role == "res_MN"
scalar f68 = r(sum)
display "res_MN = " %20.6f f68
* f69 = share_MN; expected 2.0813863823525467
scalar f69 = f67/f68*100
display "share_MN = " %20.6f f69
* f70 = dpv_MO; expected 799035.11
quietly summarize value if role == "dpv_MO"
scalar f70 = r(sum)
display "dpv_MO = " %20.6f f70
* f71 = res_MO; expected 36770042.02
quietly summarize value if role == "res_MO"
scalar f71 = r(sum)
display "res_MO = " %20.6f f71
* f72 = share_MO; expected 2.1730600948603427
scalar f72 = f70/f71*100
display "share_MO = " %20.6f f72
* f73 = dpv_MS; expected 33364.43
quietly summarize value if role == "dpv_MS"
scalar f73 = r(sum)
display "dpv_MS = " %20.6f f73
* f74 = res_MS; expected 19147827.009999998
quietly summarize value if role == "res_MS"
scalar f74 = r(sum)
display "res_MS = " %20.6f f74
* f75 = share_MS; expected 0.17424656062839586
scalar f75 = f73/f74*100
display "share_MS = " %20.6f f75
* f76 = dpv_MT; expected 148428.74
quietly summarize value if role == "dpv_MT"
scalar f76 = r(sum)
display "dpv_MT = " %20.6f f76
* f77 = res_MT; expected 5790124.99
quietly summarize value if role == "res_MT"
scalar f77 = r(sum)
display "res_MT = " %20.6f f77
* f78 = share_MT; expected 2.563480758297067
scalar f78 = f76/f77*100
display "share_MT = " %20.6f f78
* f79 = dpv_NC; expected 1025566.46
quietly summarize value if role == "dpv_NC"
scalar f79 = r(sum)
display "dpv_NC = " %20.6f f79
* f80 = res_NC; expected 64684660.03
quietly summarize value if role == "res_NC"
scalar f80 = r(sum)
display "res_NC = " %20.6f f80
* f81 = share_NC; expected 1.5854863572357867
scalar f81 = f79/f80*100
display "share_NC = " %20.6f f81
* f82 = dpv_ND; expected 3373.35
quietly summarize value if role == "dpv_ND"
scalar f82 = r(sum)
display "dpv_ND = " %20.6f f82
* f83 = res_ND; expected 5137259.02
quietly summarize value if role == "res_ND"
scalar f83 = r(sum)
display "res_ND = " %20.6f f83
* f84 = share_ND; expected 0.06566439392810683
scalar f84 = f82/f83*100
display "share_ND = " %20.6f f84
* f85 = dpv_NE; expected 62877.86
quietly summarize value if role == "dpv_NE"
scalar f85 = r(sum)
display "dpv_NE = " %20.6f f85
* f86 = res_NE; expected 10687424.02
quietly summarize value if role == "res_NE"
scalar f86 = r(sum)
display "res_NE = " %20.6f f86
* f87 = share_NE; expected 0.5883350364160063
scalar f87 = f85/f86*100
display "share_NE = " %20.6f f87
* f88 = dpv_NH; expected 407811.97
quietly summarize value if role == "dpv_NH"
scalar f88 = r(sum)
display "dpv_NH = " %20.6f f88
* f89 = res_NH; expected 5053198.02
quietly summarize value if role == "res_NH"
scalar f89 = r(sum)
display "res_NH = " %20.6f f89
* f90 = share_NH; expected 8.070373818439833
scalar f90 = f88/f89*100
display "share_NH = " %20.6f f90
* f91 = dpv_NJ; expected 3687655.53
quietly summarize value if role == "dpv_NJ"
scalar f91 = r(sum)
display "dpv_NJ = " %20.6f f91
* f92 = res_NJ; expected 30403688.0
quietly summarize value if role == "res_NJ"
scalar f92 = r(sum)
display "res_NJ = " %20.6f f92
* f93 = share_NJ; expected 12.128974386265243
scalar f93 = f91/f92*100
display "share_NJ = " %20.6f f93
* f94 = dpv_NM; expected 841162.51
quietly summarize value if role == "dpv_NM"
scalar f94 = r(sum)
display "dpv_NM = " %20.6f f94
* f95 = res_NM; expected 7239364.01
quietly summarize value if role == "res_NM"
scalar f95 = r(sum)
display "res_NM = " %20.6f f95
* f96 = share_NM; expected 11.61928739649051
scalar f96 = f94/f95*100
display "share_NM = " %20.6f f96
* f97 = dpv_NV; expected 2272268.7199999997
quietly summarize value if role == "dpv_NV"
scalar f97 = r(sum)
display "dpv_NV = " %20.6f f97
* f98 = res_NV; expected 13905209.02
quietly summarize value if role == "res_NV"
scalar f98 = r(sum)
display "res_NV = " %20.6f f98
* f99 = share_NV; expected 16.341133144649415
scalar f99 = f97/f98*100
display "share_NV = " %20.6f f99
* f100 = dpv_NY; expected 5139229.0
quietly summarize value if role == "dpv_NY"
scalar f100 = r(sum)
display "dpv_NY = " %20.6f f100
* f101 = res_NY; expected 52505369.04
quietly summarize value if role == "res_NY"
scalar f101 = r(sum)
display "res_NY = " %20.6f f101
* f102 = share_NY; expected 9.788006624779264
scalar f102 = f100/f101*100
display "share_NY = " %20.6f f102
* f103 = dpv_OH; expected 601195.16
quietly summarize value if role == "dpv_OH"
scalar f103 = r(sum)
display "dpv_OH = " %20.6f f103
* f104 = res_OH; expected 54014836.019999996
quietly summarize value if role == "res_OH"
scalar f104 = r(sum)
display "res_OH = " %20.6f f104
* f105 = share_OH; expected 1.113018578409451
scalar f105 = f103/f104*100
display "share_OH = " %20.6f f105
* f106 = dpv_OK; expected 272550.98
quietly summarize value if role == "dpv_OK"
scalar f106 = r(sum)
display "dpv_OK = " %20.6f f106
* f107 = res_OK; expected 24229540.03
quietly summarize value if role == "res_OK"
scalar f107 = r(sum)
display "res_OK = " %20.6f f107
* f108 = share_OK; expected 1.1248706317269697
scalar f108 = f106/f107*100
display "share_OK = " %20.6f f108
* f109 = dpv_OR; expected 732548.45
quietly summarize value if role == "dpv_OR"
scalar f109 = r(sum)
display "dpv_OR = " %20.6f f109
* f110 = res_OR; expected 19630147.990000002
quietly summarize value if role == "res_OR"
scalar f110 = r(sum)
display "res_OR = " %20.6f f110
* f111 = share_OR; expected 3.731752049822421
scalar f111 = f109/f110*100
display "share_OR = " %20.6f f111
* f112 = dpv_PA; expected 1481206.94
quietly summarize value if role == "dpv_PA"
scalar f112 = r(sum)
display "dpv_PA = " %20.6f f112
* f113 = res_PA; expected 56056917.019999996
quietly summarize value if role == "res_PA"
scalar f113 = r(sum)
display "res_PA = " %20.6f f113
* f114 = share_PA; expected 2.6423267970151385
scalar f114 = f112/f113*100
display "share_PA = " %20.6f f114
* f115 = dpv_RI; expected 310162.62
quietly summarize value if role == "dpv_RI"
scalar f115 = r(sum)
display "dpv_RI = " %20.6f f115
* f116 = res_RI; expected 3134178.0100000002
quietly summarize value if role == "res_RI"
scalar f116 = r(sum)
display "res_RI = " %20.6f f116
* f117 = share_RI; expected 9.896139243220585
scalar f117 = f115/f116*100
display "share_RI = " %20.6f f117
* f118 = dpv_SC; expected 662580.88
quietly summarize value if role == "dpv_SC"
scalar f118 = r(sum)
display "dpv_SC = " %20.6f f118
* f119 = res_SC; expected 33649192.01
quietly summarize value if role == "res_SC"
scalar f119 = r(sum)
display "res_SC = " %20.6f f119
* f120 = share_SC; expected 1.9690840713295334
scalar f120 = f118/f119*100
display "share_SC = " %20.6f f120
* f121 = dpv_SD; expected 7154.05
quietly summarize value if role == "dpv_SD"
scalar f121 = r(sum)
display "dpv_SD = " %20.6f f121
* f122 = res_SD; expected 5266829.01
quietly summarize value if role == "res_SD"
scalar f122 = r(sum)
display "res_SD = " %20.6f f122
* f123 = share_SD; expected 0.1358322054203161
scalar f123 = f121/f122*100
display "share_SD = " %20.6f f123
* f124 = dpv_TN; expected 86755.58
quietly summarize value if role == "dpv_TN"
scalar f124 = r(sum)
display "dpv_TN = " %20.6f f124
* f125 = res_TN; expected 45320108.0
quietly summarize value if role == "res_TN"
scalar f125 = r(sum)
display "res_TN = " %20.6f f125
* f126 = share_TN; expected 0.19142844937615772
scalar f126 = f124/f125*100
display "share_TN = " %20.6f f126
* f127 = dpv_TX; expected 5411668.98
quietly summarize value if role == "dpv_TX"
scalar f127 = r(sum)
display "dpv_TX = " %20.6f f127
* f128 = res_TX; expected 170458129.01
quietly summarize value if role == "res_TX"
scalar f128 = r(sum)
display "res_TX = " %20.6f f128
* f129 = share_TX; expected 3.1747790565520773
scalar f129 = f127/f128*100
display "share_TX = " %20.6f f129
* f130 = dpv_UT; expected 1105072.04
quietly summarize value if role == "dpv_UT"
scalar f130 = r(sum)
display "dpv_UT = " %20.6f f130
* f131 = res_UT; expected 11922485.01
quietly summarize value if role == "res_UT"
scalar f131 = r(sum)
display "res_UT = " %20.6f f131
* f132 = share_UT; expected 9.268806285544661
scalar f132 = f130/f131*100
display "share_UT = " %20.6f f132
* f133 = dpv_VA; expected 1097896.18
quietly summarize value if role == "dpv_VA"
scalar f133 = r(sum)
display "dpv_VA = " %20.6f f133
* f134 = res_VA; expected 47172714.01
quietly summarize value if role == "res_VA"
scalar f134 = r(sum)
display "res_VA = " %20.6f f134
* f135 = share_VA; expected 2.3273966805625395
scalar f135 = f133/f134*100
display "share_VA = " %20.6f f135
* f136 = dpv_VT; expected 249316.22999999998
quietly summarize value if role == "dpv_VT"
scalar f136 = r(sum)
display "dpv_VT = " %20.6f f136
* f137 = res_VT; expected 2228407.0
quietly summarize value if role == "res_VT"
scalar f137 = r(sum)
display "res_VT = " %20.6f f137
* f138 = share_VT; expected 11.188092211162502
scalar f138 = f136/f137*100
display "share_VT = " %20.6f f138
* f139 = dpv_WA; expected 721427.62
quietly summarize value if role == "dpv_WA"
scalar f139 = r(sum)
display "dpv_WA = " %20.6f f139
* f140 = res_WA; expected 38623803.99
quietly summarize value if role == "res_WA"
scalar f140 = r(sum)
display "res_WA = " %20.6f f140
* f141 = share_WA; expected 1.8678316102338939
scalar f141 = f139/f140*100
display "share_WA = " %20.6f f141
* f142 = dpv_WI; expected 412935.58999999997
quietly summarize value if role == "dpv_WI"
scalar f142 = r(sum)
display "dpv_WI = " %20.6f f142
* f143 = res_WI; expected 22954686.0
quietly summarize value if role == "res_WI"
scalar f143 = r(sum)
display "res_WI = " %20.6f f143
* f144 = share_WI; expected 1.7989163084173747
scalar f144 = f142/f143*100
display "share_WI = " %20.6f f144
* f145 = dpv_WV; expected 79892.9
quietly summarize value if role == "dpv_WV"
scalar f145 = r(sum)
display "dpv_WV = " %20.6f f145
* f146 = res_WV; expected 11161711.01
quietly summarize value if role == "res_WV"
scalar f146 = r(sum)
display "res_WV = " %20.6f f146
* f147 = share_WV; expected 0.7157764605123923
scalar f147 = f145/f146*100
display "share_WV = " %20.6f f147
* f148 = dpv_WY; expected 41052.09
quietly summarize value if role == "dpv_WY"
scalar f148 = r(sum)
display "dpv_WY = " %20.6f f148
* f149 = res_WY; expected 2930750.99
quietly summarize value if role == "res_WY"
scalar f149 = r(sum)
display "res_WY = " %20.6f f149
* f150 = share_WY; expected 1.400736198335294
scalar f150 = f148/f149*100
display "share_WY = " %20.6f f150
* f151 = dpv_US; expected 93040545.82
quietly summarize value if role == "dpv_US"
scalar f151 = r(sum)
display "dpv_US = " %20.6f f151
* f152 = res_US; expected 1519150969.1
quietly summarize value if role == "res_US"
scalar f152 = r(sum)
display "res_US = " %20.6f f152
* f153 = share_US; expected 6.124509526207299
scalar f153 = f151/f152*100
display "share_US = " %20.6f f153
