* Reprint the figures of question q350 of chain 920 from q350.csv (Stata; not run here).
* Where are the most new homes being built, and is that where homes' electricity use grows most?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q350.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = units_AK; expected 12766.0
quietly summarize value if role == "u_AK"
scalar f1 = r(sum)
display "units_AK = " %20.6f f1
* f2 = homes15_AK; expected 282282.8333333333
quietly summarize value if role == "c_AK"
scalar f2 = r(mean)
display "homes15_AK = " %20.6f f2
* f3 = units_per_home_AK; expected 0.04522414575924738
scalar f3 = f1/f2
display "units_per_home_AK = " %20.6f f3
* f4 = sales15_AK; expected 2044184.01
quietly summarize value if role == "s_AK_2015"
scalar f4 = r(sum)
display "sales15_AK = " %20.6f f4
* f5 = sales25_AK; expected 2039337.02
quietly summarize value if role == "s_AK_2025"
scalar f5 = r(sum)
display "sales25_AK = " %20.6f f5
* f6 = sales_pct_AK; expected -0.23711123735871142
scalar f6 = (f5/f4-1)*100
display "sales_pct_AK = " %20.6f f6
* f7 = units_AL; expected 184076.0
quietly summarize value if role == "u_AL"
scalar f7 = r(sum)
display "units_AL = " %20.6f f7
* f8 = homes15_AL; expected 2182614.0833333335
quietly summarize value if role == "c_AL"
scalar f8 = r(mean)
display "homes15_AL = " %20.6f f8
* f9 = units_per_home_AL; expected 0.08433740137829374
scalar f9 = f7/f8
display "units_per_home_AL = " %20.6f f9
* f10 = sales15_AL; expected 31908530.01
quietly summarize value if role == "s_AL_2015"
scalar f10 = r(sum)
display "sales15_AL = " %20.6f f10
* f11 = sales25_AL; expected 33304290.0
quietly summarize value if role == "s_AL_2025"
scalar f11 = r(sum)
display "sales25_AL = " %20.6f f11
* f12 = sales_pct_AL; expected 4.374253497615133
scalar f12 = (f11/f10-1)*100
display "sales_pct_AL = " %20.6f f12
* f13 = units_AR; expected 126244.0
quietly summarize value if role == "u_AR"
scalar f13 = r(sum)
display "units_AR = " %20.6f f13
* f14 = homes15_AR; expected 1356658.0
quietly summarize value if role == "c_AR"
scalar f14 = r(mean)
display "homes15_AR = " %20.6f f14
* f15 = units_per_home_AR; expected 0.09305513990998468
scalar f15 = f13/f14
display "units_per_home_AR = " %20.6f f15
* f16 = sales15_AR; expected 18273389.0
quietly summarize value if role == "s_AR_2015"
scalar f16 = r(sum)
display "sales15_AR = " %20.6f f16
* f17 = sales25_AR; expected 19246458.01
quietly summarize value if role == "s_AR_2025"
scalar f17 = r(sum)
display "sales25_AR = " %20.6f f17
* f18 = sales_pct_AR; expected 5.325060447189078
scalar f18 = (f17/f16-1)*100
display "sales_pct_AR = " %20.6f f18
* f19 = units_AZ; expected 520082.0
quietly summarize value if role == "u_AZ"
scalar f19 = r(sum)
display "units_AZ = " %20.6f f19
* f20 = homes15_AZ; expected 2689225.3333333335
quietly summarize value if role == "c_AZ"
scalar f20 = r(mean)
display "homes15_AZ = " %20.6f f20
* f21 = units_per_home_AZ; expected 0.19339472730436869
scalar f21 = f19/f20
display "units_per_home_AZ = " %20.6f f21
* f22 = sales15_AZ; expected 33167204.98
quietly summarize value if role == "s_AZ_2015"
scalar f22 = r(sum)
display "sales15_AZ = " %20.6f f22
* f23 = sales25_AZ; expected 39595028.01
quietly summarize value if role == "s_AZ_2025"
scalar f23 = r(sum)
display "sales25_AZ = " %20.6f f23
* f24 = sales_pct_AZ; expected 19.38005639569571
scalar f24 = (f23/f22-1)*100
display "sales_pct_AZ = " %20.6f f24
* f25 = units_CA; expected 1104281.0
quietly summarize value if role == "u_CA"
scalar f25 = r(sum)
display "units_CA = " %20.6f f25
* f26 = homes15_CA; expected 13380682.416666666
quietly summarize value if role == "c_CA"
scalar f26 = r(mean)
display "homes15_CA = " %20.6f f26
* f27 = units_per_home_CA; expected 0.08252800310278147
scalar f27 = f25/f26
display "units_per_home_CA = " %20.6f f27
* f28 = sales15_CA; expected 89386373.01
quietly summarize value if role == "s_CA_2015"
scalar f28 = r(sum)
display "sales15_CA = " %20.6f f28
* f29 = sales25_CA; expected 85113825.0
quietly summarize value if role == "s_CA_2025"
scalar f29 = r(sum)
display "sales25_CA = " %20.6f f29
* f30 = sales_pct_CA; expected -4.779865057867394
scalar f30 = (f29/f28-1)*100
display "sales_pct_CA = " %20.6f f30
* f31 = units_CO; expected 411584.0
quietly summarize value if role == "u_CO"
scalar f31 = r(sum)
display "units_CO = " %20.6f f31
* f32 = homes15_CO; expected 2225723.0833333335
quietly summarize value if role == "c_CO"
scalar f32 = r(mean)
display "homes15_CO = " %20.6f f32
* f33 = units_per_home_CO; expected 0.18492147701662645
scalar f33 = f31/f32
display "units_per_home_CO = " %20.6f f33
* f34 = sales15_CO; expected 18384936.0
quietly summarize value if role == "s_CO_2015"
scalar f34 = r(sum)
display "sales15_CO = " %20.6f f34
* f35 = sales25_CO; expected 20548680.990000002
quietly summarize value if role == "s_CO_2025"
scalar f35 = r(sum)
display "sales25_CO = " %20.6f f35
* f36 = sales_pct_CO; expected 11.769118967833236
scalar f36 = (f35/f34-1)*100
display "sales_pct_CO = " %20.6f f36
* f37 = units_CT; expected 56239.0
quietly summarize value if role == "u_CT"
scalar f37 = r(sum)
display "units_CT = " %20.6f f37
* f38 = homes15_CT; expected 1468956.5833333333
quietly summarize value if role == "c_CT"
scalar f38 = r(mean)
display "homes15_CT = " %20.6f f38
* f39 = units_per_home_CT; expected 0.03828499809870714
scalar f39 = f37/f38
display "units_per_home_CT = " %20.6f f39
* f40 = sales15_CT; expected 12892862.0
quietly summarize value if role == "s_CT_2015"
scalar f40 = r(sum)
display "sales15_CT = " %20.6f f40
* f41 = sales25_CT; expected 13367238.02
quietly summarize value if role == "s_CT_2025"
scalar f41 = r(sum)
display "sales25_CT = " %20.6f f41
* f42 = sales_pct_CT; expected 3.6793694061101334
scalar f42 = (f41/f40-1)*100
display "sales_pct_CT = " %20.6f f42
* f43 = units_DC; expected 47450.0
quietly summarize value if role == "u_DC"
scalar f43 = r(sum)
display "units_DC = " %20.6f f43
* f44 = homes15_DC; expected 247468.75
quietly summarize value if role == "c_DC"
scalar f44 = r(mean)
display "homes15_DC = " %20.6f f44
* f45 = units_per_home_DC; expected 0.19174138148756156
scalar f45 = f43/f44
display "units_per_home_DC = " %20.6f f45
* f46 = sales15_DC; expected 2497559.02
quietly summarize value if role == "s_DC_2015"
scalar f46 = r(sum)
display "sales15_DC = " %20.6f f46
* f47 = sales25_DC; expected 2489890.02
quietly summarize value if role == "s_DC_2025"
scalar f47 = r(sum)
display "sales25_DC = " %20.6f f47
* f48 = sales_pct_DC; expected -0.3070598107427269
scalar f48 = (f47/f46-1)*100
display "sales_pct_DC = " %20.6f f48
* f49 = units_DE; expected 67693.0
quietly summarize value if role == "u_DE"
scalar f49 = r(sum)
display "units_DE = " %20.6f f49
* f50 = homes15_DE; expected 413444.3333333333
quietly summarize value if role == "c_DE"
scalar f50 = r(mean)
display "homes15_DE = " %20.6f f50
* f51 = units_per_home_DE; expected 0.1637294178256968
scalar f51 = f49/f50
display "units_per_home_DE = " %20.6f f51
* f52 = sales15_DE; expected 4848997.98
quietly summarize value if role == "s_DE_2015"
scalar f52 = r(sum)
display "sales15_DE = " %20.6f f52
* f53 = sales25_DE; expected 5320069.01
quietly summarize value if role == "s_DE_2025"
scalar f53 = r(sum)
display "sales25_DE = " %20.6f f53
* f54 = sales_pct_DE; expected 9.71481184242522
scalar f54 = (f53/f52-1)*100
display "sales_pct_DE = " %20.6f f54
* f55 = units_FL; expected 1670628.0
quietly summarize value if role == "u_FL"
scalar f55 = r(sum)
display "units_FL = " %20.6f f55
* f56 = homes15_FL; expected 8963967.333333334
quietly summarize value if role == "c_FL"
scalar f56 = r(mean)
display "homes15_FL = " %20.6f f56
* f57 = units_per_home_FL; expected 0.18637149577594025
scalar f57 = f55/f56
display "units_per_home_FL = " %20.6f f57
* f58 = sales15_FL; expected 122759472.01
quietly summarize value if role == "s_FL_2015"
scalar f58 = r(sum)
display "sales15_FL = " %20.6f f58
* f59 = sales25_FL; expected 141435638.99
quietly summarize value if role == "s_FL_2025"
scalar f59 = r(sum)
display "sales25_FL = " %20.6f f59
* f60 = sales_pct_FL; expected 15.213626023479998
scalar f60 = (f59/f58-1)*100
display "sales_pct_FL = " %20.6f f60
* f61 = units_GA; expected 609829.0
quietly summarize value if role == "u_GA"
scalar f61 = r(sum)
display "units_GA = " %20.6f f61
* f62 = homes15_GA; expected 4191206.25
quietly summarize value if role == "c_GA"
scalar f62 = r(mean)
display "homes15_GA = " %20.6f f62
* f63 = units_per_home_GA; expected 0.14550202581893937
scalar f63 = f61/f62
display "units_per_home_GA = " %20.6f f63
* f64 = sales15_GA; expected 56421650.0
quietly summarize value if role == "s_GA_2015"
scalar f64 = r(sum)
display "sales15_GA = " %20.6f f64
* f65 = sales25_GA; expected 62917702.99
quietly summarize value if role == "s_GA_2025"
scalar f65 = r(sum)
display "sales25_GA = " %20.6f f65
* f66 = sales_pct_GA; expected 11.51340485434227
scalar f66 = (f65/f64-1)*100
display "sales_pct_GA = " %20.6f f66
* f67 = units_HI; expected 38460.0
quietly summarize value if role == "u_HI"
scalar f67 = r(sum)
display "units_HI = " %20.6f f67
* f68 = homes15_HI; expected 428339.6666666667
quietly summarize value if role == "c_HI"
scalar f68 = r(mean)
display "homes15_HI = " %20.6f f68
* f69 = units_per_home_HI; expected 0.0897885556555973
scalar f69 = f67/f68
display "units_per_home_HI = " %20.6f f69
* f70 = sales15_HI; expected 2641336.02
quietly summarize value if role == "s_HI_2015"
scalar f70 = r(sum)
display "sales15_HI = " %20.6f f70
* f71 = sales25_HI; expected 2772081.0
quietly summarize value if role == "s_HI_2025"
scalar f71 = r(sum)
display "sales25_HI = " %20.6f f71
* f72 = sales_pct_HI; expected 4.949956348227147
scalar f72 = (f71/f70-1)*100
display "sales_pct_HI = " %20.6f f72
* f73 = units_IA; expected 128104.0
quietly summarize value if role == "u_IA"
scalar f73 = r(sum)
display "units_IA = " %20.6f f73
* f74 = homes15_IA; expected 1356597.9166666667
quietly summarize value if role == "c_IA"
scalar f74 = r(mean)
display "homes15_IA = " %20.6f f74
* f75 = units_per_home_IA; expected 0.09443033814674269
scalar f75 = f73/f74
display "units_per_home_IA = " %20.6f f75
* f76 = sales15_IA; expected 13786327.92
quietly summarize value if role == "s_IA_2015"
scalar f76 = r(sum)
display "sales15_IA = " %20.6f f76
* f77 = sales25_IA; expected 15089329.0
quietly summarize value if role == "s_IA_2025"
scalar f77 = r(sum)
display "sales25_IA = " %20.6f f77
* f78 = sales_pct_IA; expected 9.451400601821746
scalar f78 = (f77/f76-1)*100
display "sales_pct_IA = " %20.6f f78
* f79 = units_ID; expected 172949.0
quietly summarize value if role == "u_ID"
scalar f79 = r(sum)
display "units_ID = " %20.6f f79
* f80 = homes15_ID; expected 701447.5833333334
quietly summarize value if role == "c_ID"
scalar f80 = r(mean)
display "homes15_ID = " %20.6f f80
* f81 = units_per_home_ID; expected 0.24656011954326357
scalar f81 = f79/f80
display "units_per_home_ID = " %20.6f f81
* f82 = sales15_ID; expected 8054693.0200000005
quietly summarize value if role == "s_ID_2015"
scalar f82 = r(sum)
display "sales15_ID = " %20.6f f82
* f83 = sales25_ID; expected 9936216.01
quietly summarize value if role == "s_ID_2025"
scalar f83 = r(sum)
display "sales25_ID = " %20.6f f83
* f84 = sales_pct_ID; expected 23.359338280529517
scalar f84 = (f83/f82-1)*100
display "sales_pct_ID = " %20.6f f84
* f85 = units_IL; expected 203634.0
quietly summarize value if role == "u_IL"
scalar f85 = r(sum)
display "units_IL = " %20.6f f85
* f86 = homes15_IL; expected 5172652.666666667
quietly summarize value if role == "c_IL"
scalar f86 = r(mean)
display "homes15_IL = " %20.6f f86
* f87 = units_per_home_IL; expected 0.03936742192497234
scalar f87 = f85/f86
display "units_per_home_IL = " %20.6f f87
* f88 = sales15_IL; expected 44645638.0
quietly summarize value if role == "s_IL_2015"
scalar f88 = r(sum)
display "sales15_IL = " %20.6f f88
* f89 = sales25_IL; expected 46625606.0
quietly summarize value if role == "s_IL_2025"
scalar f89 = r(sum)
display "sales25_IL = " %20.6f f89
* f90 = sales_pct_IL; expected 4.434852067742878
scalar f90 = (f89/f88-1)*100
display "sales_pct_IL = " %20.6f f90
* f91 = units_IN; expected 249954.0
quietly summarize value if role == "u_IN"
scalar f91 = r(sum)
display "units_IN = " %20.6f f91
* f92 = homes15_IN; expected 2804860.75
quietly summarize value if role == "c_IN"
scalar f92 = r(mean)
display "homes15_IN = " %20.6f f92
* f93 = units_per_home_IN; expected 0.08911458438712154
scalar f93 = f91/f92
display "units_per_home_IN = " %20.6f f93
* f94 = sales15_IN; expected 32441693.009999998
quietly summarize value if role == "s_IN_2015"
scalar f94 = r(sum)
display "sales15_IN = " %20.6f f94
* f95 = sales25_IN; expected 34713250.0
quietly summarize value if role == "s_IN_2025"
scalar f95 = r(sum)
display "sales25_IN = " %20.6f f95
* f96 = sales_pct_IN; expected 7.001968082552912
scalar f96 = (f95/f94-1)*100
display "sales_pct_IN = " %20.6f f96
* f97 = units_KS; expected 92405.0
quietly summarize value if role == "u_KS"
scalar f97 = r(sum)
display "units_KS = " %20.6f f97
* f98 = homes15_KS; expected 1231825.25
quietly summarize value if role == "c_KS"
scalar f98 = r(mean)
display "homes15_KS = " %20.6f f98
* f99 = units_per_home_KS; expected 0.07501469871639667
scalar f99 = f97/f98
display "units_per_home_KS = " %20.6f f99
* f100 = sales15_KS; expected 13241682.02
quietly summarize value if role == "s_KS_2015"
scalar f100 = r(sum)
display "sales15_KS = " %20.6f f100
* f101 = sales25_KS; expected 13943811.98
quietly summarize value if role == "s_KS_2025"
scalar f101 = r(sum)
display "sales25_KS = " %20.6f f101
* f102 = sales_pct_KS; expected 5.302422750671076
scalar f102 = (f101/f100-1)*100
display "sales_pct_KS = " %20.6f f102
* f103 = units_KY; expected 138800.0
quietly summarize value if role == "u_KY"
scalar f103 = r(sum)
display "units_KY = " %20.6f f103
* f104 = homes15_KY; expected 1947068.0
quietly summarize value if role == "c_KY"
scalar f104 = r(mean)
display "homes15_KY = " %20.6f f104
* f105 = units_per_home_KY; expected 0.07128667308999993
scalar f105 = f103/f104
display "units_per_home_KY = " %20.6f f105
* f106 = sales15_KY; expected 26168093.0
quietly summarize value if role == "s_KY_2015"
scalar f106 = r(sum)
display "sales15_KY = " %20.6f f106
* f107 = sales25_KY; expected 27428973.0
quietly summarize value if role == "s_KY_2025"
scalar f107 = r(sum)
display "sales25_KY = " %20.6f f107
* f108 = sales_pct_KY; expected 4.818387033399807
scalar f108 = (f107/f106-1)*100
display "sales_pct_KY = " %20.6f f108
* f109 = units_LA; expected 156089.0
quietly summarize value if role == "u_LA"
scalar f109 = r(sum)
display "units_LA = " %20.6f f109
* f110 = homes15_LA; expected 2043759.4166666667
quietly summarize value if role == "c_LA"
scalar f110 = r(mean)
display "homes15_LA = " %20.6f f110
* f111 = units_per_home_LA; expected 0.07637347073589426
scalar f111 = f109/f110
display "units_per_home_LA = " %20.6f f111
* f112 = sales15_LA; expected 31545313.009999998
quietly summarize value if role == "s_LA_2015"
scalar f112 = r(sum)
display "sales15_LA = " %20.6f f112
* f113 = sales25_LA; expected 31699833.03
quietly summarize value if role == "s_LA_2025"
scalar f113 = r(sum)
display "sales25_LA = " %20.6f f113
* f114 = sales_pct_LA; expected 0.4898351141769286
scalar f114 = (f113/f112-1)*100
display "sales_pct_LA = " %20.6f f114
* f115 = units_MA; expected 162162.0
quietly summarize value if role == "u_MA"
scalar f115 = r(sum)
display "units_MA = " %20.6f f115
* f116 = homes15_MA; expected 2794918.0
quietly summarize value if role == "c_MA"
scalar f116 = r(mean)
display "homes15_MA = " %20.6f f116
* f117 = units_per_home_MA; expected 0.058020306856945356
scalar f117 = f115/f116
display "units_per_home_MA = " %20.6f f117
* f118 = sales15_MA; expected 20175317.02
quietly summarize value if role == "s_MA_2015"
scalar f118 = r(sum)
display "sales15_MA = " %20.6f f118
* f119 = sales25_MA; expected 20861216.0
quietly summarize value if role == "s_MA_2025"
scalar f119 = r(sum)
display "sales25_MA = " %20.6f f119
* f120 = sales_pct_MA; expected 3.3996936916533382
scalar f120 = (f119/f118-1)*100
display "sales_pct_MA = " %20.6f f120
* f121 = units_MD; expected 178378.0
quietly summarize value if role == "u_MD"
scalar f121 = r(sum)
display "units_MD = " %20.6f f121
* f122 = homes15_MD; expected 2255557.3333333335
quietly summarize value if role == "c_MD"
scalar f122 = r(mean)
display "homes15_MD = " %20.6f f122
* f123 = units_per_home_MD; expected 0.07908378003248864
scalar f123 = f121/f122
display "units_per_home_MD = " %20.6f f123
* f124 = sales15_MD; expected 27403336.009999998
quietly summarize value if role == "s_MD_2015"
scalar f124 = r(sum)
display "sales15_MD = " %20.6f f124
* f125 = sales25_MD; expected 28008354.01
quietly summarize value if role == "s_MD_2025"
scalar f125 = r(sum)
display "sales25_MD = " %20.6f f125
* f126 = sales_pct_MD; expected 2.207826082850728
scalar f126 = (f125/f124-1)*100
display "sales_pct_MD = " %20.6f f126
* f127 = units_ME; expected 55949.0
quietly summarize value if role == "u_ME"
scalar f127 = r(sum)
display "units_ME = " %20.6f f127
* f128 = homes15_ME; expected 699241.0
quietly summarize value if role == "c_ME"
scalar f128 = r(mean)
display "homes15_ME = " %20.6f f128
* f129 = units_per_home_ME; expected 0.08001390078671017
scalar f129 = f127/f128
display "units_per_home_ME = " %20.6f f129
* f130 = sales15_ME; expected 4662300.99
quietly summarize value if role == "s_ME_2015"
scalar f130 = r(sum)
display "sales15_ME = " %20.6f f130
* f131 = sales25_ME; expected 4793977.02
quietly summarize value if role == "s_ME_2025"
scalar f131 = r(sum)
display "sales25_ME = " %20.6f f131
* f132 = sales_pct_ME; expected 2.824271326163341
scalar f132 = (f131/f130-1)*100
display "sales_pct_ME = " %20.6f f132
* f133 = units_MI; expected 212875.0
quietly summarize value if role == "u_MI"
scalar f133 = r(sum)
display "units_MI = " %20.6f f133
* f134 = homes15_MI; expected 4282857.166666667
quietly summarize value if role == "c_MI"
scalar f134 = r(mean)
display "homes15_MI = " %20.6f f134
* f135 = units_per_home_MI; expected 0.049703969036557875
scalar f135 = f133/f134
display "units_per_home_MI = " %20.6f f135
* f136 = sales15_MI; expected 33357875.99
quietly summarize value if role == "s_MI_2015"
scalar f136 = r(sum)
display "sales15_MI = " %20.6f f136
* f137 = sales25_MI; expected 34574788.01
quietly summarize value if role == "s_MI_2025"
scalar f137 = r(sum)
display "sales25_MI = " %20.6f f137
* f138 = sales_pct_MI; expected 3.6480500747853473
scalar f138 = (f137/f136-1)*100
display "sales_pct_MI = " %20.6f f138
* f139 = units_MN; expected 258114.0
quietly summarize value if role == "u_MN"
scalar f139 = r(sum)
display "units_MN = " %20.6f f139
* f140 = homes15_MN; expected 2374674.0833333335
quietly summarize value if role == "c_MN"
scalar f140 = r(mean)
display "homes15_MN = " %20.6f f140
* f141 = units_per_home_MN; expected 0.10869449488313992
scalar f141 = f139/f140
display "units_per_home_MN = " %20.6f f141
* f142 = sales15_MN; expected 21713969.96
quietly summarize value if role == "s_MN_2015"
scalar f142 = r(sum)
display "sales15_MN = " %20.6f f142
* f143 = sales25_MN; expected 23246776.0
quietly summarize value if role == "s_MN_2025"
scalar f143 = r(sum)
display "sales25_MN = " %20.6f f143
* f144 = sales_pct_MN; expected 7.059077832490468
scalar f144 = (f143/f142-1)*100
display "sales_pct_MN = " %20.6f f144
* f145 = units_MO; expected 186974.0
quietly summarize value if role == "u_MO"
scalar f145 = r(sum)
display "units_MO = " %20.6f f145
* f146 = homes15_MO; expected 2734548.4166666665
quietly summarize value if role == "c_MO"
scalar f146 = r(mean)
display "homes15_MO = " %20.6f f146
* f147 = units_per_home_MO; expected 0.06837472646687154
scalar f147 = f145/f146
display "units_per_home_MO = " %20.6f f147
* f148 = sales15_MO; expected 33911760.0
quietly summarize value if role == "s_MO_2015"
scalar f148 = r(sum)
display "sales15_MO = " %20.6f f148
* f149 = sales25_MO; expected 36770042.02
quietly summarize value if role == "s_MO_2025"
scalar f149 = r(sum)
display "sales25_MO = " %20.6f f149
* f150 = sales_pct_MO; expected 8.428586484452595
scalar f150 = (f149/f148-1)*100
display "sales_pct_MO = " %20.6f f150
* f151 = units_MS; expected 75556.0
quietly summarize value if role == "u_MS"
scalar f151 = r(sum)
display "units_MS = " %20.6f f151
* f152 = homes15_MS; expected 1270397.8333333333
quietly summarize value if role == "c_MS"
scalar f152 = r(mean)
display "homes15_MS = " %20.6f f152
* f153 = units_per_home_MS; expected 0.05947428279356585
scalar f153 = f151/f152
display "units_per_home_MS = " %20.6f f153
* f154 = sales15_MS; expected 18561101.01
quietly summarize value if role == "s_MS_2015"
scalar f154 = r(sum)
display "sales15_MS = " %20.6f f154
* f155 = sales25_MS; expected 19147827.009999998
quietly summarize value if role == "s_MS_2025"
scalar f155 = r(sum)
display "sales25_MS = " %20.6f f155
* f156 = sales_pct_MS; expected 3.1610517053050513
scalar f156 = (f155/f154-1)*100
display "sales_pct_MS = " %20.6f f156
* f157 = units_MT; expected 54232.0
quietly summarize value if role == "u_MT"
scalar f157 = r(sum)
display "units_MT = " %20.6f f157
* f158 = homes15_MT; expected 491420.9166666667
quietly summarize value if role == "c_MT"
scalar f158 = r(mean)
display "homes15_MT = " %20.6f f158
* f159 = units_per_home_MT; expected 0.1103575329431609
scalar f159 = f157/f158
display "units_per_home_MT = " %20.6f f159
* f160 = sales15_MT; expected 4825213.02
quietly summarize value if role == "s_MT_2015"
scalar f160 = r(sum)
display "sales15_MT = " %20.6f f160
* f161 = sales25_MT; expected 5790124.99
quietly summarize value if role == "s_MT_2025"
scalar f161 = r(sum)
display "sales25_MT = " %20.6f f161
* f162 = sales_pct_MT; expected 19.99729267911161
scalar f162 = (f161/f160-1)*100
display "sales_pct_MT = " %20.6f f162
* f163 = units_NC; expected 820244.0
quietly summarize value if role == "u_NC"
scalar f163 = r(sum)
display "units_NC = " %20.6f f163
* f164 = homes15_NC; expected 4336694.25
quietly summarize value if role == "c_NC"
scalar f164 = r(mean)
display "homes15_NC = " %20.6f f164
* f165 = units_per_home_NC; expected 0.18914038037152378
scalar f165 = f163/f164
display "units_per_home_NC = " %20.6f f165
* f166 = sales15_NC; expected 57901556.99
quietly summarize value if role == "s_NC_2015"
scalar f166 = r(sum)
display "sales15_NC = " %20.6f f166
* f167 = sales25_NC; expected 64684660.03
quietly summarize value if role == "s_NC_2025"
scalar f167 = r(sum)
display "sales25_NC = " %20.6f f167
* f168 = sales_pct_NC; expected 11.714888843440763
scalar f168 = (f167/f166-1)*100
display "sales_pct_NC = " %20.6f f168
* f169 = units_ND; expected 31008.0
quietly summarize value if role == "u_ND"
scalar f169 = r(sum)
display "units_ND = " %20.6f f169
* f170 = homes15_ND; expected 371502.6666666667
quietly summarize value if role == "c_ND"
scalar f170 = r(mean)
display "homes15_ND = " %20.6f f170
* f171 = units_per_home_ND; expected 0.08346642644108432
scalar f171 = f169/f170
display "units_per_home_ND = " %20.6f f171
* f172 = sales15_ND; expected 4862542.0
quietly summarize value if role == "s_ND_2015"
scalar f172 = r(sum)
display "sales15_ND = " %20.6f f172
* f173 = sales25_ND; expected 5137259.02
quietly summarize value if role == "s_ND_2025"
scalar f173 = r(sum)
display "sales25_ND = " %20.6f f173
* f174 = sales_pct_ND; expected 5.649658553077774
scalar f174 = (f173/f172-1)*100
display "sales_pct_ND = " %20.6f f174
* f175 = units_NE; expected 94105.0
quietly summarize value if role == "u_NE"
scalar f175 = r(sum)
display "units_NE = " %20.6f f175
* f176 = homes15_NE; expected 825941.9166666666
quietly summarize value if role == "c_NE"
scalar f176 = r(mean)
display "homes15_NE = " %20.6f f176
* f177 = units_per_home_NE; expected 0.11393658331301142
scalar f177 = f175/f176
display "units_per_home_NE = " %20.6f f177
* f178 = sales15_NE; expected 9532131.94
quietly summarize value if role == "s_NE_2015"
scalar f178 = r(sum)
display "sales15_NE = " %20.6f f178
* f179 = sales25_NE; expected 10687424.02
quietly summarize value if role == "s_NE_2025"
scalar f179 = r(sum)
display "sales25_NE = " %20.6f f179
* f180 = sales_pct_NE; expected 12.119975754343159
scalar f180 = (f179/f178-1)*100
display "sales_pct_NE = " %20.6f f180
* f181 = units_NH; expected 45154.0
quietly summarize value if role == "u_NH"
scalar f181 = r(sum)
display "units_NH = " %20.6f f181
* f182 = homes15_NH; expected 607463.4166666666
quietly summarize value if role == "c_NH"
scalar f182 = r(mean)
display "homes15_NH = " %20.6f f182
* f183 = units_per_home_NH; expected 0.07433204825366027
scalar f183 = f181/f182
display "units_per_home_NH = " %20.6f f183
* f184 = sales15_NH; expected 4526948.0
quietly summarize value if role == "s_NH_2015"
scalar f184 = r(sum)
display "sales15_NH = " %20.6f f184
* f185 = sales25_NH; expected 5053198.02
quietly summarize value if role == "s_NH_2025"
scalar f185 = r(sum)
display "sales25_NH = " %20.6f f185
* f186 = sales_pct_NH; expected 11.624830238827567
scalar f186 = (f185/f184-1)*100
display "sales_pct_NH = " %20.6f f186
* f187 = units_NJ; expected 325320.0
quietly summarize value if role == "u_NJ"
scalar f187 = r(sum)
display "units_NJ = " %20.6f f187
* f188 = homes15_NJ; expected 3489108.0
quietly summarize value if role == "c_NJ"
scalar f188 = r(mean)
display "homes15_NJ = " %20.6f f188
* f189 = units_per_home_NJ; expected 0.09323873035744379
scalar f189 = f187/f188
display "units_per_home_NJ = " %20.6f f189
* f190 = sales15_NJ; expected 29142283.0
quietly summarize value if role == "s_NJ_2015"
scalar f190 = r(sum)
display "sales15_NJ = " %20.6f f190
* f191 = sales25_NJ; expected 30403688.0
quietly summarize value if role == "s_NJ_2025"
scalar f191 = r(sum)
display "sales25_NJ = " %20.6f f191
* f192 = sales_pct_NJ; expected 4.3284357646242055
scalar f192 = (f191/f190-1)*100
display "sales_pct_NJ = " %20.6f f192
* f193 = units_NM; expected 64872.0
quietly summarize value if role == "u_NM"
scalar f193 = r(sum)
display "units_NM = " %20.6f f193
* f194 = homes15_NM; expected 871044.0833333334
quietly summarize value if role == "c_NM"
scalar f194 = r(mean)
display "homes15_NM = " %20.6f f194
* f195 = units_per_home_NM; expected 0.07447613874116014
scalar f195 = f193/f194
display "units_per_home_NM = " %20.6f f195
* f196 = sales15_NM; expected 6641724.01
quietly summarize value if role == "s_NM_2015"
scalar f196 = r(sum)
display "sales15_NM = " %20.6f f196
* f197 = sales25_NM; expected 7239364.01
quietly summarize value if role == "s_NM_2025"
scalar f197 = r(sum)
display "sales25_NM = " %20.6f f197
* f198 = sales_pct_NM; expected 8.998266099286468
scalar f198 = (f197/f196-1)*100
display "sales_pct_NM = " %20.6f f198
* f199 = units_NV; expected 195422.0
quietly summarize value if role == "u_NV"
scalar f199 = r(sum)
display "units_NV = " %20.6f f199
* f200 = homes15_NV; expected 1126219.25
quietly summarize value if role == "c_NV"
scalar f200 = r(mean)
display "homes15_NV = " %20.6f f200
* f201 = units_per_home_NV; expected 0.17352038690512528
scalar f201 = f199/f200
display "units_per_home_NV = " %20.6f f201
* f202 = sales15_NV; expected 12338538.01
quietly summarize value if role == "s_NV_2015"
scalar f202 = r(sum)
display "sales15_NV = " %20.6f f202
* f203 = sales25_NV; expected 13905209.02
quietly summarize value if role == "s_NV_2025"
scalar f203 = r(sum)
display "sales25_NV = " %20.6f f203
* f204 = sales_pct_NV; expected 12.697379614426453
scalar f204 = (f203/f202-1)*100
display "sales_pct_NV = " %20.6f f204
* f205 = units_NY; expected 420906.0
quietly summarize value if role == "u_NY"
scalar f205 = r(sum)
display "units_NY = " %20.6f f205
* f206 = homes15_NY; expected 7079094.583333333
quietly summarize value if role == "c_NY"
scalar f206 = r(mean)
display "homes15_NY = " %20.6f f206
* f207 = units_per_home_NY; expected 0.059457603658942496
scalar f207 = f205/f206
display "units_per_home_NY = " %20.6f f207
* f208 = sales15_NY; expected 51012745.01
quietly summarize value if role == "s_NY_2015"
scalar f208 = r(sum)
display "sales15_NY = " %20.6f f208
* f209 = sales25_NY; expected 52505369.04
quietly summarize value if role == "s_NY_2025"
scalar f209 = r(sum)
display "sales25_NY = " %20.6f f209
* f210 = sales_pct_NY; expected 2.9259825749573087
scalar f210 = (f209/f208-1)*100
display "sales_pct_NY = " %20.6f f210
* f211 = units_OH; expected 277317.0
quietly summarize value if role == "u_OH"
scalar f211 = r(sum)
display "units_OH = " %20.6f f211
* f212 = homes15_OH; expected 4892912.166666667
quietly summarize value if role == "c_OH"
scalar f212 = r(mean)
display "homes15_OH = " %20.6f f212
* f213 = units_per_home_OH; expected 0.0566772896291176
scalar f213 = f211/f212
display "units_per_home_OH = " %20.6f f213
* f214 = sales15_OH; expected 51492953.98
quietly summarize value if role == "s_OH_2015"
scalar f214 = r(sum)
display "sales15_OH = " %20.6f f214
* f215 = sales25_OH; expected 54014836.019999996
quietly summarize value if role == "s_OH_2025"
scalar f215 = r(sum)
display "sales25_OH = " %20.6f f215
* f216 = sales_pct_OH; expected 4.897528389960892
scalar f216 = (f215/f214-1)*100
display "sales_pct_OH = " %20.6f f216
* f217 = units_OK; expected 130767.0
quietly summarize value if role == "u_OK"
scalar f217 = r(sum)
display "units_OK = " %20.6f f217
* f218 = homes15_OK; expected 1723936.5
quietly summarize value if role == "c_OK"
scalar f218 = r(mean)
display "homes15_OK = " %20.6f f218
* f219 = units_per_home_OK; expected 0.07585372199034013
scalar f219 = f217/f218
display "units_per_home_OK = " %20.6f f219
* f220 = sales15_OK; expected 22615823.97
quietly summarize value if role == "s_OK_2015"
scalar f220 = r(sum)
display "sales15_OK = " %20.6f f220
* f221 = sales25_OK; expected 24229540.03
quietly summarize value if role == "s_OK_2025"
scalar f221 = r(sum)
display "sales25_OK = " %20.6f f221
* f222 = sales_pct_OK; expected 7.135340556862335
scalar f222 = (f221/f220-1)*100
display "sales_pct_OK = " %20.6f f222
* f223 = units_OR; expected 189867.0
quietly summarize value if role == "u_OR"
scalar f223 = r(sum)
display "units_OR = " %20.6f f223
* f224 = homes15_OR; expected 1686973.5833333333
quietly summarize value if role == "c_OR"
scalar f224 = r(mean)
display "homes15_OR = " %20.6f f224
* f225 = units_per_home_OR; expected 0.11254888747269952
scalar f225 = f223/f224
display "units_per_home_OR = " %20.6f f225
* f226 = sales15_OR; expected 18269006.98
quietly summarize value if role == "s_OR_2015"
scalar f226 = r(sum)
display "sales15_OR = " %20.6f f226
* f227 = sales25_OR; expected 19630147.990000002
quietly summarize value if role == "s_OR_2025"
scalar f227 = r(sum)
display "sales25_OR = " %20.6f f227
* f228 = sales_pct_OR; expected 7.4505473203339
scalar f228 = (f227/f226-1)*100
display "sales_pct_OR = " %20.6f f228
* f229 = units_PA; expected 270339.0
quietly summarize value if role == "u_PA"
scalar f229 = r(sum)
display "units_PA = " %20.6f f229
* f230 = homes15_PA; expected 5304275.25
quietly summarize value if role == "c_PA"
scalar f230 = r(mean)
display "homes15_PA = " %20.6f f230
* f231 = units_per_home_PA; expected 0.05096624651972953
scalar f231 = f229/f230
display "units_per_home_PA = " %20.6f f231
* f232 = sales15_PA; expected 54418663.01
quietly summarize value if role == "s_PA_2015"
scalar f232 = r(sum)
display "sales15_PA = " %20.6f f232
* f233 = sales25_PA; expected 56056917.019999996
quietly summarize value if role == "s_PA_2025"
scalar f233 = r(sum)
display "sales25_PA = " %20.6f f233
* f234 = sales_pct_PA; expected 3.0104635420737047
scalar f234 = (f233/f232-1)*100
display "sales_pct_PA = " %20.6f f234
* f235 = units_RI; expected 13875.0
quietly summarize value if role == "u_RI"
scalar f235 = r(sum)
display "units_RI = " %20.6f f235
* f236 = homes15_RI; expected 440190.25
quietly summarize value if role == "c_RI"
scalar f236 = r(mean)
display "homes15_RI = " %20.6f f236
* f237 = units_per_home_RI; expected 0.03152046189119364
scalar f237 = f235/f236
display "units_per_home_RI = " %20.6f f237
* f238 = sales15_RI; expected 3135506.01
quietly summarize value if role == "s_RI_2015"
scalar f238 = r(sum)
display "sales15_RI = " %20.6f f238
* f239 = sales25_RI; expected 3134178.0100000002
quietly summarize value if role == "s_RI_2025"
scalar f239 = r(sum)
display "sales25_RI = " %20.6f f239
* f240 = sales_pct_RI; expected -0.04235361041452501
scalar f240 = (f239/f238-1)*100
display "sales_pct_RI = " %20.6f f240
* f241 = units_SC; expected 413673.0
quietly summarize value if role == "u_SC"
scalar f241 = r(sum)
display "units_SC = " %20.6f f241
* f242 = homes15_SC; expected 2185965.6666666665
quietly summarize value if role == "c_SC"
scalar f242 = r(mean)
display "homes15_SC = " %20.6f f242
* f243 = units_per_home_SC; expected 0.18924039215620497
scalar f243 = f241/f242
display "units_per_home_SC = " %20.6f f243
* f244 = sales15_SC; expected 30059188.01
quietly summarize value if role == "s_SC_2015"
scalar f244 = r(sum)
display "sales15_SC = " %20.6f f244
* f245 = sales25_SC; expected 33649192.01
quietly summarize value if role == "s_SC_2025"
scalar f245 = r(sum)
display "sales25_SC = " %20.6f f245
* f246 = sales_pct_SC; expected 11.943117022341676
scalar f246 = (f245/f244-1)*100
display "sales_pct_SC = " %20.6f f246
* f247 = units_SD; expected 62863.0
quietly summarize value if role == "u_SD"
scalar f247 = r(sum)
display "units_SD = " %20.6f f247
* f248 = homes15_SD; expected 388374.3333333333
quietly summarize value if role == "c_SD"
scalar f248 = r(mean)
display "homes15_SD = " %20.6f f248
* f249 = units_per_home_SD; expected 0.16186188067697574
scalar f249 = f247/f248
display "units_per_home_SD = " %20.6f f249
* f250 = sales15_SD; expected 4571324.99
quietly summarize value if role == "s_SD_2015"
scalar f250 = r(sum)
display "sales15_SD = " %20.6f f250
* f251 = sales25_SD; expected 5266829.01
quietly summarize value if role == "s_SD_2025"
scalar f251 = r(sum)
display "sales25_SD = " %20.6f f251
* f252 = sales_pct_SD; expected 15.21449517418798
scalar f252 = (f251/f250-1)*100
display "sales_pct_SD = " %20.6f f252
* f253 = units_TN; expected 448139.0
quietly summarize value if role == "u_TN"
scalar f253 = r(sum)
display "units_TN = " %20.6f f253
* f254 = homes15_TN; expected 2783056.9166666665
quietly summarize value if role == "c_TN"
scalar f254 = r(mean)
display "homes15_TN = " %20.6f f254
* f255 = units_per_home_TN; expected 0.16102401546884162
scalar f255 = f253/f254
display "units_per_home_TN = " %20.6f f255
* f256 = sales15_TN; expected 41667411.0
quietly summarize value if role == "s_TN_2015"
scalar f256 = r(sum)
display "sales15_TN = " %20.6f f256
* f257 = sales25_TN; expected 45320108.0
quietly summarize value if role == "s_TN_2025"
scalar f257 = r(sum)
display "sales25_TN = " %20.6f f257
* f258 = sales_pct_TN; expected 8.766316198527434
scalar f258 = (f257/f256-1)*100
display "sales_pct_TN = " %20.6f f258
* f259 = units_TX; expected 2171549.0
quietly summarize value if role == "u_TX"
scalar f259 = r(sum)
display "units_TX = " %20.6f f259
* f260 = homes15_TX; expected 10317999.416666666
quietly summarize value if role == "c_TX"
scalar f260 = r(mean)
display "homes15_TX = " %20.6f f260
* f261 = units_per_home_TX; expected 0.21046221387571476
scalar f261 = f259/f260
display "units_per_home_TX = " %20.6f f261
* f262 = sales15_TX; expected 145651913.01
quietly summarize value if role == "s_TX_2015"
scalar f262 = r(sum)
display "sales15_TX = " %20.6f f262
* f263 = sales25_TX; expected 170458129.01
quietly summarize value if role == "s_TX_2025"
scalar f263 = r(sum)
display "sales25_TX = " %20.6f f263
* f264 = sales_pct_TX; expected 17.031163880626067
scalar f264 = (f263/f262-1)*100
display "sales_pct_TX = " %20.6f f264
* f265 = units_UT; expected 280314.0
quietly summarize value if role == "u_UT"
scalar f265 = r(sum)
display "units_UT = " %20.6f f265
* f266 = homes15_UT; expected 1021839.3333333334
quietly summarize value if role == "c_UT"
scalar f266 = r(mean)
display "homes15_UT = " %20.6f f266
* f267 = units_per_home_UT; expected 0.27432296923391086
scalar f267 = f265/f266
display "units_per_home_UT = " %20.6f f267
* f268 = sales15_UT; expected 9117152.99
quietly summarize value if role == "s_UT_2015"
scalar f268 = r(sum)
display "sales15_UT = " %20.6f f268
* f269 = sales25_UT; expected 11922485.01
quietly summarize value if role == "s_UT_2025"
scalar f269 = r(sum)
display "sales25_UT = " %20.6f f269
* f270 = sales_pct_UT; expected 30.76982499994221
scalar f270 = (f269/f268-1)*100
display "sales_pct_UT = " %20.6f f270
* f271 = units_VA; expected 345438.0
quietly summarize value if role == "u_VA"
scalar f271 = r(sum)
display "units_VA = " %20.6f f271
* f272 = homes15_VA; expected 3332081.5833333335
quietly summarize value if role == "c_VA"
scalar f272 = r(mean)
display "homes15_VA = " %20.6f f272
* f273 = units_per_home_VA; expected 0.10367033080097403
scalar f273 = f271/f272
display "units_per_home_VA = " %20.6f f273
* f274 = sales15_VA; expected 45928411.0
quietly summarize value if role == "s_VA_2015"
scalar f274 = r(sum)
display "sales15_VA = " %20.6f f274
* f275 = sales25_VA; expected 47172714.01
quietly summarize value if role == "s_VA_2025"
scalar f275 = r(sum)
display "sales25_VA = " %20.6f f275
* f276 = sales_pct_VA; expected 2.709222859898186
scalar f276 = (f275/f274-1)*100
display "sales_pct_VA = " %20.6f f276
* f277 = units_VT; expected 21604.0
quietly summarize value if role == "u_VT"
scalar f277 = r(sum)
display "units_VT = " %20.6f f277
* f278 = homes15_VT; expected 312058.9166666667
quietly summarize value if role == "c_VT"
scalar f278 = r(mean)
display "homes15_VT = " %20.6f f278
* f279 = units_per_home_VT; expected 0.06923051656644966
scalar f279 = f277/f278
display "units_per_home_VT = " %20.6f f279
* f280 = sales15_VT; expected 2088939.99
quietly summarize value if role == "s_VT_2015"
scalar f280 = r(sum)
display "sales15_VT = " %20.6f f280
* f281 = sales25_VT; expected 2228407.0
quietly summarize value if role == "s_VT_2025"
scalar f281 = r(sum)
display "sales25_VT = " %20.6f f281
* f282 = sales_pct_VT; expected 6.676448852894046
scalar f282 = (f281/f280-1)*100
display "sales_pct_VT = " %20.6f f282
* f283 = units_WA; expected 445681.0
quietly summarize value if role == "u_WA"
scalar f283 = r(sum)
display "units_WA = " %20.6f f283
* f284 = homes15_WA; expected 2945759.3333333335
quietly summarize value if role == "c_WA"
scalar f284 = r(mean)
display "homes15_WA = " %20.6f f284
* f285 = units_per_home_WA; expected 0.15129579492689943
scalar f285 = f283/f284
display "units_per_home_WA = " %20.6f f285
* f286 = sales15_WA; expected 34071987.0
quietly summarize value if role == "s_WA_2015"
scalar f286 = r(sum)
display "sales15_WA = " %20.6f f286
* f287 = sales25_WA; expected 38623803.99
quietly summarize value if role == "s_WA_2025"
scalar f287 = r(sum)
display "sales25_WA = " %20.6f f287
* f288 = sales_pct_WA; expected 13.359411618700134
scalar f288 = (f287/f286-1)*100
display "sales_pct_WA = " %20.6f f288
* f289 = units_WI; expected 214043.0
quietly summarize value if role == "u_WI"
scalar f289 = r(sum)
display "units_WI = " %20.6f f289
* f290 = homes15_WI; expected 2647222.9166666665
quietly summarize value if role == "c_WI"
scalar f290 = r(mean)
display "homes15_WI = " %20.6f f290
* f291 = units_per_home_WI; expected 0.08085567658560426
scalar f291 = f289/f290
display "units_per_home_WI = " %20.6f f291
* f292 = sales15_WI; expected 21214786.97
quietly summarize value if role == "s_WI_2015"
scalar f292 = r(sum)
display "sales15_WI = " %20.6f f292
* f293 = sales25_WI; expected 22954686.0
quietly summarize value if role == "s_WI_2025"
scalar f293 = r(sum)
display "sales25_WI = " %20.6f f293
* f294 = sales_pct_WI; expected 8.20135046588215
scalar f294 = (f293/f292-1)*100
display "sales_pct_WI = " %20.6f f294
* f295 = units_WV; expected 33630.0
quietly summarize value if role == "u_WV"
scalar f295 = r(sum)
display "units_WV = " %20.6f f295
* f296 = homes15_WV; expected 861332.3333333334
quietly summarize value if role == "c_WV"
scalar f296 = r(mean)
display "homes15_WV = " %20.6f f296
* f297 = units_per_home_WV; expected 0.0390441629769694
scalar f297 = f295/f296
display "units_per_home_WV = " %20.6f f297
* f298 = sales15_WV; expected 11437451.0
quietly summarize value if role == "s_WV_2015"
scalar f298 = r(sum)
display "sales15_WV = " %20.6f f298
* f299 = sales25_WV; expected 11161711.01
quietly summarize value if role == "s_WV_2025"
scalar f299 = r(sum)
display "sales25_WV = " %20.6f f299
* f300 = sales_pct_WV; expected -2.410851771080813
scalar f300 = (f299/f298-1)*100
display "sales_pct_WV = " %20.6f f300
* f301 = units_WY; expected 21066.0
quietly summarize value if role == "u_WY"
scalar f301 = r(sum)
display "units_WY = " %20.6f f301
* f302 = homes15_WY; expected 268225.75
quietly summarize value if role == "c_WY"
scalar f302 = r(mean)
display "homes15_WY = " %20.6f f302
* f303 = units_per_home_WY; expected 0.07853832079880474
scalar f303 = f301/f302
display "units_per_home_WY = " %20.6f f303
* f304 = sales15_WY; expected 2676702.0
quietly summarize value if role == "s_WY_2015"
scalar f304 = r(sum)
display "sales15_WY = " %20.6f f304
* f305 = sales25_WY; expected 2930750.99
quietly summarize value if role == "s_WY_2025"
scalar f305 = r(sum)
display "sales25_WY = " %20.6f f305
* f306 = sales_pct_WY; expected 9.49111966890599
scalar f306 = (f305/f304-1)*100
display "sales_pct_WY = " %20.6f f306
