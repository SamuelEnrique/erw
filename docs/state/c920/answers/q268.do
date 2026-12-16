* Reprint the figures of question q268 of chain 920 from q268.csv (Stata; not run here).
* Of what a home spends on energy, how much goes to electricity, against gas, oil and propane, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q268.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ESRCV_AK; expected 514000000.0
quietly summarize value if role == "ESRCV_AK"
assert r(N) == 1
scalar f1 = r(mean)
display "ESRCV_AK = " %20.6f f1
* f2 = ESRCV_AL; expected 4993100000.0
quietly summarize value if role == "ESRCV_AL"
assert r(N) == 1
scalar f2 = r(mean)
display "ESRCV_AL = " %20.6f f2
* f3 = ESRCV_AR; expected 2288700000.0
quietly summarize value if role == "ESRCV_AR"
assert r(N) == 1
scalar f3 = r(mean)
display "ESRCV_AR = " %20.6f f3
* f4 = ESRCV_AZ; expected 6027500000.0
quietly summarize value if role == "ESRCV_AZ"
assert r(N) == 1
scalar f4 = r(mean)
display "ESRCV_AZ = " %20.6f f4
* f5 = ESRCV_CA; expected 27443700000.0
quietly summarize value if role == "ESRCV_CA"
assert r(N) == 1
scalar f5 = r(mean)
display "ESRCV_CA = " %20.6f f5
* f6 = ESRCV_CO; expected 3086800000.0
quietly summarize value if role == "ESRCV_CO"
assert r(N) == 1
scalar f6 = r(mean)
display "ESRCV_CO = " %20.6f f6
* f7 = ESRCV_CT; expected 3720200000.0
quietly summarize value if role == "ESRCV_CT"
assert r(N) == 1
scalar f7 = r(mean)
display "ESRCV_CT = " %20.6f f7
* f8 = ESRCV_DC; expected 433100000.0
quietly summarize value if role == "ESRCV_DC"
assert r(N) == 1
scalar f8 = r(mean)
display "ESRCV_DC = " %20.6f f8
* f9 = ESRCV_DE; expected 857300000.0
quietly summarize value if role == "ESRCV_DE"
assert r(N) == 1
scalar f9 = r(mean)
display "ESRCV_DE = " %20.6f f9
* f10 = ESRCV_FL; expected 19561200000.0
quietly summarize value if role == "ESRCV_FL"
assert r(N) == 1
scalar f10 = r(mean)
display "ESRCV_FL = " %20.6f f10
* f11 = ESRCV_GA; expected 8740000000.0
quietly summarize value if role == "ESRCV_GA"
assert r(N) == 1
scalar f11 = r(mean)
display "ESRCV_GA = " %20.6f f11
* f12 = ESRCV_HI; expected 1136600000.0
quietly summarize value if role == "ESRCV_HI"
assert r(N) == 1
scalar f12 = r(mean)
display "ESRCV_HI = " %20.6f f12
* f13 = ESRCV_IA; expected 1939200000.0
quietly summarize value if role == "ESRCV_IA"
assert r(N) == 1
scalar f13 = r(mean)
display "ESRCV_IA = " %20.6f f13
* f14 = ESRCV_ID; expected 1132700000.0
quietly summarize value if role == "ESRCV_ID"
assert r(N) == 1
scalar f14 = r(mean)
display "ESRCV_ID = " %20.6f f14
* f15 = ESRCV_IL; expected 7117500000.0
quietly summarize value if role == "ESRCV_IL"
assert r(N) == 1
scalar f15 = r(mean)
display "ESRCV_IL = " %20.6f f15
* f16 = ESRCV_IN; expected 4879900000.0
quietly summarize value if role == "ESRCV_IN"
assert r(N) == 1
scalar f16 = r(mean)
display "ESRCV_IN = " %20.6f f16
* f17 = ESRCV_KS; expected 1958300000.0
quietly summarize value if role == "ESRCV_KS"
assert r(N) == 1
scalar f17 = r(mean)
display "ESRCV_KS = " %20.6f f17
* f18 = ESRCV_KY; expected 3335300000.0
quietly summarize value if role == "ESRCV_KY"
assert r(N) == 1
scalar f18 = r(mean)
display "ESRCV_KY = " %20.6f f18
* f19 = ESRCV_LA; expected 3633000000.0
quietly summarize value if role == "ESRCV_LA"
assert r(N) == 1
scalar f19 = r(mean)
display "ESRCV_LA = " %20.6f f19
* f20 = ESRCV_MA; expected 5867800000.0
quietly summarize value if role == "ESRCV_MA"
assert r(N) == 1
scalar f20 = r(mean)
display "ESRCV_MA = " %20.6f f20
* f21 = ESRCV_MD; expected 4880100000.0
quietly summarize value if role == "ESRCV_MD"
assert r(N) == 1
scalar f21 = r(mean)
display "ESRCV_MD = " %20.6f f21
* f22 = ESRCV_ME; expected 1190400000.0
quietly summarize value if role == "ESRCV_ME"
assert r(N) == 1
scalar f22 = r(mean)
display "ESRCV_ME = " %20.6f f22
* f23 = ESRCV_MI; expected 6466100000.0
quietly summarize value if role == "ESRCV_MI"
assert r(N) == 1
scalar f23 = r(mean)
display "ESRCV_MI = " %20.6f f23
* f24 = ESRCV_MN; expected 3409000000.0
quietly summarize value if role == "ESRCV_MN"
assert r(N) == 1
scalar f24 = r(mean)
display "ESRCV_MN = " %20.6f f24
* f25 = ESRCV_MO; expected 4548200000.0
quietly summarize value if role == "ESRCV_MO"
assert r(N) == 1
scalar f25 = r(mean)
display "ESRCV_MO = " %20.6f f25
* f26 = ESRCV_MS; expected 2490400000.0
quietly summarize value if role == "ESRCV_MS"
assert r(N) == 1
scalar f26 = r(mean)
display "ESRCV_MS = " %20.6f f26
* f27 = ESRCV_MT; expected 721800000.0
quietly summarize value if role == "ESRCV_MT"
assert r(N) == 1
scalar f27 = r(mean)
display "ESRCV_MT = " %20.6f f27
* f28 = ESRCV_NC; expected 8726600000.0
quietly summarize value if role == "ESRCV_NC"
assert r(N) == 1
scalar f28 = r(mean)
display "ESRCV_NC = " %20.6f f28
* f29 = ESRCV_ND; expected 565100000.0
quietly summarize value if role == "ESRCV_ND"
assert r(N) == 1
scalar f29 = r(mean)
display "ESRCV_ND = " %20.6f f29
* f30 = ESRCV_NE; expected 1198200000.0
quietly summarize value if role == "ESRCV_NE"
assert r(N) == 1
scalar f30 = r(mean)
display "ESRCV_NE = " %20.6f f30
* f31 = ESRCV_NH; expected 1134500000.0
quietly summarize value if role == "ESRCV_NH"
assert r(N) == 1
scalar f31 = r(mean)
display "ESRCV_NH = " %20.6f f31
* f32 = ESRCV_NJ; expected 5743700000.0
quietly summarize value if role == "ESRCV_NJ"
assert r(N) == 1
scalar f32 = r(mean)
display "ESRCV_NJ = " %20.6f f32
* f33 = ESRCV_NM; expected 1043300000.0
quietly summarize value if role == "ESRCV_NM"
assert r(N) == 1
scalar f33 = r(mean)
display "ESRCV_NM = " %20.6f f33
* f34 = ESRCV_NV; expected 2194100000.0
quietly summarize value if role == "ESRCV_NV"
assert r(N) == 1
scalar f34 = r(mean)
display "ESRCV_NV = " %20.6f f34
* f35 = ESRCV_NY; expected 12424300000.0
quietly summarize value if role == "ESRCV_NY"
assert r(N) == 1
scalar f35 = r(mean)
display "ESRCV_NY = " %20.6f f35
* f36 = ESRCV_OH; expected 8340100000.0
quietly summarize value if role == "ESRCV_OH"
assert r(N) == 1
scalar f36 = r(mean)
display "ESRCV_OH = " %20.6f f36
* f37 = ESRCV_OK; expected 2977100000.0
quietly summarize value if role == "ESRCV_OK"
assert r(N) == 1
scalar f37 = r(mean)
display "ESRCV_OK = " %20.6f f37
* f38 = ESRCV_OR; expected 2905600000.0
quietly summarize value if role == "ESRCV_OR"
assert r(N) == 1
scalar f38 = r(mean)
display "ESRCV_OR = " %20.6f f38
* f39 = ESRCV_PA; expected 9641600000.0
quietly summarize value if role == "ESRCV_PA"
assert r(N) == 1
scalar f39 = r(mean)
display "ESRCV_PA = " %20.6f f39
* f40 = ESRCV_RI; expected 891400000.0
quietly summarize value if role == "ESRCV_RI"
assert r(N) == 1
scalar f40 = r(mean)
display "ESRCV_RI = " %20.6f f40
* f41 = ESRCV_SC; expected 4632100000.0
quietly summarize value if role == "ESRCV_SC"
assert r(N) == 1
scalar f41 = r(mean)
display "ESRCV_SC = " %20.6f f41
* f42 = ESRCV_SD; expected 664900000.0
quietly summarize value if role == "ESRCV_SD"
assert r(N) == 1
scalar f42 = r(mean)
display "ESRCV_SD = " %20.6f f42
* f43 = ESRCV_TN; expected 5445100000.0
quietly summarize value if role == "ESRCV_TN"
assert r(N) == 1
scalar f43 = r(mean)
display "ESRCV_TN = " %20.6f f43
* f44 = ESRCV_TX; expected 24652400000.0
quietly summarize value if role == "ESRCV_TX"
assert r(N) == 1
scalar f44 = r(mean)
display "ESRCV_TX = " %20.6f f44
* f45 = ESRCV_US; expected 244367400000.0
quietly summarize value if role == "ESRCV_US"
assert r(N) == 1
scalar f45 = r(mean)
display "ESRCV_US = " %20.6f f45
* f46 = ESRCV_UT; expected 1444500000.0
quietly summarize value if role == "ESRCV_UT"
assert r(N) == 1
scalar f46 = r(mean)
display "ESRCV_UT = " %20.6f f46
* f47 = ESRCV_VA; expected 6524000000.0
quietly summarize value if role == "ESRCV_VA"
assert r(N) == 1
scalar f47 = r(mean)
display "ESRCV_VA = " %20.6f f47
* f48 = ESRCV_VT; expected 488500000.0
quietly summarize value if role == "ESRCV_VT"
assert r(N) == 1
scalar f48 = r(mean)
display "ESRCV_VT = " %20.6f f48
* f49 = ESRCV_WA; expected 4595900000.0
quietly summarize value if role == "ESRCV_WA"
assert r(N) == 1
scalar f49 = r(mean)
display "ESRCV_WA = " %20.6f f49
* f50 = ESRCV_WI; expected 3783400000.0
quietly summarize value if role == "ESRCV_WI"
assert r(N) == 1
scalar f50 = r(mean)
display "ESRCV_WI = " %20.6f f50
* f51 = ESRCV_WV; expected 1609100000.0
quietly summarize value if role == "ESRCV_WV"
assert r(N) == 1
scalar f51 = r(mean)
display "ESRCV_WV = " %20.6f f51
* f52 = ESRCV_WY; expected 370100000.0
quietly summarize value if role == "ESRCV_WY"
assert r(N) == 1
scalar f52 = r(mean)
display "ESRCV_WY = " %20.6f f52
* f53 = NGRCV_AK; expected 249900000.0
quietly summarize value if role == "NGRCV_AK"
assert r(N) == 1
scalar f53 = r(mean)
display "NGRCV_AK = " %20.6f f53
* f54 = NGRCV_AL; expected 549500000.0
quietly summarize value if role == "NGRCV_AL"
assert r(N) == 1
scalar f54 = r(mean)
display "NGRCV_AL = " %20.6f f54
* f55 = NGRCV_AR; expected 443500000.0
quietly summarize value if role == "NGRCV_AR"
assert r(N) == 1
scalar f55 = r(mean)
display "NGRCV_AR = " %20.6f f55
* f56 = NGRCV_AZ; expected 845600000.0
quietly summarize value if role == "NGRCV_AZ"
assert r(N) == 1
scalar f56 = r(mean)
display "NGRCV_AZ = " %20.6f f56
* f57 = NGRCV_CA; expected 8029300000.0
quietly summarize value if role == "NGRCV_CA"
assert r(N) == 1
scalar f57 = r(mean)
display "NGRCV_CA = " %20.6f f57
* f58 = NGRCV_CO; expected 1363000000.0
quietly summarize value if role == "NGRCV_CO"
assert r(N) == 1
scalar f58 = r(mean)
display "NGRCV_CO = " %20.6f f58
* f59 = NGRCV_CT; expected 801700000.0
quietly summarize value if role == "NGRCV_CT"
assert r(N) == 1
scalar f59 = r(mean)
display "NGRCV_CT = " %20.6f f59
* f60 = NGRCV_DC; expected 169500000.0
quietly summarize value if role == "NGRCV_DC"
assert r(N) == 1
scalar f60 = r(mean)
display "NGRCV_DC = " %20.6f f60
* f61 = NGRCV_DE; expected 163400000.0
quietly summarize value if role == "NGRCV_DE"
assert r(N) == 1
scalar f61 = r(mean)
display "NGRCV_DE = " %20.6f f61
* f62 = NGRCV_FL; expected 515500000.0
quietly summarize value if role == "NGRCV_FL"
assert r(N) == 1
scalar f62 = r(mean)
display "NGRCV_FL = " %20.6f f62
* f63 = NGRCV_GA; expected 2392000000.0
quietly summarize value if role == "NGRCV_GA"
assert r(N) == 1
scalar f63 = r(mean)
display "NGRCV_GA = " %20.6f f63
* f64 = NGRCV_HI; expected 30100000.0
quietly summarize value if role == "NGRCV_HI"
assert r(N) == 1
scalar f64 = r(mean)
display "NGRCV_HI = " %20.6f f64
* f65 = NGRCV_IA; expected 576200000.0
quietly summarize value if role == "NGRCV_IA"
assert r(N) == 1
scalar f65 = r(mean)
display "NGRCV_IA = " %20.6f f65
* f66 = NGRCV_ID; expected 282200000.0
quietly summarize value if role == "NGRCV_ID"
assert r(N) == 1
scalar f66 = r(mean)
display "NGRCV_ID = " %20.6f f66
* f67 = NGRCV_IL; expected 3827000000.0
quietly summarize value if role == "NGRCV_IL"
assert r(N) == 1
scalar f67 = r(mean)
display "NGRCV_IL = " %20.6f f67
* f68 = NGRCV_IN; expected 1266600000.0
quietly summarize value if role == "NGRCV_IN"
assert r(N) == 1
scalar f68 = r(mean)
display "NGRCV_IN = " %20.6f f68
* f69 = NGRCV_KS; expected 706200000.0
quietly summarize value if role == "NGRCV_KS"
assert r(N) == 1
scalar f69 = r(mean)
display "NGRCV_KS = " %20.6f f69
* f70 = NGRCV_KY; expected 568400000.0
quietly summarize value if role == "NGRCV_KY"
assert r(N) == 1
scalar f70 = r(mean)
display "NGRCV_KY = " %20.6f f70
* f71 = NGRCV_LA; expected 519400000.0
quietly summarize value if role == "NGRCV_LA"
assert r(N) == 1
scalar f71 = r(mean)
display "NGRCV_LA = " %20.6f f71
* f72 = NGRCV_MA; expected 2457500000.0
quietly summarize value if role == "NGRCV_MA"
assert r(N) == 1
scalar f72 = r(mean)
display "NGRCV_MA = " %20.6f f72
* f73 = NGRCV_MD; expected 1185800000.0
quietly summarize value if role == "NGRCV_MD"
assert r(N) == 1
scalar f73 = r(mean)
display "NGRCV_MD = " %20.6f f73
* f74 = NGRCV_ME; expected 56100000.0
quietly summarize value if role == "NGRCV_ME"
assert r(N) == 1
scalar f74 = r(mean)
display "NGRCV_ME = " %20.6f f74
* f75 = NGRCV_MI; expected 2945400000.0
quietly summarize value if role == "NGRCV_MI"
assert r(N) == 1
scalar f75 = r(mean)
display "NGRCV_MI = " %20.6f f75
* f76 = NGRCV_MN; expected 1266800000.0
quietly summarize value if role == "NGRCV_MN"
assert r(N) == 1
scalar f76 = r(mean)
display "NGRCV_MN = " %20.6f f76
* f77 = NGRCV_MO; expected 1439000000.0
quietly summarize value if role == "NGRCV_MO"
assert r(N) == 1
scalar f77 = r(mean)
display "NGRCV_MO = " %20.6f f77
* f78 = NGRCV_MS; expected 297800000.0
quietly summarize value if role == "NGRCV_MS"
assert r(N) == 1
scalar f78 = r(mean)
display "NGRCV_MS = " %20.6f f78
* f79 = NGRCV_MT; expected 172900000.0
quietly summarize value if role == "NGRCV_MT"
assert r(N) == 1
scalar f79 = r(mean)
display "NGRCV_MT = " %20.6f f79
* f80 = NGRCV_NC; expected 1129300000.0
quietly summarize value if role == "NGRCV_NC"
assert r(N) == 1
scalar f80 = r(mean)
display "NGRCV_NC = " %20.6f f80
* f81 = NGRCV_ND; expected 104500000.0
quietly summarize value if role == "NGRCV_ND"
assert r(N) == 1
scalar f81 = r(mean)
display "NGRCV_ND = " %20.6f f81
* f82 = NGRCV_NE; expected 355700000.0
quietly summarize value if role == "NGRCV_NE"
assert r(N) == 1
scalar f82 = r(mean)
display "NGRCV_NE = " %20.6f f82
* f83 = NGRCV_NH; expected 129500000.0
quietly summarize value if role == "NGRCV_NH"
assert r(N) == 1
scalar f83 = r(mean)
display "NGRCV_NH = " %20.6f f83
* f84 = NGRCV_NJ; expected 2904600000.0
quietly summarize value if role == "NGRCV_NJ"
assert r(N) == 1
scalar f84 = r(mean)
display "NGRCV_NJ = " %20.6f f84
* f85 = NGRCV_NM; expected 324100000.0
quietly summarize value if role == "NGRCV_NM"
assert r(N) == 1
scalar f85 = r(mean)
display "NGRCV_NM = " %20.6f f85
* f86 = NGRCV_NV; expected 823600000.0
quietly summarize value if role == "NGRCV_NV"
assert r(N) == 1
scalar f86 = r(mean)
display "NGRCV_NV = " %20.6f f86
* f87 = NGRCV_NY; expected 6639400000.0
quietly summarize value if role == "NGRCV_NY"
assert r(N) == 1
scalar f87 = r(mean)
display "NGRCV_NY = " %20.6f f87
* f88 = NGRCV_OH; expected 3404600000.0
quietly summarize value if role == "NGRCV_OH"
assert r(N) == 1
scalar f88 = r(mean)
display "NGRCV_OH = " %20.6f f88
* f89 = NGRCV_OK; expected 748100000.0
quietly summarize value if role == "NGRCV_OK"
assert r(N) == 1
scalar f89 = r(mean)
display "NGRCV_OK = " %20.6f f89
* f90 = NGRCV_OR; expected 705500000.0
quietly summarize value if role == "NGRCV_OR"
assert r(N) == 1
scalar f90 = r(mean)
display "NGRCV_OR = " %20.6f f90
* f91 = NGRCV_PA; expected 2882800000.0
quietly summarize value if role == "NGRCV_PA"
assert r(N) == 1
scalar f91 = r(mean)
display "NGRCV_PA = " %20.6f f91
* f92 = NGRCV_RI; expected 382300000.0
quietly summarize value if role == "NGRCV_RI"
assert r(N) == 1
scalar f92 = r(mean)
display "NGRCV_RI = " %20.6f f92
* f93 = NGRCV_SC; expected 564200000.0
quietly summarize value if role == "NGRCV_SC"
assert r(N) == 1
scalar f93 = r(mean)
display "NGRCV_SC = " %20.6f f93
* f94 = NGRCV_SD; expected 114400000.0
quietly summarize value if role == "NGRCV_SD"
assert r(N) == 1
scalar f94 = r(mean)
display "NGRCV_SD = " %20.6f f94
* f95 = NGRCV_TN; expected 713500000.0
quietly summarize value if role == "NGRCV_TN"
assert r(N) == 1
scalar f95 = r(mean)
display "NGRCV_TN = " %20.6f f95
* f96 = NGRCV_TX; expected 3543600000.0
quietly summarize value if role == "NGRCV_TX"
assert r(N) == 1
scalar f96 = r(mean)
display "NGRCV_TX = " %20.6f f96
* f97 = NGRCV_US; expected 63578300000.0
quietly summarize value if role == "NGRCV_US"
assert r(N) == 1
scalar f97 = r(mean)
display "NGRCV_US = " %20.6f f97
* f98 = NGRCV_UT; expected 974500000.0
quietly summarize value if role == "NGRCV_UT"
assert r(N) == 1
scalar f98 = r(mean)
display "NGRCV_UT = " %20.6f f98
* f99 = NGRCV_VA; expected 1158800000.0
quietly summarize value if role == "NGRCV_VA"
assert r(N) == 1
scalar f99 = r(mean)
display "NGRCV_VA = " %20.6f f99
* f100 = NGRCV_VT; expected 61400000.0
quietly summarize value if role == "NGRCV_VT"
assert r(N) == 1
scalar f100 = r(mean)
display "NGRCV_VT = " %20.6f f100
* f101 = NGRCV_WA; expected 1075100000.0
quietly summarize value if role == "NGRCV_WA"
assert r(N) == 1
scalar f101 = r(mean)
display "NGRCV_WA = " %20.6f f101
* f102 = NGRCV_WI; expected 1248100000.0
quietly summarize value if role == "NGRCV_WI"
assert r(N) == 1
scalar f102 = r(mean)
display "NGRCV_WI = " %20.6f f102
* f103 = NGRCV_WV; expected 319800000.0
quietly summarize value if role == "NGRCV_WV"
assert r(N) == 1
scalar f103 = r(mean)
display "NGRCV_WV = " %20.6f f103
* f104 = NGRCV_WY; expected 150400000.0
quietly summarize value if role == "NGRCV_WY"
assert r(N) == 1
scalar f104 = r(mean)
display "NGRCV_WY = " %20.6f f104
* f105 = PARCV_AK; expected 214900000.0
quietly summarize value if role == "PARCV_AK"
assert r(N) == 1
scalar f105 = r(mean)
display "PARCV_AK = " %20.6f f105
* f106 = PARCV_AL; expected 101500000.0
quietly summarize value if role == "PARCV_AL"
assert r(N) == 1
scalar f106 = r(mean)
display "PARCV_AL = " %20.6f f106
* f107 = PARCV_AR; expected 113700000.0
quietly summarize value if role == "PARCV_AR"
assert r(N) == 1
scalar f107 = r(mean)
display "PARCV_AR = " %20.6f f107
* f108 = PARCV_AZ; expected 143800000.0
quietly summarize value if role == "PARCV_AZ"
assert r(N) == 1
scalar f108 = r(mean)
display "PARCV_AZ = " %20.6f f108
* f109 = PARCV_CA; expected 703700000.0
quietly summarize value if role == "PARCV_CA"
assert r(N) == 1
scalar f109 = r(mean)
display "PARCV_CA = " %20.6f f109
* f110 = PARCV_CO; expected 296400000.0
quietly summarize value if role == "PARCV_CO"
assert r(N) == 1
scalar f110 = r(mean)
display "PARCV_CO = " %20.6f f110
* f111 = PARCV_CT; expected 1493000000.0
quietly summarize value if role == "PARCV_CT"
assert r(N) == 1
scalar f111 = r(mean)
display "PARCV_CT = " %20.6f f111
* f112 = PARCV_DC; expected 18200000.0
quietly summarize value if role == "PARCV_DC"
assert r(N) == 1
scalar f112 = r(mean)
display "PARCV_DC = " %20.6f f112
* f113 = PARCV_DE; expected 137600000.0
quietly summarize value if role == "PARCV_DE"
assert r(N) == 1
scalar f113 = r(mean)
display "PARCV_DE = " %20.6f f113
* f114 = PARCV_FL; expected 246200000.0
quietly summarize value if role == "PARCV_FL"
assert r(N) == 1
scalar f114 = r(mean)
display "PARCV_FL = " %20.6f f114
* f115 = PARCV_GA; expected 268100000.0
quietly summarize value if role == "PARCV_GA"
assert r(N) == 1
scalar f115 = r(mean)
display "PARCV_GA = " %20.6f f115
* f116 = PARCV_HI; expected 23600000.0
quietly summarize value if role == "PARCV_HI"
assert r(N) == 1
scalar f116 = r(mean)
display "PARCV_HI = " %20.6f f116
* f117 = PARCV_IA; expected 344700000.0
quietly summarize value if role == "PARCV_IA"
assert r(N) == 1
scalar f117 = r(mean)
display "PARCV_IA = " %20.6f f117
* f118 = PARCV_ID; expected 179700000.0
quietly summarize value if role == "PARCV_ID"
assert r(N) == 1
scalar f118 = r(mean)
display "PARCV_ID = " %20.6f f118
* f119 = PARCV_IL; expected 545400000.0
quietly summarize value if role == "PARCV_IL"
assert r(N) == 1
scalar f119 = r(mean)
display "PARCV_IL = " %20.6f f119
* f120 = PARCV_IN; expected 338900000.0
quietly summarize value if role == "PARCV_IN"
assert r(N) == 1
scalar f120 = r(mean)
display "PARCV_IN = " %20.6f f120
* f121 = PARCV_KS; expected 140500000.0
quietly summarize value if role == "PARCV_KS"
assert r(N) == 1
scalar f121 = r(mean)
display "PARCV_KS = " %20.6f f121
* f122 = PARCV_KY; expected 203200000.0
quietly summarize value if role == "PARCV_KY"
assert r(N) == 1
scalar f122 = r(mean)
display "PARCV_KY = " %20.6f f122
* f123 = PARCV_LA; expected 57000000.0
quietly summarize value if role == "PARCV_LA"
assert r(N) == 1
scalar f123 = r(mean)
display "PARCV_LA = " %20.6f f123
* f124 = PARCV_MA; expected 2008800000.0
quietly summarize value if role == "PARCV_MA"
assert r(N) == 1
scalar f124 = r(mean)
display "PARCV_MA = " %20.6f f124
* f125 = PARCV_MD; expected 562600000.0
quietly summarize value if role == "PARCV_MD"
assert r(N) == 1
scalar f125 = r(mean)
display "PARCV_MD = " %20.6f f125
* f126 = PARCV_ME; expected 945100000.0
quietly summarize value if role == "PARCV_ME"
assert r(N) == 1
scalar f126 = r(mean)
display "PARCV_ME = " %20.6f f126
* f127 = PARCV_MI; expected 761400000.0
quietly summarize value if role == "PARCV_MI"
assert r(N) == 1
scalar f127 = r(mean)
display "PARCV_MI = " %20.6f f127
* f128 = PARCV_MN; expected 609900000.0
quietly summarize value if role == "PARCV_MN"
assert r(N) == 1
scalar f128 = r(mean)
display "PARCV_MN = " %20.6f f128
* f129 = PARCV_MO; expected 352300000.0
quietly summarize value if role == "PARCV_MO"
assert r(N) == 1
scalar f129 = r(mean)
display "PARCV_MO = " %20.6f f129
* f130 = PARCV_MS; expected 141400000.0
quietly summarize value if role == "PARCV_MS"
assert r(N) == 1
scalar f130 = r(mean)
display "PARCV_MS = " %20.6f f130
* f131 = PARCV_MT; expected 162800000.0
quietly summarize value if role == "PARCV_MT"
assert r(N) == 1
scalar f131 = r(mean)
display "PARCV_MT = " %20.6f f131
* f132 = PARCV_NC; expected 716200000.0
quietly summarize value if role == "PARCV_NC"
assert r(N) == 1
scalar f132 = r(mean)
display "PARCV_NC = " %20.6f f132
* f133 = PARCV_ND; expected 116800000.0
quietly summarize value if role == "PARCV_ND"
assert r(N) == 1
scalar f133 = r(mean)
display "PARCV_ND = " %20.6f f133
* f134 = PARCV_NE; expected 73200000.0
quietly summarize value if role == "PARCV_NE"
assert r(N) == 1
scalar f134 = r(mean)
display "PARCV_NE = " %20.6f f134
* f135 = PARCV_NH; expected 830000000.0
quietly summarize value if role == "PARCV_NH"
assert r(N) == 1
scalar f135 = r(mean)
display "PARCV_NH = " %20.6f f135
* f136 = PARCV_NJ; expected 693700000.0
quietly summarize value if role == "PARCV_NJ"
assert r(N) == 1
scalar f136 = r(mean)
display "PARCV_NJ = " %20.6f f136
* f137 = PARCV_NM; expected 120500000.0
quietly summarize value if role == "PARCV_NM"
assert r(N) == 1
scalar f137 = r(mean)
display "PARCV_NM = " %20.6f f137
* f138 = PARCV_NV; expected 68000000.0
quietly summarize value if role == "PARCV_NV"
assert r(N) == 1
scalar f138 = r(mean)
display "PARCV_NV = " %20.6f f138
* f139 = PARCV_NY; expected 3222400000.0
quietly summarize value if role == "PARCV_NY"
assert r(N) == 1
scalar f139 = r(mean)
display "PARCV_NY = " %20.6f f139
* f140 = PARCV_OH; expected 642000000.0
quietly summarize value if role == "PARCV_OH"
assert r(N) == 1
scalar f140 = r(mean)
display "PARCV_OH = " %20.6f f140
* f141 = PARCV_OK; expected 115100000.0
quietly summarize value if role == "PARCV_OK"
assert r(N) == 1
scalar f141 = r(mean)
display "PARCV_OK = " %20.6f f141
* f142 = PARCV_OR; expected 114600000.0
quietly summarize value if role == "PARCV_OR"
assert r(N) == 1
scalar f142 = r(mean)
display "PARCV_OR = " %20.6f f142
* f143 = PARCV_PA; expected 2323900000.0
quietly summarize value if role == "PARCV_PA"
assert r(N) == 1
scalar f143 = r(mean)
display "PARCV_PA = " %20.6f f143
* f144 = PARCV_RI; expected 387200000.0
quietly summarize value if role == "PARCV_RI"
assert r(N) == 1
scalar f144 = r(mean)
display "PARCV_RI = " %20.6f f144
* f145 = PARCV_SC; expected 159400000.0
quietly summarize value if role == "PARCV_SC"
assert r(N) == 1
scalar f145 = r(mean)
display "PARCV_SC = " %20.6f f145
* f146 = PARCV_SD; expected 77200000.0
quietly summarize value if role == "PARCV_SD"
assert r(N) == 1
scalar f146 = r(mean)
display "PARCV_SD = " %20.6f f146
* f147 = PARCV_TN; expected 161700000.0
quietly summarize value if role == "PARCV_TN"
assert r(N) == 1
scalar f147 = r(mean)
display "PARCV_TN = " %20.6f f147
* f148 = PARCV_TX; expected 436200000.0
quietly summarize value if role == "PARCV_TX"
assert r(N) == 1
scalar f148 = r(mean)
display "PARCV_TX = " %20.6f f148
* f149 = PARCV_US; expected 23711300000.0
quietly summarize value if role == "PARCV_US"
assert r(N) == 1
scalar f149 = r(mean)
display "PARCV_US = " %20.6f f149
* f150 = PARCV_UT; expected 60800000.0
quietly summarize value if role == "PARCV_UT"
assert r(N) == 1
scalar f150 = r(mean)
display "PARCV_UT = " %20.6f f150
* f151 = PARCV_VA; expected 726700000.0
quietly summarize value if role == "PARCV_VA"
assert r(N) == 1
scalar f151 = r(mean)
display "PARCV_VA = " %20.6f f151
* f152 = PARCV_VT; expected 427800000.0
quietly summarize value if role == "PARCV_VT"
assert r(N) == 1
scalar f152 = r(mean)
display "PARCV_VT = " %20.6f f152
* f153 = PARCV_WA; expected 333400000.0
quietly summarize value if role == "PARCV_WA"
assert r(N) == 1
scalar f153 = r(mean)
display "PARCV_WA = " %20.6f f153
* f154 = PARCV_WI; expected 574800000.0
quietly summarize value if role == "PARCV_WI"
assert r(N) == 1
scalar f154 = r(mean)
display "PARCV_WI = " %20.6f f154
* f155 = PARCV_WV; expected 138200000.0
quietly summarize value if role == "PARCV_WV"
assert r(N) == 1
scalar f155 = r(mean)
display "PARCV_WV = " %20.6f f155
* f156 = PARCV_WY; expected 77000000.0
quietly summarize value if role == "PARCV_WY"
assert r(N) == 1
scalar f156 = r(mean)
display "PARCV_WY = " %20.6f f156
* f157 = TERCV_AK; expected 992200000.0
quietly summarize value if role == "TERCV_AK"
assert r(N) == 1
scalar f157 = r(mean)
display "TERCV_AK = " %20.6f f157
* f158 = TERCV_AL; expected 5659100000.0
quietly summarize value if role == "TERCV_AL"
assert r(N) == 1
scalar f158 = r(mean)
display "TERCV_AL = " %20.6f f158
* f159 = TERCV_AR; expected 2870700000.0
quietly summarize value if role == "TERCV_AR"
assert r(N) == 1
scalar f159 = r(mean)
display "TERCV_AR = " %20.6f f159
* f160 = TERCV_AZ; expected 7039100000.0
quietly summarize value if role == "TERCV_AZ"
assert r(N) == 1
scalar f160 = r(mean)
display "TERCV_AZ = " %20.6f f160
* f161 = TERCV_CA; expected 36289100000.0
quietly summarize value if role == "TERCV_CA"
assert r(N) == 1
scalar f161 = r(mean)
display "TERCV_CA = " %20.6f f161
* f162 = TERCV_CO; expected 4777500000.0
quietly summarize value if role == "TERCV_CO"
assert r(N) == 1
scalar f162 = r(mean)
display "TERCV_CO = " %20.6f f162
* f163 = TERCV_CT; expected 6055800000.0
quietly summarize value if role == "TERCV_CT"
assert r(N) == 1
scalar f163 = r(mean)
display "TERCV_CT = " %20.6f f163
* f164 = TERCV_DC; expected 620800000.0
quietly summarize value if role == "TERCV_DC"
assert r(N) == 1
scalar f164 = r(mean)
display "TERCV_DC = " %20.6f f164
* f165 = TERCV_DE; expected 1160600000.0
quietly summarize value if role == "TERCV_DE"
assert r(N) == 1
scalar f165 = r(mean)
display "TERCV_DE = " %20.6f f165
* f166 = TERCV_FL; expected 20324000000.0
quietly summarize value if role == "TERCV_FL"
assert r(N) == 1
scalar f166 = r(mean)
display "TERCV_FL = " %20.6f f166
* f167 = TERCV_GA; expected 11419100000.0
quietly summarize value if role == "TERCV_GA"
assert r(N) == 1
scalar f167 = r(mean)
display "TERCV_GA = " %20.6f f167
* f168 = TERCV_HI; expected 1190500000.0
quietly summarize value if role == "TERCV_HI"
assert r(N) == 1
scalar f168 = r(mean)
display "TERCV_HI = " %20.6f f168
* f169 = TERCV_IA; expected 2873300000.0
quietly summarize value if role == "TERCV_IA"
assert r(N) == 1
scalar f169 = r(mean)
display "TERCV_IA = " %20.6f f169
* f170 = TERCV_ID; expected 1625800000.0
quietly summarize value if role == "TERCV_ID"
assert r(N) == 1
scalar f170 = r(mean)
display "TERCV_ID = " %20.6f f170
* f171 = TERCV_IL; expected 11519600000.0
quietly summarize value if role == "TERCV_IL"
assert r(N) == 1
scalar f171 = r(mean)
display "TERCV_IL = " %20.6f f171
* f172 = TERCV_IN; expected 6509500000.0
quietly summarize value if role == "TERCV_IN"
assert r(N) == 1
scalar f172 = r(mean)
display "TERCV_IN = " %20.6f f172
* f173 = TERCV_KS; expected 2813200000.0
quietly summarize value if role == "TERCV_KS"
assert r(N) == 1
scalar f173 = r(mean)
display "TERCV_KS = " %20.6f f173
* f174 = TERCV_KY; expected 4124600000.0
quietly summarize value if role == "TERCV_KY"
assert r(N) == 1
scalar f174 = r(mean)
display "TERCV_KY = " %20.6f f174
* f175 = TERCV_LA; expected 4211200000.0
quietly summarize value if role == "TERCV_LA"
assert r(N) == 1
scalar f175 = r(mean)
display "TERCV_LA = " %20.6f f175
* f176 = TERCV_MA; expected 10383900000.0
quietly summarize value if role == "TERCV_MA"
assert r(N) == 1
scalar f176 = r(mean)
display "TERCV_MA = " %20.6f f176
* f177 = TERCV_MD; expected 6650000000.0
quietly summarize value if role == "TERCV_MD"
assert r(N) == 1
scalar f177 = r(mean)
display "TERCV_MD = " %20.6f f177
* f178 = TERCV_ME; expected 2235400000.0
quietly summarize value if role == "TERCV_ME"
assert r(N) == 1
scalar f178 = r(mean)
display "TERCV_ME = " %20.6f f178
* f179 = TERCV_MI; expected 10261800000.0
quietly summarize value if role == "TERCV_MI"
assert r(N) == 1
scalar f179 = r(mean)
display "TERCV_MI = " %20.6f f179
* f180 = TERCV_MN; expected 5332800000.0
quietly summarize value if role == "TERCV_MN"
assert r(N) == 1
scalar f180 = r(mean)
display "TERCV_MN = " %20.6f f180
* f181 = TERCV_MO; expected 6366000000.0
quietly summarize value if role == "TERCV_MO"
assert r(N) == 1
scalar f181 = r(mean)
display "TERCV_MO = " %20.6f f181
* f182 = TERCV_MS; expected 2934400000.0
quietly summarize value if role == "TERCV_MS"
assert r(N) == 1
scalar f182 = r(mean)
display "TERCV_MS = " %20.6f f182
* f183 = TERCV_MT; expected 1085500000.0
quietly summarize value if role == "TERCV_MT"
assert r(N) == 1
scalar f183 = r(mean)
display "TERCV_MT = " %20.6f f183
* f184 = TERCV_NC; expected 10598700000.0
quietly summarize value if role == "TERCV_NC"
assert r(N) == 1
scalar f184 = r(mean)
display "TERCV_NC = " %20.6f f184
* f185 = TERCV_ND; expected 787500000.0
quietly summarize value if role == "TERCV_ND"
assert r(N) == 1
scalar f185 = r(mean)
display "TERCV_ND = " %20.6f f185
* f186 = TERCV_NE; expected 1632400000.0
quietly summarize value if role == "TERCV_NE"
assert r(N) == 1
scalar f186 = r(mean)
display "TERCV_NE = " %20.6f f186
* f187 = TERCV_NH; expected 2135100000.0
quietly summarize value if role == "TERCV_NH"
assert r(N) == 1
scalar f187 = r(mean)
display "TERCV_NH = " %20.6f f187
* f188 = TERCV_NJ; expected 9375700000.0
quietly summarize value if role == "TERCV_NJ"
assert r(N) == 1
scalar f188 = r(mean)
display "TERCV_NJ = " %20.6f f188
* f189 = TERCV_NM; expected 1518700000.0
quietly summarize value if role == "TERCV_NM"
assert r(N) == 1
scalar f189 = r(mean)
display "TERCV_NM = " %20.6f f189
* f190 = TERCV_NV; expected 3097600000.0
quietly summarize value if role == "TERCV_NV"
assert r(N) == 1
scalar f190 = r(mean)
display "TERCV_NV = " %20.6f f190
* f191 = TERCV_NY; expected 22392300000.0
quietly summarize value if role == "TERCV_NY"
assert r(N) == 1
scalar f191 = r(mean)
display "TERCV_NY = " %20.6f f191
* f192 = TERCV_OH; expected 12463700000.0
quietly summarize value if role == "TERCV_OH"
assert r(N) == 1
scalar f192 = r(mean)
display "TERCV_OH = " %20.6f f192
* f193 = TERCV_OK; expected 3864200000.0
quietly summarize value if role == "TERCV_OK"
assert r(N) == 1
scalar f193 = r(mean)
display "TERCV_OK = " %20.6f f193
* f194 = TERCV_OR; expected 3795000000.0
quietly summarize value if role == "TERCV_OR"
assert r(N) == 1
scalar f194 = r(mean)
display "TERCV_OR = " %20.6f f194
* f195 = TERCV_PA; expected 14984700000.0
quietly summarize value if role == "TERCV_PA"
assert r(N) == 1
scalar f195 = r(mean)
display "TERCV_PA = " %20.6f f195
* f196 = TERCV_RI; expected 1669200000.0
quietly summarize value if role == "TERCV_RI"
assert r(N) == 1
scalar f196 = r(mean)
display "TERCV_RI = " %20.6f f196
* f197 = TERCV_SC; expected 5360800000.0
quietly summarize value if role == "TERCV_SC"
assert r(N) == 1
scalar f197 = r(mean)
display "TERCV_SC = " %20.6f f197
* f198 = TERCV_SD; expected 861500000.0
quietly summarize value if role == "TERCV_SD"
assert r(N) == 1
scalar f198 = r(mean)
display "TERCV_SD = " %20.6f f198
* f199 = TERCV_TN; expected 6339200000.0
quietly summarize value if role == "TERCV_TN"
assert r(N) == 1
scalar f199 = r(mean)
display "TERCV_TN = " %20.6f f199
* f200 = TERCV_TX; expected 28659300000.0
quietly summarize value if role == "TERCV_TX"
assert r(N) == 1
scalar f200 = r(mean)
display "TERCV_TX = " %20.6f f200
* f201 = TERCV_US; expected 333267900000.0
quietly summarize value if role == "TERCV_US"
assert r(N) == 1
scalar f201 = r(mean)
display "TERCV_US = " %20.6f f201
* f202 = TERCV_UT; expected 2500000000.0
quietly summarize value if role == "TERCV_UT"
assert r(N) == 1
scalar f202 = r(mean)
display "TERCV_UT = " %20.6f f202
* f203 = TERCV_VA; expected 8487000000.0
quietly summarize value if role == "TERCV_VA"
assert r(N) == 1
scalar f203 = r(mean)
display "TERCV_VA = " %20.6f f203
* f204 = TERCV_VT; expected 999900000.0
quietly summarize value if role == "TERCV_VT"
assert r(N) == 1
scalar f204 = r(mean)
display "TERCV_VT = " %20.6f f204
* f205 = TERCV_WA; expected 6069600000.0
quietly summarize value if role == "TERCV_WA"
assert r(N) == 1
scalar f205 = r(mean)
display "TERCV_WA = " %20.6f f205
* f206 = TERCV_WI; expected 5659100000.0
quietly summarize value if role == "TERCV_WI"
assert r(N) == 1
scalar f206 = r(mean)
display "TERCV_WI = " %20.6f f206
* f207 = TERCV_WV; expected 2086000000.0
quietly summarize value if role == "TERCV_WV"
assert r(N) == 1
scalar f207 = r(mean)
display "TERCV_WV = " %20.6f f207
* f208 = TERCV_WY; expected 605300000.0
quietly summarize value if role == "TERCV_WY"
assert r(N) == 1
scalar f208 = r(mean)
display "TERCV_WY = " %20.6f f208
* f209 = WDRCV_AK; expected 13400000.0
quietly summarize value if role == "WDRCV_AK"
assert r(N) == 1
scalar f209 = r(mean)
display "WDRCV_AK = " %20.6f f209
* f210 = WDRCV_AL; expected 15100000.0
quietly summarize value if role == "WDRCV_AL"
assert r(N) == 1
scalar f210 = r(mean)
display "WDRCV_AL = " %20.6f f210
* f211 = WDRCV_AR; expected 24800000.0
quietly summarize value if role == "WDRCV_AR"
assert r(N) == 1
scalar f211 = r(mean)
display "WDRCV_AR = " %20.6f f211
* f212 = WDRCV_AZ; expected 22200000.0
quietly summarize value if role == "WDRCV_AZ"
assert r(N) == 1
scalar f212 = r(mean)
display "WDRCV_AZ = " %20.6f f212
* f213 = WDRCV_CA; expected 112500000.0
quietly summarize value if role == "WDRCV_CA"
assert r(N) == 1
scalar f213 = r(mean)
display "WDRCV_CA = " %20.6f f213
* f214 = WDRCV_CO; expected 31300000.0
quietly summarize value if role == "WDRCV_CO"
assert r(N) == 1
scalar f214 = r(mean)
display "WDRCV_CO = " %20.6f f214
* f215 = WDRCV_CT; expected 40900000.0
quietly summarize value if role == "WDRCV_CT"
assert r(N) == 1
scalar f215 = r(mean)
display "WDRCV_CT = " %20.6f f215
* f216 = WDRCV_DC; expected 0.0
quietly summarize value if role == "WDRCV_DC"
assert r(N) == 1
scalar f216 = r(mean)
display "WDRCV_DC = " %20.6f f216
* f217 = WDRCV_DE; expected 2300000.0
quietly summarize value if role == "WDRCV_DE"
assert r(N) == 1
scalar f217 = r(mean)
display "WDRCV_DE = " %20.6f f217
* f218 = WDRCV_FL; expected 1100000.0
quietly summarize value if role == "WDRCV_FL"
assert r(N) == 1
scalar f218 = r(mean)
display "WDRCV_FL = " %20.6f f218
* f219 = WDRCV_GA; expected 19100000.0
quietly summarize value if role == "WDRCV_GA"
assert r(N) == 1
scalar f219 = r(mean)
display "WDRCV_GA = " %20.6f f219
* f220 = WDRCV_HI; expected 200000.0
quietly summarize value if role == "WDRCV_HI"
assert r(N) == 1
scalar f220 = r(mean)
display "WDRCV_HI = " %20.6f f220
* f221 = WDRCV_IA; expected 13300000.0
quietly summarize value if role == "WDRCV_IA"
assert r(N) == 1
scalar f221 = r(mean)
display "WDRCV_IA = " %20.6f f221
* f222 = WDRCV_ID; expected 31200000.0
quietly summarize value if role == "WDRCV_ID"
assert r(N) == 1
scalar f222 = r(mean)
display "WDRCV_ID = " %20.6f f222
* f223 = WDRCV_IL; expected 29700000.0
quietly summarize value if role == "WDRCV_IL"
assert r(N) == 1
scalar f223 = r(mean)
display "WDRCV_IL = " %20.6f f223
* f224 = WDRCV_IN; expected 24200000.0
quietly summarize value if role == "WDRCV_IN"
assert r(N) == 1
scalar f224 = r(mean)
display "WDRCV_IN = " %20.6f f224
* f225 = WDRCV_KS; expected 8200000.0
quietly summarize value if role == "WDRCV_KS"
assert r(N) == 1
scalar f225 = r(mean)
display "WDRCV_KS = " %20.6f f225
* f226 = WDRCV_KY; expected 17600000.0
quietly summarize value if role == "WDRCV_KY"
assert r(N) == 1
scalar f226 = r(mean)
display "WDRCV_KY = " %20.6f f226
* f227 = WDRCV_LA; expected 1800000.0
quietly summarize value if role == "WDRCV_LA"
assert r(N) == 1
scalar f227 = r(mean)
display "WDRCV_LA = " %20.6f f227
* f228 = WDRCV_MA; expected 49800000.0
quietly summarize value if role == "WDRCV_MA"
assert r(N) == 1
scalar f228 = r(mean)
display "WDRCV_MA = " %20.6f f228
* f229 = WDRCV_MD; expected 21500000.0
quietly summarize value if role == "WDRCV_MD"
assert r(N) == 1
scalar f229 = r(mean)
display "WDRCV_MD = " %20.6f f229
* f230 = WDRCV_ME; expected 43800000.0
quietly summarize value if role == "WDRCV_ME"
assert r(N) == 1
scalar f230 = r(mean)
display "WDRCV_ME = " %20.6f f230
* f231 = WDRCV_MI; expected 88900000.0
quietly summarize value if role == "WDRCV_MI"
assert r(N) == 1
scalar f231 = r(mean)
display "WDRCV_MI = " %20.6f f231
* f232 = WDRCV_MN; expected 47000000.0
quietly summarize value if role == "WDRCV_MN"
assert r(N) == 1
scalar f232 = r(mean)
display "WDRCV_MN = " %20.6f f232
* f233 = WDRCV_MO; expected 26500000.0
quietly summarize value if role == "WDRCV_MO"
assert r(N) == 1
scalar f233 = r(mean)
display "WDRCV_MO = " %20.6f f233
* f234 = WDRCV_MS; expected 4800000.0
quietly summarize value if role == "WDRCV_MS"
assert r(N) == 1
scalar f234 = r(mean)
display "WDRCV_MS = " %20.6f f234
* f235 = WDRCV_MT; expected 28000000.0
quietly summarize value if role == "WDRCV_MT"
assert r(N) == 1
scalar f235 = r(mean)
display "WDRCV_MT = " %20.6f f235
* f236 = WDRCV_NC; expected 26500000.0
quietly summarize value if role == "WDRCV_NC"
assert r(N) == 1
scalar f236 = r(mean)
display "WDRCV_NC = " %20.6f f236
* f237 = WDRCV_ND; expected 1100000.0
quietly summarize value if role == "WDRCV_ND"
assert r(N) == 1
scalar f237 = r(mean)
display "WDRCV_ND = " %20.6f f237
* f238 = WDRCV_NE; expected 5300000.0
quietly summarize value if role == "WDRCV_NE"
assert r(N) == 1
scalar f238 = r(mean)
display "WDRCV_NE = " %20.6f f238
* f239 = WDRCV_NH; expected 41000000.0
quietly summarize value if role == "WDRCV_NH"
assert r(N) == 1
scalar f239 = r(mean)
display "WDRCV_NH = " %20.6f f239
* f240 = WDRCV_NJ; expected 33600000.0
quietly summarize value if role == "WDRCV_NJ"
assert r(N) == 1
scalar f240 = r(mean)
display "WDRCV_NJ = " %20.6f f240
* f241 = WDRCV_NM; expected 30800000.0
quietly summarize value if role == "WDRCV_NM"
assert r(N) == 1
scalar f241 = r(mean)
display "WDRCV_NM = " %20.6f f241
* f242 = WDRCV_NV; expected 11900000.0
quietly summarize value if role == "WDRCV_NV"
assert r(N) == 1
scalar f242 = r(mean)
display "WDRCV_NV = " %20.6f f242
* f243 = WDRCV_NY; expected 106300000.0
quietly summarize value if role == "WDRCV_NY"
assert r(N) == 1
scalar f243 = r(mean)
display "WDRCV_NY = " %20.6f f243
* f244 = WDRCV_OH; expected 77000000.0
quietly summarize value if role == "WDRCV_OH"
assert r(N) == 1
scalar f244 = r(mean)
display "WDRCV_OH = " %20.6f f244
* f245 = WDRCV_OK; expected 23800000.0
quietly summarize value if role == "WDRCV_OK"
assert r(N) == 1
scalar f245 = r(mean)
display "WDRCV_OK = " %20.6f f245
* f246 = WDRCV_OR; expected 69300000.0
quietly summarize value if role == "WDRCV_OR"
assert r(N) == 1
scalar f246 = r(mean)
display "WDRCV_OR = " %20.6f f246
* f247 = WDRCV_PA; expected 136300000.0
quietly summarize value if role == "WDRCV_PA"
assert r(N) == 1
scalar f247 = r(mean)
display "WDRCV_PA = " %20.6f f247
* f248 = WDRCV_RI; expected 8300000.0
quietly summarize value if role == "WDRCV_RI"
assert r(N) == 1
scalar f248 = r(mean)
display "WDRCV_RI = " %20.6f f248
* f249 = WDRCV_SC; expected 5000000.0
quietly summarize value if role == "WDRCV_SC"
assert r(N) == 1
scalar f249 = r(mean)
display "WDRCV_SC = " %20.6f f249
* f250 = WDRCV_SD; expected 5100000.0
quietly summarize value if role == "WDRCV_SD"
assert r(N) == 1
scalar f250 = r(mean)
display "WDRCV_SD = " %20.6f f250
* f251 = WDRCV_TN; expected 18800000.0
quietly summarize value if role == "WDRCV_TN"
assert r(N) == 1
scalar f251 = r(mean)
display "WDRCV_TN = " %20.6f f251
* f252 = WDRCV_TX; expected 27100000.0
quietly summarize value if role == "WDRCV_TX"
assert r(N) == 1
scalar f252 = r(mean)
display "WDRCV_TX = " %20.6f f252
* f253 = WDRCV_US; expected 1611000000.0
quietly summarize value if role == "WDRCV_US"
assert r(N) == 1
scalar f253 = r(mean)
display "WDRCV_US = " %20.6f f253
* f254 = WDRCV_UT; expected 20200000.0
quietly summarize value if role == "WDRCV_UT"
assert r(N) == 1
scalar f254 = r(mean)
display "WDRCV_UT = " %20.6f f254
* f255 = WDRCV_VA; expected 77500000.0
quietly summarize value if role == "WDRCV_VA"
assert r(N) == 1
scalar f255 = r(mean)
display "WDRCV_VA = " %20.6f f255
* f256 = WDRCV_VT; expected 22300000.0
quietly summarize value if role == "WDRCV_VT"
assert r(N) == 1
scalar f256 = r(mean)
display "WDRCV_VT = " %20.6f f256
* f257 = WDRCV_WA; expected 65200000.0
quietly summarize value if role == "WDRCV_WA"
assert r(N) == 1
scalar f257 = r(mean)
display "WDRCV_WA = " %20.6f f257
* f258 = WDRCV_WI; expected 52700000.0
quietly summarize value if role == "WDRCV_WI"
assert r(N) == 1
scalar f258 = r(mean)
display "WDRCV_WI = " %20.6f f258
* f259 = WDRCV_WV; expected 19000000.0
quietly summarize value if role == "WDRCV_WV"
assert r(N) == 1
scalar f259 = r(mean)
display "WDRCV_WV = " %20.6f f259
* f260 = WDRCV_WY; expected 7800000.0
quietly summarize value if role == "WDRCV_WY"
assert r(N) == 1
scalar f260 = r(mean)
display "WDRCV_WY = " %20.6f f260
* f261 = el_share_AK; expected 51.804071759725865
scalar f261 = f1/f157*100
display "el_share_AK = " %20.6f f261
* f262 = ng_share_AK; expected 25.186454343882282
scalar f262 = f53/f157*100
display "ng_share_AK = " %20.6f f262
* f263 = pa_share_AK; expected 21.658939729893167
scalar f263 = f105/f157*100
display "pa_share_AK = " %20.6f f263
* f264 = el_share_AL; expected 88.23134420667597
scalar f264 = f2/f158*100
display "el_share_AL = " %20.6f f264
* f265 = ng_share_AL; expected 9.710024562209538
scalar f265 = f54/f158*100
display "ng_share_AL = " %20.6f f265
* f266 = pa_share_AL; expected 1.7935714159495326
scalar f266 = f106/f158*100
display "pa_share_AL = " %20.6f f266
* f267 = el_share_AR; expected 79.72619918486781
scalar f267 = f3/f159*100
display "el_share_AR = " %20.6f f267
* f268 = ng_share_AR; expected 15.449193576479603
scalar f268 = f55/f159*100
display "ng_share_AR = " %20.6f f268
* f269 = pa_share_AR; expected 3.9607064479046925
scalar f269 = f107/f159*100
display "pa_share_AR = " %20.6f f269
* f270 = el_share_AZ; expected 85.62884459661036
scalar f270 = f4/f160*100
display "el_share_AZ = " %20.6f f270
* f271 = ng_share_AZ; expected 12.012899376340727
scalar f271 = f56/f160*100
display "ng_share_AZ = " %20.6f f271
* f272 = pa_share_AZ; expected 2.0428747993351424
scalar f272 = f108/f160*100
display "pa_share_AZ = " %20.6f f272
* f273 = el_share_CA; expected 75.62518772854658
scalar f273 = f5/f161*100
display "el_share_CA = " %20.6f f273
* f274 = ng_share_CA; expected 22.12592762013938
scalar f274 = f57/f161*100
display "ng_share_CA = " %20.6f f274
* f275 = pa_share_CA; expected 1.9391497722456605
scalar f275 = f109/f161*100
display "pa_share_CA = " %20.6f f275
* f276 = el_share_CO; expected 64.61119832548404
scalar f276 = f6/f162*100
display "el_share_CO = " %20.6f f276
* f277 = ng_share_CO; expected 28.529565672422812
scalar f277 = f58/f162*100
display "ng_share_CO = " %20.6f f277
* f278 = pa_share_CO; expected 6.204081632653061
scalar f278 = f110/f162*100
display "pa_share_CO = " %20.6f f278
* f279 = el_share_CT; expected 61.432015588361566
scalar f279 = f7/f163*100
display "el_share_CT = " %20.6f f279
* f280 = ng_share_CT; expected 13.238548168697777
scalar f280 = f59/f163*100
display "ng_share_CT = " %20.6f f280
* f281 = pa_share_CT; expected 24.654050662175106
scalar f281 = f111/f163*100
display "pa_share_CT = " %20.6f f281
* f282 = el_share_DC; expected 69.76481958762886
scalar f282 = f8/f164*100
display "el_share_DC = " %20.6f f282
* f283 = ng_share_DC; expected 27.303479381443296
scalar f283 = f60/f164*100
display "ng_share_DC = " %20.6f f283
* f284 = pa_share_DC; expected 2.931701030927835
scalar f284 = f112/f164*100
display "pa_share_DC = " %20.6f f284
* f285 = el_share_DE; expected 73.86696536274341
scalar f285 = f9/f165*100
display "el_share_DE = " %20.6f f285
* f286 = ng_share_DE; expected 14.078924694123728
scalar f286 = f61/f165*100
display "ng_share_DE = " %20.6f f286
* f287 = pa_share_DE; expected 11.855936584525246
scalar f287 = f113/f165*100
display "pa_share_DE = " %20.6f f287
* f288 = el_share_FL; expected 96.2468018106672
scalar f288 = f10/f166*100
display "el_share_FL = " %20.6f f288
* f289 = ng_share_FL; expected 2.5364101554812044
scalar f289 = f62/f166*100
display "ng_share_FL = " %20.6f f289
* f290 = pa_share_FL; expected 1.2113757134422358
scalar f290 = f114/f166*100
display "pa_share_FL = " %20.6f f290
* f291 = el_share_GA; expected 76.53843122487761
scalar f291 = f11/f167*100
display "el_share_GA = " %20.6f f291
* f292 = ng_share_GA; expected 20.947360124703348
scalar f292 = f63/f167*100
display "ng_share_GA = " %20.6f f292
* f293 = pa_share_GA; expected 2.3478207564519096
scalar f293 = f115/f167*100
display "pa_share_GA = " %20.6f f293
* f294 = el_share_HI; expected 95.472490550189
scalar f294 = f12/f168*100
display "el_share_HI = " %20.6f f294
* f295 = ng_share_HI; expected 2.52834943301134
scalar f295 = f64/f168*100
display "ng_share_HI = " %20.6f f295
* f296 = pa_share_HI; expected 1.982360352792944
scalar f296 = f116/f168*100
display "pa_share_HI = " %20.6f f296
* f297 = el_share_IA; expected 67.49034211533777
scalar f297 = f13/f169*100
display "el_share_IA = " %20.6f f297
* f298 = ng_share_IA; expected 20.05359690947691
scalar f298 = f65/f169*100
display "ng_share_IA = " %20.6f f298
* f299 = pa_share_IA; expected 11.996658893954686
scalar f299 = f117/f169*100
display "pa_share_IA = " %20.6f f299
* f300 = el_share_ID; expected 69.67031615204822
scalar f300 = f14/f170*100
display "el_share_ID = " %20.6f f300
* f301 = ng_share_ID; expected 17.357608561938736
scalar f301 = f66/f170*100
display "ng_share_ID = " %20.6f f301
* f302 = pa_share_ID; expected 11.053020051666872
scalar f302 = f118/f170*100
display "pa_share_ID = " %20.6f f302
* f303 = el_share_IL; expected 61.785999513872014
scalar f303 = f15/f171*100
display "el_share_IL = " %20.6f f303
* f304 = ng_share_IL; expected 33.22163964026529
scalar f304 = f67/f171*100
display "ng_share_IL = " %20.6f f304
* f305 = pa_share_IL; expected 4.734539393728949
scalar f305 = f119/f171*100
display "pa_share_IL = " %20.6f f305
* f306 = el_share_IN; expected 74.96581918734158
scalar f306 = f16/f172*100
display "el_share_IN = " %20.6f f306
* f307 = ng_share_IN; expected 19.45771564636301
scalar f307 = f68/f172*100
display "ng_share_IN = " %20.6f f307
* f308 = pa_share_IN; expected 5.206237038174975
scalar f308 = f120/f172*100
display "pa_share_IN = " %20.6f f308
* f309 = el_share_KS; expected 69.61111901037964
scalar f309 = f17/f173*100
display "el_share_KS = " %20.6f f309
* f310 = ng_share_KS; expected 25.103085454286933
scalar f310 = f69/f173*100
display "ng_share_KS = " %20.6f f310
* f311 = pa_share_KS; expected 4.994312526660032
scalar f311 = f121/f173*100
display "pa_share_KS = " %20.6f f311
* f312 = el_share_KY; expected 80.86359889443825
scalar f312 = f18/f174*100
display "el_share_KY = " %20.6f f312
* f313 = ng_share_KY; expected 13.780730252630558
scalar f313 = f70/f174*100
display "ng_share_KY = " %20.6f f313
* f314 = pa_share_KY; expected 4.926538330989672
scalar f314 = f122/f174*100
display "pa_share_KY = " %20.6f f314
* f315 = el_share_LA; expected 86.26994680851064
scalar f315 = f19/f175*100
display "el_share_LA = " %20.6f f315
* f316 = ng_share_LA; expected 12.33377659574468
scalar f316 = f71/f175*100
display "ng_share_LA = " %20.6f f316
* f317 = pa_share_LA; expected 1.353533434650456
scalar f317 = f123/f175*100
display "pa_share_LA = " %20.6f f317
* f318 = el_share_MA; expected 56.50863355771916
scalar f318 = f20/f176*100
display "el_share_MA = " %20.6f f318
* f319 = ng_share_MA; expected 23.66644516992652
scalar f319 = f72/f176*100
display "ng_share_MA = " %20.6f f319
* f320 = pa_share_MA; expected 19.345332678473408
scalar f320 = f124/f176*100
display "pa_share_MA = " %20.6f f320
* f321 = el_share_MD; expected 73.38496240601503
scalar f321 = f21/f177*100
display "el_share_MD = " %20.6f f321
* f322 = ng_share_MD; expected 17.83157894736842
scalar f322 = f73/f177*100
display "ng_share_MD = " %20.6f f322
* f323 = pa_share_MD; expected 8.46015037593985
scalar f323 = f125/f177*100
display "pa_share_MD = " %20.6f f323
* f324 = el_share_ME; expected 53.25221436879306
scalar f324 = f22/f178*100
display "el_share_ME = " %20.6f f324
* f325 = ng_share_ME; expected 2.5096179654647934
scalar f325 = f74/f178*100
display "ng_share_ME = " %20.6f f325
* f326 = pa_share_ME; expected 42.27878679430974
scalar f326 = f126/f178*100
display "pa_share_ME = " %20.6f f326
* f327 = el_share_MI; expected 63.01136252899101
scalar f327 = f23/f179*100
display "el_share_MI = " %20.6f f327
* f328 = ng_share_MI; expected 28.702566801145995
scalar f328 = f75/f179*100
display "ng_share_MI = " %20.6f f328
* f329 = pa_share_MI; expected 7.4197509208910715
scalar f329 = f127/f179*100
display "pa_share_MI = " %20.6f f329
* f330 = el_share_MN; expected 63.92514251425142
scalar f330 = f24/f180*100
display "el_share_MN = " %20.6f f330
* f331 = ng_share_MN; expected 23.754875487548755
scalar f331 = f76/f180*100
display "ng_share_MN = " %20.6f f331
* f332 = pa_share_MN; expected 11.436768676867686
scalar f332 = f128/f180*100
display "pa_share_MN = " %20.6f f332
* f333 = el_share_MO; expected 71.44517750549795
scalar f333 = f25/f181*100
display "el_share_MO = " %20.6f f333
* f334 = ng_share_MO; expected 22.604461200125666
scalar f334 = f77/f181*100
display "ng_share_MO = " %20.6f f334
* f335 = pa_share_MO; expected 5.534087338988376
scalar f335 = f129/f181*100
display "pa_share_MO = " %20.6f f335
* f336 = el_share_MS; expected 84.86913849509268
scalar f336 = f26/f182*100
display "el_share_MS = " %20.6f f336
* f337 = ng_share_MS; expected 10.148582333696837
scalar f337 = f78/f182*100
display "ng_share_MS = " %20.6f f337
* f338 = pa_share_MS; expected 4.818702290076335
scalar f338 = f130/f182*100
display "pa_share_MS = " %20.6f f338
* f339 = el_share_MT; expected 66.49470290188853
scalar f339 = f27/f183*100
display "el_share_MT = " %20.6f f339
* f340 = ng_share_MT; expected 15.92814371257485
scalar f340 = f79/f183*100
display "ng_share_MT = " %20.6f f340
* f341 = pa_share_MT; expected 14.997696913864578
scalar f341 = f131/f183*100
display "pa_share_MT = " %20.6f f341
* f342 = el_share_NC; expected 82.33651296857161
scalar f342 = f28/f184*100
display "el_share_NC = " %20.6f f342
* f343 = ng_share_NC; expected 10.655080340041703
scalar f343 = f80/f184*100
display "ng_share_NC = " %20.6f f343
* f344 = pa_share_NC; expected 6.757432515308482
scalar f344 = f132/f184*100
display "pa_share_NC = " %20.6f f344
* f345 = el_share_ND; expected 71.75873015873016
scalar f345 = f29/f185*100
display "el_share_ND = " %20.6f f345
* f346 = ng_share_ND; expected 13.26984126984127
scalar f346 = f81/f185*100
display "ng_share_ND = " %20.6f f346
* f347 = pa_share_ND; expected 14.831746031746032
scalar f347 = f133/f185*100
display "pa_share_ND = " %20.6f f347
* f348 = el_share_NE; expected 73.40112717471207
scalar f348 = f30/f186*100
display "el_share_NE = " %20.6f f348
* f349 = ng_share_NE; expected 21.79000245037981
scalar f349 = f82/f186*100
display "ng_share_NE = " %20.6f f349
* f350 = pa_share_NE; expected 4.484195050232786
scalar f350 = f134/f186*100
display "pa_share_NE = " %20.6f f350
* f351 = el_share_NH; expected 53.13568451126412
scalar f351 = f31/f187*100
display "el_share_NH = " %20.6f f351
* f352 = ng_share_NH; expected 6.065289681982108
scalar f352 = f83/f187*100
display "ng_share_NH = " %20.6f f352
* f353 = pa_share_NH; expected 38.874057421198074
scalar f353 = f135/f187*100
display "pa_share_NH = " %20.6f f353
* f354 = el_share_NJ; expected 61.261559136917775
scalar f354 = f32/f188*100
display "el_share_NJ = " %20.6f f354
* f355 = ng_share_NJ; expected 30.980086820184095
scalar f355 = f84/f188*100
display "ng_share_NJ = " %20.6f f355
* f356 = pa_share_NJ; expected 7.398914214405325
scalar f356 = f136/f188*100
display "pa_share_NJ = " %20.6f f356
* f357 = el_share_NM; expected 68.69691183248831
scalar f357 = f33/f189*100
display "el_share_NM = " %20.6f f357
* f358 = ng_share_NM; expected 21.340620267333904
scalar f358 = f85/f189*100
display "ng_share_NM = " %20.6f f358
* f359 = pa_share_NM; expected 7.934417593994864
scalar f359 = f137/f189*100
display "pa_share_NM = " %20.6f f359
* f360 = el_share_NV; expected 70.83225723140497
scalar f360 = f34/f190*100
display "el_share_NV = " %20.6f f360
* f361 = ng_share_NV; expected 26.58832644628099
scalar f361 = f86/f190*100
display "ng_share_NV = " %20.6f f361
* f362 = pa_share_NV; expected 2.1952479338842976
scalar f362 = f138/f190*100
display "pa_share_NV = " %20.6f f362
* f363 = el_share_NY; expected 55.484697864891054
scalar f363 = f35/f191*100
display "el_share_NY = " %20.6f f363
* f364 = ng_share_NY; expected 29.65037088642078
scalar f364 = f87/f191*100
display "ng_share_NY = " %20.6f f364
* f365 = pa_share_NY; expected 14.390661075458974
scalar f365 = f139/f191*100
display "pa_share_NY = " %20.6f f365
* f366 = el_share_OH; expected 66.91512151287338
scalar f366 = f36/f192*100
display "el_share_OH = " %20.6f f366
* f367 = ng_share_OH; expected 27.316126029991096
scalar f367 = f88/f192*100
display "ng_share_OH = " %20.6f f367
* f368 = pa_share_OH; expected 5.150958383144652
scalar f368 = f140/f192*100
display "pa_share_OH = " %20.6f f368
* f369 = el_share_OK; expected 77.04311371047046
scalar f369 = f37/f193*100
display "el_share_OK = " %20.6f f369
* f370 = ng_share_OK; expected 19.359763987371252
scalar f370 = f89/f193*100
display "ng_share_OK = " %20.6f f370
* f371 = pa_share_OK; expected 2.9786242948087573
scalar f371 = f141/f193*100
display "pa_share_OK = " %20.6f f371
* f372 = el_share_OR; expected 76.5638998682477
scalar f372 = f38/f194*100
display "el_share_OR = " %20.6f f372
* f373 = ng_share_OR; expected 18.590250329380765
scalar f373 = f90/f194*100
display "ng_share_OR = " %20.6f f373
* f374 = pa_share_OR; expected 3.0197628458498027
scalar f374 = f142/f194*100
display "pa_share_OR = " %20.6f f374
* f375 = el_share_PA; expected 64.3429631557522
scalar f375 = f39/f195*100
display "el_share_PA = " %20.6f f375
* f376 = ng_share_PA; expected 19.238289722183293
scalar f376 = f91/f195*100
display "ng_share_PA = " %20.6f f376
* f377 = pa_share_PA; expected 15.508485321694796
scalar f377 = f143/f195*100
display "pa_share_PA = " %20.6f f377
* f378 = el_share_RI; expected 53.402827701893116
scalar f378 = f40/f196*100
display "el_share_RI = " %20.6f f378
* f379 = ng_share_RI; expected 22.903187155523604
scalar f379 = f92/f196*100
display "ng_share_RI = " %20.6f f379
* f380 = pa_share_RI; expected 23.1967409537503
scalar f380 = f144/f196*100
display "pa_share_RI = " %20.6f f380
* f381 = el_share_SC; expected 86.4068795702134
scalar f381 = f41/f197*100
display "el_share_SC = " %20.6f f381
* f382 = ng_share_SC; expected 10.524548574839576
scalar f382 = f93/f197*100
display "ng_share_SC = " %20.6f f382
* f383 = pa_share_SC; expected 2.9734368004775407
scalar f383 = f145/f197*100
display "pa_share_SC = " %20.6f f383
* f384 = el_share_SD; expected 77.1793383633198
scalar f384 = f42/f198*100
display "el_share_SD = " %20.6f f384
* f385 = ng_share_SD; expected 13.279164248403946
scalar f385 = f94/f198*100
display "ng_share_SD = " %20.6f f385
* f386 = pa_share_SD; expected 8.961114335461405
scalar f386 = f146/f198*100
display "pa_share_SD = " %20.6f f386
* f387 = el_share_TN; expected 85.89569661786976
scalar f387 = f43/f199*100
display "el_share_TN = " %20.6f f387
* f388 = ng_share_TN; expected 11.255363452801616
scalar f388 = f95/f199*100
display "ng_share_TN = " %20.6f f388
* f389 = pa_share_TN; expected 2.5507950530035335
scalar f389 = f147/f199*100
display "pa_share_TN = " %20.6f f389
* f390 = el_share_TX; expected 86.01884902980882
scalar f390 = f44/f200*100
display "el_share_TX = " %20.6f f390
* f391 = ng_share_TX; expected 12.364572756487423
scalar f391 = f96/f200*100
display "ng_share_TX = " %20.6f f391
* f392 = pa_share_TX; expected 1.522019030471784
scalar f392 = f148/f200*100
display "pa_share_TX = " %20.6f f392
* f393 = el_share_UT; expected 57.78
scalar f393 = f46/f202*100
display "el_share_UT = " %20.6f f393
* f394 = ng_share_UT; expected 38.98
scalar f394 = f98/f202*100
display "ng_share_UT = " %20.6f f394
* f395 = pa_share_UT; expected 2.432
scalar f395 = f150/f202*100
display "pa_share_UT = " %20.6f f395
* f396 = el_share_VA; expected 76.87050783551314
scalar f396 = f47/f203*100
display "el_share_VA = " %20.6f f396
* f397 = ng_share_VA; expected 13.653823494756686
scalar f397 = f99/f203*100
display "ng_share_VA = " %20.6f f397
* f398 = pa_share_VA; expected 8.562507364204077
scalar f398 = f151/f203*100
display "pa_share_VA = " %20.6f f398
* f399 = el_share_VT; expected 48.85488548854885
scalar f399 = f48/f204*100
display "el_share_VT = " %20.6f f399
* f400 = ng_share_VT; expected 6.14061406140614
scalar f400 = f100/f204*100
display "ng_share_VT = " %20.6f f400
* f401 = pa_share_VT; expected 42.784278427842786
scalar f401 = f152/f204*100
display "pa_share_VT = " %20.6f f401
* f402 = el_share_WA; expected 75.71998154738368
scalar f402 = f49/f205*100
display "el_share_WA = " %20.6f f402
* f403 = ng_share_WA; expected 17.712864109661265
scalar f403 = f101/f205*100
display "ng_share_WA = " %20.6f f403
* f404 = pa_share_WA; expected 5.492948464478713
scalar f404 = f153/f205*100
display "pa_share_WA = " %20.6f f404
* f405 = el_share_WI; expected 66.85515364633953
scalar f405 = f50/f206*100
display "el_share_WI = " %20.6f f405
* f406 = ng_share_WI; expected 22.054743687158734
scalar f406 = f102/f206*100
display "ng_share_WI = " %20.6f f406
* f407 = pa_share_WI; expected 10.157092117121097
scalar f407 = f154/f206*100
display "pa_share_WI = " %20.6f f407
* f408 = el_share_WV; expected 77.13806327900288
scalar f408 = f51/f207*100
display "el_share_WV = " %20.6f f408
* f409 = ng_share_WV; expected 15.33077660594439
scalar f409 = f103/f207*100
display "ng_share_WV = " %20.6f f409
* f410 = pa_share_WV; expected 6.625119846596357
scalar f410 = f155/f207*100
display "pa_share_WV = " %20.6f f410
* f411 = el_share_WY; expected 61.14323475962333
scalar f411 = f52/f208*100
display "el_share_WY = " %20.6f f411
* f412 = ng_share_WY; expected 24.84718321493474
scalar f412 = f104/f208*100
display "ng_share_WY = " %20.6f f412
* f413 = pa_share_WY; expected 12.720964810837602
scalar f413 = f156/f208*100
display "pa_share_WY = " %20.6f f413
* f414 = el_share_US; expected 73.32461362165394
scalar f414 = f45/f201*100
display "el_share_US = " %20.6f f414
* f415 = ng_share_US; expected 19.077234861203255
scalar f415 = f97/f201*100
display "ng_share_US = " %20.6f f415
* f416 = pa_share_US; expected 7.114786632615982
scalar f416 = f149/f201*100
display "pa_share_US = " %20.6f f416
