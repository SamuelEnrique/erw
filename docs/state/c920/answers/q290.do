* Reprint the figures of question q290 of chain 920 from q290.csv (Stata; not run here).
* What does a home's natural gas bill come to in January, against its electricity bill in the same month?
* The csv's first 18 lines are its provenance comment; its header is line 19.
import delimited using "q290.csv", clear varnames(19) rowrange(20) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gp_AK; expected 12.92
quietly summarize value if role == "gp_AK"
assert r(N) == 1
scalar f1 = r(mean)
display "gp_AK = " %20.6f f1
* f2 = gv_AK; expected 3622.0
quietly summarize value if role == "gv_AK"
assert r(N) == 1
scalar f2 = r(mean)
display "gv_AK = " %20.6f f2
* f3 = gn_AK; expected 143614.0
quietly summarize value if role == "gn_AK"
assert r(N) == 1
scalar f3 = r(mean)
display "gn_AK = " %20.6f f3
* f4 = es_AK; expected 251783.36
quietly summarize value if role == "es_AK"
assert r(N) == 1
scalar f4 = r(mean)
display "es_AK = " %20.6f f4
* f5 = ec_AK; expected 304177.0
quietly summarize value if role == "ec_AK"
assert r(N) == 1
scalar f5 = r(mean)
display "ec_AK = " %20.6f f5
* f6 = ep_AK; expected 254.4
quietly summarize value if role == "ep_AK"
assert r(N) == 1
scalar f6 = r(mean)
display "ep_AK = " %20.6f f6
* f7 = gp_AL; expected 16.59
quietly summarize value if role == "gp_AL"
assert r(N) == 1
scalar f7 = r(mean)
display "gp_AL = " %20.6f f7
* f8 = gv_AL; expected 7289.0
quietly summarize value if role == "gv_AL"
assert r(N) == 1
scalar f8 = r(mean)
display "gv_AL = " %20.6f f8
* f9 = gn_AL; expected 799428.0
quietly summarize value if role == "gn_AL"
assert r(N) == 1
scalar f9 = r(mean)
display "gn_AL = " %20.6f f9
* f10 = es_AL; expected 3297811.17
quietly summarize value if role == "es_AL"
assert r(N) == 1
scalar f10 = r(mean)
display "es_AL = " %20.6f f10
* f11 = ec_AL; expected 2442400.0
quietly summarize value if role == "ec_AL"
assert r(N) == 1
scalar f11 = r(mean)
display "ec_AL = " %20.6f f11
* f12 = ep_AL; expected 160.6
quietly summarize value if role == "ep_AL"
assert r(N) == 1
scalar f12 = r(mean)
display "ep_AL = " %20.6f f12
* f13 = gp_AR; expected 21.11
quietly summarize value if role == "gp_AR"
assert r(N) == 1
scalar f13 = r(mean)
display "gp_AR = " %20.6f f13
* f14 = gv_AR; expected 5177.0
quietly summarize value if role == "gv_AR"
assert r(N) == 1
scalar f14 = r(mean)
display "gv_AR = " %20.6f f14
* f15 = gn_AR; expected 568727.0
quietly summarize value if role == "gn_AR"
assert r(N) == 1
scalar f15 = r(mean)
display "gn_AR = " %20.6f f15
* f16 = es_AR; expected 1851906.88
quietly summarize value if role == "es_AR"
assert r(N) == 1
scalar f16 = r(mean)
display "es_AR = " %20.6f f16
* f17 = ec_AR; expected 1501332.0
quietly summarize value if role == "ec_AR"
assert r(N) == 1
scalar f17 = r(mean)
display "ec_AR = " %20.6f f17
* f18 = ep_AR; expected 123.5
quietly summarize value if role == "ep_AR"
assert r(N) == 1
scalar f18 = r(mean)
display "ep_AR = " %20.6f f18
* f19 = gp_AZ; expected 17.24
quietly summarize value if role == "gp_AZ"
assert r(N) == 1
scalar f19 = r(mean)
display "gp_AZ = " %20.6f f19
* f20 = gv_AZ; expected 5860.0
quietly summarize value if role == "gv_AZ"
assert r(N) == 1
scalar f20 = r(mean)
display "gv_AZ = " %20.6f f20
* f21 = gn_AZ; expected 1395584.0
quietly summarize value if role == "gn_AZ"
assert r(N) == 1
scalar f21 = r(mean)
display "gn_AZ = " %20.6f f21
* f22 = es_AZ; expected 2415370.73
quietly summarize value if role == "es_AZ"
assert r(N) == 1
scalar f22 = r(mean)
display "es_AZ = " %20.6f f22
* f23 = ec_AZ; expected 3199506.0
quietly summarize value if role == "ec_AZ"
assert r(N) == 1
scalar f23 = r(mean)
display "ec_AZ = " %20.6f f23
* f24 = ep_AZ; expected 156.1
quietly summarize value if role == "ep_AZ"
assert r(N) == 1
scalar f24 = r(mean)
display "ep_AZ = " %20.6f f24
* f25 = gp_CA; expected 22.96
quietly summarize value if role == "gp_CA"
assert r(N) == 1
scalar f25 = r(mean)
display "gp_CA = " %20.6f f25
* f26 = gv_CA; expected 54060.0
quietly summarize value if role == "gv_CA"
assert r(N) == 1
scalar f26 = r(mean)
display "gv_CA = " %20.6f f26
* f27 = gn_CA; expected 11428636.0
quietly summarize value if role == "gn_CA"
assert r(N) == 1
scalar f27 = r(mean)
display "gn_CA = " %20.6f f27
* f28 = es_CA; expected 8500852.46
quietly summarize value if role == "es_CA"
assert r(N) == 1
scalar f28 = r(mean)
display "es_CA = " %20.6f f28
* f29 = ec_CA; expected 14081526.0
quietly summarize value if role == "ec_CA"
assert r(N) == 1
scalar f29 = r(mean)
display "ec_CA = " %20.6f f29
* f30 = ep_CA; expected 302.9
quietly summarize value if role == "ep_CA"
assert r(N) == 1
scalar f30 = r(mean)
display "ep_CA = " %20.6f f30
* f31 = gp_CO; expected 10.57
quietly summarize value if role == "gp_CO"
assert r(N) == 1
scalar f31 = r(mean)
display "gp_CO = " %20.6f f31
* f32 = gv_CO; expected 20303.0
quietly summarize value if role == "gv_CO"
assert r(N) == 1
scalar f32 = r(mean)
display "gv_CO = " %20.6f f32
* f33 = gn_CO; expected 1937980.0
quietly summarize value if role == "gn_CO"
assert r(N) == 1
scalar f33 = r(mean)
display "gn_CO = " %20.6f f33
* f34 = es_CO; expected 1734511.78
quietly summarize value if role == "es_CO"
assert r(N) == 1
scalar f34 = r(mean)
display "es_CO = " %20.6f f34
* f35 = ec_CO; expected 2533471.0
quietly summarize value if role == "ec_CO"
assert r(N) == 1
scalar f35 = r(mean)
display "ec_CO = " %20.6f f35
* f36 = ep_CO; expected 164.4
quietly summarize value if role == "ep_CO"
assert r(N) == 1
scalar f36 = r(mean)
display "ep_CO = " %20.6f f36
* f37 = gp_CT; expected 17.77
quietly summarize value if role == "gp_CT"
assert r(N) == 1
scalar f37 = r(mean)
display "gp_CT = " %20.6f f37
* f38 = gv_CT; expected 10672.0
quietly summarize value if role == "gv_CT"
assert r(N) == 1
scalar f38 = r(mean)
display "gv_CT = " %20.6f f38
* f39 = gn_CT; expected 597512.0
quietly summarize value if role == "gn_CT"
assert r(N) == 1
scalar f39 = r(mean)
display "gn_CT = " %20.6f f39
* f40 = es_CT; expected 1390593.57
quietly summarize value if role == "es_CT"
assert r(N) == 1
scalar f40 = r(mean)
display "es_CT = " %20.6f f40
* f41 = ec_CT; expected 1604279.0
quietly summarize value if role == "ec_CT"
assert r(N) == 1
scalar f41 = r(mean)
display "ec_CT = " %20.6f f41
* f42 = ep_CT; expected 283.0
quietly summarize value if role == "ep_CT"
assert r(N) == 1
scalar f42 = r(mean)
display "ep_CT = " %20.6f f42
* f43 = gp_DC; expected 15.67
quietly summarize value if role == "gp_DC"
assert r(N) == 1
scalar f43 = r(mean)
display "gp_DC = " %20.6f f43
* f44 = gv_DC; expected 2504.0
quietly summarize value if role == "gv_DC"
assert r(N) == 1
scalar f44 = r(mean)
display "gv_DC = " %20.6f f44
* f45 = gn_DC; expected 153561.0
quietly summarize value if role == "gn_DC"
assert r(N) == 1
scalar f45 = r(mean)
display "gn_DC = " %20.6f f45
* f46 = es_DC; expected 258655.08
quietly summarize value if role == "es_DC"
assert r(N) == 1
scalar f46 = r(mean)
display "es_DC = " %20.6f f46
* f47 = ec_DC; expected 326288.0
quietly summarize value if role == "ec_DC"
assert r(N) == 1
scalar f47 = r(mean)
display "ec_DC = " %20.6f f47
* f48 = ep_DC; expected 237.2
quietly summarize value if role == "ep_DC"
assert r(N) == 1
scalar f48 = r(mean)
display "ep_DC = " %20.6f f48
* f49 = gp_DE; expected 16.17
quietly summarize value if role == "gp_DE"
assert r(N) == 1
scalar f49 = r(mean)
display "gp_DE = " %20.6f f49
* f50 = gv_DE; expected 3065.0
quietly summarize value if role == "gv_DE"
assert r(N) == 1
scalar f50 = r(mean)
display "gv_DE = " %20.6f f50
* f51 = gn_DE; expected 203443.0
quietly summarize value if role == "gn_DE"
assert r(N) == 1
scalar f51 = r(mean)
display "gn_DE = " %20.6f f51
* f52 = es_DE; expected 560633.24
quietly summarize value if role == "es_DE"
assert r(N) == 1
scalar f52 = r(mean)
display "es_DE = " %20.6f f52
* f53 = ec_DE; expected 480414.0
quietly summarize value if role == "ec_DE"
assert r(N) == 1
scalar f53 = r(mean)
display "ec_DE = " %20.6f f53
* f54 = ep_DE; expected 165.1
quietly summarize value if role == "ep_DE"
assert r(N) == 1
scalar f54 = r(mean)
display "ep_DE = " %20.6f f54
* f55 = gp_GA; expected 15.63
quietly summarize value if role == "gp_GA"
assert r(N) == 1
scalar f55 = r(mean)
display "gp_GA = " %20.6f f55
* f56 = gv_GA; expected 27075.0
quietly summarize value if role == "gv_GA"
assert r(N) == 1
scalar f56 = r(mean)
display "gv_GA = " %20.6f f56
* f57 = gn_GA; expected 1915244.0
quietly summarize value if role == "gn_GA"
assert r(N) == 1
scalar f57 = r(mean)
display "gn_GA = " %20.6f f57
* f58 = es_GA; expected 6097553.71
quietly summarize value if role == "es_GA"
assert r(N) == 1
scalar f58 = r(mean)
display "es_GA = " %20.6f f58
* f59 = ec_GA; expected 4886479.0
quietly summarize value if role == "ec_GA"
assert r(N) == 1
scalar f59 = r(mean)
display "ec_GA = " %20.6f f59
* f60 = ep_GA; expected 144.5
quietly summarize value if role == "ep_GA"
assert r(N) == 1
scalar f60 = r(mean)
display "ep_GA = " %20.6f f60
* f61 = gp_HI; expected 52.13
quietly summarize value if role == "gp_HI"
assert r(N) == 1
scalar f61 = r(mean)
display "gp_HI = " %20.6f f61
* f62 = gv_HI; expected 58.0
quietly summarize value if role == "gv_HI"
assert r(N) == 1
scalar f62 = r(mean)
display "gv_HI = " %20.6f f62
* f63 = gn_HI; expected 28624.0
quietly summarize value if role == "gn_HI"
assert r(N) == 1
scalar f63 = r(mean)
display "gn_HI = " %20.6f f63
* f64 = es_HI; expected 251721.21
quietly summarize value if role == "es_HI"
assert r(N) == 1
scalar f64 = r(mean)
display "es_HI = " %20.6f f64
* f65 = ec_HI; expected 450550.0
quietly summarize value if role == "ec_HI"
assert r(N) == 1
scalar f65 = r(mean)
display "ec_HI = " %20.6f f65
* f66 = ep_HI; expected 397.9
quietly summarize value if role == "ep_HI"
assert r(N) == 1
scalar f66 = r(mean)
display "ep_HI = " %20.6f f66
* f67 = gp_IA; expected 9.51
quietly summarize value if role == "gp_IA"
assert r(N) == 1
scalar f67 = r(mean)
display "gp_IA = " %20.6f f67
* f68 = gv_IA; expected 13751.0
quietly summarize value if role == "gv_IA"
assert r(N) == 1
scalar f68 = r(mean)
display "gv_IA = " %20.6f f68
* f69 = gn_IA; expected 969793.0
quietly summarize value if role == "gn_IA"
assert r(N) == 1
scalar f69 = r(mean)
display "gn_IA = " %20.6f f69
* f70 = es_IA; expected 1599483.42
quietly summarize value if role == "es_IA"
assert r(N) == 1
scalar f70 = r(mean)
display "es_IA = " %20.6f f70
* f71 = ec_IA; expected 1482097.0
quietly summarize value if role == "ec_IA"
assert r(N) == 1
scalar f71 = r(mean)
display "ec_IA = " %20.6f f71
* f72 = ep_IA; expected 128.2
quietly summarize value if role == "ep_IA"
assert r(N) == 1
scalar f72 = r(mean)
display "ep_IA = " %20.6f f72
* f73 = gp_ID; expected 6.71
quietly summarize value if role == "gp_ID"
assert r(N) == 1
scalar f73 = r(mean)
display "gp_ID = " %20.6f f73
* f74 = gv_ID; expected 5656.0
quietly summarize value if role == "gv_ID"
assert r(N) == 1
scalar f74 = r(mean)
display "gv_ID = " %20.6f f74
* f75 = gn_ID; expected 475518.0
quietly summarize value if role == "gn_ID"
assert r(N) == 1
scalar f75 = r(mean)
display "gn_ID = " %20.6f f75
* f76 = es_ID; expected 1062983.34
quietly summarize value if role == "es_ID"
assert r(N) == 1
scalar f76 = r(mean)
display "es_ID = " %20.6f f76
* f77 = ec_ID; expected 898297.0
quietly summarize value if role == "ec_ID"
assert r(N) == 1
scalar f77 = r(mean)
display "ec_ID = " %20.6f f77
* f78 = ep_ID; expected 120.6
quietly summarize value if role == "ep_ID"
assert r(N) == 1
scalar f78 = r(mean)
display "ep_ID = " %20.6f f78
* f79 = gp_IL; expected 9.65
quietly summarize value if role == "gp_IL"
assert r(N) == 1
scalar f79 = r(mean)
display "gp_IL = " %20.6f f79
* f80 = gv_IL; expected 84574.0
quietly summarize value if role == "gv_IL"
assert r(N) == 1
scalar f80 = r(mean)
display "gv_IL = " %20.6f f80
* f81 = gn_IL; expected 4002563.0
quietly summarize value if role == "gn_IL"
assert r(N) == 1
scalar f81 = r(mean)
display "gn_IL = " %20.6f f81
* f82 = es_IL; expected 4398370.69
quietly summarize value if role == "es_IL"
assert r(N) == 1
scalar f82 = r(mean)
display "es_IL = " %20.6f f82
* f83 = ec_IL; expected 5414712.0
quietly summarize value if role == "ec_IL"
assert r(N) == 1
scalar f83 = r(mean)
display "ec_IL = " %20.6f f83
* f84 = ep_IL; expected 163.6
quietly summarize value if role == "ep_IL"
assert r(N) == 1
scalar f84 = r(mean)
display "ep_IL = " %20.6f f84
* f85 = gp_IN; expected 10.03
quietly summarize value if role == "gp_IN"
assert r(N) == 1
scalar f85 = r(mean)
display "gp_IN = " %20.6f f85
* f86 = gv_IN; expected 31192.0
quietly summarize value if role == "gv_IN"
assert r(N) == 1
scalar f86 = r(mean)
display "gv_IN = " %20.6f f86
* f87 = gn_IN; expected 1866080.0
quietly summarize value if role == "gn_IN"
assert r(N) == 1
scalar f87 = r(mean)
display "gn_IN = " %20.6f f87
* f88 = es_IN; expected 3592844.07
quietly summarize value if role == "es_IN"
assert r(N) == 1
scalar f88 = r(mean)
display "es_IN = " %20.6f f88
* f89 = ec_IN; expected 3027627.0
quietly summarize value if role == "ec_IN"
assert r(N) == 1
scalar f89 = r(mean)
display "ec_IN = " %20.6f f89
* f90 = ep_IN; expected 161.9
quietly summarize value if role == "ep_IN"
assert r(N) == 1
scalar f90 = r(mean)
display "ep_IN = " %20.6f f90
* f91 = gp_KS; expected 12.69
quietly summarize value if role == "gp_KS"
assert r(N) == 1
scalar f91 = r(mean)
display "gp_KS = " %20.6f f91
* f92 = gv_KS; expected 12500.0
quietly summarize value if role == "gv_KS"
assert r(N) == 1
scalar f92 = r(mean)
display "gv_KS = " %20.6f f92
* f93 = gn_KS; expected 892739.0
quietly summarize value if role == "gn_KS"
assert r(N) == 1
scalar f93 = r(mean)
display "gn_KS = " %20.6f f93
* f94 = es_KS; expected 1358093.08
quietly summarize value if role == "es_KS"
assert r(N) == 1
scalar f94 = r(mean)
display "es_KS = " %20.6f f94
* f95 = ec_KS; expected 1352112.0
quietly summarize value if role == "ec_KS"
assert r(N) == 1
scalar f95 = r(mean)
display "ec_KS = " %20.6f f95
* f96 = ep_KS; expected 142.9
quietly summarize value if role == "ep_KS"
assert r(N) == 1
scalar f96 = r(mean)
display "ep_KS = " %20.6f f96
* f97 = gp_KY; expected 12.72
quietly summarize value if role == "gp_KY"
assert r(N) == 1
scalar f97 = r(mean)
display "gp_KY = " %20.6f f97
* f98 = gv_KY; expected 12108.0
quietly summarize value if role == "gv_KY"
assert r(N) == 1
scalar f98 = r(mean)
display "gv_KY = " %20.6f f98
* f99 = gn_KY; expected 795860.0
quietly summarize value if role == "gn_KY"
assert r(N) == 1
scalar f99 = r(mean)
display "gn_KY = " %20.6f f99
* f100 = es_KY; expected 2968018.11
quietly summarize value if role == "es_KY"
assert r(N) == 1
scalar f100 = r(mean)
display "es_KY = " %20.6f f100
* f101 = ec_KY; expected 2026719.0
quietly summarize value if role == "ec_KY"
assert r(N) == 1
scalar f101 = r(mean)
display "ec_KY = " %20.6f f101
* f102 = ep_KY; expected 142.7
quietly summarize value if role == "ep_KY"
assert r(N) == 1
scalar f102 = r(mean)
display "ep_KY = " %20.6f f102
* f103 = gp_MA; expected 25.77
quietly summarize value if role == "gp_MA"
assert r(N) == 1
scalar f103 = r(mean)
display "gp_MA = " %20.6f f103
* f104 = gv_MA; expected 25035.0
quietly summarize value if role == "gv_MA"
assert r(N) == 1
scalar f104 = r(mean)
display "gv_MA = " %20.6f f104
* f105 = gn_MA; expected 1604279.0
quietly summarize value if role == "gn_MA"
assert r(N) == 1
scalar f105 = r(mean)
display "gn_MA = " %20.6f f105
* f106 = es_MA; expected 2093543.78
quietly summarize value if role == "es_MA"
assert r(N) == 1
scalar f106 = r(mean)
display "es_MA = " %20.6f f106
* f107 = ec_MA; expected 2920503.0
quietly summarize value if role == "ec_MA"
assert r(N) == 1
scalar f107 = r(mean)
display "ec_MA = " %20.6f f107
* f108 = ep_MA; expected 311.6
quietly summarize value if role == "ep_MA"
assert r(N) == 1
scalar f108 = r(mean)
display "ep_MA = " %20.6f f108
* f109 = gp_MD; expected 15.96
quietly summarize value if role == "gp_MD"
assert r(N) == 1
scalar f109 = r(mean)
display "gp_MD = " %20.6f f109
* f110 = gv_MD; expected 18246.0
quietly summarize value if role == "gv_MD"
assert r(N) == 1
scalar f110 = r(mean)
display "gv_MD = " %20.6f f110
* f111 = gn_MD; expected 1210355.0
quietly summarize value if role == "gn_MD"
assert r(N) == 1
scalar f111 = r(mean)
display "gn_MD = " %20.6f f111
* f112 = es_MD; expected 3259488.63
quietly summarize value if role == "es_MD"
assert r(N) == 1
scalar f112 = r(mean)
display "es_MD = " %20.6f f112
* f113 = ec_MD; expected 2475164.0
quietly summarize value if role == "ec_MD"
assert r(N) == 1
scalar f113 = r(mean)
display "ec_MD = " %20.6f f113
* f114 = ep_MD; expected 206.1
quietly summarize value if role == "ep_MD"
assert r(N) == 1
scalar f114 = r(mean)
display "ep_MD = " %20.6f f114
* f115 = gp_ME; expected 17.87
quietly summarize value if role == "gp_ME"
assert r(N) == 1
scalar f115 = r(mean)
display "gp_ME = " %20.6f f115
* f116 = gv_ME; expected 760.0
quietly summarize value if role == "gv_ME"
assert r(N) == 1
scalar f116 = r(mean)
display "gv_ME = " %20.6f f116
* f117 = gn_ME; expected 42989.0
quietly summarize value if role == "gn_ME"
assert r(N) == 1
scalar f117 = r(mean)
display "gn_ME = " %20.6f f117
* f118 = es_ME; expected 447588.13
quietly summarize value if role == "es_ME"
assert r(N) == 1
scalar f118 = r(mean)
display "es_ME = " %20.6f f118
* f119 = ec_ME; expected 758680.0
quietly summarize value if role == "ec_ME"
assert r(N) == 1
scalar f119 = r(mean)
display "ec_ME = " %20.6f f119
* f120 = ep_ME; expected 307.3
quietly summarize value if role == "ep_ME"
assert r(N) == 1
scalar f120 = r(mean)
display "ep_ME = " %20.6f f120
* f121 = gp_MI; expected 10.02
quietly summarize value if role == "gp_MI"
assert r(N) == 1
scalar f121 = r(mean)
display "gp_MI = " %20.6f f121
* f122 = gv_MI; expected 70188.0
quietly summarize value if role == "gv_MI"
assert r(N) == 1
scalar f122 = r(mean)
display "gv_MI = " %20.6f f122
* f123 = gn_MI; expected 3441467.0
quietly summarize value if role == "gn_MI"
assert r(N) == 1
scalar f123 = r(mean)
display "gn_MI = " %20.6f f123
* f124 = es_MI; expected 3263718.47
quietly summarize value if role == "es_MI"
assert r(N) == 1
scalar f124 = r(mean)
display "es_MI = " %20.6f f124
* f125 = ec_MI; expected 4557178.0
quietly summarize value if role == "ec_MI"
assert r(N) == 1
scalar f125 = r(mean)
display "ec_MI = " %20.6f f125
* f126 = ep_MI; expected 195.2
quietly summarize value if role == "ep_MI"
assert r(N) == 1
scalar f126 = r(mean)
display "ep_MI = " %20.6f f126
* f127 = gp_MN; expected 11.17
quietly summarize value if role == "gp_MN"
assert r(N) == 1
scalar f127 = r(mean)
display "gp_MN = " %20.6f f127
* f128 = gv_MN; expected 29514.0
quietly summarize value if role == "gv_MN"
assert r(N) == 1
scalar f128 = r(mean)
display "gv_MN = " %20.6f f128
* f129 = gn_MN; expected 1663597.0
quietly summarize value if role == "gn_MN"
assert r(N) == 1
scalar f129 = r(mean)
display "gn_MN = " %20.6f f129
* f130 = es_MN; expected 2342305.63
quietly summarize value if role == "es_MN"
assert r(N) == 1
scalar f130 = r(mean)
display "es_MN = " %20.6f f130
* f131 = ec_MN; expected 2629302.0
quietly summarize value if role == "ec_MN"
assert r(N) == 1
scalar f131 = r(mean)
display "ec_MN = " %20.6f f131
* f132 = ep_MN; expected 149.6
quietly summarize value if role == "ep_MN"
assert r(N) == 1
scalar f132 = r(mean)
display "ep_MN = " %20.6f f132
* f133 = gp_MO; expected 14.51
quietly summarize value if role == "gp_MO"
assert r(N) == 1
scalar f133 = r(mean)
display "gp_MO = " %20.6f f133
* f134 = gv_MO; expected 22904.0
quietly summarize value if role == "gv_MO"
assert r(N) == 1
scalar f134 = r(mean)
display "gv_MO = " %20.6f f134
* f135 = gn_MO; expected 1461770.0
quietly summarize value if role == "gn_MO"
assert r(N) == 1
scalar f135 = r(mean)
display "gn_MO = " %20.6f f135
* f136 = es_MO; expected 3910970.13
quietly summarize value if role == "es_MO"
assert r(N) == 1
scalar f136 = r(mean)
display "es_MO = " %20.6f f136
* f137 = ec_MO; expected 2908140.0
quietly summarize value if role == "ec_MO"
assert r(N) == 1
scalar f137 = r(mean)
display "ec_MO = " %20.6f f137
* f138 = ep_MO; expected 118.0
quietly summarize value if role == "ep_MO"
assert r(N) == 1
scalar f138 = r(mean)
display "ep_MO = " %20.6f f138
* f139 = gp_MS; expected 12.73
quietly summarize value if role == "gp_MS"
assert r(N) == 1
scalar f139 = r(mean)
display "gp_MS = " %20.6f f139
* f140 = gv_MS; expected 4958.0
quietly summarize value if role == "gv_MS"
assert r(N) == 1
scalar f140 = r(mean)
display "gv_MS = " %20.6f f140
* f141 = gn_MS; expected 425053.0
quietly summarize value if role == "gn_MS"
assert r(N) == 1
scalar f141 = r(mean)
display "gn_MS = " %20.6f f141
* f142 = es_MS; expected 1713620.68
quietly summarize value if role == "es_MS"
assert r(N) == 1
scalar f142 = r(mean)
display "es_MS = " %20.6f f142
* f143 = ec_MS; expected 1351837.0
quietly summarize value if role == "ec_MS"
assert r(N) == 1
scalar f143 = r(mean)
display "ec_MS = " %20.6f f143
* f144 = ep_MS; expected 142.4
quietly summarize value if role == "ep_MS"
assert r(N) == 1
scalar f144 = r(mean)
display "ep_MS = " %20.6f f144
* f145 = gp_MT; expected 8.67
quietly summarize value if role == "gp_MT"
assert r(N) == 1
scalar f145 = r(mean)
display "gp_MT = " %20.6f f145
* f146 = gv_MT; expected 3146.0
quietly summarize value if role == "gv_MT"
assert r(N) == 1
scalar f146 = r(mean)
display "gv_MT = " %20.6f f146
* f147 = gn_MT; expected 295415.0
quietly summarize value if role == "gn_MT"
assert r(N) == 1
scalar f147 = r(mean)
display "gn_MT = " %20.6f f147
* f148 = es_MT; expected 628050.85
quietly summarize value if role == "es_MT"
assert r(N) == 1
scalar f148 = r(mean)
display "es_MT = " %20.6f f148
* f149 = ec_MT; expected 571062.0
quietly summarize value if role == "ec_MT"
assert r(N) == 1
scalar f149 = r(mean)
display "ec_MT = " %20.6f f149
* f150 = ep_MT; expected 128.5
quietly summarize value if role == "ep_MT"
assert r(N) == 1
scalar f150 = r(mean)
display "ep_MT = " %20.6f f150
* f151 = gp_NC; expected 17.89
quietly summarize value if role == "gp_NC"
assert r(N) == 1
scalar f151 = r(mean)
display "gp_NC = " %20.6f f151
* f152 = gv_NC; expected 18081.0
quietly summarize value if role == "gv_NC"
assert r(N) == 1
scalar f152 = r(mean)
display "gv_NC = " %20.6f f152
* f153 = gn_NC; expected 1444353.0
quietly summarize value if role == "gn_NC"
assert r(N) == 1
scalar f153 = r(mean)
display "gn_NC = " %20.6f f153
* f154 = es_NC; expected 7034595.18
quietly summarize value if role == "es_NC"
assert r(N) == 1
scalar f154 = r(mean)
display "es_NC = " %20.6f f154
* f155 = ec_NC; expected 5207018.0
quietly summarize value if role == "ec_NC"
assert r(N) == 1
scalar f155 = r(mean)
display "ec_NC = " %20.6f f155
* f156 = ep_NC; expected 136.8
quietly summarize value if role == "ep_NC"
assert r(N) == 1
scalar f156 = r(mean)
display "ep_NC = " %20.6f f156
* f157 = gp_ND; expected 8.38
quietly summarize value if role == "gp_ND"
assert r(N) == 1
scalar f157 = r(mean)
display "gp_ND = " %20.6f f157
* f158 = gv_ND; expected 2579.0
quietly summarize value if role == "gv_ND"
assert r(N) == 1
scalar f158 = r(mean)
display "gv_ND = " %20.6f f158
* f159 = gn_ND; expected 158611.0
quietly summarize value if role == "gn_ND"
assert r(N) == 1
scalar f159 = r(mean)
display "gn_ND = " %20.6f f159
* f160 = es_ND; expected 632775.24
quietly summarize value if role == "es_ND"
assert r(N) == 1
scalar f160 = r(mean)
display "es_ND = " %20.6f f160
* f161 = ec_ND; expected 400981.0
quietly summarize value if role == "ec_ND"
assert r(N) == 1
scalar f161 = r(mean)
display "ec_ND = " %20.6f f161
* f162 = ep_ND; expected 109.2
quietly summarize value if role == "ep_ND"
assert r(N) == 1
scalar f162 = r(mean)
display "ep_ND = " %20.6f f162
* f163 = gp_NE; expected 10.33
quietly summarize value if role == "gp_NE"
assert r(N) == 1
scalar f163 = r(mean)
display "gp_NE = " %20.6f f163
* f164 = gv_NE; expected 7437.0
quietly summarize value if role == "gv_NE"
assert r(N) == 1
scalar f164 = r(mean)
display "gv_NE = " %20.6f f164
* f165 = gn_NE; expected 560551.0
quietly summarize value if role == "gn_NE"
assert r(N) == 1
scalar f165 = r(mean)
display "gn_NE = " %20.6f f165
* f166 = es_NE; expected 1068642.04
quietly summarize value if role == "es_NE"
assert r(N) == 1
scalar f166 = r(mean)
display "es_NE = " %20.6f f166
* f167 = ec_NE; expected 926853.0
quietly summarize value if role == "ec_NE"
assert r(N) == 1
scalar f167 = r(mean)
display "ec_NE = " %20.6f f167
* f168 = ep_NE; expected 115.9
quietly summarize value if role == "ep_NE"
assert r(N) == 1
scalar f168 = r(mean)
display "ep_NE = " %20.6f f168
* f169 = gp_NH; expected 18.95
quietly summarize value if role == "gp_NH"
assert r(N) == 1
scalar f169 = r(mean)
display "gp_NH = " %20.6f f169
* f170 = gv_NH; expected 1674.0
quietly summarize value if role == "gv_NH"
assert r(N) == 1
scalar f170 = r(mean)
display "gv_NH = " %20.6f f170
* f171 = gn_NH; expected 116692.0
quietly summarize value if role == "gn_NH"
assert r(N) == 1
scalar f171 = r(mean)
display "gn_NH = " %20.6f f171
* f172 = es_NH; expected 536068.88
quietly summarize value if role == "es_NH"
assert r(N) == 1
scalar f172 = r(mean)
display "es_NH = " %20.6f f172
* f173 = ec_NH; expected 661073.0
quietly summarize value if role == "ec_NH"
assert r(N) == 1
scalar f173 = r(mean)
display "ec_NH = " %20.6f f173
* f174 = ep_NH; expected 263.2
quietly summarize value if role == "ep_NH"
assert r(N) == 1
scalar f174 = r(mean)
display "ep_NH = " %20.6f f174
* f175 = gp_NJ; expected 14.22
quietly summarize value if role == "gp_NJ"
assert r(N) == 1
scalar f175 = r(mean)
display "gp_NJ = " %20.6f f175
* f176 = gv_NJ; expected 52546.0
quietly summarize value if role == "gv_NJ"
assert r(N) == 1
scalar f176 = r(mean)
display "gv_NJ = " %20.6f f176
* f177 = gn_NJ; expected 2839369.0
quietly summarize value if role == "gn_NJ"
assert r(N) == 1
scalar f177 = r(mean)
display "gn_NJ = " %20.6f f177
* f178 = es_NJ; expected 2869833.77
quietly summarize value if role == "es_NJ"
assert r(N) == 1
scalar f178 = r(mean)
display "es_NJ = " %20.6f f178
* f179 = ec_NJ; expected 3810942.0
quietly summarize value if role == "ec_NJ"
assert r(N) == 1
scalar f179 = r(mean)
display "ec_NJ = " %20.6f f179
* f180 = ep_NJ; expected 231.3
quietly summarize value if role == "ep_NJ"
assert r(N) == 1
scalar f180 = r(mean)
display "ep_NJ = " %20.6f f180
* f181 = gp_NV; expected 9.29
quietly summarize value if role == "gp_NV"
assert r(N) == 1
scalar f181 = r(mean)
display "gp_NV = " %20.6f f181
* f182 = gv_NV; expected 6919.0
quietly summarize value if role == "gv_NV"
assert r(N) == 1
scalar f182 = r(mean)
display "gv_NV = " %20.6f f182
* f183 = gn_NV; expected 966710.0
quietly summarize value if role == "gn_NV"
assert r(N) == 1
scalar f183 = r(mean)
display "gn_NV = " %20.6f f183
* f184 = es_NV; expected 933081.42
quietly summarize value if role == "es_NV"
assert r(N) == 1
scalar f184 = r(mean)
display "es_NV = " %20.6f f184
* f185 = ec_NV; expected 1347276.0
quietly summarize value if role == "ec_NV"
assert r(N) == 1
scalar f185 = r(mean)
display "ec_NV = " %20.6f f185
* f186 = ep_NV; expected 139.8
quietly summarize value if role == "ep_NV"
assert r(N) == 1
scalar f186 = r(mean)
display "ep_NV = " %20.6f f186
* f187 = gp_NY; expected 16.01
quietly summarize value if role == "gp_NY"
assert r(N) == 1
scalar f187 = r(mean)
display "gp_NY = " %20.6f f187
* f188 = gv_NY; expected 91913.0
quietly summarize value if role == "gv_NY"
assert r(N) == 1
scalar f188 = r(mean)
display "gv_NY = " %20.6f f188
* f189 = gn_NY; expected 4617162.0
quietly summarize value if role == "gn_NY"
assert r(N) == 1
scalar f189 = r(mean)
display "gn_NY = " %20.6f f189
* f190 = es_NY; expected 5033949.6
quietly summarize value if role == "es_NY"
assert r(N) == 1
scalar f190 = r(mean)
display "es_NY = " %20.6f f190
* f191 = ec_NY; expected 7474195.0
quietly summarize value if role == "ec_NY"
assert r(N) == 1
scalar f191 = r(mean)
display "ec_NY = " %20.6f f191
* f192 = ep_NY; expected 283.7
quietly summarize value if role == "ep_NY"
assert r(N) == 1
scalar f192 = r(mean)
display "ep_NY = " %20.6f f192
* f193 = gp_OH; expected 11.03
quietly summarize value if role == "gp_OH"
assert r(N) == 1
scalar f193 = r(mean)
display "gp_OH = " %20.6f f193
* f194 = gv_OH; expected 63704.0
quietly summarize value if role == "gv_OH"
assert r(N) == 1
scalar f194 = r(mean)
display "gv_OH = " %20.6f f194
* f195 = gn_OH; expected 3501459.0
quietly summarize value if role == "gn_OH"
assert r(N) == 1
scalar f195 = r(mean)
display "gn_OH = " %20.6f f195
* f196 = es_OH; expected 5685544.47
quietly summarize value if role == "es_OH"
assert r(N) == 1
scalar f196 = r(mean)
display "es_OH = " %20.6f f196
* f197 = ec_OH; expected 5121195.0
quietly summarize value if role == "ec_OH"
assert r(N) == 1
scalar f197 = r(mean)
display "ec_OH = " %20.6f f197
* f198 = ep_OH; expected 175.9
quietly summarize value if role == "ep_OH"
assert r(N) == 1
scalar f198 = r(mean)
display "ep_OH = " %20.6f f198
* f199 = gp_OK; expected 10.78
quietly summarize value if role == "gp_OK"
assert r(N) == 1
scalar f199 = r(mean)
display "gp_OK = " %20.6f f199
* f200 = gv_OK; expected 13122.0
quietly summarize value if role == "gv_OK"
assert r(N) == 1
scalar f200 = r(mean)
display "gv_OK = " %20.6f f200
* f201 = gn_OK; expected 989595.0
quietly summarize value if role == "gn_OK"
assert r(N) == 1
scalar f201 = r(mean)
display "gn_OK = " %20.6f f201
* f202 = es_OK; expected 2306410.71
quietly summarize value if role == "es_OK"
assert r(N) == 1
scalar f202 = r(mean)
display "es_OK = " %20.6f f202
* f203 = ec_OK; expected 1914750.0
quietly summarize value if role == "ec_OK"
assert r(N) == 1
scalar f203 = r(mean)
display "ec_OK = " %20.6f f203
* f204 = ep_OK; expected 126.2
quietly summarize value if role == "ep_OK"
assert r(N) == 1
scalar f204 = r(mean)
display "ep_OK = " %20.6f f204
* f205 = gp_OR; expected 15.37
quietly summarize value if role == "gp_OR"
assert r(N) == 1
scalar f205 = r(mean)
display "gp_OR = " %20.6f f205
* f206 = gv_OR; expected 7356.0
quietly summarize value if role == "gv_OR"
assert r(N) == 1
scalar f206 = r(mean)
display "gv_OR = " %20.6f f206
* f207 = gn_OR; expected 809918.0
quietly summarize value if role == "gn_OR"
assert r(N) == 1
scalar f207 = r(mean)
display "gn_OR = " %20.6f f207
* f208 = es_OR; expected 2165869.76
quietly summarize value if role == "es_OR"
assert r(N) == 1
scalar f208 = r(mean)
display "es_OR = " %20.6f f208
* f209 = ec_OR; expected 1901943.0
quietly summarize value if role == "ec_OR"
assert r(N) == 1
scalar f209 = r(mean)
display "ec_OR = " %20.6f f209
* f210 = ep_OR; expected 146.5
quietly summarize value if role == "ep_OR"
assert r(N) == 1
scalar f210 = r(mean)
display "ep_OR = " %20.6f f210
* f211 = gp_PA; expected 14.21
quietly summarize value if role == "gp_PA"
assert r(N) == 1
scalar f211 = r(mean)
display "gp_PA = " %20.6f f211
* f212 = gv_PA; expected 54928.0
quietly summarize value if role == "gv_PA"
assert r(N) == 1
scalar f212 = r(mean)
display "gv_PA = " %20.6f f212
* f213 = gn_PA; expected 2895337.0
quietly summarize value if role == "gn_PA"
assert r(N) == 1
scalar f213 = r(mean)
display "gn_PA = " %20.6f f213
* f214 = es_PA; expected 6282941.62
quietly summarize value if role == "es_PA"
assert r(N) == 1
scalar f214 = r(mean)
display "es_PA = " %20.6f f214
* f215 = ec_PA; expected 5563270.0
quietly summarize value if role == "ec_PA"
assert r(N) == 1
scalar f215 = r(mean)
display "ec_PA = " %20.6f f215
* f216 = ep_PA; expected 201.9
quietly summarize value if role == "ep_PA"
assert r(N) == 1
scalar f216 = r(mean)
display "ep_PA = " %20.6f f216
* f217 = gp_RI; expected 19.39
quietly summarize value if role == "gp_RI"
assert r(N) == 1
scalar f217 = r(mean)
display "gp_RI = " %20.6f f217
* f218 = gv_RI; expected 3908.0
quietly summarize value if role == "gv_RI"
assert r(N) == 1
scalar f218 = r(mean)
display "gv_RI = " %20.6f f218
* f219 = gn_RI; expected 253412.0
quietly summarize value if role == "gn_RI"
assert r(N) == 1
scalar f219 = r(mean)
display "gn_RI = " %20.6f f219
* f220 = es_RI; expected 295762.58
quietly summarize value if role == "es_RI"
assert r(N) == 1
scalar f220 = r(mean)
display "es_RI = " %20.6f f220
* f221 = ec_RI; expected 467257.0
quietly summarize value if role == "ec_RI"
assert r(N) == 1
scalar f221 = r(mean)
display "ec_RI = " %20.6f f221
* f222 = ep_RI; expected 301.4
quietly summarize value if role == "ep_RI"
assert r(N) == 1
scalar f222 = r(mean)
display "ep_RI = " %20.6f f222
* f223 = gp_SC; expected 15.91
quietly summarize value if role == "gp_SC"
assert r(N) == 1
scalar f223 = r(mean)
display "gp_SC = " %20.6f f223
* f224 = gv_SC; expected 8911.0
quietly summarize value if role == "gv_SC"
assert r(N) == 1
scalar f224 = r(mean)
display "gv_SC = " %20.6f f224
* f225 = gn_SC; expected 837026.0
quietly summarize value if role == "gn_SC"
assert r(N) == 1
scalar f225 = r(mean)
display "gn_SC = " %20.6f f225
* f226 = es_SC; expected 3399391.92
quietly summarize value if role == "es_SC"
assert r(N) == 1
scalar f226 = r(mean)
display "es_SC = " %20.6f f226
* f227 = ec_SC; expected 2650982.0
quietly summarize value if role == "ec_SC"
assert r(N) == 1
scalar f227 = r(mean)
display "ec_SC = " %20.6f f227
* f228 = ep_SC; expected 154.1
quietly summarize value if role == "ep_SC"
assert r(N) == 1
scalar f228 = r(mean)
display "ep_SC = " %20.6f f228
* f229 = gp_SD; expected 9.42
quietly summarize value if role == "gp_SD"
assert r(N) == 1
scalar f229 = r(mean)
display "gp_SD = " %20.6f f229
* f230 = gv_SD; expected 2633.0
quietly summarize value if role == "gv_SD"
assert r(N) == 1
scalar f230 = r(mean)
display "gv_SD = " %20.6f f230
* f231 = gn_SD; expected 212508.0
quietly summarize value if role == "gn_SD"
assert r(N) == 1
scalar f231 = r(mean)
display "gn_SD = " %20.6f f231
* f232 = es_SD; expected 566738.45
quietly summarize value if role == "es_SD"
assert r(N) == 1
scalar f232 = r(mean)
display "es_SD = " %20.6f f232
* f233 = ec_SD; expected 446662.0
quietly summarize value if role == "ec_SD"
assert r(N) == 1
scalar f233 = r(mean)
display "ec_SD = " %20.6f f233
* f234 = ep_SD; expected 135.8
quietly summarize value if role == "ep_SD"
assert r(N) == 1
scalar f234 = r(mean)
display "ep_SD = " %20.6f f234
* f235 = gp_TN; expected 11.23
quietly summarize value if role == "gp_TN"
assert r(N) == 1
scalar f235 = r(mean)
display "gp_TN = " %20.6f f235
* f236 = gv_TN; expected 18360.0
quietly summarize value if role == "gv_TN"
assert r(N) == 1
scalar f236 = r(mean)
display "gv_TN = " %20.6f f236
* f237 = gn_TN; expected 1252232.0
quietly summarize value if role == "gn_TN"
assert r(N) == 1
scalar f237 = r(mean)
display "gn_TN = " %20.6f f237
* f238 = es_TN; expected 4274763.62
quietly summarize value if role == "es_TN"
assert r(N) == 1
scalar f238 = r(mean)
display "es_TN = " %20.6f f238
* f239 = ec_TN; expected 3121216.0
quietly summarize value if role == "ec_TN"
assert r(N) == 1
scalar f239 = r(mean)
display "ec_TN = " %20.6f f239
* f240 = ep_TN; expected 131.0
quietly summarize value if role == "ep_TN"
assert r(N) == 1
scalar f240 = r(mean)
display "ep_TN = " %20.6f f240
* f241 = gp_TX; expected 16.47
quietly summarize value if role == "gp_TX"
assert r(N) == 1
scalar f241 = r(mean)
display "gp_TX = " %20.6f f241
* f242 = gv_TX; expected 46438.0
quietly summarize value if role == "gv_TX"
assert r(N) == 1
scalar f242 = r(mean)
display "gv_TX = " %20.6f f242
* f243 = gn_TX; expected 5308705.0
quietly summarize value if role == "gn_TX"
assert r(N) == 1
scalar f243 = r(mean)
display "gn_TX = " %20.6f f243
* f244 = es_TX; expected 13959803.28
quietly summarize value if role == "es_TX"
assert r(N) == 1
scalar f244 = r(mean)
display "es_TX = " %20.6f f244
* f245 = ec_TX; expected 12847326.0
quietly summarize value if role == "ec_TX"
assert r(N) == 1
scalar f245 = r(mean)
display "ec_TX = " %20.6f f245
* f246 = ep_TX; expected 156.7
quietly summarize value if role == "ep_TX"
assert r(N) == 1
scalar f246 = r(mean)
display "ep_TX = " %20.6f f246
* f247 = gp_UT; expected 11.28
quietly summarize value if role == "gp_UT"
assert r(N) == 1
scalar f247 = r(mean)
display "gp_UT = " %20.6f f247
* f248 = gv_UT; expected 12302.0
quietly summarize value if role == "gv_UT"
assert r(N) == 1
scalar f248 = r(mean)
display "gv_UT = " %20.6f f248
* f249 = gn_UT; expected 1102955.0
quietly summarize value if role == "gn_UT"
assert r(N) == 1
scalar f249 = r(mean)
display "gn_UT = " %20.6f f249
* f250 = es_UT; expected 957652.17
quietly summarize value if role == "es_UT"
assert r(N) == 1
scalar f250 = r(mean)
display "es_UT = " %20.6f f250
* f251 = ec_UT; expected 1275269.0
quietly summarize value if role == "ec_UT"
assert r(N) == 1
scalar f251 = r(mean)
display "ec_UT = " %20.6f f251
* f252 = ep_UT; expected 128.8
quietly summarize value if role == "ep_UT"
assert r(N) == 1
scalar f252 = r(mean)
display "ep_UT = " %20.6f f252
* f253 = gp_VA; expected 16.34
quietly summarize value if role == "gp_VA"
assert r(N) == 1
scalar f253 = r(mean)
display "gp_VA = " %20.6f f253
* f254 = gv_VA; expected 19219.0
quietly summarize value if role == "gv_VA"
assert r(N) == 1
scalar f254 = r(mean)
display "gv_VA = " %20.6f f254
* f255 = gn_VA; expected 1303910.0
quietly summarize value if role == "gn_VA"
assert r(N) == 1
scalar f255 = r(mean)
display "gn_VA = " %20.6f f255
* f256 = es_VA; expected 5599599.34
quietly summarize value if role == "es_VA"
assert r(N) == 1
scalar f256 = r(mean)
display "es_VA = " %20.6f f256
* f257 = ec_VA; expected 3710267.0
quietly summarize value if role == "ec_VA"
assert r(N) == 1
scalar f257 = r(mean)
display "ec_VA = " %20.6f f257
* f258 = ep_VA; expected 158.7
quietly summarize value if role == "ep_VA"
assert r(N) == 1
scalar f258 = r(mean)
display "ep_VA = " %20.6f f258
* f259 = gp_VT; expected 16.18
quietly summarize value if role == "gp_VT"
assert r(N) == 1
scalar f259 = r(mean)
display "gp_VT = " %20.6f f259
* f260 = gv_VT; expected 792.0
quietly summarize value if role == "gv_VT"
assert r(N) == 1
scalar f260 = r(mean)
display "gv_VT = " %20.6f f260
* f261 = gn_VT; expected 49358.0
quietly summarize value if role == "gn_VT"
assert r(N) == 1
scalar f261 = r(mean)
display "gn_VT = " %20.6f f261
* f262 = es_VT; expected 246627.52
quietly summarize value if role == "es_VT"
assert r(N) == 1
scalar f262 = r(mean)
display "es_VT = " %20.6f f262
* f263 = ec_VT; expected 312241.0
quietly summarize value if role == "ec_VT"
assert r(N) == 1
scalar f263 = r(mean)
display "ec_VT = " %20.6f f263
* f264 = ep_VT; expected 232.9
quietly summarize value if role == "ep_VT"
assert r(N) == 1
scalar f264 = r(mean)
display "ep_VT = " %20.6f f264
* f265 = gp_WA; expected 17.38
quietly summarize value if role == "gp_WA"
assert r(N) == 1
scalar f265 = r(mean)
display "gp_WA = " %20.6f f265
* f266 = gv_WA; expected 12930.0
quietly summarize value if role == "gv_WA"
assert r(N) == 1
scalar f266 = r(mean)
display "gv_WA = " %20.6f f266
* f267 = gn_WA; expected 1287447.0
quietly summarize value if role == "gn_WA"
assert r(N) == 1
scalar f267 = r(mean)
display "gn_WA = " %20.6f f267
* f268 = es_WA; expected 4336157.67
quietly summarize value if role == "es_WA"
assert r(N) == 1
scalar f268 = r(mean)
display "es_WA = " %20.6f f268
* f269 = ec_WA; expected 3415723.0
quietly summarize value if role == "ec_WA"
assert r(N) == 1
scalar f269 = r(mean)
display "ec_WA = " %20.6f f269
* f270 = ep_WA; expected 138.0
quietly summarize value if role == "ep_WA"
assert r(N) == 1
scalar f270 = r(mean)
display "ep_WA = " %20.6f f270
* f271 = gp_WI; expected 11.24
quietly summarize value if role == "gp_WI"
assert r(N) == 1
scalar f271 = r(mean)
display "gp_WI = " %20.6f f271
* f272 = gv_WI; expected 30216.0
quietly summarize value if role == "gv_WI"
assert r(N) == 1
scalar f272 = r(mean)
display "gv_WI = " %20.6f f272
* f273 = gn_WI; expected 1887729.0
quietly summarize value if role == "gn_WI"
assert r(N) == 1
scalar f273 = r(mean)
display "gn_WI = " %20.6f f273
* f274 = es_WI; expected 2276639.91
quietly summarize value if role == "es_WI"
assert r(N) == 1
scalar f274 = r(mean)
display "es_WI = " %20.6f f274
* f275 = ec_WI; expected 2899638.0
quietly summarize value if role == "ec_WI"
assert r(N) == 1
scalar f275 = r(mean)
display "ec_WI = " %20.6f f275
* f276 = ep_WI; expected 181.8
quietly summarize value if role == "ep_WI"
assert r(N) == 1
scalar f276 = r(mean)
display "ep_WI = " %20.6f f276
* f277 = gp_WV; expected 12.15
quietly summarize value if role == "gp_WV"
assert r(N) == 1
scalar f277 = r(mean)
display "gp_WV = " %20.6f f277
* f278 = gv_WV; expected 5594.0
quietly summarize value if role == "gv_WV"
assert r(N) == 1
scalar f278 = r(mean)
display "gv_WV = " %20.6f f278
* f279 = gn_WV; expected 336511.0
quietly summarize value if role == "gn_WV"
assert r(N) == 1
scalar f279 = r(mean)
display "gn_WV = " %20.6f f279
* f280 = es_WV; expected 1410962.13
quietly summarize value if role == "es_WV"
assert r(N) == 1
scalar f280 = r(mean)
display "es_WV = " %20.6f f280
* f281 = ec_WV; expected 869634.0
quietly summarize value if role == "ec_WV"
assert r(N) == 1
scalar f281 = r(mean)
display "ec_WV = " %20.6f f281
* f282 = ep_WV; expected 147.7
quietly summarize value if role == "ep_WV"
assert r(N) == 1
scalar f282 = r(mean)
display "ep_WV = " %20.6f f282
* f283 = gp_WY; expected 10.33
quietly summarize value if role == "gp_WY"
assert r(N) == 1
scalar f283 = r(mean)
display "gp_WY = " %20.6f f283
* f284 = gv_WY; expected 2188.0
quietly summarize value if role == "gv_WY"
assert r(N) == 1
scalar f284 = r(mean)
display "gv_WY = " %20.6f f284
* f285 = gn_WY; expected 174634.0
quietly summarize value if role == "gn_WY"
assert r(N) == 1
scalar f285 = r(mean)
display "gn_WY = " %20.6f f285
* f286 = es_WY; expected 324664.52
quietly summarize value if role == "es_WY"
assert r(N) == 1
scalar f286 = r(mean)
display "es_WY = " %20.6f f286
* f287 = ec_WY; expected 291640.0
quietly summarize value if role == "ec_WY"
assert r(N) == 1
scalar f287 = r(mean)
display "ec_WY = " %20.6f f287
* f288 = ep_WY; expected 128.4
quietly summarize value if role == "ep_WY"
assert r(N) == 1
scalar f288 = r(mean)
display "ep_WY = " %20.6f f288
* f289 = gp_US; expected 13.96
quietly summarize value if role == "gp_US"
assert r(N) == 1
scalar f289 = r(mean)
display "gp_US = " %20.6f f289
* f290 = gv_US; expected 974032.0
quietly summarize value if role == "gv_US"
assert r(N) == 1
scalar f290 = r(mean)
display "gv_US = " %20.6f f290
* f291 = gn_US; expected 73719064.0
quietly summarize value if role == "gn_US"
assert r(N) == 1
scalar f291 = r(mean)
display "gn_US = " %20.6f f291
* f292 = es_US; expected 145127876.9
quietly summarize value if role == "es_US"
assert r(N) == 1
scalar f292 = r(mean)
display "es_US = " %20.6f f292
* f293 = ec_US; expected 144634481.0
quietly summarize value if role == "ec_US"
assert r(N) == 1
scalar f293 = r(mean)
display "ec_US = " %20.6f f293
* f294 = ep_US; expected 174.5
quietly summarize value if role == "ep_US"
assert r(N) == 1
scalar f294 = r(mean)
display "ep_US = " %20.6f f294
