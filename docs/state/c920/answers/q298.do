* Reprint the figures of question q298 of chain 920 from q298.csv (Stata; not run here).
* How many tons of CO2 does an average home's electricity put out in a year, in the cleanest and dirtiest states?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q298.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rate_AK; expected 542.496032
quietly summarize value if role == "rate_AK"
assert r(N) == 1
scalar f1 = r(mean)
display "rate_AK = " %20.6f f1
* f2 = mwh_AK; expected 2070594.0
quietly summarize value if role == "s_AK"
scalar f2 = r(sum)
display "mwh_AK = " %20.6f f2
* f3 = homes_AK; expected 298394.5833333333
quietly summarize value if role == "c_AK"
scalar f3 = r(mean)
display "homes_AK = " %20.6f f3
* f4 = mwh_home_AK; expected 6.9391138970071795
scalar f4 = f2/f3
display "mwh_home_AK = " %20.6f f4
* f5 = rate_AL; expected 338.833224
quietly summarize value if role == "rate_AL"
assert r(N) == 1
scalar f5 = r(mean)
display "rate_AL = " %20.6f f5
* f6 = mwh_AL; expected 32899071.0
quietly summarize value if role == "s_AL"
scalar f6 = r(sum)
display "mwh_AL = " %20.6f f6
* f7 = homes_AL; expected 2398170.9166666665
quietly summarize value if role == "c_AL"
scalar f7 = r(mean)
display "homes_AL = " %20.6f f7
* f8 = mwh_home_AL; expected 13.71840129131747
scalar f8 = f6/f7
display "mwh_home_AL = " %20.6f f8
* f9 = rate_AR; expected 435.44832
quietly summarize value if role == "rate_AR"
assert r(N) == 1
scalar f9 = r(mean)
display "rate_AR = " %20.6f f9
* f10 = mwh_AR; expected 18580638.03
quietly summarize value if role == "s_AR"
scalar f10 = r(sum)
display "mwh_AR = " %20.6f f10
* f11 = homes_AR; expected 1476943.5833333333
quietly summarize value if role == "c_AR"
scalar f11 = r(mean)
display "homes_AR = " %20.6f f11
* f12 = mwh_home_AR; expected 12.580465658725512
scalar f12 = f10/f11
display "mwh_home_AR = " %20.6f f12
* f13 = rate_AZ; expected 287.577328
quietly summarize value if role == "rate_AZ"
assert r(N) == 1
scalar f13 = r(mean)
display "rate_AZ = " %20.6f f13
* f14 = mwh_AZ; expected 40434930.980000004
quietly summarize value if role == "s_AZ"
scalar f14 = r(sum)
display "mwh_AZ = " %20.6f f14
* f15 = homes_AZ; expected 3134731.6666666665
quietly summarize value if role == "c_AZ"
scalar f15 = r(mean)
display "homes_AZ = " %20.6f f15
* f16 = mwh_home_AZ; expected 12.899008680700476
scalar f16 = f14/f15
display "mwh_home_AZ = " %20.6f f16
* f17 = rate_CA; expected 184.611944
quietly summarize value if role == "rate_CA"
assert r(N) == 1
scalar f17 = r(mean)
display "rate_CA = " %20.6f f17
* f18 = mwh_CA; expected 85850538.02
quietly summarize value if role == "s_CA"
scalar f18 = r(sum)
display "mwh_CA = " %20.6f f18
* f19 = homes_CA; expected 14217179.083333334
quietly summarize value if role == "c_CA"
scalar f19 = r(mean)
display "homes_CA = " %20.6f f19
* f20 = mwh_home_CA; expected 6.0385071832317125
scalar f20 = f18/f19
display "mwh_home_CA = " %20.6f f20
* f21 = rate_CO; expected 434.541136
quietly summarize value if role == "rate_CO"
assert r(N) == 1
scalar f21 = r(mean)
display "rate_CO = " %20.6f f21
* f22 = mwh_CO; expected 20693690.01
quietly summarize value if role == "s_CO"
scalar f22 = r(sum)
display "mwh_CO = " %20.6f f22
* f23 = homes_CO; expected 2557727.3333333335
quietly summarize value if role == "c_CO"
scalar f23 = r(mean)
display "homes_CO = " %20.6f f23
* f24 = mwh_home_CO; expected 8.090655223608668
scalar f24 = f22/f23
display "mwh_home_CO = " %20.6f f24
* f25 = rate_CT; expected 245.393272
quietly summarize value if role == "rate_CT"
assert r(N) == 1
scalar f25 = r(mean)
display "rate_CT = " %20.6f f25
* f26 = mwh_CT; expected 12941903.01
quietly summarize value if role == "s_CT"
scalar f26 = r(sum)
display "mwh_CT = " %20.6f f26
* f27 = homes_CT; expected 1552745.4166666667
quietly summarize value if role == "c_CT"
scalar f27 = r(mean)
display "homes_CT = " %20.6f f27
* f28 = mwh_home_CT; expected 8.334851850848054
scalar f28 = f26/f27
display "mwh_home_CT = " %20.6f f28
* f29 = rate_DC; expected 425.015704
quietly summarize value if role == "rate_DC"
assert r(N) == 1
scalar f29 = r(mean)
display "rate_DC = " %20.6f f29
* f30 = mwh_DC; expected 2445805.01
quietly summarize value if role == "s_DC"
scalar f30 = r(sum)
display "mwh_DC = " %20.6f f30
* f31 = homes_DC; expected 318780.25
quietly summarize value if role == "c_DC"
scalar f31 = r(mean)
display "homes_DC = " %20.6f f31
* f32 = mwh_home_DC; expected 7.672385632422334
scalar f32 = f30/f31
display "mwh_home_DC = " %20.6f f32
* f33 = rate_DE; expected 510.744592
quietly summarize value if role == "rate_DE"
assert r(N) == 1
scalar f33 = r(mean)
display "rate_DE = " %20.6f f33
* f34 = mwh_DE; expected 5174514.01
quietly summarize value if role == "s_DE"
scalar f34 = r(sum)
display "mwh_DE = " %20.6f f34
* f35 = homes_DE; expected 473507.0833333333
quietly summarize value if role == "c_DE"
scalar f35 = r(mean)
display "homes_DE = " %20.6f f35
* f36 = mwh_home_DE; expected 10.928060407403269
scalar f36 = f34/f35
display "mwh_home_DE = " %20.6f f36
* f37 = rate_FL; expected 346.99788
quietly summarize value if role == "rate_FL"
assert r(N) == 1
scalar f37 = r(mean)
display "rate_FL = " %20.6f f37
* f38 = mwh_FL; expected 138370720.03
quietly summarize value if role == "s_FL"
scalar f38 = r(sum)
display "mwh_FL = " %20.6f f38
* f39 = homes_FL; expected 10443370.166666666
quietly summarize value if role == "c_FL"
scalar f39 = r(mean)
display "homes_FL = " %20.6f f39
* f40 = mwh_home_FL; expected 13.249623236726217
scalar f40 = f38/f39
display "mwh_home_FL = " %20.6f f40
* f41 = rate_GA; expected 304.813824
quietly summarize value if role == "rate_GA"
assert r(N) == 1
scalar f41 = r(mean)
display "rate_GA = " %20.6f f41
* f42 = mwh_GA; expected 62062952.99
quietly summarize value if role == "s_GA"
scalar f42 = r(sum)
display "mwh_GA = " %20.6f f42
* f43 = homes_GA; expected 4815500.25
quietly summarize value if role == "c_GA"
scalar f43 = r(mean)
display "homes_GA = " %20.6f f43
* f44 = mwh_home_GA; expected 12.888163174739738
scalar f44 = f42/f43
display "mwh_home_GA = " %20.6f f44
* f45 = rate_HI; expected 646.822192
quietly summarize value if role == "rate_HI"
assert r(N) == 1
scalar f45 = r(mean)
display "rate_HI = " %20.6f f45
* f46 = mwh_HI; expected 2651594.02
quietly summarize value if role == "s_HI"
scalar f46 = r(sum)
display "mwh_HI = " %20.6f f46
* f47 = homes_HI; expected 446510.8333333333
quietly summarize value if role == "c_HI"
scalar f47 = r(mean)
display "homes_HI = " %20.6f f47
* f48 = mwh_home_HI; expected 5.938476341559462
scalar f48 = f46/f47
display "mwh_home_HI = " %20.6f f48
* f49 = rate_IA; expected 317.060808
quietly summarize value if role == "rate_IA"
assert r(N) == 1
scalar f49 = r(mean)
display "rate_IA = " %20.6f f49
* f50 = mwh_IA; expected 14468849.98
quietly summarize value if role == "s_IA"
scalar f50 = r(sum)
display "mwh_IA = " %20.6f f50
* f51 = homes_IA; expected 1448810.75
quietly summarize value if role == "c_IA"
scalar f51 = r(mean)
display "homes_IA = " %20.6f f51
* f52 = mwh_home_IA; expected 9.98670805003345
scalar f52 = f50/f51
display "mwh_home_IA = " %20.6f f52
* f53 = rate_ID; expected 173.272144
quietly summarize value if role == "rate_ID"
assert r(N) == 1
scalar f53 = r(mean)
display "rate_ID = " %20.6f f53
* f54 = mwh_ID; expected 9832269.0
quietly summarize value if role == "s_ID"
scalar f54 = r(sum)
display "mwh_ID = " %20.6f f54
* f55 = homes_ID; expected 868141.0
quietly summarize value if role == "c_ID"
scalar f55 = r(mean)
display "homes_ID = " %20.6f f55
* f56 = mwh_home_ID; expected 11.325659080725366
scalar f56 = f54/f55
display "mwh_home_ID = " %20.6f f56
* f57 = rate_IL; expected 231.33192
quietly summarize value if role == "rate_IL"
assert r(N) == 1
scalar f57 = r(mean)
display "rate_IL = " %20.6f f57
* f58 = mwh_IL; expected 44850718.99
quietly summarize value if role == "s_IL"
scalar f58 = r(sum)
display "mwh_IL = " %20.6f f58
* f59 = homes_IL; expected 5392473.416666667
quietly summarize value if role == "c_IL"
scalar f59 = r(mean)
display "homes_IL = " %20.6f f59
* f60 = mwh_home_IL; expected 8.317281426252125
scalar f60 = f58/f59
display "mwh_home_IL = " %20.6f f60
* f61 = rate_IN; expected 631.853656
quietly summarize value if role == "rate_IN"
assert r(N) == 1
scalar f61 = r(mean)
display "rate_IN = " %20.6f f61
* f62 = mwh_IN; expected 33048641.0
quietly summarize value if role == "s_IN"
scalar f62 = r(sum)
display "mwh_IN = " %20.6f f62
* f63 = homes_IN; expected 3056214.75
quietly summarize value if role == "c_IN"
scalar f63 = r(mean)
display "homes_IN = " %20.6f f63
* f64 = mwh_home_IN; expected 10.813585989008136
scalar f64 = f62/f63
display "mwh_home_IN = " %20.6f f64
* f65 = rate_KS; expected 308.44256
quietly summarize value if role == "rate_KS"
assert r(N) == 1
scalar f65 = r(mean)
display "rate_KS = " %20.6f f65
* f66 = mwh_KS; expected 13839988.97
quietly summarize value if role == "s_KS"
scalar f66 = r(sum)
display "mwh_KS = " %20.6f f66
* f67 = homes_KS; expected 1317084.8333333333
quietly summarize value if role == "c_KS"
scalar f67 = r(mean)
display "homes_KS = " %20.6f f67
* f68 = mwh_home_KS; expected 10.508046725413411
scalar f68 = f66/f67
display "mwh_home_KS = " %20.6f f68
* f69 = rate_KY; expected 791.064448
quietly summarize value if role == "rate_KY"
assert r(N) == 1
scalar f69 = r(mean)
display "rate_KY = " %20.6f f69
* f70 = mwh_KY; expected 26085708.99
quietly summarize value if role == "s_KY"
scalar f70 = r(sum)
display "mwh_KY = " %20.6f f70
* f71 = homes_KY; expected 2077213.4166666667
quietly summarize value if role == "c_KY"
scalar f71 = r(mean)
display "homes_KY = " %20.6f f71
* f72 = mwh_home_KY; expected 12.558030282637063
scalar f72 = f70/f71
display "mwh_home_KY = " %20.6f f72
* f73 = rate_LA; expected 420.479784
quietly summarize value if role == "rate_LA"
assert r(N) == 1
scalar f73 = r(mean)
display "rate_LA = " %20.6f f73
* f74 = mwh_LA; expected 30974840.01
quietly summarize value if role == "s_LA"
scalar f74 = r(sum)
display "mwh_LA = " %20.6f f74
* f75 = homes_LA; expected 2147741.9166666665
quietly summarize value if role == "c_LA"
scalar f75 = r(mean)
display "homes_LA = " %20.6f f75
* f76 = mwh_home_LA; expected 14.422049395056508
scalar f76 = f74/f75
display "mwh_home_LA = " %20.6f f76
* f77 = rate_MA; expected 424.562112
quietly summarize value if role == "rate_MA"
assert r(N) == 1
scalar f77 = r(mean)
display "rate_MA = " %20.6f f77
* f78 = mwh_MA; expected 19992634.990000002
quietly summarize value if role == "s_MA"
scalar f78 = r(sum)
display "mwh_MA = " %20.6f f78
* f79 = homes_MA; expected 2924530.3333333335
quietly summarize value if role == "c_MA"
scalar f79 = r(mean)
display "homes_MA = " %20.6f f79
* f80 = mwh_home_MA; expected 6.836186570584382
scalar f80 = f78/f79
display "mwh_home_MA = " %20.6f f80
* f81 = rate_MD; expected 273.969568
quietly summarize value if role == "rate_MD"
assert r(N) == 1
scalar f81 = r(mean)
display "rate_MD = " %20.6f f81
* f82 = mwh_MD; expected 27327356.009999998
quietly summarize value if role == "s_MD"
scalar f82 = r(sum)
display "mwh_MD = " %20.6f f82
* f83 = homes_MD; expected 2451753.75
quietly summarize value if role == "c_MD"
scalar f83 = r(mean)
display "homes_MD = " %20.6f f83
* f84 = mwh_home_MD; expected 11.146044340709174
scalar f84 = f82/f83
display "mwh_home_MD = " %20.6f f84
* f85 = rate_ME; expected 220.899304
quietly summarize value if role == "rate_ME"
assert r(N) == 1
scalar f85 = r(mean)
display "rate_ME = " %20.6f f85
* f86 = mwh_ME; expected 4901491.99
quietly summarize value if role == "s_ME"
scalar f86 = r(sum)
display "mwh_ME = " %20.6f f86
* f87 = homes_ME; expected 742548.5
quietly summarize value if role == "c_ME"
scalar f87 = r(mean)
display "homes_ME = " %20.6f f87
* f88 = mwh_home_ME; expected 6.600904843252663
scalar f88 = f86/f87
display "mwh_home_ME = " %20.6f f88
* f89 = rate_MI; expected 434.087544
quietly summarize value if role == "rate_MI"
assert r(N) == 1
scalar f89 = r(mean)
display "rate_MI = " %20.6f f89
* f90 = mwh_MI; expected 33504932.02
quietly summarize value if role == "s_MI"
scalar f90 = r(sum)
display "mwh_MI = " %20.6f f90
* f91 = homes_MI; expected 4516364.25
quietly summarize value if role == "c_MI"
scalar f91 = r(mean)
display "homes_MI = " %20.6f f91
* f92 = mwh_home_MI; expected 7.418562845102673
scalar f92 = f90/f91
display "mwh_home_MI = " %20.6f f92
* f93 = rate_MN; expected 347.451472
quietly summarize value if role == "rate_MN"
assert r(N) == 1
scalar f93 = r(mean)
display "rate_MN = " %20.6f f93
* f94 = mwh_MN; expected 22062757.97
quietly summarize value if role == "s_MN"
scalar f94 = r(sum)
display "mwh_MN = " %20.6f f94
* f95 = homes_MN; expected 2581181.6666666665
quietly summarize value if role == "c_MN"
scalar f95 = r(mean)
display "homes_MN = " %20.6f f95
* f96 = mwh_home_MN; expected 8.547541715067196
scalar f96 = f94/f95
display "mwh_home_MN = " %20.6f f96
* f97 = rate_MO; expected 660.429952
quietly summarize value if role == "rate_MO"
assert r(N) == 1
scalar f97 = r(mean)
display "rate_MO = " %20.6f f97
* f98 = mwh_MO; expected 35226895.01
quietly summarize value if role == "s_MO"
scalar f98 = r(sum)
display "mwh_MO = " %20.6f f98
* f99 = homes_MO; expected 2933903.6666666665
quietly summarize value if role == "c_MO"
scalar f99 = r(mean)
display "homes_MO = " %20.6f f99
* f100 = mwh_home_MO; expected 12.006834242796657
scalar f100 = f98/f99
display "mwh_home_MO = " %20.6f f100
* f101 = rate_MS; expected 360.152048
quietly summarize value if role == "rate_MS"
assert r(N) == 1
scalar f101 = r(mean)
display "rate_MS = " %20.6f f101
* f102 = mwh_MS; expected 18593200.990000002
quietly summarize value if role == "s_MS"
scalar f102 = r(sum)
display "mwh_MS = " %20.6f f102
* f103 = homes_MS; expected 1340457.75
quietly summarize value if role == "c_MS"
scalar f103 = r(mean)
display "homes_MS = " %20.6f f103
* f104 = mwh_home_MS; expected 13.870784804668407
scalar f104 = f102/f103
display "mwh_home_MS = " %20.6f f104
* f105 = rate_MT; expected 439.530648
quietly summarize value if role == "rate_MT"
assert r(N) == 1
scalar f105 = r(mean)
display "rate_MT = " %20.6f f105
* f106 = mwh_MT; expected 5700240.99
quietly summarize value if role == "s_MT"
scalar f106 = r(sum)
display "mwh_MT = " %20.6f f106
* f107 = homes_MT; expected 557429.4166666666
quietly summarize value if role == "c_MT"
scalar f107 = r(mean)
display "homes_MT = " %20.6f f107
* f108 = mwh_home_MT; expected 10.225942190289265
scalar f108 = f106/f107
display "mwh_home_MT = " %20.6f f108
* f109 = rate_NC; expected 303.90664
quietly summarize value if role == "rate_NC"
assert r(N) == 1
scalar f109 = r(mean)
display "rate_NC = " %20.6f f109
* f110 = mwh_NC; expected 61744941.980000004
quietly summarize value if role == "s_NC"
scalar f110 = r(sum)
display "mwh_NC = " %20.6f f110
* f111 = homes_NC; expected 5067754.666666667
quietly summarize value if role == "c_NC"
scalar f111 = r(mean)
display "homes_NC = " %20.6f f111
* f112 = mwh_home_NC; expected 12.183885377508409
scalar f112 = f110/f111
display "mwh_home_NC = " %20.6f f112
* f113 = rate_ND; expected 645.915008
quietly summarize value if role == "rate_ND"
assert r(N) == 1
scalar f113 = r(mean)
display "rate_ND = " %20.6f f113
* f114 = mwh_ND; expected 4910755.03
quietly summarize value if role == "s_ND"
scalar f114 = r(sum)
display "mwh_ND = " %20.6f f114
* f115 = homes_ND; expected 397836.3333333333
quietly summarize value if role == "c_ND"
scalar f115 = r(mean)
display "homes_ND = " %20.6f f115
* f116 = mwh_home_ND; expected 12.343656470122975
scalar f116 = f114/f115
display "mwh_home_ND = " %20.6f f116
* f117 = rate_NE; expected 490.786544
quietly summarize value if role == "rate_NE"
assert r(N) == 1
scalar f117 = r(mean)
display "rate_NE = " %20.6f f117
* f118 = mwh_NE; expected 10391014.01
quietly summarize value if role == "s_NE"
scalar f118 = r(sum)
display "mwh_NE = " %20.6f f118
* f119 = homes_NE; expected 905413.6666666666
quietly summarize value if role == "c_NE"
scalar f119 = r(mean)
display "homes_NE = " %20.6f f119
* f120 = mwh_home_NE; expected 11.476537623134325
scalar f120 = f118/f119
display "mwh_home_NE = " %20.6f f120
* f121 = rate_NH; expected 127.00576
quietly summarize value if role == "rate_NH"
assert r(N) == 1
scalar f121 = r(mean)
display "rate_NH = " %20.6f f121
* f122 = mwh_NH; expected 4847442.99
quietly summarize value if role == "s_NH"
scalar f122 = r(sum)
display "mwh_NH = " %20.6f f122
* f123 = homes_NH; expected 652607.6666666666
quietly summarize value if role == "c_NH"
scalar f123 = r(mean)
display "homes_NH = " %20.6f f123
* f124 = mwh_home_NH; expected 7.427805766915601
scalar f124 = f122/f123
display "mwh_home_NH = " %20.6f f124
* f125 = rate_NJ; expected 229.971144
quietly summarize value if role == "rate_NJ"
assert r(N) == 1
scalar f125 = r(mean)
display "rate_NJ = " %20.6f f125
* f126 = mwh_NJ; expected 29692962.02
quietly summarize value if role == "s_NJ"
scalar f126 = r(sum)
display "mwh_NJ = " %20.6f f126
* f127 = homes_NJ; expected 3735635.6666666665
quietly summarize value if role == "c_NJ"
scalar f127 = r(mean)
display "homes_NJ = " %20.6f f127
* f128 = mwh_home_NJ; expected 7.948570114840785
scalar f128 = f126/f127
display "mwh_home_NJ = " %20.6f f128
* f129 = rate_NM; expected 337.018856
quietly summarize value if role == "rate_NM"
assert r(N) == 1
scalar f129 = r(mean)
display "rate_NM = " %20.6f f129
* f130 = mwh_NM; expected 7347619.99
quietly summarize value if role == "s_NM"
scalar f130 = r(sum)
display "mwh_NM = " %20.6f f130
* f131 = homes_NM; expected 936097.0833333334
quietly summarize value if role == "c_NM"
scalar f131 = r(mean)
display "homes_NM = " %20.6f f131
* f132 = mwh_home_NM; expected 7.849207225212129
scalar f132 = f130/f131
display "mwh_home_NM = " %20.6f f132
* f133 = rate_NV; expected 286.216552
quietly summarize value if role == "rate_NV"
assert r(N) == 1
scalar f133 = r(mean)
display "rate_NV = " %20.6f f133
* f134 = mwh_NV; expected 14631493.0
quietly summarize value if role == "s_NV"
scalar f134 = r(sum)
display "mwh_NV = " %20.6f f134
* f135 = homes_NV; expected 1311755.3333333333
quietly summarize value if role == "c_NV"
scalar f135 = r(mean)
display "homes_NV = " %20.6f f135
* f136 = mwh_home_NV; expected 11.154132655835719
scalar f136 = f134/f135
display "mwh_home_NV = " %20.6f f136
* f137 = rate_NY; expected 243.578904
quietly summarize value if role == "rate_NY"
assert r(N) == 1
scalar f137 = r(mean)
display "rate_NY = " %20.6f f137
* f138 = mwh_NY; expected 50857373.01
quietly summarize value if role == "s_NY"
scalar f138 = r(sum)
display "mwh_NY = " %20.6f f138
* f139 = homes_NY; expected 7420207.916666667
quietly summarize value if role == "c_NY"
scalar f139 = r(mean)
display "homes_NY = " %20.6f f139
* f140 = mwh_home_NY; expected 6.8539013436225025
scalar f140 = f138/f139
display "mwh_home_NY = " %20.6f f140
* f141 = rate_OH; expected 455.85996
quietly summarize value if role == "rate_OH"
assert r(N) == 1
scalar f141 = r(mean)
display "rate_OH = " %20.6f f141
* f142 = mwh_OH; expected 52174355.99
quietly summarize value if role == "s_OH"
scalar f142 = r(sum)
display "mwh_OH = " %20.6f f142
* f143 = homes_OH; expected 5142103.583333333
quietly summarize value if role == "c_OH"
scalar f143 = r(mean)
display "homes_OH = " %20.6f f143
* f144 = mwh_home_OH; expected 10.146500385388647
scalar f144 = f142/f143
display "mwh_home_OH = " %20.6f f144
* f145 = rate_OK; expected 305.267416
quietly summarize value if role == "rate_OK"
assert r(N) == 1
scalar f145 = r(mean)
display "rate_OK = " %20.6f f145
* f146 = mwh_OK; expected 24328279.04
quietly summarize value if role == "s_OK"
scalar f146 = r(sum)
display "mwh_OK = " %20.6f f146
* f147 = homes_OK; expected 1878819.1666666667
quietly summarize value if role == "c_OK"
scalar f147 = r(mean)
display "homes_OK = " %20.6f f147
* f148 = mwh_home_OK; expected 12.948707077095852
scalar f148 = f146/f147
display "mwh_home_OK = " %20.6f f148
* f149 = rate_OR; expected 159.66438399999998
quietly summarize value if role == "rate_OR"
assert r(N) == 1
scalar f149 = r(mean)
display "rate_OR = " %20.6f f149
* f150 = mwh_OR; expected 19767745.02
quietly summarize value if role == "s_OR"
scalar f150 = r(sum)
display "mwh_OR = " %20.6f f150
* f151 = homes_OR; expected 1868009.0
quietly summarize value if role == "c_OR"
scalar f151 = r(mean)
display "homes_OR = " %20.6f f151
* f152 = mwh_home_OR; expected 10.582253629399002
scalar f152 = f150/f151
display "mwh_home_OR = " %20.6f f152
* f153 = rate_PA; expected 298.917128
quietly summarize value if role == "rate_PA"
assert r(N) == 1
scalar f153 = r(mean)
display "rate_PA = " %20.6f f153
* f154 = mwh_PA; expected 54272558.0
quietly summarize value if role == "s_PA"
scalar f154 = r(sum)
display "mwh_PA = " %20.6f f154
* f155 = homes_PA; expected 5534578.25
quietly summarize value if role == "c_PA"
scalar f155 = r(mean)
display "homes_PA = " %20.6f f155
* f156 = mwh_home_PA; expected 9.806087392476563
scalar f156 = f154/f155
display "mwh_home_PA = " %20.6f f156
* f157 = rate_RI; expected 375.574176
quietly summarize value if role == "rate_RI"
assert r(N) == 1
scalar f157 = r(mean)
display "rate_RI = " %20.6f f157
* f158 = mwh_RI; expected 3111332.0
quietly summarize value if role == "s_RI"
scalar f158 = r(sum)
display "mwh_RI = " %20.6f f158
* f159 = homes_RI; expected 457382.5
quietly summarize value if role == "c_RI"
scalar f159 = r(mean)
display "homes_RI = " %20.6f f159
* f160 = mwh_home_RI; expected 6.802472766229578
scalar f160 = f158/f159
display "mwh_home_RI = " %20.6f f160
* f161 = rate_SC; expected 267.165688
quietly summarize value if role == "rate_SC"
assert r(N) == 1
scalar f161 = r(mean)
display "rate_SC = " %20.6f f161
* f162 = mwh_SC; expected 32544816.02
quietly summarize value if role == "s_SC"
scalar f162 = r(sum)
display "mwh_SC = " %20.6f f162
* f163 = homes_SC; expected 2581881.0833333335
quietly summarize value if role == "c_SC"
scalar f163 = r(mean)
display "homes_SC = " %20.6f f163
* f164 = mwh_home_SC; expected 12.60507938575663
scalar f164 = f162/f163
display "mwh_home_SC = " %20.6f f164
* f165 = rate_SD; expected 144.242256
quietly summarize value if role == "rate_SD"
assert r(N) == 1
scalar f165 = r(mean)
display "rate_SD = " %20.6f f165
* f166 = mwh_SD; expected 5170066.99
quietly summarize value if role == "s_SD"
scalar f166 = r(sum)
display "mwh_SD = " %20.6f f166
* f167 = homes_SD; expected 433542.6666666667
quietly summarize value if role == "c_SD"
scalar f167 = r(mean)
display "homes_SD = " %20.6f f167
* f168 = mwh_home_SD; expected 11.92516305200257
scalar f168 = f166/f167
display "mwh_home_SD = " %20.6f f168
* f169 = rate_TN; expected 364.687968
quietly summarize value if role == "rate_TN"
assert r(N) == 1
scalar f169 = r(mean)
display "rate_TN = " %20.6f f169
* f170 = mwh_TN; expected 43827503.0
quietly summarize value if role == "s_TN"
scalar f170 = r(sum)
display "mwh_TN = " %20.6f f170
* f171 = homes_TN; expected 3166100.0833333335
quietly summarize value if role == "c_TN"
scalar f171 = r(mean)
display "homes_TN = " %20.6f f171
* f172 = mwh_home_TN; expected 13.842740863029677
scalar f172 = f170/f171
display "mwh_home_TN = " %20.6f f172
* f173 = rate_TX; expected 373.306216
quietly summarize value if role == "rate_TX"
assert r(N) == 1
scalar f173 = r(mean)
display "rate_TX = " %20.6f f173
* f174 = mwh_TX; expected 165051743.01
quietly summarize value if role == "s_TX"
scalar f174 = r(sum)
display "mwh_TX = " %20.6f f174
* f175 = homes_TX; expected 12547859.75
quietly summarize value if role == "c_TX"
scalar f175 = r(mean)
display "homes_TX = " %20.6f f175
* f176 = mwh_home_TX; expected 13.153776524319216
scalar f176 = f174/f175
display "mwh_home_TX = " %20.6f f176
* f177 = rate_UT; expected 599.648624
quietly summarize value if role == "rate_UT"
assert r(N) == 1
scalar f177 = r(mean)
display "rate_UT = " %20.6f f177
* f178 = mwh_UT; expected 11825248.02
quietly summarize value if role == "s_UT"
scalar f178 = r(sum)
display "mwh_UT = " %20.6f f178
* f179 = homes_UT; expected 1272857.1666666667
quietly summarize value if role == "c_UT"
scalar f179 = r(mean)
display "homes_UT = " %20.6f f179
* f180 = mwh_home_UT; expected 9.290318135983574
scalar f180 = f178/f179
display "mwh_home_UT = " %20.6f f180
* f181 = rate_VA; expected 286.216552
quietly summarize value if role == "rate_VA"
assert r(N) == 1
scalar f181 = r(mean)
display "rate_VA = " %20.6f f181
* f182 = mwh_VA; expected 45272825.0
quietly summarize value if role == "s_VA"
scalar f182 = r(sum)
display "mwh_VA = " %20.6f f182
* f183 = homes_VA; expected 3654479.8333333335
quietly summarize value if role == "c_VA"
scalar f183 = r(mean)
display "homes_VA = " %20.6f f183
* f184 = mwh_home_VA; expected 12.388308887917884
scalar f184 = f182/f183
display "mwh_home_VA = " %20.6f f184
* f185 = rate_VT; expected 3.628736
quietly summarize value if role == "rate_VT"
assert r(N) == 1
scalar f185 = r(mean)
display "rate_VT = " %20.6f f185
* f186 = mwh_VT; expected 2230155.0100000002
quietly summarize value if role == "s_VT"
scalar f186 = r(sum)
display "mwh_VT = " %20.6f f186
* f187 = homes_VT; expected 323960.25
quietly summarize value if role == "c_VT"
scalar f187 = r(mean)
display "homes_VT = " %20.6f f187
* f188 = mwh_home_VT; expected 6.88403904491369
scalar f188 = f186/f187
display "mwh_home_VT = " %20.6f f188
* f189 = rate_WA; expected 112.944408
quietly summarize value if role == "rate_WA"
assert r(N) == 1
scalar f189 = r(mean)
display "rate_WA = " %20.6f f189
* f190 = mwh_WA; expected 38626766.01
quietly summarize value if role == "s_WA"
scalar f190 = r(sum)
display "mwh_WA = " %20.6f f190
* f191 = homes_WA; expected 3368974.6666666665
quietly summarize value if role == "c_WA"
scalar f191 = r(mean)
display "homes_WA = " %20.6f f191
* f192 = mwh_home_WA; expected 11.465436766913454
scalar f192 = f190/f191
display "mwh_home_WA = " %20.6f f192
* f193 = rate_WI; expected 494.41528
quietly summarize value if role == "rate_WI"
assert r(N) == 1
scalar f193 = r(mean)
display "rate_WI = " %20.6f f193
* f194 = mwh_WI; expected 22016558.98
quietly summarize value if role == "s_WI"
scalar f194 = r(sum)
display "mwh_WI = " %20.6f f194
* f195 = homes_WI; expected 2843873.6666666665
quietly summarize value if role == "c_WI"
scalar f195 = r(mean)
display "homes_WI = " %20.6f f195
* f196 = mwh_home_WI; expected 7.741750007413597
scalar f196 = f194/f195
display "mwh_home_WI = " %20.6f f196
* f197 = rate_WV; expected 867.267904
quietly summarize value if role == "rate_WV"
assert r(N) == 1
scalar f197 = r(mean)
display "rate_WV = " %20.6f f197
* f198 = mwh_WV; expected 10674503.01
quietly summarize value if role == "s_WV"
scalar f198 = r(sum)
display "mwh_WV = " %20.6f f198
* f199 = homes_WV; expected 866456.0
quietly summarize value if role == "c_WV"
scalar f199 = r(mean)
display "homes_WV = " %20.6f f199
* f200 = mwh_home_WV; expected 12.31972888409798
scalar f200 = f198/f199
display "mwh_home_WV = " %20.6f f200
* f201 = rate_WY; expected 781.992608
quietly summarize value if role == "rate_WY"
assert r(N) == 1
scalar f201 = r(mean)
display "rate_WY = " %20.6f f201
* f202 = mwh_WY; expected 2968051.0
quietly summarize value if role == "s_WY"
scalar f202 = r(sum)
display "mwh_WY = " %20.6f f202
* f203 = homes_WY; expected 286476.5
quietly summarize value if role == "c_WY"
scalar f203 = r(mean)
display "homes_WY = " %20.6f f203
* f204 = mwh_home_WY; expected 10.360539171624898
scalar f204 = f202/f203
display "mwh_home_WY = " %20.6f f204
* f205 = rate_US; expected 356.06972
quietly summarize value if role == "rate_US"
assert r(N) == 1
scalar f205 = r(mean)
display "rate_US = " %20.6f f205
* f206 = mwh_US; expected 1482873585.88
quietly summarize value if role == "s_US"
scalar f206 = r(sum)
display "mwh_US = " %20.6f f206
* f207 = homes_US; expected 143144073.08333334
quietly summarize value if role == "c_US"
scalar f207 = r(mean)
display "homes_US = " %20.6f f207
* f208 = mwh_home_US; expected 10.359308310423193
scalar f208 = f206/f207
display "mwh_home_US = " %20.6f f208
