* Reprint the figures of question q484 of chain 920 from q484.csv (Stata; not run here).
* How much of America's oil comes from one basin in Texas and New Mexico, the Permian?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q484.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = months_2026; expected 7.0
quietly summarize value if role == "us_2026"
scalar f1 = r(N)
display "months_2026 = " %20.6f f1
* f2 = permian_kbd_2026; expected 6747.586744428571
quietly summarize value if role == "permian_2026"
scalar f2 = r(mean)
display "permian_kbd_2026 = " %20.6f f2
* f3 = us_kbd_2026; expected 13760.857142857143
quietly summarize value if role == "us_2026"
scalar f3 = r(mean)
display "us_kbd_2026 = " %20.6f f3
* f4 = share_pct_2026; expected 49.0346398801985
scalar f4 = f2/f3*100
display "share_pct_2026 = " %20.6f f4
* f5 = months_2016; expected 7.0
quietly summarize value if role == "us_2016"
scalar f5 = r(N)
display "months_2016 = " %20.6f f5
* f6 = permian_kbd_2016; expected 2007.5441034285716
quietly summarize value if role == "permian_2016"
scalar f6 = r(mean)
display "permian_kbd_2016 = " %20.6f f6
* f7 = us_kbd_2016; expected 8927.857142857143
quietly summarize value if role == "us_2016"
scalar f7 = r(mean)
display "us_kbd_2016 = " %20.6f f7
* f8 = share_pct_2016; expected 22.486292861828947
scalar f8 = f6/f7*100
display "share_pct_2016 = " %20.6f f8
* f9 = yr_permian_kbd_2015; expected 1884.9439545714285
quietly summarize value if role == "yrp_2015"
scalar f9 = r(mean)
display "yr_permian_kbd_2015 = " %20.6f f9
* f10 = yrp_sum_2015; expected 13194.607682
quietly summarize value if role == "yrp_2015"
scalar f10 = r(sum)
display "yrp_sum_2015 = " %20.6f f10
* f11 = yru_sum_2015; expected 66346.0
quietly summarize value if role == "yru_2015"
scalar f11 = r(sum)
display "yru_sum_2015 = " %20.6f f11
* f12 = yr_share_pct_2015; expected 19.887570738250986
scalar f12 = f10/f11*100
display "yr_share_pct_2015 = " %20.6f f12
* f13 = yr_permian_kbd_2016; expected 2007.5441034285716
quietly summarize value if role == "yrp_2016"
scalar f13 = r(mean)
display "yr_permian_kbd_2016 = " %20.6f f13
* f14 = yrp_sum_2016; expected 14052.808724
quietly summarize value if role == "yrp_2016"
scalar f14 = r(sum)
display "yrp_sum_2016 = " %20.6f f14
* f15 = yru_sum_2016; expected 62495.0
quietly summarize value if role == "yru_2016"
scalar f15 = r(sum)
display "yru_sum_2016 = " %20.6f f15
* f16 = yr_share_pct_2016; expected 22.486292861828947
scalar f16 = f14/f15*100
display "yr_share_pct_2016 = " %20.6f f16
* f17 = yr_permian_kbd_2017; expected 2339.3829688571427
quietly summarize value if role == "yrp_2017"
scalar f17 = r(mean)
display "yr_permian_kbd_2017 = " %20.6f f17
* f18 = yrp_sum_2017; expected 16375.680782
quietly summarize value if role == "yrp_2017"
scalar f18 = r(sum)
display "yrp_sum_2017 = " %20.6f f18
* f19 = yru_sum_2017; expected 63890.0
quietly summarize value if role == "yru_2017"
scalar f19 = r(sum)
display "yru_sum_2017 = " %20.6f f19
* f20 = yr_share_pct_2017; expected 25.63105459696353
scalar f20 = f18/f19*100
display "yr_share_pct_2017 = " %20.6f f20
* f21 = yr_permian_kbd_2018; expected 3248.041494
quietly summarize value if role == "yrp_2018"
scalar f21 = r(mean)
display "yr_permian_kbd_2018 = " %20.6f f21
* f22 = yrp_sum_2018; expected 22736.290458
quietly summarize value if role == "yrp_2018"
scalar f22 = r(sum)
display "yrp_sum_2018 = " %20.6f f22
* f23 = yru_sum_2018; expected 73333.0
quietly summarize value if role == "yru_2018"
scalar f23 = r(sum)
display "yru_sum_2018 = " %20.6f f23
* f24 = yr_share_pct_2018; expected 31.004173370788045
scalar f24 = f22/f23*100
display "yr_share_pct_2018 = " %20.6f f24
* f25 = yr_permian_kbd_2019; expected 4182.593612714286
quietly summarize value if role == "yrp_2019"
scalar f25 = r(mean)
display "yr_permian_kbd_2019 = " %20.6f f25
* f26 = yrp_sum_2019; expected 29278.155289000002
quietly summarize value if role == "yrp_2019"
scalar f26 = r(sum)
display "yrp_sum_2019 = " %20.6f f26
* f27 = yru_sum_2019; expected 84012.0
quietly summarize value if role == "yru_2019"
scalar f27 = r(sum)
display "yru_sum_2019 = " %20.6f f27
* f28 = yr_share_pct_2019; expected 34.849968205732516
scalar f28 = f26/f27*100
display "yr_share_pct_2019 = " %20.6f f28
* f29 = yr_permian_kbd_2020; expected 4552.171040142857
quietly summarize value if role == "yrp_2020"
scalar f29 = r(mean)
display "yr_permian_kbd_2020 = " %20.6f f29
* f30 = yrp_sum_2020; expected 31865.197281
quietly summarize value if role == "yrp_2020"
scalar f30 = r(sum)
display "yrp_sum_2020 = " %20.6f f30
* f31 = yru_sum_2020; expected 81735.0
quietly summarize value if role == "yru_2020"
scalar f31 = r(sum)
display "yru_sum_2020 = " %20.6f f31
* f32 = yr_share_pct_2020; expected 38.98598798678657
scalar f32 = f30/f31*100
display "yr_share_pct_2020 = " %20.6f f32
* f33 = yr_permian_kbd_2021; expected 4517.188868428571
quietly summarize value if role == "yrp_2021"
scalar f33 = r(mean)
display "yr_permian_kbd_2021 = " %20.6f f33
* f34 = yrp_sum_2021; expected 31620.322079
quietly summarize value if role == "yrp_2021"
scalar f34 = r(sum)
display "yrp_sum_2021 = " %20.6f f34
* f35 = yru_sum_2021; expected 78151.0
quietly summarize value if role == "yru_2021"
scalar f35 = r(sum)
display "yru_sum_2021 = " %20.6f f35
* f36 = yr_share_pct_2021; expected 40.46054699108137
scalar f36 = f34/f35*100
display "yr_share_pct_2021 = " %20.6f f36
* f37 = yr_permian_kbd_2022; expected 5221.991960857143
quietly summarize value if role == "yrp_2022"
scalar f37 = r(mean)
display "yr_permian_kbd_2022 = " %20.6f f37
* f38 = yrp_sum_2022; expected 36553.943726
quietly summarize value if role == "yrp_2022"
scalar f38 = r(sum)
display "yrp_sum_2022 = " %20.6f f38
* f39 = yru_sum_2022; expected 82494.0
quietly summarize value if role == "yru_2022"
scalar f39 = r(sum)
display "yru_sum_2022 = " %20.6f f39
* f40 = yr_share_pct_2022; expected 44.31103319756588
scalar f40 = f38/f39*100
display "yr_share_pct_2022 = " %20.6f f40
* f41 = yr_permian_kbd_2023; expected 5838.788701857143
quietly summarize value if role == "yrp_2023"
scalar f41 = r(mean)
display "yr_permian_kbd_2023 = " %20.6f f41
* f42 = yrp_sum_2023; expected 40871.520913
quietly summarize value if role == "yrp_2023"
scalar f42 = r(sum)
display "yrp_sum_2023 = " %20.6f f42
* f43 = yru_sum_2023; expected 89488.0
quietly summarize value if role == "yru_2023"
scalar f43 = r(sum)
display "yru_sum_2023 = " %20.6f f43
* f44 = yr_share_pct_2023; expected 45.672627517656004
scalar f44 = f42/f43*100
display "yr_share_pct_2023 = " %20.6f f44
* f45 = yr_permian_kbd_2024; expected 6216.825067
quietly summarize value if role == "yrp_2024"
scalar f45 = r(mean)
display "yr_permian_kbd_2024 = " %20.6f f45
* f46 = yrp_sum_2024; expected 43517.775469
quietly summarize value if role == "yrp_2024"
scalar f46 = r(sum)
display "yrp_sum_2024 = " %20.6f f46
* f47 = yru_sum_2024; expected 91955.0
quietly summarize value if role == "yru_2024"
scalar f47 = r(sum)
display "yru_sum_2024 = " %20.6f f47
* f48 = yr_share_pct_2024; expected 47.32507799358382
scalar f48 = f46/f47*100
display "yr_share_pct_2024 = " %20.6f f48
* f49 = yr_permian_kbd_2025; expected 6471.813495285714
quietly summarize value if role == "yrp_2025"
scalar f49 = r(mean)
display "yr_permian_kbd_2025 = " %20.6f f49
* f50 = yrp_sum_2025; expected 45302.694467
quietly summarize value if role == "yrp_2025"
scalar f50 = r(sum)
display "yrp_sum_2025 = " %20.6f f50
* f51 = yru_sum_2025; expected 94436.0
quietly summarize value if role == "yru_2025"
scalar f51 = r(sum)
display "yru_sum_2025 = " %20.6f f51
* f52 = yr_share_pct_2025; expected 47.971848095006145
scalar f52 = f50/f51*100
display "yr_share_pct_2025 = " %20.6f f52
* f53 = yr_permian_kbd_2026; expected 6747.586744428571
quietly summarize value if role == "yrp_2026"
scalar f53 = r(mean)
display "yr_permian_kbd_2026 = " %20.6f f53
* f54 = yrp_sum_2026; expected 47233.107211
quietly summarize value if role == "yrp_2026"
scalar f54 = r(sum)
display "yrp_sum_2026 = " %20.6f f54
* f55 = yru_sum_2026; expected 96326.0
quietly summarize value if role == "yru_2026"
scalar f55 = r(sum)
display "yru_sum_2026 = " %20.6f f55
* f56 = yr_share_pct_2026; expected 49.0346398801985
scalar f56 = f54/f55*100
display "yr_share_pct_2026 = " %20.6f f56
* f57 = st_kbd_2016_AK; expected 490.85714285714283
quietly summarize value if role == "st16_AK"
scalar f57 = r(mean)
display "st_kbd_2016_AK = " %20.6f f57
* f58 = st_kbd_2026_AK; expected 419.14285714285717
quietly summarize value if role == "st26_AK"
scalar f58 = r(mean)
display "st_kbd_2026_AK = " %20.6f f58
* f59 = st_kbd_2016_AL; expected 22.428571428571427
quietly summarize value if role == "st16_AL"
scalar f59 = r(mean)
display "st_kbd_2016_AL = " %20.6f f59
* f60 = st_kbd_2026_AL; expected 8.142857142857142
quietly summarize value if role == "st26_AL"
scalar f60 = r(mean)
display "st_kbd_2026_AL = " %20.6f f60
* f61 = st_kbd_2016_AR; expected 15.428571428571429
quietly summarize value if role == "st16_AR"
scalar f61 = r(mean)
display "st_kbd_2016_AR = " %20.6f f61
* f62 = st_kbd_2026_AR; expected 10.0
quietly summarize value if role == "st26_AR"
scalar f62 = r(mean)
display "st_kbd_2026_AR = " %20.6f f62
* f63 = st_kbd_2016_AZ; expected 0.0
quietly summarize value if role == "st16_AZ"
scalar f63 = r(mean)
display "st_kbd_2016_AZ = " %20.6f f63
* f64 = st_kbd_2026_AZ; expected 0.0
quietly summarize value if role == "st26_AZ"
scalar f64 = r(mean)
display "st_kbd_2026_AZ = " %20.6f f64
* f65 = st_kbd_2016_CA; expected 515.5714285714286
quietly summarize value if role == "st16_CA"
scalar f65 = r(mean)
display "st_kbd_2016_CA = " %20.6f f65
* f66 = st_kbd_2026_CA; expected 245.42857142857142
quietly summarize value if role == "st26_CA"
scalar f66 = r(mean)
display "st_kbd_2026_CA = " %20.6f f66
* f67 = st_kbd_2016_CO; expected 318.14285714285717
quietly summarize value if role == "st16_CO"
scalar f67 = r(mean)
display "st_kbd_2016_CO = " %20.6f f67
* f68 = st_kbd_2026_CO; expected 451.14285714285717
quietly summarize value if role == "st26_CO"
scalar f68 = r(mean)
display "st_kbd_2026_CO = " %20.6f f68
* f69 = st_kbd_2016_FL; expected 5.428571428571429
quietly summarize value if role == "st16_FL"
scalar f69 = r(mean)
display "st_kbd_2016_FL = " %20.6f f69
* f70 = st_kbd_2026_FL; expected 2.4285714285714284
quietly summarize value if role == "st26_FL"
scalar f70 = r(mean)
display "st_kbd_2026_FL = " %20.6f f70
* f71 = st_kbd_2016_ID; expected 0.7142857142857143
quietly summarize value if role == "st16_ID"
scalar f71 = r(mean)
display "st_kbd_2016_ID = " %20.6f f71
* f72 = st_kbd_2026_ID; expected 0.0
quietly summarize value if role == "st26_ID"
scalar f72 = r(mean)
display "st_kbd_2026_ID = " %20.6f f72
* f73 = st_kbd_2016_IL; expected 23.571428571428573
quietly summarize value if role == "st16_IL"
scalar f73 = r(mean)
display "st_kbd_2016_IL = " %20.6f f73
* f74 = st_kbd_2026_IL; expected 17.285714285714285
quietly summarize value if role == "st26_IL"
scalar f74 = r(mean)
display "st_kbd_2026_IL = " %20.6f f74
* f75 = st_kbd_2016_IN; expected 5.0
quietly summarize value if role == "st16_IN"
scalar f75 = r(mean)
display "st_kbd_2016_IN = " %20.6f f75
* f76 = st_kbd_2026_IN; expected 3.5714285714285716
quietly summarize value if role == "st26_IN"
scalar f76 = r(mean)
display "st_kbd_2026_IN = " %20.6f f76
* f77 = st_kbd_2016_KS; expected 106.85714285714286
quietly summarize value if role == "st16_KS"
scalar f77 = r(mean)
display "st_kbd_2016_KS = " %20.6f f77
* f78 = st_kbd_2026_KS; expected 68.0
quietly summarize value if role == "st26_KS"
scalar f78 = r(mean)
display "st_kbd_2026_KS = " %20.6f f78
* f79 = st_kbd_2016_KY; expected 6.857142857142857
quietly summarize value if role == "st16_KY"
scalar f79 = r(mean)
display "st_kbd_2016_KY = " %20.6f f79
* f80 = st_kbd_2026_KY; expected 4.571428571428571
quietly summarize value if role == "st26_KY"
scalar f80 = r(mean)
display "st_kbd_2026_KY = " %20.6f f80
* f81 = st_kbd_2016_LA; expected 160.14285714285714
quietly summarize value if role == "st16_LA"
scalar f81 = r(mean)
display "st_kbd_2016_LA = " %20.6f f81
* f82 = st_kbd_2026_LA; expected 66.28571428571429
quietly summarize value if role == "st26_LA"
scalar f82 = r(mean)
display "st_kbd_2026_LA = " %20.6f f82
* f83 = st_kbd_2016_MI; expected 15.428571428571429
quietly summarize value if role == "st16_MI"
scalar f83 = r(mean)
display "st_kbd_2016_MI = " %20.6f f83
* f84 = st_kbd_2026_MI; expected 9.571428571428571
quietly summarize value if role == "st26_MI"
scalar f84 = r(mean)
display "st_kbd_2026_MI = " %20.6f f84
* f85 = st_kbd_2016_MO; expected 0.0
quietly summarize value if role == "st16_MO"
scalar f85 = r(mean)
display "st_kbd_2016_MO = " %20.6f f85
* f86 = st_kbd_2026_MO; expected 0.0
quietly summarize value if role == "st26_MO"
scalar f86 = r(mean)
display "st_kbd_2026_MO = " %20.6f f86
* f87 = st_kbd_2016_MS; expected 57.285714285714285
quietly summarize value if role == "st16_MS"
scalar f87 = r(mean)
display "st_kbd_2016_MS = " %20.6f f87
* f88 = st_kbd_2026_MS; expected 24.571428571428573
quietly summarize value if role == "st26_MS"
scalar f88 = r(mean)
display "st_kbd_2026_MS = " %20.6f f88
* f89 = st_kbd_2016_MT; expected 65.57142857142857
quietly summarize value if role == "st16_MT"
scalar f89 = r(mean)
display "st_kbd_2016_MT = " %20.6f f89
* f90 = st_kbd_2026_MT; expected 76.0
quietly summarize value if role == "st26_MT"
scalar f90 = r(mean)
display "st_kbd_2026_MT = " %20.6f f90
* f91 = st_kbd_2016_ND; expected 1071.4285714285713
quietly summarize value if role == "st16_ND"
scalar f91 = r(mean)
display "st_kbd_2016_ND = " %20.6f f91
* f92 = st_kbd_2026_ND; expected 1135.5714285714287
quietly summarize value if role == "st26_ND"
scalar f92 = r(mean)
display "st_kbd_2026_ND = " %20.6f f92
* f93 = st_kbd_2016_NE; expected 5.428571428571429
quietly summarize value if role == "st16_NE"
scalar f93 = r(mean)
display "st_kbd_2016_NE = " %20.6f f93
* f94 = st_kbd_2026_NE; expected 3.857142857142857
quietly summarize value if role == "st26_NE"
scalar f94 = r(mean)
display "st_kbd_2026_NE = " %20.6f f94
* f95 = st_kbd_2016_NM; expected 395.85714285714283
quietly summarize value if role == "st16_NM"
scalar f95 = r(mean)
display "st_kbd_2016_NM = " %20.6f f95
* f96 = st_kbd_2026_NM; expected 2324.714285714286
quietly summarize value if role == "st26_NM"
scalar f96 = r(mean)
display "st_kbd_2026_NM = " %20.6f f96
* f97 = st_kbd_2016_NV; expected 1.0
quietly summarize value if role == "st16_NV"
scalar f97 = r(mean)
display "st_kbd_2016_NV = " %20.6f f97
* f98 = st_kbd_2026_NV; expected 0.0
quietly summarize value if role == "st26_NV"
scalar f98 = r(mean)
display "st_kbd_2026_NV = " %20.6f f98
* f99 = st_kbd_2016_NY; expected 1.0
quietly summarize value if role == "st16_NY"
scalar f99 = r(mean)
display "st_kbd_2016_NY = " %20.6f f99
* f100 = st_kbd_2026_NY; expected 0.0
quietly summarize value if role == "st26_NY"
scalar f100 = r(mean)
display "st_kbd_2026_NY = " %20.6f f100
* f101 = st_kbd_2016_OH; expected 64.85714285714286
quietly summarize value if role == "st16_OH"
scalar f101 = r(mean)
display "st_kbd_2016_OH = " %20.6f f101
* f102 = st_kbd_2026_OH; expected 142.42857142857142
quietly summarize value if role == "st26_OH"
scalar f102 = r(mean)
display "st_kbd_2026_OH = " %20.6f f102
* f103 = st_kbd_2016_OK; expected 426.0
quietly summarize value if role == "st16_OK"
scalar f103 = r(mean)
display "st_kbd_2016_OK = " %20.6f f103
* f104 = st_kbd_2026_OK; expected 389.0
quietly summarize value if role == "st26_OK"
scalar f104 = r(mean)
display "st_kbd_2026_OK = " %20.6f f104
* f105 = st_kbd_2016_PA; expected 17.428571428571427
quietly summarize value if role == "st16_PA"
scalar f105 = r(mean)
display "st_kbd_2016_PA = " %20.6f f105
* f106 = st_kbd_2026_PA; expected 15.571428571428571
quietly summarize value if role == "st26_PA"
scalar f106 = r(mean)
display "st_kbd_2026_PA = " %20.6f f106
* f107 = st_kbd_2016_SD; expected 4.0
quietly summarize value if role == "st16_SD"
scalar f107 = r(mean)
display "st_kbd_2016_SD = " %20.6f f107
* f108 = st_kbd_2026_SD; expected 2.142857142857143
quietly summarize value if role == "st26_SD"
scalar f108 = r(mean)
display "st_kbd_2026_SD = " %20.6f f108
* f109 = st_kbd_2016_TN; expected 1.0
quietly summarize value if role == "st16_TN"
scalar f109 = r(mean)
display "st_kbd_2016_TN = " %20.6f f109
* f110 = st_kbd_2026_TN; expected 0.0
quietly summarize value if role == "st26_TN"
scalar f110 = r(mean)
display "st_kbd_2026_TN = " %20.6f f110
* f111 = st_kbd_2016_TX; expected 3228.714285714286
quietly summarize value if role == "st16_TX"
scalar f111 = r(mean)
display "st_kbd_2016_TX = " %20.6f f111
* f112 = st_kbd_2026_TX; expected 5760.0
quietly summarize value if role == "st26_TX"
scalar f112 = r(mean)
display "st_kbd_2026_TX = " %20.6f f112
* f113 = st_kbd_2016_UT; expected 82.71428571428571
quietly summarize value if role == "st16_UT"
scalar f113 = r(mean)
display "st_kbd_2016_UT = " %20.6f f113
* f114 = st_kbd_2026_UT; expected 190.85714285714286
quietly summarize value if role == "st26_UT"
scalar f114 = r(mean)
display "st_kbd_2026_UT = " %20.6f f114
* f115 = st_kbd_2016_VA; expected 0.0
quietly summarize value if role == "st16_VA"
scalar f115 = r(mean)
display "st_kbd_2016_VA = " %20.6f f115
* f116 = st_kbd_2026_VA; expected 0.0
quietly summarize value if role == "st26_VA"
scalar f116 = r(mean)
display "st_kbd_2026_VA = " %20.6f f116
* f117 = st_kbd_2016_WV; expected 21.142857142857142
quietly summarize value if role == "st16_WV"
scalar f117 = r(mean)
display "st_kbd_2016_WV = " %20.6f f117
* f118 = st_kbd_2026_WV; expected 39.57142857142857
quietly summarize value if role == "st26_WV"
scalar f118 = r(mean)
display "st_kbd_2026_WV = " %20.6f f118
* f119 = st_kbd_2016_WY; expected 204.28571428571428
quietly summarize value if role == "st16_WY"
scalar f119 = r(mean)
display "st_kbd_2016_WY = " %20.6f f119
* f120 = st_kbd_2026_WY; expected 291.85714285714283
quietly summarize value if role == "st26_WY"
scalar f120 = r(mean)
display "st_kbd_2026_WY = " %20.6f f120
