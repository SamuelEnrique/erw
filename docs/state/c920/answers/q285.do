* Reprint the figures of question q285 of chain 920 from q285.csv (Stata; not run here).
* Which state has the most grid batteries for each person who lives there?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q285.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_AK; expected 131.7
quietly summarize value if role == "b_AK"
scalar f1 = r(sum)
display "mw_AK = " %20.6f f1
* f2 = pop_AK; expected 737270.0
quietly summarize value if role == "pop_AK"
scalar f2 = r(sum)
display "pop_AK = " %20.6f f2
* f3 = mw_per_m_AK; expected 0.00017863198014295983
scalar f3 = f1/f2
display "mw_per_m_AK = " %20.6f f3
* f4 = mw_AL; expected 1.0
quietly summarize value if role == "b_AL"
scalar f4 = r(sum)
display "mw_AL = " %20.6f f4
* f5 = pop_AL; expected 5193088.0
quietly summarize value if role == "pop_AL"
scalar f5 = r(sum)
display "pop_AL = " %20.6f f5
* f6 = mw_per_m_AL; expected 1.9256365384141382e-07
scalar f6 = f4/f5
display "mw_per_m_AL = " %20.6f f6
* f7 = mw_AR; expected 28.2
quietly summarize value if role == "b_AR"
scalar f7 = r(sum)
display "mw_AR = " %20.6f f7
* f8 = pop_AR; expected 3114791.0
quietly summarize value if role == "pop_AR"
scalar f8 = r(sum)
display "pop_AR = " %20.6f f8
* f9 = mw_per_m_AR; expected 9.053576949464667e-06
scalar f9 = f7/f8
display "mw_per_m_AR = " %20.6f f9
* f10 = mw_AZ; expected 6887.8
quietly summarize value if role == "b_AZ"
scalar f10 = r(sum)
display "mw_AZ = " %20.6f f10
* f11 = pop_AZ; expected 7623818.0
quietly summarize value if role == "pop_AZ"
scalar f11 = r(sum)
display "pop_AZ = " %20.6f f11
* f12 = mw_per_m_AZ; expected 0.0009034580836006316
scalar f12 = f10/f11
display "mw_per_m_AZ = " %20.6f f12
* f13 = mw_CA; expected 16507.6
quietly summarize value if role == "b_CA"
scalar f13 = r(sum)
display "mw_CA = " %20.6f f13
* f14 = pop_CA; expected 39355309.0
quietly summarize value if role == "pop_CA"
scalar f14 = r(sum)
display "pop_CA = " %20.6f f14
* f15 = mw_per_m_CA; expected 0.00041945039740381654
scalar f15 = f13/f14
display "mw_per_m_CA = " %20.6f f15
* f16 = mw_CO; expected 670.4
quietly summarize value if role == "b_CO"
scalar f16 = r(sum)
display "mw_CO = " %20.6f f16
* f17 = pop_CO; expected 6012561.0
quietly summarize value if role == "pop_CO"
scalar f17 = r(sum)
display "pop_CO = " %20.6f f17
* f18 = mw_per_m_CO; expected 0.00011149990827535887
scalar f18 = f16/f17
display "mw_per_m_CO = " %20.6f f18
* f19 = mw_CT; expected 1.6
quietly summarize value if role == "b_CT"
scalar f19 = r(sum)
display "mw_CT = " %20.6f f19
* f20 = pop_CT; expected 3688496.0
quietly summarize value if role == "pop_CT"
scalar f20 = r(sum)
display "pop_CT = " %20.6f f20
* f21 = mw_per_m_CT; expected 4.3378114006359234e-07
scalar f21 = f19/f20
display "mw_per_m_CT = " %20.6f f21
* f22 = mw_FL; expected 1202.2
quietly summarize value if role == "b_FL"
scalar f22 = r(sum)
display "mw_FL = " %20.6f f22
* f23 = pop_FL; expected 23462518.0
quietly summarize value if role == "pop_FL"
scalar f23 = r(sum)
display "pop_FL = " %20.6f f23
* f24 = mw_per_m_FL; expected 5.123917219797125e-05
scalar f24 = f22/f23
display "mw_per_m_FL = " %20.6f f24
* f25 = mw_GA; expected 921.2
quietly summarize value if role == "b_GA"
scalar f25 = r(sum)
display "mw_GA = " %20.6f f25
* f26 = pop_GA; expected 11302748.0
quietly summarize value if role == "pop_GA"
scalar f26 = r(sum)
display "pop_GA = " %20.6f f26
* f27 = mw_per_m_GA; expected 8.150230368756341e-05
scalar f27 = f25/f26
display "mw_per_m_GA = " %20.6f f27
* f28 = mw_HI; expected 516.9
quietly summarize value if role == "b_HI"
scalar f28 = r(sum)
display "mw_HI = " %20.6f f28
* f29 = pop_HI; expected 1432820.0
quietly summarize value if role == "pop_HI"
scalar f29 = r(sum)
display "pop_HI = " %20.6f f29
* f30 = mw_per_m_HI; expected 0.00036075710835973814
scalar f30 = f28/f29
display "mw_per_m_HI = " %20.6f f30
* f31 = mw_IA; expected 109.7
quietly summarize value if role == "b_IA"
scalar f31 = r(sum)
display "mw_IA = " %20.6f f31
* f32 = pop_IA; expected 3238387.0
quietly summarize value if role == "pop_IA"
scalar f32 = r(sum)
display "pop_IA = " %20.6f f32
* f33 = mw_per_m_IA; expected 3.3874888949344224e-05
scalar f33 = f31/f32
display "mw_per_m_IA = " %20.6f f33
* f34 = mw_ID; expected 659.0
quietly summarize value if role == "b_ID"
scalar f34 = r(sum)
display "mw_ID = " %20.6f f34
* f35 = pop_ID; expected 2029733.0
quietly summarize value if role == "pop_ID"
scalar f35 = r(sum)
display "pop_ID = " %20.6f f35
* f36 = mw_per_m_ID; expected 0.00032467324520023077
scalar f36 = f34/f35
display "mw_per_m_ID = " %20.6f f36
* f37 = mw_IL; expected 102.3
quietly summarize value if role == "b_IL"
scalar f37 = r(sum)
display "mw_IL = " %20.6f f37
* f38 = pop_IL; expected 12719141.0
quietly summarize value if role == "pop_IL"
scalar f38 = r(sum)
display "pop_IL = " %20.6f f38
* f39 = mw_per_m_IL; expected 8.042995985342091e-06
scalar f39 = f37/f38
display "mw_per_m_IL = " %20.6f f39
* f40 = mw_IN; expected 587.3
quietly summarize value if role == "b_IN"
scalar f40 = r(sum)
display "mw_IN = " %20.6f f40
* f41 = pop_IN; expected 6973333.0
quietly summarize value if role == "pop_IN"
scalar f41 = r(sum)
display "pop_IN = " %20.6f f41
* f42 = mw_per_m_IN; expected 8.422084532604422e-05
scalar f42 = f40/f41
display "mw_per_m_IN = " %20.6f f42
* f43 = mw_MA; expected 747.1
quietly summarize value if role == "b_MA"
scalar f43 = r(sum)
display "mw_MA = " %20.6f f43
* f44 = pop_MA; expected 7154084.0
quietly summarize value if role == "pop_MA"
scalar f44 = r(sum)
display "pop_MA = " %20.6f f44
* f45 = mw_per_m_MA; expected 0.00010442986132116984
scalar f45 = f43/f44
display "mw_per_m_MA = " %20.6f f45
* f46 = mw_MD; expected 12.3
quietly summarize value if role == "b_MD"
scalar f46 = r(sum)
display "mw_MD = " %20.6f f46
* f47 = pop_MD; expected 6265347.0
quietly summarize value if role == "pop_MD"
scalar f47 = r(sum)
display "pop_MD = " %20.6f f47
* f48 = mw_per_m_MD; expected 1.963179373784086e-06
scalar f48 = f46/f47
display "mw_per_m_MD = " %20.6f f48
* f49 = mw_ME; expected 239.0
quietly summarize value if role == "b_ME"
scalar f49 = r(sum)
display "mw_ME = " %20.6f f49
* f50 = pop_ME; expected 1414874.0
quietly summarize value if role == "pop_ME"
scalar f50 = r(sum)
display "pop_ME = " %20.6f f50
* f51 = mw_per_m_ME; expected 0.00016891963524667215
scalar f51 = f49/f50
display "mw_per_m_ME = " %20.6f f51
* f52 = mw_MI; expected 120.30000000000001
quietly summarize value if role == "b_MI"
scalar f52 = r(sum)
display "mw_MI = " %20.6f f52
* f53 = pop_MI; expected 10127884.0
quietly summarize value if role == "pop_MI"
scalar f53 = r(sum)
display "pop_MI = " %20.6f f53
* f54 = mw_per_m_MI; expected 1.1878098129875896e-05
scalar f54 = f52/f53
display "mw_per_m_MI = " %20.6f f54
* f55 = mw_MN; expected 23.0
quietly summarize value if role == "b_MN"
scalar f55 = r(sum)
display "mw_MN = " %20.6f f55
* f56 = pop_MN; expected 5830405.0
quietly summarize value if role == "pop_MN"
scalar f56 = r(sum)
display "pop_MN = " %20.6f f56
* f57 = mw_per_m_MN; expected 3.9448374512576745e-06
scalar f57 = f55/f56
display "mw_per_m_MN = " %20.6f f57
* f58 = mw_MO; expected 1.0
quietly summarize value if role == "b_MO"
scalar f58 = r(sum)
display "mw_MO = " %20.6f f58
* f59 = pop_MO; expected 6270541.0
quietly summarize value if role == "pop_MO"
scalar f59 = r(sum)
display "pop_MO = " %20.6f f59
* f60 = mw_per_m_MO; expected 1.5947587297491555e-07
scalar f60 = f58/f59
display "mw_per_m_MO = " %20.6f f60
* f61 = mw_MS; expected 151.5
quietly summarize value if role == "b_MS"
scalar f61 = r(sum)
display "mw_MS = " %20.6f f61
* f62 = pop_MS; expected 2954160.0
quietly summarize value if role == "pop_MS"
scalar f62 = r(sum)
display "pop_MS = " %20.6f f62
* f63 = mw_per_m_MS; expected 5.12836136160533e-05
scalar f63 = f61/f62
display "mw_per_m_MS = " %20.6f f63
* f64 = mw_NC; expected 372.1
quietly summarize value if role == "b_NC"
scalar f64 = r(sum)
display "mw_NC = " %20.6f f64
* f65 = pop_NC; expected 11197968.0
quietly summarize value if role == "pop_NC"
scalar f65 = r(sum)
display "pop_NC = " %20.6f f65
* f66 = mw_per_m_NC; expected 3.322924301980502e-05
scalar f66 = f64/f65
display "mw_per_m_NC = " %20.6f f66
* f67 = mw_NE; expected 9.0
quietly summarize value if role == "b_NE"
scalar f67 = r(sum)
display "mw_NE = " %20.6f f67
* f68 = pop_NE; expected 2018006.0
quietly summarize value if role == "pop_NE"
scalar f68 = r(sum)
display "pop_NE = " %20.6f f68
* f69 = mw_per_m_NE; expected 4.459847988559004e-06
scalar f69 = f67/f68
display "mw_per_m_NE = " %20.6f f69
* f70 = mw_NH; expected 14.0
quietly summarize value if role == "b_NH"
scalar f70 = r(sum)
display "mw_NH = " %20.6f f70
* f71 = pop_NH; expected 1415342.0
quietly summarize value if role == "pop_NH"
scalar f71 = r(sum)
display "pop_NH = " %20.6f f71
* f72 = mw_per_m_NH; expected 9.891602171065369e-06
scalar f72 = f70/f71
display "mw_per_m_NH = " %20.6f f72
* f73 = mw_NJ; expected 143.3
quietly summarize value if role == "b_NJ"
scalar f73 = r(sum)
display "mw_NJ = " %20.6f f73
* f74 = pop_NJ; expected 9548215.0
quietly summarize value if role == "pop_NJ"
scalar f74 = r(sum)
display "pop_NJ = " %20.6f f74
* f75 = mw_per_m_NJ; expected 1.5008040769924013e-05
scalar f75 = f73/f74
display "mw_per_m_NJ = " %20.6f f75
* f76 = mw_NM; expected 1510.2
quietly summarize value if role == "b_NM"
scalar f76 = r(sum)
display "mw_NM = " %20.6f f76
* f77 = pop_NM; expected 2125498.0
quietly summarize value if role == "pop_NM"
scalar f77 = r(sum)
display "pop_NM = " %20.6f f77
* f78 = mw_per_m_NM; expected 0.0007105158414639769
scalar f78 = f76/f77
display "mw_per_m_NM = " %20.6f f78
* f79 = mw_NV; expected 2104.0
quietly summarize value if role == "b_NV"
scalar f79 = r(sum)
display "mw_NV = " %20.6f f79
* f80 = pop_NV; expected 3282188.0
quietly summarize value if role == "pop_NV"
scalar f80 = r(sum)
display "pop_NV = " %20.6f f80
* f81 = mw_per_m_NV; expected 0.0006410357968525874
scalar f81 = f79/f80
display "mw_per_m_NV = " %20.6f f81
* f82 = mw_NY; expected 270.7
quietly summarize value if role == "b_NY"
scalar f82 = r(sum)
display "mw_NY = " %20.6f f82
* f83 = pop_NY; expected 20002427.0
quietly summarize value if role == "pop_NY"
scalar f83 = r(sum)
display "pop_NY = " %20.6f f83
* f84 = mw_per_m_NY; expected 1.3533357727039823e-05
scalar f84 = f82/f83
display "mw_per_m_NY = " %20.6f f84
* f85 = mw_OH; expected 51.4
quietly summarize value if role == "b_OH"
scalar f85 = r(sum)
display "mw_OH = " %20.6f f85
* f86 = pop_OH; expected 11900510.0
quietly summarize value if role == "pop_OH"
scalar f86 = r(sum)
display "pop_OH = " %20.6f f86
* f87 = mw_per_m_OH; expected 4.319142624979938e-06
scalar f87 = f85/f86
display "mw_per_m_OH = " %20.6f f87
* f88 = mw_OK; expected 432.0
quietly summarize value if role == "b_OK"
scalar f88 = r(sum)
display "mw_OK = " %20.6f f88
* f89 = pop_OK; expected 4123288.0
quietly summarize value if role == "pop_OK"
scalar f89 = r(sum)
display "pop_OK = " %20.6f f89
* f90 = mw_per_m_OK; expected 0.00010477075576578691
scalar f90 = f88/f89
display "mw_per_m_OK = " %20.6f f90
* f91 = mw_OR; expected 523.0
quietly summarize value if role == "b_OR"
scalar f91 = r(sum)
display "mw_OR = " %20.6f f91
* f92 = pop_OR; expected 4273586.0
quietly summarize value if role == "pop_OR"
scalar f92 = r(sum)
display "pop_OR = " %20.6f f92
* f93 = mw_per_m_OR; expected 0.00012237965961138959
scalar f93 = f91/f92
display "mw_per_m_OR = " %20.6f f93
* f94 = mw_PA; expected 34.6
quietly summarize value if role == "b_PA"
scalar f94 = r(sum)
display "mw_PA = " %20.6f f94
* f95 = pop_PA; expected 13059432.0
quietly summarize value if role == "pop_PA"
scalar f95 = r(sum)
display "pop_PA = " %20.6f f95
* f96 = mw_per_m_PA; expected 2.6494261006144832e-06
scalar f96 = f94/f95
display "mw_per_m_PA = " %20.6f f96
* f97 = mw_RI; expected 3.0
quietly summarize value if role == "b_RI"
scalar f97 = r(sum)
display "mw_RI = " %20.6f f97
* f98 = pop_RI; expected 1114521.0
quietly summarize value if role == "pop_RI"
scalar f98 = r(sum)
display "pop_RI = " %20.6f f98
* f99 = mw_per_m_RI; expected 2.691739321197178e-06
scalar f99 = f97/f98
display "mw_per_m_RI = " %20.6f f99
* f100 = mw_SC; expected 88.0
quietly summarize value if role == "b_SC"
scalar f100 = r(sum)
display "mw_SC = " %20.6f f100
* f101 = pop_SC; expected 5570274.0
quietly summarize value if role == "pop_SC"
scalar f101 = r(sum)
display "pop_SC = " %20.6f f101
* f102 = mw_per_m_SC; expected 1.5798145656748663e-05
scalar f102 = f100/f101
display "mw_per_m_SC = " %20.6f f102
* f103 = mw_SD; expected 0.8
quietly summarize value if role == "b_SD"
scalar f103 = r(sum)
display "mw_SD = " %20.6f f103
* f104 = pop_SD; expected 935094.0
quietly summarize value if role == "pop_SD"
scalar f104 = r(sum)
display "pop_SD = " %20.6f f104
* f105 = mw_per_m_SD; expected 8.555289628636266e-07
scalar f105 = f103/f104
display "mw_per_m_SD = " %20.6f f105
* f106 = mw_TX; expected 19804.9
quietly summarize value if role == "b_TX"
scalar f106 = r(sum)
display "mw_TX = " %20.6f f106
* f107 = pop_TX; expected 31709821.0
quietly summarize value if role == "pop_TX"
scalar f107 = r(sum)
display "pop_TX = " %20.6f f107
* f108 = mw_per_m_TX; expected 0.0006245667548864436
scalar f108 = f106/f107
display "mw_per_m_TX = " %20.6f f108
* f109 = mw_UT; expected 1071.0
quietly summarize value if role == "b_UT"
scalar f109 = r(sum)
display "mw_UT = " %20.6f f109
* f110 = pop_UT; expected 3538904.0
quietly summarize value if role == "pop_UT"
scalar f110 = r(sum)
display "pop_UT = " %20.6f f110
* f111 = mw_per_m_UT; expected 0.00030263607037659117
scalar f111 = f109/f110
display "mw_per_m_UT = " %20.6f f111
* f112 = mw_VA; expected 230.6
quietly summarize value if role == "b_VA"
scalar f112 = r(sum)
display "mw_VA = " %20.6f f112
* f113 = pop_VA; expected 8880107.0
quietly summarize value if role == "pop_VA"
scalar f113 = r(sum)
display "pop_VA = " %20.6f f113
* f114 = mw_per_m_VA; expected 2.596815556389129e-05
scalar f114 = f112/f113
display "mw_per_m_VA = " %20.6f f114
* f115 = mw_VT; expected 20.9
quietly summarize value if role == "b_VT"
scalar f115 = r(sum)
display "mw_VT = " %20.6f f115
* f116 = pop_VT; expected 644663.0
quietly summarize value if role == "pop_VT"
scalar f116 = r(sum)
display "pop_VT = " %20.6f f116
* f117 = mw_per_m_VT; expected 3.242003961759865e-05
scalar f117 = f115/f116
display "mw_per_m_VT = " %20.6f f117
* f118 = mw_WA; expected 4.0
quietly summarize value if role == "b_WA"
scalar f118 = r(sum)
display "mw_WA = " %20.6f f118
* f119 = pop_WA; expected 8001020.0
quietly summarize value if role == "pop_WA"
scalar f119 = r(sum)
display "pop_WA = " %20.6f f119
* f120 = mw_per_m_WA; expected 4.999362581270888e-07
scalar f120 = f118/f119
display "mw_per_m_WA = " %20.6f f120
* f121 = mw_WI; expected 314.9
quietly summarize value if role == "b_WI"
scalar f121 = r(sum)
display "mw_WI = " %20.6f f121
* f122 = pop_WI; expected 5972787.0
quietly summarize value if role == "pop_WI"
scalar f122 = r(sum)
display "pop_WI = " %20.6f f122
* f123 = mw_per_m_WI; expected 5.27224560326695e-05
scalar f123 = f121/f122
display "mw_per_m_WI = " %20.6f f123
* f124 = mw_WV; expected 110.5
quietly summarize value if role == "b_WV"
scalar f124 = r(sum)
display "mw_WV = " %20.6f f124
* f125 = pop_WV; expected 1766147.0
quietly summarize value if role == "pop_WV"
scalar f125 = r(sum)
display "pop_WV = " %20.6f f125
* f126 = mw_per_m_WV; expected 6.256557353379985e-05
scalar f126 = f124/f125
display "mw_per_m_WV = " %20.6f f126
