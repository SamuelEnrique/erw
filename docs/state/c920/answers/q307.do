* Reprint the figures of question q307 of chain 920 from q307.csv (Stata; not run here).
* In which state does a home with gas burn the most gas in a year, and in which the least?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q307.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mmcf_AK; expected 21309.0
quietly summarize value if role == "v_AK"
scalar f1 = r(sum)
display "mmcf_AK = " %20.6f f1
* f2 = n_AK; expected 143614.0
quietly summarize value if role == "n_AK"
assert r(N) == 1
scalar f2 = r(mean)
display "n_AK = " %20.6f f2
* f3 = mmcf_per_AK; expected 0.14837689918810143
scalar f3 = f1/f2
display "mmcf_per_AK = " %20.6f f3
* f4 = mcf_per_AK; expected 148.37689918810142
scalar f4 = f3*1000
display "mcf_per_AK = " %20.6f f4
* f5 = mmcf_AL; expected 29493.0
quietly summarize value if role == "v_AL"
scalar f5 = r(sum)
display "mmcf_AL = " %20.6f f5
* f6 = n_AL; expected 799428.0
quietly summarize value if role == "n_AL"
assert r(N) == 1
scalar f6 = r(mean)
display "n_AL = " %20.6f f6
* f7 = mmcf_per_AL; expected 0.03689262822918386
scalar f7 = f5/f6
display "mmcf_per_AL = " %20.6f f7
* f8 = mcf_per_AL; expected 36.89262822918386
scalar f8 = f7*1000
display "mcf_per_AL = " %20.6f f8
* f9 = mmcf_AR; expected 27565.0
quietly summarize value if role == "v_AR"
scalar f9 = r(sum)
display "mmcf_AR = " %20.6f f9
* f10 = n_AR; expected 568727.0
quietly summarize value if role == "n_AR"
assert r(N) == 1
scalar f10 = r(mean)
display "n_AR = " %20.6f f10
* f11 = mmcf_per_AR; expected 0.048467894086266346
scalar f11 = f9/f10
display "mmcf_per_AR = " %20.6f f11
* f12 = mcf_per_AR; expected 48.46789408626635
scalar f12 = f11*1000
display "mcf_per_AR = " %20.6f f12
* f13 = mmcf_AZ; expected 41313.0
quietly summarize value if role == "v_AZ"
scalar f13 = r(sum)
display "mmcf_AZ = " %20.6f f13
* f14 = n_AZ; expected 1395584.0
quietly summarize value if role == "n_AZ"
assert r(N) == 1
scalar f14 = r(mean)
display "n_AZ = " %20.6f f14
* f15 = mmcf_per_AZ; expected 0.029602660964872053
scalar f15 = f13/f14
display "mmcf_per_AZ = " %20.6f f15
* f16 = mcf_per_AZ; expected 29.602660964872054
scalar f16 = f15*1000
display "mcf_per_AZ = " %20.6f f16
* f17 = mmcf_CA; expected 419504.0
quietly summarize value if role == "v_CA"
scalar f17 = r(sum)
display "mmcf_CA = " %20.6f f17
* f18 = n_CA; expected 11428636.0
quietly summarize value if role == "n_CA"
assert r(N) == 1
scalar f18 = r(mean)
display "n_CA = " %20.6f f18
* f19 = mmcf_per_CA; expected 0.03670639260888176
scalar f19 = f17/f18
display "mmcf_per_CA = " %20.6f f19
* f20 = mcf_per_CA; expected 36.706392608881764
scalar f20 = f19*1000
display "mcf_per_CA = " %20.6f f20
* f21 = mmcf_CO; expected 128825.0
quietly summarize value if role == "v_CO"
scalar f21 = r(sum)
display "mmcf_CO = " %20.6f f21
* f22 = n_CO; expected 1937980.0
quietly summarize value if role == "n_CO"
assert r(N) == 1
scalar f22 = r(mean)
display "n_CO = " %20.6f f22
* f23 = mmcf_per_CO; expected 0.0664738542193418
scalar f23 = f21/f22
display "mmcf_per_CO = " %20.6f f23
* f24 = mcf_per_CO; expected 66.47385421934179
scalar f24 = f23*1000
display "mcf_per_CO = " %20.6f f24
* f25 = mmcf_CT; expected 47636.0
quietly summarize value if role == "v_CT"
scalar f25 = r(sum)
display "mmcf_CT = " %20.6f f25
* f26 = n_CT; expected 597512.0
quietly summarize value if role == "n_CT"
assert r(N) == 1
scalar f26 = r(mean)
display "n_CT = " %20.6f f26
* f27 = mmcf_per_CT; expected 0.07972392186265716
scalar f27 = f25/f26
display "mmcf_per_CT = " %20.6f f27
* f28 = mcf_per_CT; expected 79.72392186265716
scalar f28 = f27*1000
display "mcf_per_CT = " %20.6f f28
* f29 = mmcf_DC; expected 10279.0
quietly summarize value if role == "v_DC"
scalar f29 = r(sum)
display "mmcf_DC = " %20.6f f29
* f30 = n_DC; expected 153561.0
quietly summarize value if role == "n_DC"
assert r(N) == 1
scalar f30 = r(mean)
display "n_DC = " %20.6f f30
* f31 = mmcf_per_DC; expected 0.06693756878374066
scalar f31 = f29/f30
display "mmcf_per_DC = " %20.6f f31
* f32 = mcf_per_DC; expected 66.93756878374066
scalar f32 = f31*1000
display "mcf_per_DC = " %20.6f f32
* f33 = mmcf_DE; expected 11059.0
quietly summarize value if role == "v_DE"
scalar f33 = r(sum)
display "mmcf_DE = " %20.6f f33
* f34 = n_DE; expected 203443.0
quietly summarize value if role == "n_DE"
assert r(N) == 1
scalar f34 = r(mean)
display "n_DE = " %20.6f f34
* f35 = mmcf_per_DE; expected 0.05435920626416244
scalar f35 = f33/f34
display "mmcf_per_DE = " %20.6f f35
* f36 = mcf_per_DE; expected 54.359206264162445
scalar f36 = f35*1000
display "mcf_per_DE = " %20.6f f36
* f37 = mmcf_FL; expected 20319.0
quietly summarize value if role == "v_FL"
scalar f37 = r(sum)
display "mmcf_FL = " %20.6f f37
* f38 = n_FL; expected 945906.0
quietly summarize value if role == "n_FL"
assert r(N) == 1
scalar f38 = r(mean)
display "n_FL = " %20.6f f38
* f39 = mmcf_per_FL; expected 0.02148099282592562
scalar f39 = f37/f38
display "mmcf_per_FL = " %20.6f f39
* f40 = mcf_per_FL; expected 21.48099282592562
scalar f40 = f39*1000
display "mcf_per_FL = " %20.6f f40
* f41 = mmcf_GA; expected 131499.0
quietly summarize value if role == "v_GA"
scalar f41 = r(sum)
display "mmcf_GA = " %20.6f f41
* f42 = n_GA; expected 1915244.0
quietly summarize value if role == "n_GA"
assert r(N) == 1
scalar f42 = r(mean)
display "n_GA = " %20.6f f42
* f43 = mmcf_per_GA; expected 0.06865913690370522
scalar f43 = f41/f42
display "mmcf_per_GA = " %20.6f f43
* f44 = mcf_per_GA; expected 68.65913690370522
scalar f44 = f43*1000
display "mcf_per_GA = " %20.6f f44
* f45 = mmcf_HI; expected 615.0
quietly summarize value if role == "v_HI"
scalar f45 = r(sum)
display "mmcf_HI = " %20.6f f45
* f46 = n_HI; expected 28624.0
quietly summarize value if role == "n_HI"
assert r(N) == 1
scalar f46 = r(mean)
display "n_HI = " %20.6f f46
* f47 = mmcf_per_HI; expected 0.0214854667411962
scalar f47 = f45/f46
display "mmcf_per_HI = " %20.6f f47
* f48 = mcf_per_HI; expected 21.4854667411962
scalar f48 = f47*1000
display "mcf_per_HI = " %20.6f f48
* f49 = mmcf_IA; expected 55779.0
quietly summarize value if role == "v_IA"
scalar f49 = r(sum)
display "mmcf_IA = " %20.6f f49
* f50 = n_IA; expected 969793.0
quietly summarize value if role == "n_IA"
assert r(N) == 1
scalar f50 = r(mean)
display "n_IA = " %20.6f f50
* f51 = mmcf_per_IA; expected 0.057516397829227475
scalar f51 = f49/f50
display "mmcf_per_IA = " %20.6f f51
* f52 = mcf_per_IA; expected 57.51639782922747
scalar f52 = f51*1000
display "mcf_per_IA = " %20.6f f52
* f53 = mmcf_ID; expected 33165.0
quietly summarize value if role == "v_ID"
scalar f53 = r(sum)
display "mmcf_ID = " %20.6f f53
* f54 = n_ID; expected 475518.0
quietly summarize value if role == "n_ID"
assert r(N) == 1
scalar f54 = r(mean)
display "n_ID = " %20.6f f54
* f55 = mmcf_per_ID; expected 0.06974499388035785
scalar f55 = f53/f54
display "mmcf_per_ID = " %20.6f f55
* f56 = mcf_per_ID; expected 69.74499388035785
scalar f56 = f55*1000
display "mcf_per_ID = " %20.6f f56
* f57 = mmcf_IL; expected 344459.0
quietly summarize value if role == "v_IL"
scalar f57 = r(sum)
display "mmcf_IL = " %20.6f f57
* f58 = n_IL; expected 4002563.0
quietly summarize value if role == "n_IL"
assert r(N) == 1
scalar f58 = r(mean)
display "n_IL = " %20.6f f58
* f59 = mmcf_per_IL; expected 0.08605960730661828
scalar f59 = f57/f58
display "mmcf_per_IL = " %20.6f f59
* f60 = mcf_per_IL; expected 86.05960730661829
scalar f60 = f59*1000
display "mcf_per_IL = " %20.6f f60
* f61 = mmcf_IN; expected 133327.0
quietly summarize value if role == "v_IN"
scalar f61 = r(sum)
display "mmcf_IN = " %20.6f f61
* f62 = n_IN; expected 1866080.0
quietly summarize value if role == "n_IN"
assert r(N) == 1
scalar f62 = r(mean)
display "n_IN = " %20.6f f62
* f63 = mmcf_per_IN; expected 0.07144763354197034
scalar f63 = f61/f62
display "mmcf_per_IN = " %20.6f f63
* f64 = mcf_per_IN; expected 71.44763354197033
scalar f64 = f63*1000
display "mcf_per_IN = " %20.6f f64
* f65 = mmcf_KS; expected 53743.0
quietly summarize value if role == "v_KS"
scalar f65 = r(sum)
display "mmcf_KS = " %20.6f f65
* f66 = n_KS; expected 892739.0
quietly summarize value if role == "n_KS"
assert r(N) == 1
scalar f66 = r(mean)
display "n_KS = " %20.6f f66
* f67 = mmcf_per_KS; expected 0.06020012568063006
scalar f67 = f65/f66
display "mmcf_per_KS = " %20.6f f67
* f68 = mcf_per_KS; expected 60.20012568063006
scalar f68 = f67*1000
display "mcf_per_KS = " %20.6f f68
* f69 = mmcf_KY; expected 41758.0
quietly summarize value if role == "v_KY"
scalar f69 = r(sum)
display "mmcf_KY = " %20.6f f69
* f70 = n_KY; expected 795860.0
quietly summarize value if role == "n_KY"
assert r(N) == 1
scalar f70 = r(mean)
display "n_KY = " %20.6f f70
* f71 = mmcf_per_KY; expected 0.052469027215841985
scalar f71 = f69/f70
display "mmcf_per_KY = " %20.6f f71
* f72 = mcf_per_KY; expected 52.46902721584198
scalar f72 = f71*1000
display "mcf_per_KY = " %20.6f f72
* f73 = mmcf_LA; expected 31709.0
quietly summarize value if role == "v_LA"
scalar f73 = r(sum)
display "mmcf_LA = " %20.6f f73
* f74 = n_LA; expected 927737.0
quietly summarize value if role == "n_LA"
assert r(N) == 1
scalar f74 = r(mean)
display "n_LA = " %20.6f f74
* f75 = mmcf_per_LA; expected 0.03417886750232016
scalar f75 = f73/f74
display "mmcf_per_LA = " %20.6f f75
* f76 = mcf_per_LA; expected 34.17886750232016
scalar f76 = f75*1000
display "mcf_per_LA = " %20.6f f76
* f77 = mmcf_MA; expected 112215.0
quietly summarize value if role == "v_MA"
scalar f77 = r(sum)
display "mmcf_MA = " %20.6f f77
* f78 = n_MA; expected 1604279.0
quietly summarize value if role == "n_MA"
assert r(N) == 1
scalar f78 = r(mean)
display "n_MA = " %20.6f f78
* f79 = mmcf_per_MA; expected 0.0699473096637181
scalar f79 = f77/f78
display "mmcf_per_MA = " %20.6f f79
* f80 = mcf_per_MA; expected 69.94730966371809
scalar f80 = f79*1000
display "mcf_per_MA = " %20.6f f80
* f81 = mmcf_MD; expected 73466.0
quietly summarize value if role == "v_MD"
scalar f81 = r(sum)
display "mmcf_MD = " %20.6f f81
* f82 = n_MD; expected 1210355.0
quietly summarize value if role == "n_MD"
assert r(N) == 1
scalar f82 = r(mean)
display "n_MD = " %20.6f f82
* f83 = mmcf_per_MD; expected 0.06069789441940587
scalar f83 = f81/f82
display "mmcf_per_MD = " %20.6f f83
* f84 = mcf_per_MD; expected 60.69789441940587
scalar f84 = f83*1000
display "mcf_per_MD = " %20.6f f84
* f85 = mmcf_ME; expected 2960.0
quietly summarize value if role == "v_ME"
scalar f85 = r(sum)
display "mmcf_ME = " %20.6f f85
* f86 = n_ME; expected 42989.0
quietly summarize value if role == "n_ME"
assert r(N) == 1
scalar f86 = r(mean)
display "n_ME = " %20.6f f86
* f87 = mmcf_per_ME; expected 0.06885482332689757
scalar f87 = f85/f86
display "mmcf_per_ME = " %20.6f f87
* f88 = mcf_per_ME; expected 68.85482332689757
scalar f88 = f87*1000
display "mcf_per_ME = " %20.6f f88
* f89 = mmcf_MI; expected 273736.0
quietly summarize value if role == "v_MI"
scalar f89 = r(sum)
display "mmcf_MI = " %20.6f f89
* f90 = n_MI; expected 3441467.0
quietly summarize value if role == "n_MI"
assert r(N) == 1
scalar f90 = r(mean)
display "n_MI = " %20.6f f90
* f91 = mmcf_per_MI; expected 0.07954049828169209
scalar f91 = f89/f90
display "mmcf_per_MI = " %20.6f f91
* f92 = mcf_per_MI; expected 79.54049828169208
scalar f92 = f91*1000
display "mcf_per_MI = " %20.6f f92
* f93 = mmcf_MN; expected 118954.0
quietly summarize value if role == "v_MN"
scalar f93 = r(sum)
display "mmcf_MN = " %20.6f f93
* f94 = n_MN; expected 1663597.0
quietly summarize value if role == "n_MN"
assert r(N) == 1
scalar f94 = r(mean)
display "n_MN = " %20.6f f94
* f95 = mmcf_per_MN; expected 0.07150409624446305
scalar f95 = f93/f94
display "mmcf_per_MN = " %20.6f f95
* f96 = mcf_per_MN; expected 71.50409624446306
scalar f96 = f95*1000
display "mcf_per_MN = " %20.6f f96
* f97 = mmcf_MO; expected 85349.0
quietly summarize value if role == "v_MO"
scalar f97 = r(sum)
display "mmcf_MO = " %20.6f f97
* f98 = n_MO; expected 1461770.0
quietly summarize value if role == "n_MO"
assert r(N) == 1
scalar f98 = r(mean)
display "n_MO = " %20.6f f98
* f99 = mmcf_per_MO; expected 0.05838743441170636
scalar f99 = f97/f98
display "mmcf_per_MO = " %20.6f f99
* f100 = mcf_per_MO; expected 58.38743441170636
scalar f100 = f99*1000
display "mcf_per_MO = " %20.6f f100
* f101 = mmcf_MS; expected 19316.0
quietly summarize value if role == "v_MS"
scalar f101 = r(sum)
display "mmcf_MS = " %20.6f f101
* f102 = n_MS; expected 425053.0
quietly summarize value if role == "n_MS"
assert r(N) == 1
scalar f102 = r(mean)
display "n_MS = " %20.6f f102
* f103 = mmcf_per_MS; expected 0.045443744662430334
scalar f103 = f101/f102
display "mmcf_per_MS = " %20.6f f103
* f104 = mcf_per_MS; expected 45.44374466243033
scalar f104 = f103*1000
display "mcf_per_MS = " %20.6f f104
* f105 = mmcf_MT; expected 21033.0
quietly summarize value if role == "v_MT"
scalar f105 = r(sum)
display "mmcf_MT = " %20.6f f105
* f106 = n_MT; expected 295415.0
quietly summarize value if role == "n_MT"
assert r(N) == 1
scalar f106 = r(mean)
display "n_MT = " %20.6f f106
* f107 = mmcf_per_MT; expected 0.07119814498248227
scalar f107 = f105/f106
display "mmcf_per_MT = " %20.6f f107
* f108 = mcf_per_MT; expected 71.19814498248226
scalar f108 = f107*1000
display "mcf_per_MT = " %20.6f f108
* f109 = mmcf_NC; expected 68778.0
quietly summarize value if role == "v_NC"
scalar f109 = r(sum)
display "mmcf_NC = " %20.6f f109
* f110 = n_NC; expected 1444353.0
quietly summarize value if role == "n_NC"
assert r(N) == 1
scalar f110 = r(mean)
display "n_NC = " %20.6f f110
* f111 = mmcf_per_NC; expected 0.04761855308224513
scalar f111 = f109/f110
display "mmcf_per_NC = " %20.6f f111
* f112 = mcf_per_NC; expected 47.61855308224513
scalar f112 = f111*1000
display "mcf_per_NC = " %20.6f f112
* f113 = mmcf_ND; expected 11625.0
quietly summarize value if role == "v_ND"
scalar f113 = r(sum)
display "mmcf_ND = " %20.6f f113
* f114 = n_ND; expected 158611.0
quietly summarize value if role == "n_ND"
assert r(N) == 1
scalar f114 = r(mean)
display "n_ND = " %20.6f f114
* f115 = mmcf_per_ND; expected 0.07329252069528595
scalar f115 = f113/f114
display "mmcf_per_ND = " %20.6f f115
* f116 = mcf_per_ND; expected 73.29252069528596
scalar f116 = f115*1000
display "mcf_per_ND = " %20.6f f116
* f117 = mmcf_NE; expected 33466.0
quietly summarize value if role == "v_NE"
scalar f117 = r(sum)
display "mmcf_NE = " %20.6f f117
* f118 = n_NE; expected 560551.0
quietly summarize value if role == "n_NE"
assert r(N) == 1
scalar f118 = r(mean)
display "n_NE = " %20.6f f118
* f119 = mmcf_per_NE; expected 0.05970197180987992
scalar f119 = f117/f118
display "mmcf_per_NE = " %20.6f f119
* f120 = mcf_per_NE; expected 59.70197180987992
scalar f120 = f119*1000
display "mcf_per_NE = " %20.6f f120
* f121 = mmcf_NH; expected 6910.0
quietly summarize value if role == "v_NH"
scalar f121 = r(sum)
display "mmcf_NH = " %20.6f f121
* f122 = n_NH; expected 116692.0
quietly summarize value if role == "n_NH"
assert r(N) == 1
scalar f122 = r(mean)
display "n_NH = " %20.6f f122
* f123 = mmcf_per_NH; expected 0.05921571315942824
scalar f123 = f121/f122
display "mmcf_per_NH = " %20.6f f123
* f124 = mcf_per_NH; expected 59.21571315942824
scalar f124 = f123*1000
display "mcf_per_NH = " %20.6f f124
* f125 = mmcf_NJ; expected 219879.0
quietly summarize value if role == "v_NJ"
scalar f125 = r(sum)
display "mmcf_NJ = " %20.6f f125
* f126 = n_NJ; expected 2839369.0
quietly summarize value if role == "n_NJ"
assert r(N) == 1
scalar f126 = r(mean)
display "n_NJ = " %20.6f f126
* f127 = mmcf_per_NJ; expected 0.07743938882195305
scalar f127 = f125/f126
display "mmcf_per_NJ = " %20.6f f127
* f128 = mcf_per_NJ; expected 77.43938882195305
scalar f128 = f127*1000
display "mcf_per_NJ = " %20.6f f128
* f129 = mmcf_NM; expected 35811.0
quietly summarize value if role == "v_NM"
scalar f129 = r(sum)
display "mmcf_NM = " %20.6f f129
* f130 = n_NM; expected 619406.0
quietly summarize value if role == "n_NM"
assert r(N) == 1
scalar f130 = r(mean)
display "n_NM = " %20.6f f130
* f131 = mmcf_per_NM; expected 0.057815067984488364
scalar f131 = f129/f130
display "mmcf_per_NM = " %20.6f f131
* f132 = mcf_per_NM; expected 57.815067984488365
scalar f132 = f131*1000
display "mcf_per_NM = " %20.6f f132
* f133 = mmcf_NV; expected 44067.0
quietly summarize value if role == "v_NV"
scalar f133 = r(sum)
display "mmcf_NV = " %20.6f f133
* f134 = n_NV; expected 966710.0
quietly summarize value if role == "n_NV"
assert r(N) == 1
scalar f134 = r(mean)
display "n_NV = " %20.6f f134
* f135 = mmcf_per_NV; expected 0.04558450828066328
scalar f135 = f133/f134
display "mmcf_per_NV = " %20.6f f135
* f136 = mcf_per_NV; expected 45.58450828066328
scalar f136 = f135*1000
display "mcf_per_NV = " %20.6f f136
* f137 = mmcf_NY; expected 400446.0
quietly summarize value if role == "v_NY"
scalar f137 = r(sum)
display "mmcf_NY = " %20.6f f137
* f138 = n_NY; expected 4617162.0
quietly summarize value if role == "n_NY"
assert r(N) == 1
scalar f138 = r(mean)
display "n_NY = " %20.6f f138
* f139 = mmcf_per_NY; expected 0.08672990031538855
scalar f139 = f137/f138
display "mmcf_per_NY = " %20.6f f139
* f140 = mcf_per_NY; expected 86.72990031538855
scalar f140 = f139*1000
display "mcf_per_NY = " %20.6f f140
* f141 = mmcf_OH; expected 247244.0
quietly summarize value if role == "v_OH"
scalar f141 = r(sum)
display "mmcf_OH = " %20.6f f141
* f142 = n_OH; expected 3501459.0
quietly summarize value if role == "n_OH"
assert r(N) == 1
scalar f142 = r(mean)
display "n_OH = " %20.6f f142
* f143 = mmcf_per_OH; expected 0.07061170786235109
scalar f143 = f141/f142
display "mmcf_per_OH = " %20.6f f143
* f144 = mcf_per_OH; expected 70.61170786235108
scalar f144 = f143*1000
display "mcf_per_OH = " %20.6f f144
* f145 = mmcf_OK; expected 53476.0
quietly summarize value if role == "v_OK"
scalar f145 = r(sum)
display "mmcf_OK = " %20.6f f145
* f146 = n_OK; expected 989595.0
quietly summarize value if role == "n_OK"
assert r(N) == 1
scalar f146 = r(mean)
display "n_OK = " %20.6f f146
* f147 = mmcf_per_OK; expected 0.054038268180417244
scalar f147 = f145/f146
display "mmcf_per_OK = " %20.6f f147
* f148 = mcf_per_OK; expected 54.03826818041724
scalar f148 = f147*1000
display "mcf_per_OK = " %20.6f f148
* f149 = mmcf_OR; expected 44912.0
quietly summarize value if role == "v_OR"
scalar f149 = r(sum)
display "mmcf_OR = " %20.6f f149
* f150 = n_OR; expected 809918.0
quietly summarize value if role == "n_OR"
assert r(N) == 1
scalar f150 = r(mean)
display "n_OR = " %20.6f f150
* f151 = mmcf_per_OR; expected 0.05545252729288644
scalar f151 = f149/f150
display "mmcf_per_OR = " %20.6f f151
* f152 = mcf_per_OR; expected 55.45252729288644
scalar f152 = f151*1000
display "mcf_per_OR = " %20.6f f152
* f153 = mmcf_PA; expected 211664.0
quietly summarize value if role == "v_PA"
scalar f153 = r(sum)
display "mmcf_PA = " %20.6f f153
* f154 = n_PA; expected 2895337.0
quietly summarize value if role == "n_PA"
assert r(N) == 1
scalar f154 = r(mean)
display "n_PA = " %20.6f f154
* f155 = mmcf_per_PA; expected 0.0731051342209905
scalar f155 = f153/f154
display "mmcf_per_PA = " %20.6f f155
* f156 = mcf_per_PA; expected 73.10513422099051
scalar f156 = f155*1000
display "mcf_per_PA = " %20.6f f156
* f157 = mmcf_RI; expected 17652.0
quietly summarize value if role == "v_RI"
scalar f157 = r(sum)
display "mmcf_RI = " %20.6f f157
* f158 = n_RI; expected 253412.0
quietly summarize value if role == "n_RI"
assert r(N) == 1
scalar f158 = r(mean)
display "n_RI = " %20.6f f158
* f159 = mmcf_per_RI; expected 0.06965731693842439
scalar f159 = f157/f158
display "mmcf_per_RI = " %20.6f f159
* f160 = mcf_per_RI; expected 69.65731693842439
scalar f160 = f159*1000
display "mcf_per_RI = " %20.6f f160
* f161 = mmcf_SC; expected 33365.0
quietly summarize value if role == "v_SC"
scalar f161 = r(sum)
display "mmcf_SC = " %20.6f f161
* f162 = n_SC; expected 837026.0
quietly summarize value if role == "n_SC"
assert r(N) == 1
scalar f162 = r(mean)
display "n_SC = " %20.6f f162
* f163 = mmcf_per_SC; expected 0.03986136631359122
scalar f163 = f161/f162
display "mmcf_per_SC = " %20.6f f163
* f164 = mcf_per_SC; expected 39.86136631359122
scalar f164 = f163*1000
display "mcf_per_SC = " %20.6f f164
* f165 = mmcf_SD; expected 12270.0
quietly summarize value if role == "v_SD"
scalar f165 = r(sum)
display "mmcf_SD = " %20.6f f165
* f166 = n_SD; expected 212508.0
quietly summarize value if role == "n_SD"
assert r(N) == 1
scalar f166 = r(mean)
display "n_SD = " %20.6f f166
* f167 = mmcf_per_SD; expected 0.05773900276695466
scalar f167 = f165/f166
display "mmcf_per_SD = " %20.6f f167
* f168 = mcf_per_SD; expected 57.739002766954655
scalar f168 = f167*1000
display "mcf_per_SD = " %20.6f f168
* f169 = mmcf_TN; expected 66370.0
quietly summarize value if role == "v_TN"
scalar f169 = r(sum)
display "mmcf_TN = " %20.6f f169
* f170 = n_TN; expected 1252232.0
quietly summarize value if role == "n_TN"
assert r(N) == 1
scalar f170 = r(mean)
display "n_TN = " %20.6f f170
* f171 = mmcf_per_TN; expected 0.053001360770208714
scalar f171 = f169/f170
display "mmcf_per_TN = " %20.6f f171
* f172 = mcf_per_TN; expected 53.00136077020871
scalar f172 = f171*1000
display "mcf_per_TN = " %20.6f f172
* f173 = mmcf_TX; expected 197085.0
quietly summarize value if role == "v_TX"
scalar f173 = r(sum)
display "mmcf_TX = " %20.6f f173
* f174 = n_TX; expected 5308705.0
quietly summarize value if role == "n_TX"
assert r(N) == 1
scalar f174 = r(mean)
display "n_TX = " %20.6f f174
* f175 = mmcf_per_TX; expected 0.03712487320354022
scalar f175 = f173/f174
display "mmcf_per_TX = " %20.6f f175
* f176 = mcf_per_TX; expected 37.124873203540226
scalar f176 = f175*1000
display "mcf_per_TX = " %20.6f f176
* f177 = mmcf_UT; expected 74108.0
quietly summarize value if role == "v_UT"
scalar f177 = r(sum)
display "mmcf_UT = " %20.6f f177
* f178 = n_UT; expected 1102955.0
quietly summarize value if role == "n_UT"
assert r(N) == 1
scalar f178 = r(mean)
display "n_UT = " %20.6f f178
* f179 = mmcf_per_UT; expected 0.0671904112135128
scalar f179 = f177/f178
display "mmcf_per_UT = " %20.6f f179
* f180 = mcf_per_UT; expected 67.1904112135128
scalar f180 = f179*1000
display "mcf_per_UT = " %20.6f f180
* f181 = mmcf_VA; expected 75247.0
quietly summarize value if role == "v_VA"
scalar f181 = r(sum)
display "mmcf_VA = " %20.6f f181
* f182 = n_VA; expected 1303910.0
quietly summarize value if role == "n_VA"
assert r(N) == 1
scalar f182 = r(mean)
display "n_VA = " %20.6f f182
* f183 = mmcf_per_VA; expected 0.05770873756624307
scalar f183 = f181/f182
display "mmcf_per_VA = " %20.6f f183
* f184 = mcf_per_VA; expected 57.708737566243066
scalar f184 = f183*1000
display "mcf_per_VA = " %20.6f f184
* f185 = mmcf_VT; expected 3540.0
quietly summarize value if role == "v_VT"
scalar f185 = r(sum)
display "mmcf_VT = " %20.6f f185
* f186 = n_VT; expected 49358.0
quietly summarize value if role == "n_VT"
assert r(N) == 1
scalar f186 = r(mean)
display "n_VT = " %20.6f f186
* f187 = mmcf_per_VT; expected 0.07172089630860246
scalar f187 = f185/f186
display "mmcf_per_VT = " %20.6f f187
* f188 = mcf_per_VT; expected 71.72089630860245
scalar f188 = f187*1000
display "mcf_per_VT = " %20.6f f188
* f189 = mmcf_WA; expected 84518.0
quietly summarize value if role == "v_WA"
scalar f189 = r(sum)
display "mmcf_WA = " %20.6f f189
* f190 = n_WA; expected 1287447.0
quietly summarize value if role == "n_WA"
assert r(N) == 1
scalar f190 = r(mean)
display "n_WA = " %20.6f f190
* f191 = mmcf_per_WA; expected 0.0656477509365434
scalar f191 = f189/f190
display "mmcf_per_WA = " %20.6f f191
* f192 = mcf_per_WA; expected 65.6477509365434
scalar f192 = f191*1000
display "mcf_per_WA = " %20.6f f192
* f193 = mmcf_WI; expected 123086.0
quietly summarize value if role == "v_WI"
scalar f193 = r(sum)
display "mmcf_WI = " %20.6f f193
* f194 = n_WI; expected 1887729.0
quietly summarize value if role == "n_WI"
assert r(N) == 1
scalar f194 = r(mean)
display "n_WI = " %20.6f f194
* f195 = mmcf_per_WI; expected 0.06520321508013067
scalar f195 = f193/f194
display "mmcf_per_WI = " %20.6f f195
* f196 = mcf_per_WI; expected 65.20321508013068
scalar f196 = f195*1000
display "mcf_per_WI = " %20.6f f196
* f197 = mmcf_WV; expected 20957.0
quietly summarize value if role == "v_WV"
scalar f197 = r(sum)
display "mmcf_WV = " %20.6f f197
* f198 = n_WV; expected 336511.0
quietly summarize value if role == "n_WV"
assert r(N) == 1
scalar f198 = r(mean)
display "n_WV = " %20.6f f198
* f199 = mmcf_per_WV; expected 0.06227731039995721
scalar f199 = f197/f198
display "mmcf_per_WV = " %20.6f f199
* f200 = mcf_per_WV; expected 62.27731039995721
scalar f200 = f199*1000
display "mcf_per_WV = " %20.6f f200
* f201 = mmcf_WY; expected 12137.0
quietly summarize value if role == "v_WY"
scalar f201 = r(sum)
display "mmcf_WY = " %20.6f f201
* f202 = n_WY; expected 174634.0
quietly summarize value if role == "n_WY"
assert r(N) == 1
scalar f202 = r(mean)
display "n_WY = " %20.6f f202
* f203 = mmcf_per_WY; expected 0.06949963924550774
scalar f203 = f201/f202
display "mmcf_per_WY = " %20.6f f203
* f204 = mcf_per_WY; expected 69.49963924550774
scalar f204 = f203*1000
display "mcf_per_WY = " %20.6f f204
* f205 = mmcf_US; expected 4389002.0
quietly summarize value if role == "v_US"
scalar f205 = r(sum)
display "mmcf_US = " %20.6f f205
* f206 = n_US; expected 73719064.0
quietly summarize value if role == "n_US"
assert r(N) == 1
scalar f206 = r(mean)
display "n_US = " %20.6f f206
* f207 = mmcf_per_US; expected 0.059536865525042476
scalar f207 = f205/f206
display "mmcf_per_US = " %20.6f f207
* f208 = mcf_per_US; expected 59.53686552504248
scalar f208 = f207*1000
display "mcf_per_US = " %20.6f f208
