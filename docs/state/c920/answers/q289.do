* Reprint the figures of question q289 of chain 920 from q289.csv (Stata; not run here).
* Do homes served by a co-op or a town's own utility pay less for a kilowatt-hour than homes of investor-owned utilities?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q289.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s_iou; expected 805088589.0
quietly summarize value if role == "s_iou"
scalar f1 = r(sum)
display "s_iou = " %20.6f f1
* f2 = r_iou; expected 143161994000.0
quietly summarize value if role == "r_iou"
scalar f2 = r(sum)
display "r_iou = " %20.6f f2
* f3 = usd_mwh_iou; expected 177.82141736454298
scalar f3 = f2/f1
display "usd_mwh_iou = " %20.6f f3
* f4 = s_coop; expected 252580542.0
quietly summarize value if role == "s_coop"
scalar f4 = r(sum)
display "s_coop = " %20.6f f4
* f5 = r_coop; expected 35622999900.0
quietly summarize value if role == "r_coop"
scalar f5 = r(sum)
display "r_coop = " %20.6f f5
* f6 = usd_mwh_coop; expected 141.03620024696914
scalar f6 = f5/f4
display "usd_mwh_coop = " %20.6f f6
* f7 = s_muni; expected 141244851.0
quietly summarize value if role == "s_muni"
scalar f7 = r(sum)
display "s_muni = " %20.6f f7
* f8 = r_muni; expected 19907417500.0
quietly summarize value if role == "r_muni"
scalar f8 = r(sum)
display "r_muni = " %20.6f f8
* f9 = usd_mwh_muni; expected 140.9426068211152
scalar f9 = f8/f7
display "usd_mwh_muni = " %20.6f f9
* f10 = s_iou_AK; expected 197565.0
quietly summarize value if role == "s_iou_AK"
scalar f10 = r(sum)
display "s_iou_AK = " %20.6f f10
* f11 = r_iou_AK; expected 35157700.0
quietly summarize value if role == "r_iou_AK"
scalar f11 = r(sum)
display "r_iou_AK = " %20.6f f11
* f12 = usd_mwh_iou_AK; expected 177.9551033836965
scalar f12 = f11/f10
display "usd_mwh_iou_AK = " %20.6f f12
* f13 = s_coop_AK; expected 1579546.0
quietly summarize value if role == "s_coop_AK"
scalar f13 = r(sum)
display "s_coop_AK = " %20.6f f13
* f14 = r_coop_AK; expected 428924100.0
quietly summarize value if role == "r_coop_AK"
scalar f14 = r(sum)
display "r_coop_AK = " %20.6f f14
* f15 = usd_mwh_coop_AK; expected 271.54897673128863
scalar f15 = f14/f13
display "usd_mwh_coop_AK = " %20.6f f15
* f16 = s_muni_AK; expected 78706.0
quietly summarize value if role == "s_muni_AK"
scalar f16 = r(sum)
display "s_muni_AK = " %20.6f f16
* f17 = r_muni_AK; expected 10928300.0
quietly summarize value if role == "r_muni_AK"
scalar f17 = r(sum)
display "r_muni_AK = " %20.6f f17
* f18 = usd_mwh_muni_AK; expected 138.8496429751226
scalar f18 = f17/f16
display "usd_mwh_muni_AK = " %20.6f f18
* f19 = s_iou_AL; expected 18189758.0
quietly summarize value if role == "s_iou_AL"
scalar f19 = r(sum)
display "s_iou_AL = " %20.6f f19
* f20 = r_iou_AL; expected 3257038000.0
quietly summarize value if role == "r_iou_AL"
scalar f20 = r(sum)
display "r_iou_AL = " %20.6f f20
* f21 = usd_mwh_iou_AL; expected 179.05889677036936
scalar f21 = f20/f19
display "usd_mwh_iou_AL = " %20.6f f21
* f22 = s_coop_AL; expected 7207177.0
quietly summarize value if role == "s_coop_AL"
scalar f22 = r(sum)
display "s_coop_AL = " %20.6f f22
* f23 = r_coop_AL; expected 1094963900.0
quietly summarize value if role == "r_coop_AL"
scalar f23 = r(sum)
display "r_coop_AL = " %20.6f f23
* f24 = usd_mwh_coop_AL; expected 151.92687788852695
scalar f24 = f23/f22
display "usd_mwh_coop_AL = " %20.6f f24
* f25 = s_muni_AL; expected 7167491.0
quietly summarize value if role == "s_muni_AL"
scalar f25 = r(sum)
display "s_muni_AL = " %20.6f f25
* f26 = r_muni_AL; expected 896912500.0
quietly summarize value if role == "r_muni_AL"
scalar f26 = r(sum)
display "r_muni_AL = " %20.6f f26
* f27 = usd_mwh_muni_AL; expected 125.13618782360523
scalar f27 = f26/f25
display "usd_mwh_muni_AL = " %20.6f f27
* f28 = s_iou_AR; expected 9927287.0
quietly summarize value if role == "s_iou_AR"
scalar f28 = r(sum)
display "s_iou_AR = " %20.6f f28
* f29 = r_iou_AR; expected 1299692200.0
quietly summarize value if role == "r_iou_AR"
scalar f29 = r(sum)
display "r_iou_AR = " %20.6f f29
* f30 = usd_mwh_iou_AR; expected 130.92118722869603
scalar f30 = f29/f28
display "usd_mwh_iou_AR = " %20.6f f30
* f31 = s_coop_AR; expected 6664755.0
quietly summarize value if role == "s_coop_AR"
scalar f31 = r(sum)
display "s_coop_AR = " %20.6f f31
* f32 = r_coop_AR; expected 904704000.0
quietly summarize value if role == "r_coop_AR"
scalar f32 = r(sum)
display "r_coop_AR = " %20.6f f32
* f33 = usd_mwh_coop_AR; expected 135.7445247424699
scalar f33 = f32/f31
display "usd_mwh_coop_AR = " %20.6f f33
* f34 = s_muni_AR; expected 2305477.0
quietly summarize value if role == "s_muni_AR"
scalar f34 = r(sum)
display "s_muni_AR = " %20.6f f34
* f35 = r_muni_AR; expected 227508900.0
quietly summarize value if role == "r_muni_AR"
scalar f35 = r(sum)
display "r_muni_AR = " %20.6f f35
* f36 = usd_mwh_muni_AR; expected 98.68192135510353
scalar f36 = f35/f34
display "usd_mwh_muni_AR = " %20.6f f36
* f37 = s_iou_AZ; expected 19833732.0
quietly summarize value if role == "s_iou_AZ"
scalar f37 = r(sum)
display "s_iou_AZ = " %20.6f f37
* f38 = r_iou_AZ; expected 3290660700.0
quietly summarize value if role == "r_iou_AZ"
scalar f38 = r(sum)
display "r_iou_AZ = " %20.6f f38
* f39 = usd_mwh_iou_AZ; expected 165.91233056895192
scalar f39 = f38/f37
display "usd_mwh_iou_AZ = " %20.6f f39
* f40 = s_coop_AZ; expected 1860275.0
quietly summarize value if role == "s_coop_AZ"
scalar f40 = r(sum)
display "s_coop_AZ = " %20.6f f40
* f41 = r_coop_AZ; expected 248768100.0
quietly summarize value if role == "r_coop_AZ"
scalar f41 = r(sum)
display "r_coop_AZ = " %20.6f f41
* f42 = usd_mwh_coop_AZ; expected 133.72651892865304
scalar f42 = f41/f40
display "usd_mwh_coop_AZ = " %20.6f f42
* f43 = s_muni_AZ; expected 152961.0
quietly summarize value if role == "s_muni_AZ"
scalar f43 = r(sum)
display "s_muni_AZ = " %20.6f f43
* f44 = r_muni_AZ; expected 31455100.0
quietly summarize value if role == "r_muni_AZ"
scalar f44 = r(sum)
display "r_muni_AZ = " %20.6f f44
* f45 = usd_mwh_muni_AZ; expected 205.64130726132805
scalar f45 = f44/f43
display "usd_mwh_muni_AZ = " %20.6f f45
* f46 = s_iou_CA; expected 30180726.0
quietly summarize value if role == "s_iou_CA"
scalar f46 = r(sum)
display "s_iou_CA = " %20.6f f46
* f47 = r_iou_CA; expected 10234519100.0
quietly summarize value if role == "r_iou_CA"
scalar f47 = r(sum)
display "r_iou_CA = " %20.6f f47
* f48 = usd_mwh_iou_CA; expected 339.10778355696283
scalar f48 = f47/f46
display "usd_mwh_iou_CA = " %20.6f f48
* f49 = s_coop_CA; expected 31787.0
quietly summarize value if role == "s_coop_CA"
scalar f49 = r(sum)
display "s_coop_CA = " %20.6f f49
* f50 = r_coop_CA; expected 4295600.0
quietly summarize value if role == "r_coop_CA"
scalar f50 = r(sum)
display "r_coop_CA = " %20.6f f50
* f51 = usd_mwh_coop_CA; expected 135.1370056941517
scalar f51 = f50/f49
display "usd_mwh_coop_CA = " %20.6f f51
* f52 = s_muni_CA; expected 12259550.0
quietly summarize value if role == "s_muni_CA"
scalar f52 = r(sum)
display "s_muni_CA = " %20.6f f52
* f53 = r_muni_CA; expected 3083682200.0
quietly summarize value if role == "r_muni_CA"
scalar f53 = r(sum)
display "r_muni_CA = " %20.6f f53
* f54 = usd_mwh_muni_CA; expected 251.53306605870526
scalar f54 = f53/f52
display "usd_mwh_muni_CA = " %20.6f f54
* f55 = s_iou_CO; expected 10269249.0
quietly summarize value if role == "s_iou_CO"
scalar f55 = r(sum)
display "s_iou_CO = " %20.6f f55
* f56 = r_iou_CO; expected 1649804200.0
quietly summarize value if role == "r_iou_CO"
scalar f56 = r(sum)
display "r_iou_CO = " %20.6f f56
* f57 = usd_mwh_iou_CO; expected 160.65480542929672
scalar f57 = f56/f55
display "usd_mwh_iou_CO = " %20.6f f57
* f58 = s_coop_CO; expected 6530653.0
quietly summarize value if role == "s_coop_CO"
scalar f58 = r(sum)
display "s_coop_CO = " %20.6f f58
* f59 = r_coop_CO; expected 1012703900.0
quietly summarize value if role == "r_coop_CO"
scalar f59 = r(sum)
display "r_coop_CO = " %20.6f f59
* f60 = usd_mwh_coop_CO; expected 155.06931695804386
scalar f60 = f59/f58
display "usd_mwh_coop_CO = " %20.6f f60
* f61 = s_muni_CO; expected 2940965.0
quietly summarize value if role == "s_muni_CO"
scalar f61 = r(sum)
display "s_muni_CO = " %20.6f f61
* f62 = r_muni_CO; expected 432517600.0
quietly summarize value if role == "r_muni_CO"
scalar f62 = r(sum)
display "r_muni_CO = " %20.6f f62
* f63 = usd_mwh_muni_CO; expected 147.06655808552634
scalar f63 = f62/f61
display "usd_mwh_muni_CO = " %20.6f f63
* f64 = s_iou_DE; expected 2979085.0
quietly summarize value if role == "s_iou_DE"
scalar f64 = r(sum)
display "s_iou_DE = " %20.6f f64
* f65 = r_iou_DE; expected 541027900.0
quietly summarize value if role == "r_iou_DE"
scalar f65 = r(sum)
display "r_iou_DE = " %20.6f f65
* f66 = usd_mwh_iou_DE; expected 181.60874899507735
scalar f66 = f65/f64
display "usd_mwh_iou_DE = " %20.6f f66
* f67 = s_coop_DE; expected 1376315.0
quietly summarize value if role == "s_coop_DE"
scalar f67 = r(sum)
display "s_coop_DE = " %20.6f f67
* f68 = r_coop_DE; expected 191105000.0
quietly summarize value if role == "r_coop_DE"
scalar f68 = r(sum)
display "r_coop_DE = " %20.6f f68
* f69 = usd_mwh_coop_DE; expected 138.85266090974812
scalar f69 = f68/f67
display "usd_mwh_coop_DE = " %20.6f f69
* f70 = s_muni_DE; expected 494833.0
quietly summarize value if role == "s_muni_DE"
scalar f70 = r(sum)
display "s_muni_DE = " %20.6f f70
* f71 = r_muni_DE; expected 83731400.0
quietly summarize value if role == "r_muni_DE"
scalar f71 = r(sum)
display "r_muni_DE = " %20.6f f71
* f72 = usd_mwh_muni_DE; expected 169.2114309272017
scalar f72 = f71/f70
display "usd_mwh_muni_DE = " %20.6f f72
* f73 = s_iou_FL; expected 103814830.0
quietly summarize value if role == "s_iou_FL"
scalar f73 = r(sum)
display "s_iou_FL = " %20.6f f73
* f74 = r_iou_FL; expected 16288100000.0
quietly summarize value if role == "r_iou_FL"
scalar f74 = r(sum)
display "r_iou_FL = " %20.6f f74
* f75 = usd_mwh_iou_FL; expected 156.89569592321251
scalar f75 = f74/f73
display "usd_mwh_iou_FL = " %20.6f f75
* f76 = s_coop_FL; expected 17373058.0
quietly summarize value if role == "s_coop_FL"
scalar f76 = r(sum)
display "s_coop_FL = " %20.6f f76
* f77 = r_coop_FL; expected 2506123400.0
quietly summarize value if role == "r_coop_FL"
scalar f77 = r(sum)
display "r_coop_FL = " %20.6f f77
* f78 = usd_mwh_coop_FL; expected 144.2534411615963
scalar f78 = f77/f76
display "usd_mwh_coop_FL = " %20.6f f78
* f79 = s_muni_FL; expected 17340135.0
quietly summarize value if role == "s_muni_FL"
scalar f79 = r(sum)
display "s_muni_FL = " %20.6f f79
* f80 = r_muni_FL; expected 2283548700.0
quietly summarize value if role == "r_muni_FL"
scalar f80 = r(sum)
display "r_muni_FL = " %20.6f f80
* f81 = usd_mwh_muni_FL; expected 131.69151797261094
scalar f81 = f80/f79
display "usd_mwh_muni_FL = " %20.6f f81
* f82 = s_iou_GA; expected 29462359.0
quietly summarize value if role == "s_iou_GA"
scalar f82 = r(sum)
display "s_iou_GA = " %20.6f f82
* f83 = r_iou_GA; expected 4796297400.0
quietly summarize value if role == "r_iou_GA"
scalar f83 = r(sum)
display "r_iou_GA = " %20.6f f83
* f84 = usd_mwh_iou_GA; expected 162.79407226013367
scalar f84 = f83/f82
display "usd_mwh_iou_GA = " %20.6f f84
* f85 = s_coop_GA; expected 29226397.0
quietly summarize value if role == "s_coop_GA"
scalar f85 = r(sum)
display "s_coop_GA = " %20.6f f85
* f86 = r_coop_GA; expected 3899999000.0
quietly summarize value if role == "r_coop_GA"
scalar f86 = r(sum)
display "r_coop_GA = " %20.6f f86
* f87 = usd_mwh_coop_GA; expected 133.44097803092185
scalar f87 = f86/f85
display "usd_mwh_coop_GA = " %20.6f f87
* f88 = s_muni_GA; expected 2477662.0
quietly summarize value if role == "s_muni_GA"
scalar f88 = r(sum)
display "s_muni_GA = " %20.6f f88
* f89 = r_muni_GA; expected 323912100.0
quietly summarize value if role == "r_muni_GA"
scalar f89 = r(sum)
display "r_muni_GA = " %20.6f f89
* f90 = usd_mwh_muni_GA; expected 130.73296519057078
scalar f90 = f89/f88
display "usd_mwh_muni_GA = " %20.6f f90
* f91 = s_iou_HI; expected 2357541.0
quietly summarize value if role == "s_iou_HI"
scalar f91 = r(sum)
display "s_iou_HI = " %20.6f f91
* f92 = r_iou_HI; expected 983583000.0
quietly summarize value if role == "r_iou_HI"
scalar f92 = r(sum)
display "r_iou_HI = " %20.6f f92
* f93 = usd_mwh_iou_HI; expected 417.20716628045915
scalar f93 = f92/f91
display "usd_mwh_iou_HI = " %20.6f f93
* f94 = s_coop_HI; expected 201377.0
quietly summarize value if role == "s_coop_HI"
scalar f94 = r(sum)
display "s_coop_HI = " %20.6f f94
* f95 = r_coop_HI; expected 77384400.0
quietly summarize value if role == "r_coop_HI"
scalar f95 = r(sum)
display "r_coop_HI = " %20.6f f95
* f96 = usd_mwh_coop_HI; expected 384.2762579639184
scalar f96 = f95/f94
display "usd_mwh_coop_HI = " %20.6f f96
* f97 = s_iou_IA; expected 10083789.0
quietly summarize value if role == "s_iou_IA"
scalar f97 = r(sum)
display "s_iou_IA = " %20.6f f97
* f98 = r_iou_IA; expected 1375047600.0
quietly summarize value if role == "r_iou_IA"
scalar f98 = r(sum)
display "r_iou_IA = " %20.6f f98
* f99 = usd_mwh_iou_IA; expected 136.3621948059405
scalar f99 = f98/f97
display "usd_mwh_iou_IA = " %20.6f f99
* f100 = s_coop_IA; expected 2045939.0
quietly summarize value if role == "s_coop_IA"
scalar f100 = r(sum)
display "s_coop_IA = " %20.6f f100
* f101 = r_coop_IA; expected 278472300.0
quietly summarize value if role == "r_coop_IA"
scalar f101 = r(sum)
display "r_coop_IA = " %20.6f f101
* f102 = usd_mwh_coop_IA; expected 136.10977648893734
scalar f102 = f101/f100
display "usd_mwh_coop_IA = " %20.6f f102
* f103 = s_muni_IA; expected 517316.0
quietly summarize value if role == "s_muni_IA"
scalar f103 = r(sum)
display "s_muni_IA = " %20.6f f103
* f104 = r_muni_IA; expected 63240100.0
quietly summarize value if role == "r_muni_IA"
scalar f104 = r(sum)
display "r_muni_IA = " %20.6f f104
* f105 = usd_mwh_muni_IA; expected 122.24655723001028
scalar f105 = f104/f103
display "usd_mwh_muni_IA = " %20.6f f105
* f106 = s_iou_ID; expected 8028650.0
quietly summarize value if role == "s_iou_ID"
scalar f106 = r(sum)
display "s_iou_ID = " %20.6f f106
* f107 = r_iou_ID; expected 960675800.0
quietly summarize value if role == "r_iou_ID"
scalar f107 = r(sum)
display "r_iou_ID = " %20.6f f107
* f108 = usd_mwh_iou_ID; expected 119.65595710362265
scalar f108 = f107/f106
display "usd_mwh_iou_ID = " %20.6f f108
* f109 = s_coop_ID; expected 1102386.0
quietly summarize value if role == "s_coop_ID"
scalar f109 = r(sum)
display "s_coop_ID = " %20.6f f109
* f110 = r_coop_ID; expected 130162400.0
quietly summarize value if role == "r_coop_ID"
scalar f110 = r(sum)
display "r_coop_ID = " %20.6f f110
* f111 = usd_mwh_coop_ID; expected 118.07334273113048
scalar f111 = f110/f109
display "usd_mwh_coop_ID = " %20.6f f111
* f112 = s_muni_ID; expected 326506.0
quietly summarize value if role == "s_muni_ID"
scalar f112 = r(sum)
display "s_muni_ID = " %20.6f f112
* f113 = r_muni_ID; expected 31353600.0
quietly summarize value if role == "r_muni_ID"
scalar f113 = r(sum)
display "r_muni_ID = " %20.6f f113
* f114 = usd_mwh_muni_ID; expected 96.02763808322052
scalar f114 = f113/f112
display "usd_mwh_muni_ID = " %20.6f f114
* f115 = s_iou_IL; expected 28923565.0
quietly summarize value if role == "s_iou_IL"
scalar f115 = r(sum)
display "s_iou_IL = " %20.6f f115
* f116 = r_iou_IL; expected 5009962900.0
quietly summarize value if role == "r_iou_IL"
scalar f116 = r(sum)
display "r_iou_IL = " %20.6f f116
* f117 = usd_mwh_iou_IL; expected 173.21387940940198
scalar f117 = f116/f115
display "usd_mwh_iou_IL = " %20.6f f117
* f118 = s_coop_IL; expected 2684449.0
quietly summarize value if role == "s_coop_IL"
scalar f118 = r(sum)
display "s_coop_IL = " %20.6f f118
* f119 = r_coop_IL; expected 442272000.0
quietly summarize value if role == "r_coop_IL"
scalar f119 = r(sum)
display "r_coop_IL = " %20.6f f119
* f120 = usd_mwh_coop_IL; expected 164.75336279437605
scalar f120 = f119/f118
display "usd_mwh_coop_IL = " %20.6f f120
* f121 = s_muni_IL; expected 1525982.0
quietly summarize value if role == "s_muni_IL"
scalar f121 = r(sum)
display "s_muni_IL = " %20.6f f121
* f122 = r_muni_IL; expected 209169800.0
quietly summarize value if role == "r_muni_IL"
scalar f122 = r(sum)
display "r_muni_IL = " %20.6f f122
* f123 = usd_mwh_muni_IL; expected 137.07225904368465
scalar f123 = f122/f121
display "usd_mwh_muni_IL = " %20.6f f123
* f124 = s_iou_IN; expected 24223018.0
quietly summarize value if role == "s_iou_IN"
scalar f124 = r(sum)
display "s_iou_IN = " %20.6f f124
* f125 = r_iou_IN; expected 4024670800.0
quietly summarize value if role == "r_iou_IN"
scalar f125 = r(sum)
display "r_iou_IN = " %20.6f f125
* f126 = usd_mwh_iou_IN; expected 166.15067536175715
scalar f126 = f125/f124
display "usd_mwh_iou_IN = " %20.6f f126
* f127 = s_coop_IN; expected 7149040.0
quietly summarize value if role == "s_coop_IN"
scalar f127 = r(sum)
display "s_coop_IN = " %20.6f f127
* f128 = r_coop_IN; expected 1071128700.0
quietly summarize value if role == "r_coop_IN"
scalar f128 = r(sum)
display "r_coop_IN = " %20.6f f128
* f129 = usd_mwh_coop_IN; expected 149.82832660049462
scalar f129 = f128/f127
display "usd_mwh_coop_IN = " %20.6f f129
* f130 = s_muni_IN; expected 1432057.0
quietly summarize value if role == "s_muni_IN"
scalar f130 = r(sum)
display "s_muni_IN = " %20.6f f130
* f131 = r_muni_IN; expected 171241000.0
quietly summarize value if role == "r_muni_IN"
scalar f131 = r(sum)
display "r_muni_IN = " %20.6f f131
* f132 = usd_mwh_muni_IN; expected 119.57694421381272
scalar f132 = f131/f130
display "usd_mwh_muni_IN = " %20.6f f132
* f133 = s_iou_KS; expected 9664376.0
quietly summarize value if role == "s_iou_KS"
scalar f133 = r(sum)
display "s_iou_KS = " %20.6f f133
* f134 = r_iou_KS; expected 1365706400.0
quietly summarize value if role == "r_iou_KS"
scalar f134 = r(sum)
display "r_iou_KS = " %20.6f f134
* f135 = usd_mwh_iou_KS; expected 141.31345883065808
scalar f135 = f134/f133
display "usd_mwh_iou_KS = " %20.6f f135
* f136 = s_coop_KS; expected 1312146.0
quietly summarize value if role == "s_coop_KS"
scalar f136 = r(sum)
display "s_coop_KS = " %20.6f f136
* f137 = r_coop_KS; expected 190841900.0
quietly summarize value if role == "r_coop_KS"
scalar f137 = r(sum)
display "r_coop_KS = " %20.6f f137
* f138 = usd_mwh_coop_KS; expected 145.44258032261655
scalar f138 = f137/f136
display "usd_mwh_coop_KS = " %20.6f f138
* f139 = s_muni_KS; expected 927995.0
quietly summarize value if role == "s_muni_KS"
scalar f139 = r(sum)
display "s_muni_KS = " %20.6f f139
* f140 = r_muni_KS; expected 132715800.0
quietly summarize value if role == "r_muni_KS"
scalar f140 = r(sum)
display "r_muni_KS = " %20.6f f140
* f141 = usd_mwh_muni_KS; expected 143.0134860640413
scalar f141 = f140/f139
display "usd_mwh_muni_KS = " %20.6f f141
* f142 = s_iou_KY; expected 14202505.0
quietly summarize value if role == "s_iou_KY"
scalar f142 = r(sum)
display "s_iou_KY = " %20.6f f142
* f143 = r_iou_KY; expected 1821603600.0
quietly summarize value if role == "r_iou_KY"
scalar f143 = r(sum)
display "r_iou_KY = " %20.6f f143
* f144 = usd_mwh_iou_KY; expected 128.25931763445956
scalar f144 = f143/f142
display "usd_mwh_iou_KY = " %20.6f f144
* f145 = s_coop_KY; expected 11259800.0
quietly summarize value if role == "s_coop_KY"
scalar f145 = r(sum)
display "s_coop_KY = " %20.6f f145
* f146 = r_coop_KY; expected 1531881600.0
quietly summarize value if role == "r_coop_KY"
scalar f146 = r(sum)
display "r_coop_KY = " %20.6f f146
* f147 = usd_mwh_coop_KY; expected 136.04873976447183
scalar f147 = f146/f145
display "usd_mwh_coop_KY = " %20.6f f147
* f148 = s_muni_KY; expected 1673121.0
quietly summarize value if role == "s_muni_KY"
scalar f148 = r(sum)
display "s_muni_KY = " %20.6f f148
* f149 = r_muni_KY; expected 214467900.0
quietly summarize value if role == "r_muni_KY"
scalar f149 = r(sum)
display "r_muni_KY = " %20.6f f149
* f150 = usd_mwh_muni_KY; expected 128.1843333506662
scalar f150 = f149/f148
display "usd_mwh_muni_KY = " %20.6f f150
* f151 = s_iou_LA; expected 23297571.0
quietly summarize value if role == "s_iou_LA"
scalar f151 = r(sum)
display "s_iou_LA = " %20.6f f151
* f152 = r_iou_LA; expected 2949485300.0
quietly summarize value if role == "r_iou_LA"
scalar f152 = r(sum)
display "r_iou_LA = " %20.6f f152
* f153 = usd_mwh_iou_LA; expected 126.60054990282035
scalar f153 = f152/f151
display "usd_mwh_iou_LA = " %20.6f f153
* f154 = s_coop_LA; expected 6342150.0
quietly summarize value if role == "s_coop_LA"
scalar f154 = r(sum)
display "s_coop_LA = " %20.6f f154
* f155 = r_coop_LA; expected 788557400.0
quietly summarize value if role == "r_coop_LA"
scalar f155 = r(sum)
display "r_coop_LA = " %20.6f f155
* f156 = usd_mwh_coop_LA; expected 124.33597439354162
scalar f156 = f155/f154
display "usd_mwh_coop_LA = " %20.6f f156
* f157 = s_muni_LA; expected 1535111.0
quietly summarize value if role == "s_muni_LA"
scalar f157 = r(sum)
display "s_muni_LA = " %20.6f f157
* f158 = r_muni_LA; expected 166582200.0
quietly summarize value if role == "r_muni_LA"
scalar f158 = r(sum)
display "r_muni_LA = " %20.6f f158
* f159 = usd_mwh_muni_LA; expected 108.5147588675998
scalar f159 = f158/f157
display "usd_mwh_muni_LA = " %20.6f f159
* f160 = s_iou_MD; expected 22888143.0
quietly summarize value if role == "s_iou_MD"
scalar f160 = r(sum)
display "s_iou_MD = " %20.6f f160
* f161 = r_iou_MD; expected 4577555900.0
quietly summarize value if role == "r_iou_MD"
scalar f161 = r(sum)
display "r_iou_MD = " %20.6f f161
* f162 = usd_mwh_iou_MD; expected 199.99682368289993
scalar f162 = f161/f160
display "usd_mwh_iou_MD = " %20.6f f162
* f163 = s_coop_MD; expected 3005800.0
quietly summarize value if role == "s_coop_MD"
scalar f163 = r(sum)
display "s_coop_MD = " %20.6f f163
* f164 = r_coop_MD; expected 498544300.0
quietly summarize value if role == "r_coop_MD"
scalar f164 = r(sum)
display "r_coop_MD = " %20.6f f164
* f165 = usd_mwh_coop_MD; expected 165.86076917958613
scalar f165 = f164/f163
display "usd_mwh_coop_MD = " %20.6f f165
* f166 = s_muni_MD; expected 280641.0
quietly summarize value if role == "s_muni_MD"
scalar f166 = r(sum)
display "s_muni_MD = " %20.6f f166
* f167 = r_muni_MD; expected 35923000.0
quietly summarize value if role == "r_muni_MD"
scalar f167 = r(sum)
display "r_muni_MD = " %20.6f f167
* f168 = usd_mwh_muni_MD; expected 128.0033922342067
scalar f168 = f167/f166
display "usd_mwh_muni_MD = " %20.6f f168
* f169 = s_iou_ME; expected 4251023.0
quietly summarize value if role == "s_iou_ME"
scalar f169 = r(sum)
display "s_iou_ME = " %20.6f f169
* f170 = r_iou_ME; expected 1186521600.0
quietly summarize value if role == "r_iou_ME"
scalar f170 = r(sum)
display "r_iou_ME = " %20.6f f170
* f171 = usd_mwh_iou_ME; expected 279.1143684708363
scalar f171 = f170/f169
display "usd_mwh_iou_ME = " %20.6f f171
* f172 = s_coop_ME; expected 67495.0
quietly summarize value if role == "s_coop_ME"
scalar f172 = r(sum)
display "s_coop_ME = " %20.6f f172
* f173 = r_coop_ME; expected 13065100.0
quietly summarize value if role == "r_coop_ME"
scalar f173 = r(sum)
display "r_coop_ME = " %20.6f f173
* f174 = usd_mwh_coop_ME; expected 193.57137565745612
scalar f174 = f173/f172
display "usd_mwh_coop_ME = " %20.6f f174
* f175 = s_muni_ME; expected 118629.0
quietly summarize value if role == "s_muni_ME"
scalar f175 = r(sum)
display "s_muni_ME = " %20.6f f175
* f176 = r_muni_ME; expected 16542300.0
quietly summarize value if role == "r_muni_ME"
scalar f176 = r(sum)
display "r_muni_ME = " %20.6f f176
* f177 = usd_mwh_muni_ME; expected 139.44566674253343
scalar f177 = f176/f175
display "usd_mwh_muni_ME = " %20.6f f177
* f178 = s_iou_MI; expected 30223697.0
quietly summarize value if role == "s_iou_MI"
scalar f178 = r(sum)
display "s_iou_MI = " %20.6f f178
* f179 = r_iou_MI; expected 6147948700.0
quietly summarize value if role == "r_iou_MI"
scalar f179 = r(sum)
display "r_iou_MI = " %20.6f f179
* f180 = usd_mwh_iou_MI; expected 203.414846965942
scalar f180 = f179/f178
display "usd_mwh_iou_MI = " %20.6f f180
* f181 = s_coop_MI; expected 2343374.0
quietly summarize value if role == "s_coop_MI"
scalar f181 = r(sum)
display "s_coop_MI = " %20.6f f181
* f182 = r_coop_MI; expected 449088500.0
quietly summarize value if role == "r_coop_MI"
scalar f182 = r(sum)
display "r_coop_MI = " %20.6f f182
* f183 = usd_mwh_coop_MI; expected 191.6418377945646
scalar f183 = f182/f181
display "usd_mwh_coop_MI = " %20.6f f183
* f184 = s_muni_MI; expected 1422059.0
quietly summarize value if role == "s_muni_MI"
scalar f184 = r(sum)
display "s_muni_MI = " %20.6f f184
* f185 = r_muni_MI; expected 234114200.0
quietly summarize value if role == "r_muni_MI"
scalar f185 = r(sum)
display "r_muni_MI = " %20.6f f185
* f186 = usd_mwh_muni_MI; expected 164.63044079043135
scalar f186 = f185/f184
display "usd_mwh_muni_MI = " %20.6f f186
* f187 = s_iou_MN; expected 10741898.0
quietly summarize value if role == "s_iou_MN"
scalar f187 = r(sum)
display "s_iou_MN = " %20.6f f187
* f188 = r_iou_MN; expected 1789924800.0
quietly summarize value if role == "r_iou_MN"
scalar f188 = r(sum)
display "r_iou_MN = " %20.6f f188
* f189 = usd_mwh_iou_MN; expected 166.6302174904286
scalar f189 = f188/f187
display "usd_mwh_iou_MN = " %20.6f f189
* f190 = s_coop_MN; expected 8226331.0
quietly summarize value if role == "s_coop_MN"
scalar f190 = r(sum)
display "s_coop_MN = " %20.6f f190
* f191 = r_coop_MN; expected 1252200600.0
quietly summarize value if role == "r_coop_MN"
scalar f191 = r(sum)
display "r_coop_MN = " %20.6f f191
* f192 = usd_mwh_coop_MN; expected 152.21860146400624
scalar f192 = f191/f190
display "usd_mwh_coop_MN = " %20.6f f192
* f193 = s_muni_MN; expected 1569909.0
quietly summarize value if role == "s_muni_MN"
scalar f193 = r(sum)
display "s_muni_MN = " %20.6f f193
* f194 = r_muni_MN; expected 236178000.0
quietly summarize value if role == "r_muni_MN"
scalar f194 = r(sum)
display "r_muni_MN = " %20.6f f194
* f195 = usd_mwh_muni_MN; expected 150.4405669373193
scalar f195 = f194/f193
display "usd_mwh_muni_MN = " %20.6f f195
* f196 = s_iou_MO; expected 21836917.0
quietly summarize value if role == "s_iou_MO"
scalar f196 = r(sum)
display "s_iou_MO = " %20.6f f196
* f197 = r_iou_MO; expected 2890585100.0
quietly summarize value if role == "r_iou_MO"
scalar f197 = r(sum)
display "r_iou_MO = " %20.6f f197
* f198 = usd_mwh_iou_MO; expected 132.37148357526843
scalar f198 = f197/f196
display "usd_mwh_iou_MO = " %20.6f f198
* f199 = s_coop_MO; expected 9477490.0
quietly summarize value if role == "s_coop_MO"
scalar f199 = r(sum)
display "s_coop_MO = " %20.6f f199
* f200 = r_coop_MO; expected 1258352500.0
quietly summarize value if role == "r_coop_MO"
scalar f200 = r(sum)
display "r_coop_MO = " %20.6f f200
* f201 = usd_mwh_coop_MO; expected 132.7727594542437
scalar f201 = f200/f199
display "usd_mwh_coop_MO = " %20.6f f201
* f202 = s_muni_MO; expected 2880798.0
quietly summarize value if role == "s_muni_MO"
scalar f202 = r(sum)
display "s_muni_MO = " %20.6f f202
* f203 = r_muni_MO; expected 383618500.0
quietly summarize value if role == "r_muni_MO"
scalar f203 = r(sum)
display "r_muni_MO = " %20.6f f203
* f204 = usd_mwh_muni_MO; expected 133.1639705387188
scalar f204 = f203/f202
display "usd_mwh_muni_MO = " %20.6f f204
* f205 = s_iou_MS; expected 7745788.0
quietly summarize value if role == "s_iou_MS"
scalar f205 = r(sum)
display "s_iou_MS = " %20.6f f205
* f206 = r_iou_MS; expected 1113388000.0
quietly summarize value if role == "r_iou_MS"
scalar f206 = r(sum)
display "r_iou_MS = " %20.6f f206
* f207 = usd_mwh_iou_MS; expected 143.74108870524213
scalar f207 = f206/f205
display "usd_mwh_iou_MS = " %20.6f f207
* f208 = s_coop_MS; expected 9852795.0
quietly summarize value if role == "s_coop_MS"
scalar f208 = r(sum)
display "s_coop_MS = " %20.6f f208
* f209 = r_coop_MS; expected 1375447700.0
quietly summarize value if role == "r_coop_MS"
scalar f209 = r(sum)
display "r_coop_MS = " %20.6f f209
* f210 = usd_mwh_coop_MS; expected 139.59974809178513
scalar f210 = f209/f208
display "usd_mwh_coop_MS = " %20.6f f210
* f211 = s_muni_MS; expected 1088398.0
quietly summarize value if role == "s_muni_MS"
scalar f211 = r(sum)
display "s_muni_MS = " %20.6f f211
* f212 = r_muni_MS; expected 136470800.0
quietly summarize value if role == "r_muni_MS"
scalar f212 = r(sum)
display "r_muni_MS = " %20.6f f212
* f213 = usd_mwh_muni_MS; expected 125.38685297106389
scalar f213 = f212/f211
display "usd_mwh_muni_MS = " %20.6f f213
* f214 = s_iou_MT; expected 3013445.0
quietly summarize value if role == "s_iou_MT"
scalar f214 = r(sum)
display "s_iou_MT = " %20.6f f214
* f215 = r_iou_MT; expected 430824600.0
quietly summarize value if role == "r_iou_MT"
scalar f215 = r(sum)
display "r_iou_MT = " %20.6f f215
* f216 = usd_mwh_iou_MT; expected 142.96746746663703
scalar f216 = f215/f214
display "usd_mwh_iou_MT = " %20.6f f216
* f217 = s_coop_MT; expected 1525245.0
quietly summarize value if role == "s_coop_MT"
scalar f217 = r(sum)
display "s_coop_MT = " %20.6f f217
* f218 = r_coop_MT; expected 170197600.0
quietly summarize value if role == "r_coop_MT"
scalar f218 = r(sum)
display "r_coop_MT = " %20.6f f218
* f219 = usd_mwh_coop_MT; expected 111.58705650567613
scalar f219 = f218/f217
display "usd_mwh_coop_MT = " %20.6f f219
* f220 = s_iou_NC; expected 42498704.0
quietly summarize value if role == "s_iou_NC"
scalar f220 = r(sum)
display "s_iou_NC = " %20.6f f220
* f221 = r_iou_NC; expected 5997875400.0
quietly summarize value if role == "r_iou_NC"
scalar f221 = r(sum)
display "r_iou_NC = " %20.6f f221
* f222 = usd_mwh_iou_NC; expected 141.1307836587205
scalar f222 = f221/f220
display "usd_mwh_iou_NC = " %20.6f f222
* f223 = s_coop_NC; expected 14887444.0
quietly summarize value if role == "s_coop_NC"
scalar f223 = r(sum)
display "s_coop_NC = " %20.6f f223
* f224 = r_coop_NC; expected 2104036200.0
quietly summarize value if role == "r_coop_NC"
scalar f224 = r(sum)
display "r_coop_NC = " %20.6f f224
* f225 = usd_mwh_coop_NC; expected 141.32957947650382
scalar f225 = f224/f223
display "usd_mwh_coop_NC = " %20.6f f225
* f226 = s_muni_NC; expected 5618853.0
quietly summarize value if role == "s_muni_NC"
scalar f226 = r(sum)
display "s_muni_NC = " %20.6f f226
* f227 = r_muni_NC; expected 710450000.0
quietly summarize value if role == "r_muni_NC"
scalar f227 = r(sum)
display "r_muni_NC = " %20.6f f227
* f228 = usd_mwh_muni_NC; expected 126.44039628728497
scalar f228 = f227/f226
display "usd_mwh_muni_NC = " %20.6f f228
* f229 = s_iou_ND; expected 2151514.0
quietly summarize value if role == "s_iou_ND"
scalar f229 = r(sum)
display "s_iou_ND = " %20.6f f229
* f230 = r_iou_ND; expected 257109200.0
quietly summarize value if role == "r_iou_ND"
scalar f230 = r(sum)
display "r_iou_ND = " %20.6f f230
* f231 = usd_mwh_iou_ND; expected 119.50152311349125
scalar f231 = f230/f229
display "usd_mwh_iou_ND = " %20.6f f231
* f232 = s_coop_ND; expected 2658601.0
quietly summarize value if role == "s_coop_ND"
scalar f232 = r(sum)
display "s_coop_ND = " %20.6f f232
* f233 = r_coop_ND; expected 308951500.0
quietly summarize value if role == "r_coop_ND"
scalar f233 = r(sum)
display "r_coop_ND = " %20.6f f233
* f234 = usd_mwh_coop_ND; expected 116.20829902644286
scalar f234 = f233/f232
display "usd_mwh_coop_ND = " %20.6f f234
* f235 = s_iou_NH; expected 2335381.0
quietly summarize value if role == "s_iou_NH"
scalar f235 = r(sum)
display "s_iou_NH = " %20.6f f235
* f236 = r_iou_NH; expected 556978500.0
quietly summarize value if role == "r_iou_NH"
scalar f236 = r(sum)
display "r_iou_NH = " %20.6f f236
* f237 = usd_mwh_iou_NH; expected 238.49577435116584
scalar f237 = f236/f235
display "usd_mwh_iou_NH = " %20.6f f237
* f238 = s_coop_NH; expected 513437.0
quietly summarize value if role == "s_coop_NH"
scalar f238 = r(sum)
display "s_coop_NH = " %20.6f f238
* f239 = r_coop_NH; expected 126799300.0
quietly summarize value if role == "r_coop_NH"
scalar f239 = r(sum)
display "r_coop_NH = " %20.6f f239
* f240 = usd_mwh_coop_NH; expected 246.96174993231887
scalar f240 = f239/f238
display "usd_mwh_coop_NH = " %20.6f f240
* f241 = s_iou_NM; expected 5331992.0
quietly summarize value if role == "s_iou_NM"
scalar f241 = r(sum)
display "s_iou_NM = " %20.6f f241
* f242 = r_iou_NM; expected 780211500.0
quietly summarize value if role == "r_iou_NM"
scalar f242 = r(sum)
display "r_iou_NM = " %20.6f f242
* f243 = usd_mwh_iou_NM; expected 146.32645735402454
scalar f243 = f242/f241
display "usd_mwh_iou_NM = " %20.6f f243
* f244 = s_coop_NM; expected 1101269.0
quietly summarize value if role == "s_coop_NM"
scalar f244 = r(sum)
display "s_coop_NM = " %20.6f f244
* f245 = r_coop_NM; expected 170512800.0
quietly summarize value if role == "r_coop_NM"
scalar f245 = r(sum)
display "r_coop_NM = " %20.6f f245
* f246 = usd_mwh_coop_NM; expected 154.83301536681773
scalar f246 = f245/f244
display "usd_mwh_coop_NM = " %20.6f f246
* f247 = s_muni_NM; expected 344949.0
quietly summarize value if role == "s_muni_NM"
scalar f247 = r(sum)
display "s_muni_NM = " %20.6f f247
* f248 = r_muni_NM; expected 45852300.0
quietly summarize value if role == "r_muni_NM"
scalar f248 = r(sum)
display "r_muni_NM = " %20.6f f248
* f249 = usd_mwh_muni_NM; expected 132.92486715427498
scalar f249 = f248/f247
display "usd_mwh_muni_NM = " %20.6f f249
* f250 = s_iou_NV; expected 12505103.0
quietly summarize value if role == "s_iou_NV"
scalar f250 = r(sum)
display "s_iou_NV = " %20.6f f250
* f251 = r_iou_NV; expected 1651111800.0
quietly summarize value if role == "r_iou_NV"
scalar f251 = r(sum)
display "r_iou_NV = " %20.6f f251
* f252 = usd_mwh_iou_NV; expected 132.035042014448
scalar f252 = f251/f250
display "usd_mwh_iou_NV = " %20.6f f252
* f253 = s_coop_NV; expected 461891.0
quietly summarize value if role == "s_coop_NV"
scalar f253 = r(sum)
display "s_coop_NV = " %20.6f f253
* f254 = r_coop_NV; expected 62479900.0
quietly summarize value if role == "r_coop_NV"
scalar f254 = r(sum)
display "r_coop_NV = " %20.6f f254
* f255 = usd_mwh_coop_NV; expected 135.26979308971164
scalar f255 = f254/f253
display "usd_mwh_coop_NV = " %20.6f f255
* f256 = s_muni_NV; expected 95768.0
quietly summarize value if role == "s_muni_NV"
scalar f256 = r(sum)
display "s_muni_NV = " %20.6f f256
* f257 = r_muni_NV; expected 10219000.0
quietly summarize value if role == "r_muni_NV"
scalar f257 = r(sum)
display "r_muni_NV = " %20.6f f257
* f258 = usd_mwh_muni_NV; expected 106.7057889900593
scalar f258 = f257/f256
display "usd_mwh_muni_NV = " %20.6f f258
* f259 = s_iou_OH; expected 15281768.0
quietly summarize value if role == "s_iou_OH"
scalar f259 = r(sum)
display "s_iou_OH = " %20.6f f259
* f260 = r_iou_OH; expected 2659735900.0
quietly summarize value if role == "r_iou_OH"
scalar f260 = r(sum)
display "r_iou_OH = " %20.6f f260
* f261 = usd_mwh_iou_OH; expected 174.04634725510817
scalar f261 = f260/f259
display "usd_mwh_iou_OH = " %20.6f f261
* f262 = s_coop_OH; expected 4227540.0
quietly summarize value if role == "s_coop_OH"
scalar f262 = r(sum)
display "s_coop_OH = " %20.6f f262
* f263 = r_coop_OH; expected 705397700.0
quietly summarize value if role == "r_coop_OH"
scalar f263 = r(sum)
display "r_coop_OH = " %20.6f f263
* f264 = usd_mwh_coop_OH; expected 166.85772340415465
scalar f264 = f263/f262
display "usd_mwh_coop_OH = " %20.6f f264
* f265 = s_muni_OH; expected 1966483.0
quietly summarize value if role == "s_muni_OH"
scalar f265 = r(sum)
display "s_muni_OH = " %20.6f f265
* f266 = r_muni_OH; expected 274587400.0
quietly summarize value if role == "r_muni_OH"
scalar f266 = r(sum)
display "r_muni_OH = " %20.6f f266
* f267 = usd_mwh_muni_OH; expected 139.63375223686145
scalar f267 = f266/f265
display "usd_mwh_muni_OH = " %20.6f f267
* f268 = s_iou_OK; expected 15241469.0
quietly summarize value if role == "s_iou_OK"
scalar f268 = r(sum)
display "s_iou_OK = " %20.6f f268
* f269 = r_iou_OK; expected 2013190500.0
quietly summarize value if role == "r_iou_OK"
scalar f269 = r(sum)
display "r_iou_OK = " %20.6f f269
* f270 = usd_mwh_iou_OK; expected 132.08638222470552
scalar f270 = f269/f268
display "usd_mwh_iou_OK = " %20.6f f270
* f271 = s_coop_OK; expected 6748171.0
quietly summarize value if role == "s_coop_OK"
scalar f271 = r(sum)
display "s_coop_OK = " %20.6f f271
* f272 = r_coop_OK; expected 905249000.0
quietly summarize value if role == "r_coop_OK"
scalar f272 = r(sum)
display "r_coop_OK = " %20.6f f272
* f273 = usd_mwh_coop_OK; expected 134.14731191607325
scalar f273 = f272/f271
display "usd_mwh_coop_OK = " %20.6f f273
* f274 = s_muni_OK; expected 1127456.0
quietly summarize value if role == "s_muni_OK"
scalar f274 = r(sum)
display "s_muni_OK = " %20.6f f274
* f275 = r_muni_OK; expected 136270200.0
quietly summarize value if role == "r_muni_OK"
scalar f275 = r(sum)
display "r_muni_OK = " %20.6f f275
* f276 = usd_mwh_muni_OK; expected 120.8652044957852
scalar f276 = f275/f274
display "usd_mwh_muni_OK = " %20.6f f276
* f277 = s_iou_OR; expected 13594920.0
quietly summarize value if role == "s_iou_OR"
scalar f277 = r(sum)
display "s_iou_OR = " %20.6f f277
* f278 = r_iou_OR; expected 2332070200.0
quietly summarize value if role == "r_iou_OR"
scalar f278 = r(sum)
display "r_iou_OR = " %20.6f f278
* f279 = usd_mwh_iou_OR; expected 171.53982516998997
scalar f279 = f278/f277
display "usd_mwh_iou_OR = " %20.6f f279
* f280 = s_coop_OR; expected 2173119.0
quietly summarize value if role == "s_coop_OR"
scalar f280 = r(sum)
display "s_coop_OR = " %20.6f f280
* f281 = r_coop_OR; expected 254566300.0
quietly summarize value if role == "r_coop_OR"
scalar f281 = r(sum)
display "r_coop_OR = " %20.6f f281
* f282 = usd_mwh_coop_OR; expected 117.14328575655544
scalar f282 = f281/f280
display "usd_mwh_coop_OR = " %20.6f f282
* f283 = s_muni_OR; expected 1641238.0
quietly summarize value if role == "s_muni_OR"
scalar f283 = r(sum)
display "s_muni_OR = " %20.6f f283
* f284 = r_muni_OR; expected 194570800.0
quietly summarize value if role == "r_muni_OR"
scalar f284 = r(sum)
display "r_muni_OR = " %20.6f f284
* f285 = usd_mwh_muni_OR; expected 118.55123997860152
scalar f285 = f284/f283
display "usd_mwh_muni_OR = " %20.6f f285
* f286 = s_iou_PA; expected 39483241.0
quietly summarize value if role == "s_iou_PA"
scalar f286 = r(sum)
display "s_iou_PA = " %20.6f f286
* f287 = r_iou_PA; expected 7466194200.0
quietly summarize value if role == "r_iou_PA"
scalar f287 = r(sum)
display "r_iou_PA = " %20.6f f287
* f288 = usd_mwh_iou_PA; expected 189.09780481293316
scalar f288 = f287/f286
display "usd_mwh_iou_PA = " %20.6f f288
* f289 = s_coop_PA; expected 1881170.0
quietly summarize value if role == "s_coop_PA"
scalar f289 = r(sum)
display "s_coop_PA = " %20.6f f289
* f290 = r_coop_PA; expected 310234000.0
quietly summarize value if role == "r_coop_PA"
scalar f290 = r(sum)
display "r_coop_PA = " %20.6f f290
* f291 = usd_mwh_coop_PA; expected 164.91545155408602
scalar f291 = f290/f289
display "usd_mwh_coop_PA = " %20.6f f291
* f292 = s_muni_PA; expected 100638.0
quietly summarize value if role == "s_muni_PA"
scalar f292 = r(sum)
display "s_muni_PA = " %20.6f f292
* f293 = r_muni_PA; expected 12331400.0
quietly summarize value if role == "r_muni_PA"
scalar f293 = r(sum)
display "r_muni_PA = " %20.6f f293
* f294 = usd_mwh_muni_PA; expected 122.53224428148413
scalar f294 = f293/f292
display "usd_mwh_muni_PA = " %20.6f f294
* f295 = s_iou_SC; expected 18315773.0
quietly summarize value if role == "s_iou_SC"
scalar f295 = r(sum)
display "s_iou_SC = " %20.6f f295
* f296 = r_iou_SC; expected 2739844300.0
quietly summarize value if role == "r_iou_SC"
scalar f296 = r(sum)
display "r_iou_SC = " %20.6f f296
* f297 = usd_mwh_iou_SC; expected 149.5893348317868
scalar f297 = f296/f295
display "usd_mwh_iou_SC = " %20.6f f297
* f298 = s_coop_SC; expected 10955082.0
quietly summarize value if role == "s_coop_SC"
scalar f298 = r(sum)
display "s_coop_SC = " %20.6f f298
* f299 = r_coop_SC; expected 1748477300.0
quietly summarize value if role == "r_coop_SC"
scalar f299 = r(sum)
display "r_coop_SC = " %20.6f f299
* f300 = usd_mwh_coop_SC; expected 159.60421838923708
scalar f300 = f299/f298
display "usd_mwh_coop_SC = " %20.6f f300
* f301 = s_muni_SC; expected 1263481.0
quietly summarize value if role == "s_muni_SC"
scalar f301 = r(sum)
display "s_muni_SC = " %20.6f f301
* f302 = r_muni_SC; expected 162799600.0
quietly summarize value if role == "r_muni_SC"
scalar f302 = r(sum)
display "r_muni_SC = " %20.6f f302
* f303 = usd_mwh_muni_SC; expected 128.85005789560745
scalar f303 = f302/f301
display "usd_mwh_muni_SC = " %20.6f f303
* f304 = s_iou_SD; expected 2261829.0
quietly summarize value if role == "s_iou_SD"
scalar f304 = r(sum)
display "s_iou_SD = " %20.6f f304
* f305 = r_iou_SD; expected 305098900.0
quietly summarize value if role == "r_iou_SD"
scalar f305 = r(sum)
display "r_iou_SD = " %20.6f f305
* f306 = usd_mwh_iou_SD; expected 134.8903475903793
scalar f306 = f305/f304
display "usd_mwh_iou_SD = " %20.6f f306
* f307 = s_coop_SD; expected 1418441.0
quietly summarize value if role == "s_coop_SD"
scalar f307 = r(sum)
display "s_coop_SD = " %20.6f f307
* f308 = r_coop_SD; expected 194268300.0
quietly summarize value if role == "r_coop_SD"
scalar f308 = r(sum)
display "r_coop_SD = " %20.6f f308
* f309 = usd_mwh_coop_SD; expected 136.95902755208007
scalar f309 = f308/f307
display "usd_mwh_coop_SD = " %20.6f f309
* f310 = s_muni_SD; expected 353738.0
quietly summarize value if role == "s_muni_SD"
scalar f310 = r(sum)
display "s_muni_SD = " %20.6f f310
* f311 = r_muni_SD; expected 37103500.0
quietly summarize value if role == "r_muni_SD"
scalar f311 = r(sum)
display "r_muni_SD = " %20.6f f311
* f312 = usd_mwh_muni_SD; expected 104.88977717972058
scalar f312 = f311/f310
display "usd_mwh_muni_SD = " %20.6f f312
* f313 = s_iou_TN; expected 671411.0
quietly summarize value if role == "s_iou_TN"
scalar f313 = r(sum)
display "s_iou_TN = " %20.6f f313
* f314 = r_iou_TN; expected 82456300.0
quietly summarize value if role == "r_iou_TN"
scalar f314 = r(sum)
display "r_iou_TN = " %20.6f f314
* f315 = usd_mwh_iou_TN; expected 122.81046929526028
scalar f315 = f314/f313
display "usd_mwh_iou_TN = " %20.6f f315
* f316 = s_coop_TN; expected 16022331.0
quietly summarize value if role == "s_coop_TN"
scalar f316 = r(sum)
display "s_coop_TN = " %20.6f f316
* f317 = r_coop_TN; expected 2110675400.0
quietly summarize value if role == "r_coop_TN"
scalar f317 = r(sum)
display "r_coop_TN = " %20.6f f317
* f318 = usd_mwh_coop_TN; expected 131.73335390462225
scalar f318 = f317/f316
display "usd_mwh_coop_TN = " %20.6f f318
* f319 = s_muni_TN; expected 28626366.0
quietly summarize value if role == "s_muni_TN"
scalar f319 = r(sum)
display "s_muni_TN = " %20.6f f319
* f320 = r_muni_TN; expected 3797629000.0
quietly summarize value if role == "r_muni_TN"
scalar f320 = r(sum)
display "r_muni_TN = " %20.6f f320
* f321 = usd_mwh_muni_TN; expected 132.66193131185426
scalar f321 = f320/f319
display "usd_mwh_muni_TN = " %20.6f f321
* f322 = s_iou_TX; expected 14295034.0
quietly summarize value if role == "s_iou_TX"
scalar f322 = r(sum)
display "s_iou_TX = " %20.6f f322
* f323 = r_iou_TX; expected 1958270200.0
quietly summarize value if role == "r_iou_TX"
scalar f323 = r(sum)
display "r_iou_TX = " %20.6f f323
* f324 = usd_mwh_iou_TX; expected 136.98954476078896
scalar f324 = f323/f322
display "usd_mwh_iou_TX = " %20.6f f324
* f325 = s_coop_TX; expected 36441757.0
quietly summarize value if role == "s_coop_TX"
scalar f325 = r(sum)
display "s_coop_TX = " %20.6f f325
* f326 = r_coop_TX; expected 4797861700.0
quietly summarize value if role == "r_coop_TX"
scalar f326 = r(sum)
display "r_coop_TX = " %20.6f f326
* f327 = usd_mwh_coop_TX; expected 131.6583528066443
scalar f327 = f326/f325
display "usd_mwh_coop_TX = " %20.6f f327
* f328 = s_muni_TX; expected 22742248.0
quietly summarize value if role == "s_muni_TX"
scalar f328 = r(sum)
display "s_muni_TX = " %20.6f f328
* f329 = r_muni_TX; expected 2872379600.0
quietly summarize value if role == "r_muni_TX"
scalar f329 = r(sum)
display "r_muni_TX = " %20.6f f329
* f330 = usd_mwh_muni_TX; expected 126.30148083865764
scalar f330 = f329/f328
display "usd_mwh_muni_TX = " %20.6f f330
* f331 = s_iou_UT; expected 8669972.0
quietly summarize value if role == "s_iou_UT"
scalar f331 = r(sum)
display "s_iou_UT = " %20.6f f331
* f332 = r_iou_UT; expected 1172554700.0
quietly summarize value if role == "r_iou_UT"
scalar f332 = r(sum)
display "r_iou_UT = " %20.6f f332
* f333 = usd_mwh_iou_UT; expected 135.24319340362345
scalar f333 = f332/f331
display "usd_mwh_iou_UT = " %20.6f f333
* f334 = s_coop_UT; expected 758405.0
quietly summarize value if role == "s_coop_UT"
scalar f334 = r(sum)
display "s_coop_UT = " %20.6f f334
* f335 = r_coop_UT; expected 73557900.0
quietly summarize value if role == "r_coop_UT"
scalar f335 = r(sum)
display "r_coop_UT = " %20.6f f335
* f336 = usd_mwh_coop_UT; expected 96.99026245871269
scalar f336 = f335/f334
display "usd_mwh_coop_UT = " %20.6f f336
* f337 = s_muni_UT; expected 1652453.0
quietly summarize value if role == "s_muni_UT"
scalar f337 = r(sum)
display "s_muni_UT = " %20.6f f337
* f338 = r_muni_UT; expected 196465500.0
quietly summarize value if role == "r_muni_UT"
scalar f338 = r(sum)
display "r_muni_UT = " %20.6f f338
* f339 = usd_mwh_muni_UT; expected 118.89324537520885
scalar f339 = f338/f337
display "usd_mwh_muni_UT = " %20.6f f339
* f340 = s_iou_VA; expected 36424322.0
quietly summarize value if role == "s_iou_VA"
scalar f340 = r(sum)
display "s_iou_VA = " %20.6f f340
* f341 = r_iou_VA; expected 5655332200.0
quietly summarize value if role == "r_iou_VA"
scalar f341 = r(sum)
display "r_iou_VA = " %20.6f f341
* f342 = usd_mwh_iou_VA; expected 155.2625248590763
scalar f342 = f341/f340
display "usd_mwh_iou_VA = " %20.6f f342
* f343 = s_coop_VA; expected 8674760.0
quietly summarize value if role == "s_coop_VA"
scalar f343 = r(sum)
display "s_coop_VA = " %20.6f f343
* f344 = r_coop_VA; expected 1253951400.0
quietly summarize value if role == "r_coop_VA"
scalar f344 = r(sum)
display "r_coop_VA = " %20.6f f344
* f345 = usd_mwh_coop_VA; expected 144.55171094070613
scalar f345 = f344/f343
display "usd_mwh_coop_VA = " %20.6f f345
* f346 = s_muni_VA; expected 1199901.0
quietly summarize value if role == "s_muni_VA"
scalar f346 = r(sum)
display "s_muni_VA = " %20.6f f346
* f347 = r_muni_VA; expected 165215700.0
quietly summarize value if role == "r_muni_VA"
scalar f347 = r(sum)
display "r_muni_VA = " %20.6f f347
* f348 = usd_mwh_muni_VA; expected 137.6911095165351
scalar f348 = f347/f346
display "usd_mwh_muni_VA = " %20.6f f348
* f349 = s_iou_VT; expected 1641614.0
quietly summarize value if role == "s_iou_VT"
scalar f349 = r(sum)
display "s_iou_VT = " %20.6f f349
* f350 = r_iou_VT; expected 382311000.0
quietly summarize value if role == "r_iou_VT"
scalar f350 = r(sum)
display "r_iou_VT = " %20.6f f350
* f351 = usd_mwh_iou_VT; expected 232.8872682616011
scalar f351 = f350/f349
display "usd_mwh_iou_VT = " %20.6f f351
* f352 = s_coop_VT; expected 245185.0
quietly summarize value if role == "s_coop_VT"
scalar f352 = r(sum)
display "s_coop_VT = " %20.6f f352
* f353 = r_coop_VT; expected 59658000.0
quietly summarize value if role == "r_coop_VT"
scalar f353 = r(sum)
display "r_coop_VT = " %20.6f f353
* f354 = usd_mwh_coop_VT; expected 243.31831066337662
scalar f354 = f353/f352
display "usd_mwh_coop_VT = " %20.6f f354
* f355 = s_muni_VT; expected 92404.0
quietly summarize value if role == "s_muni_VT"
scalar f355 = r(sum)
display "s_muni_VT = " %20.6f f355
* f356 = r_muni_VT; expected 18291500.0
quietly summarize value if role == "r_muni_VT"
scalar f356 = r(sum)
display "r_muni_VT = " %20.6f f356
* f357 = usd_mwh_muni_VT; expected 197.95138738582745
scalar f357 = f356/f355
display "usd_mwh_muni_VT = " %20.6f f357
* f358 = s_iou_WA; expected 15758669.0
quietly summarize value if role == "s_iou_WA"
scalar f358 = r(sum)
display "s_iou_WA = " %20.6f f358
* f359 = r_iou_WA; expected 2559663200.0
quietly summarize value if role == "r_iou_WA"
scalar f359 = r(sum)
display "r_iou_WA = " %20.6f f359
* f360 = usd_mwh_iou_WA; expected 162.42889548603375
scalar f360 = f359/f358
display "usd_mwh_iou_WA = " %20.6f f360
* f361 = s_coop_WA; expected 2270776.0
quietly summarize value if role == "s_coop_WA"
scalar f361 = r(sum)
display "s_coop_WA = " %20.6f f361
* f362 = r_coop_WA; expected 242598200.0
quietly summarize value if role == "r_coop_WA"
scalar f362 = r(sum)
display "r_coop_WA = " %20.6f f362
* f363 = usd_mwh_coop_WA; expected 106.8349321993891
scalar f363 = f362/f361
display "usd_mwh_coop_WA = " %20.6f f363
* f364 = s_muni_WA; expected 6021252.0
quietly summarize value if role == "s_muni_WA"
scalar f364 = r(sum)
display "s_muni_WA = " %20.6f f364
* f365 = r_muni_WA; expected 790897500.0
quietly summarize value if role == "r_muni_WA"
scalar f365 = r(sum)
display "r_muni_WA = " %20.6f f365
* f366 = usd_mwh_muni_WA; expected 131.35100474120665
scalar f366 = f365/f364
display "usd_mwh_muni_WA = " %20.6f f366
* f367 = s_iou_WI; expected 17990422.0
quietly summarize value if role == "s_iou_WI"
scalar f367 = r(sum)
display "s_iou_WI = " %20.6f f367
* f368 = r_iou_WI; expected 3407594600.0
quietly summarize value if role == "r_iou_WI"
scalar f368 = r(sum)
display "r_iou_WI = " %20.6f f368
* f369 = usd_mwh_iou_WI; expected 189.41159912758022
scalar f369 = f368/f367
display "usd_mwh_iou_WI = " %20.6f f369
* f370 = s_coop_WI; expected 1659184.0
quietly summarize value if role == "s_coop_WI"
scalar f370 = r(sum)
display "s_coop_WI = " %20.6f f370
* f371 = r_coop_WI; expected 270309500.0
quietly summarize value if role == "r_coop_WI"
scalar f371 = r(sum)
display "r_coop_WI = " %20.6f f371
* f372 = usd_mwh_coop_WI; expected 162.91713275923587
scalar f372 = f371/f370
display "usd_mwh_coop_WI = " %20.6f f372
* f373 = s_muni_WI; expected 1715071.0
quietly summarize value if role == "s_muni_WI"
scalar f373 = r(sum)
display "s_muni_WI = " %20.6f f373
* f374 = r_muni_WI; expected 218715700.0
quietly summarize value if role == "r_muni_WI"
scalar f374 = r(sum)
display "r_muni_WI = " %20.6f f374
* f375 = usd_mwh_muni_WI; expected 127.52574091684833
scalar f375 = f374/f373
display "usd_mwh_muni_WI = " %20.6f f375
* f376 = s_iou_WY; expected 1463627.0
quietly summarize value if role == "s_iou_WY"
scalar f376 = r(sum)
display "s_iou_WY = " %20.6f f376
* f377 = r_iou_WY; expected 222341600.0
quietly summarize value if role == "r_iou_WY"
scalar f377 = r(sum)
display "r_iou_WY = " %20.6f f377
* f378 = usd_mwh_iou_WY; expected 151.9113817933121
scalar f378 = f377/f376
display "usd_mwh_iou_WY = " %20.6f f378
* f379 = s_coop_WY; expected 974728.0
quietly summarize value if role == "s_coop_WY"
scalar f379 = r(sum)
display "s_coop_WY = " %20.6f f379
* f380 = r_coop_WY; expected 96089500.0
quietly summarize value if role == "r_coop_WY"
scalar f380 = r(sum)
display "r_coop_WY = " %20.6f f380
* f381 = usd_mwh_coop_WY; expected 98.58083485854516
scalar f381 = f380/f379
display "usd_mwh_coop_WY = " %20.6f f381
* f382 = s_muni_WY; expected 151063.0
quietly summarize value if role == "s_muni_WY"
scalar f382 = r(sum)
display "s_muni_WY = " %20.6f f382
* f383 = r_muni_WY; expected 19487000.0
quietly summarize value if role == "r_muni_WY"
scalar f383 = r(sum)
display "r_muni_WY = " %20.6f f383
* f384 = usd_mwh_muni_WY; expected 128.99915929115667
scalar f384 = f383/f382
display "usd_mwh_muni_WY = " %20.6f f384
