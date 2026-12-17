* Reprint the figures of question q314 of chain 920 from q314.csv (Stata; not run here).
* Which country gets the largest share of its electricity from the wind, and where does the US rank?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q314.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_AGO; expected 15596397.54
quietly summarize value if role == "all_AGO"
assert r(N) == 1
scalar f1 = r(mean)
display "all_AGO = " %20.6f f1
* f2 = wind_AGO; expected 0.0
quietly summarize value if role == "wind_AGO"
assert r(N) == 1
scalar f2 = r(mean)
display "wind_AGO = " %20.6f f2
* f3 = wind_share_AGO; expected 0.0
scalar f3 = f2/f1*100
display "wind_share_AGO = " %20.6f f3
* f4 = all_ARE; expected 169025496.942
quietly summarize value if role == "all_ARE"
assert r(N) == 1
scalar f4 = r(mean)
display "all_ARE = " %20.6f f4
* f5 = wind_ARE; expected 0.0
quietly summarize value if role == "wind_ARE"
assert r(N) == 1
scalar f5 = r(mean)
display "wind_ARE = " %20.6f f5
* f6 = wind_share_ARE; expected 0.0
scalar f6 = f5/f4*100
display "wind_share_ARE = " %20.6f f6
* f7 = all_ARG; expected 147465015.70000002
quietly summarize value if role == "all_ARG"
assert r(N) == 1
scalar f7 = r(mean)
display "all_ARG = " %20.6f f7
* f8 = wind_ARG; expected 16004868.8
quietly summarize value if role == "wind_ARG"
assert r(N) == 1
scalar f8 = r(mean)
display "wind_ARG = " %20.6f f8
* f9 = wind_share_ARG; expected 10.853332720324662
scalar f9 = f8/f7*100
display "wind_share_ARG = " %20.6f f9
* f10 = all_AUS; expected 270108907.5
quietly summarize value if role == "all_AUS"
assert r(N) == 1
scalar f10 = r(mean)
display "all_AUS = " %20.6f f10
* f11 = wind_AUS; expected 35923330.900000006
quietly summarize value if role == "wind_AUS"
assert r(N) == 1
scalar f11 = r(mean)
display "wind_AUS = " %20.6f f11
* f12 = wind_share_AUS; expected 13.29957283989237
scalar f12 = f11/f10*100
display "wind_share_AUS = " %20.6f f12
* f13 = all_AUT; expected 71525214.99700001
quietly summarize value if role == "all_AUT"
assert r(N) == 1
scalar f13 = r(mean)
display "all_AUT = " %20.6f f13
* f14 = wind_AUT; expected 8935326.8
quietly summarize value if role == "wind_AUT"
assert r(N) == 1
scalar f14 = r(mean)
display "wind_AUT = " %20.6f f14
* f15 = wind_share_AUT; expected 12.49255496872645
scalar f15 = f14/f13*100
display "wind_share_AUT = " %20.6f f15
* f16 = all_AZE; expected 27831769.802
quietly summarize value if role == "all_AZE"
assert r(N) == 1
scalar f16 = r(mean)
display "all_AZE = " %20.6f f16
* f17 = wind_AZE; expected 89865.765
quietly summarize value if role == "wind_AZE"
assert r(N) == 1
scalar f17 = r(mean)
display "wind_AZE = " %20.6f f17
* f18 = wind_share_AZE; expected 0.3228891502025222
scalar f18 = f17/f16*100
display "wind_share_AZE = " %20.6f f18
* f19 = all_BEL; expected 72375281.406
quietly summarize value if role == "all_BEL"
assert r(N) == 1
scalar f19 = r(mean)
display "all_BEL = " %20.6f f19
* f20 = wind_BEL; expected 13974499.4
quietly summarize value if role == "wind_BEL"
assert r(N) == 1
scalar f20 = r(mean)
display "wind_BEL = " %20.6f f20
* f21 = wind_share_BEL; expected 19.30838696378664
scalar f21 = f20/f19*100
display "wind_share_BEL = " %20.6f f21
* f22 = all_BGD; expected 101747961.78
quietly summarize value if role == "all_BGD"
assert r(N) == 1
scalar f22 = r(mean)
display "all_BGD = " %20.6f f22
* f23 = wind_BGD; expected 5000.0
quietly summarize value if role == "wind_BGD"
assert r(N) == 1
scalar f23 = r(mean)
display "wind_BGD = " %20.6f f23
* f24 = wind_share_BGD; expected 0.004914103351584602
scalar f24 = f23/f22*100
display "wind_share_BGD = " %20.6f f24
* f25 = all_BGR; expected 38634258.5
quietly summarize value if role == "all_BGR"
assert r(N) == 1
scalar f25 = r(mean)
display "all_BGR = " %20.6f f25
* f26 = wind_BGR; expected 1377084.0
quietly summarize value if role == "wind_BGR"
assert r(N) == 1
scalar f26 = r(mean)
display "wind_BGR = " %20.6f f26
* f27 = wind_share_BGR; expected 3.564411621876993
scalar f27 = f26/f25*100
display "wind_share_BGR = " %20.6f f27
* f28 = all_BHR; expected 37955757.225
quietly summarize value if role == "all_BHR"
assert r(N) == 1
scalar f28 = r(mean)
display "all_BHR = " %20.6f f28
* f29 = wind_BHR; expected 5000.0
quietly summarize value if role == "wind_BHR"
assert r(N) == 1
scalar f29 = r(mean)
display "wind_BHR = " %20.6f f29
* f30 = wind_share_BHR; expected 0.013173232114327815
scalar f30 = f29/f28*100
display "wind_share_BHR = " %20.6f f30
* f31 = all_BIH; expected 15716113.29
quietly summarize value if role == "all_BIH"
assert r(N) == 1
scalar f31 = r(mean)
display "all_BIH = " %20.6f f31
* f32 = wind_BIH; expected 428342.227
quietly summarize value if role == "wind_BIH"
assert r(N) == 1
scalar f32 = r(mean)
display "wind_BIH = " %20.6f f32
* f33 = wind_share_BIH; expected 2.725497195750999
scalar f33 = f32/f31*100
display "wind_share_BIH = " %20.6f f33
* f34 = all_BLR; expected 45832217.345
quietly summarize value if role == "all_BLR"
assert r(N) == 1
scalar f34 = r(mean)
display "all_BLR = " %20.6f f34
* f35 = wind_BLR; expected 203551.371
quietly summarize value if role == "wind_BLR"
assert r(N) == 1
scalar f35 = r(mean)
display "wind_BLR = " %20.6f f35
* f36 = wind_share_BLR; expected 0.44412289605753963
scalar f36 = f35/f34*100
display "wind_share_BLR = " %20.6f f36
* f37 = all_BOL; expected 13531980.861
quietly summarize value if role == "all_BOL"
assert r(N) == 1
scalar f37 = r(mean)
display "all_BOL = " %20.6f f37
* f38 = wind_BOL; expected 477479.547
quietly summarize value if role == "wind_BOL"
assert r(N) == 1
scalar f38 = r(mean)
display "wind_BOL = " %20.6f f38
* f39 = wind_share_BOL; expected 3.528526620785619
scalar f39 = f38/f37*100
display "wind_share_BOL = " %20.6f f39
* f40 = all_BRA; expected 737075470.0
quietly summarize value if role == "all_BRA"
assert r(N) == 1
scalar f40 = r(mean)
display "all_BRA = " %20.6f f40
* f41 = wind_BRA; expected 105612000.0
quietly summarize value if role == "wind_BRA"
assert r(N) == 1
scalar f41 = r(mean)
display "wind_BRA = " %20.6f f41
* f42 = wind_share_BRA; expected 14.328519167786169
scalar f42 = f41/f40*100
display "wind_share_BRA = " %20.6f f42
* f43 = all_BTN; expected 11001004.2
quietly summarize value if role == "all_BTN"
assert r(N) == 1
scalar f43 = r(mean)
display "all_BTN = " %20.6f f43
* f44 = wind_BTN; expected 1000.0
quietly summarize value if role == "wind_BTN"
assert r(N) == 1
scalar f44 = r(mean)
display "wind_BTN = " %20.6f f44
* f45 = wind_share_BTN; expected 0.009090079249310714
scalar f45 = f44/f43*100
display "wind_share_BTN = " %20.6f f45
* f46 = all_CAN; expected 611344773.1999999
quietly summarize value if role == "all_CAN"
assert r(N) == 1
scalar f46 = r(mean)
display "all_CAN = " %20.6f f46
* f47 = wind_CAN; expected 46361129.400000006
quietly summarize value if role == "wind_CAN"
assert r(N) == 1
scalar f47 = r(mean)
display "wind_CAN = " %20.6f f47
* f48 = wind_share_CAN; expected 7.5834670438628375
scalar f48 = f47/f46*100
display "wind_share_CAN = " %20.6f f48
* f49 = all_CHE; expected 75065891.937
quietly summarize value if role == "all_CHE"
assert r(N) == 1
scalar f49 = r(mean)
display "all_CHE = " %20.6f f49
* f50 = wind_CHE; expected 170651.2
quietly summarize value if role == "wind_CHE"
assert r(N) == 1
scalar f50 = r(mean)
display "wind_CHE = " %20.6f f50
* f51 = wind_share_CHE; expected 0.2273352059057943
scalar f51 = f50/f49*100
display "wind_share_CHE = " %20.6f f51
* f52 = all_CHL; expected 88612096.30000001
quietly summarize value if role == "all_CHL"
assert r(N) == 1
scalar f52 = r(mean)
display "all_CHL = " %20.6f f52
* f53 = wind_CHL; expected 10427386.4
quietly summarize value if role == "wind_CHL"
assert r(N) == 1
scalar f53 = r(mean)
display "wind_CHL = " %20.6f f53
* f54 = wind_share_CHL; expected 11.767452566179724
scalar f54 = f53/f52*100
display "wind_share_CHL = " %20.6f f54
* f55 = all_CHN; expected 10161504461.0
quietly summarize value if role == "all_CHN"
assert r(N) == 1
scalar f55 = r(mean)
display "all_CHN = " %20.6f f55
* f56 = wind_CHN; expected 997040000.0
quietly summarize value if role == "wind_CHN"
assert r(N) == 1
scalar f56 = r(mean)
display "wind_CHN = " %20.6f f56
* f57 = wind_share_CHN; expected 9.811932906457441
scalar f57 = f56/f55*100
display "wind_share_CHN = " %20.6f f57
* f58 = all_CIV; expected 10792530.118
quietly summarize value if role == "all_CIV"
assert r(N) == 1
scalar f58 = r(mean)
display "all_CIV = " %20.6f f58
* f59 = wind_CIV; expected 0.0
quietly summarize value if role == "wind_CIV"
assert r(N) == 1
scalar f59 = r(mean)
display "wind_CIV = " %20.6f f59
* f60 = wind_share_CIV; expected 0.0
scalar f60 = f59/f58*100
display "wind_share_CIV = " %20.6f f60
* f61 = all_COD; expected 15921015.659
quietly summarize value if role == "all_COD"
assert r(N) == 1
scalar f61 = r(mean)
display "all_COD = " %20.6f f61
* f62 = wind_COD; expected 0.0
quietly summarize value if role == "wind_COD"
assert r(N) == 1
scalar f62 = r(mean)
display "wind_COD = " %20.6f f62
* f63 = wind_share_COD; expected 0.0
scalar f63 = f62/f61*100
display "wind_share_COD = " %20.6f f63
* f64 = all_COL; expected 115252860.6
quietly summarize value if role == "all_COL"
assert r(N) == 1
scalar f64 = r(mean)
display "all_COL = " %20.6f f64
* f65 = wind_COL; expected 897336.8
quietly summarize value if role == "wind_COL"
assert r(N) == 1
scalar f65 = r(mean)
display "wind_COL = " %20.6f f65
* f66 = wind_share_COL; expected 0.7785809352830936
scalar f66 = f65/f64*100
display "wind_share_COL = " %20.6f f66
* f67 = all_CRI; expected 11006468.0
quietly summarize value if role == "all_CRI"
assert r(N) == 1
scalar f67 = r(mean)
display "all_CRI = " %20.6f f67
* f68 = wind_CRI; expected 1243893.5
quietly summarize value if role == "wind_CRI"
assert r(N) == 1
scalar f68 = r(mean)
display "wind_CRI = " %20.6f f68
* f69 = wind_share_CRI; expected 11.301477458527113
scalar f69 = f68/f67*100
display "wind_share_CRI = " %20.6f f69
* f70 = all_CUB; expected 19438105.024
quietly summarize value if role == "all_CUB"
assert r(N) == 1
scalar f70 = r(mean)
display "all_CUB = " %20.6f f70
* f71 = wind_CUB; expected 69294.084
quietly summarize value if role == "wind_CUB"
assert r(N) == 1
scalar f71 = r(mean)
display "wind_CUB = " %20.6f f71
* f72 = wind_share_CUB; expected 0.3564857989729112
scalar f72 = f71/f70*100
display "wind_share_CUB = " %20.6f f72
* f73 = all_CZE; expected 73663514.715
quietly summarize value if role == "all_CZE"
assert r(N) == 1
scalar f73 = r(mean)
display "all_CZE = " %20.6f f73
* f74 = wind_CZE; expected 696378.3
quietly summarize value if role == "wind_CZE"
assert r(N) == 1
scalar f74 = r(mean)
display "wind_CZE = " %20.6f f74
* f75 = wind_share_CZE; expected 0.9453503579000384
scalar f75 = f74/f73*100
display "wind_share_CZE = " %20.6f f75
* f76 = all_DEU; expected 490176993.982
quietly summarize value if role == "all_DEU"
assert r(N) == 1
scalar f76 = r(mean)
display "all_DEU = " %20.6f f76
* f77 = wind_DEU; expected 134301207.29999998
quietly summarize value if role == "wind_DEU"
assert r(N) == 1
scalar f77 = r(mean)
display "wind_DEU = " %20.6f f77
* f78 = wind_share_DEU; expected 27.39851297568888
scalar f78 = f77/f76*100
display "wind_share_DEU = " %20.6f f78
* f79 = all_DNK; expected 34521455.42600001
quietly summarize value if role == "all_DNK"
assert r(N) == 1
scalar f79 = r(mean)
display "all_DNK = " %20.6f f79
* f80 = wind_DNK; expected 20553250.9
quietly summarize value if role == "wind_DNK"
assert r(N) == 1
scalar f80 = r(mean)
display "wind_DNK = " %20.6f f80
* f81 = wind_share_DNK; expected 59.53761406166037
scalar f81 = f80/f79*100
display "wind_share_DNK = " %20.6f f81
* f82 = all_DOM; expected 24031367.509
quietly summarize value if role == "all_DOM"
assert r(N) == 1
scalar f82 = r(mean)
display "all_DOM = " %20.6f f82
* f83 = wind_DOM; expected 1299264.073
quietly summarize value if role == "wind_DOM"
assert r(N) == 1
scalar f83 = r(mean)
display "wind_DOM = " %20.6f f83
* f84 = wind_share_DOM; expected 5.406534074739659
scalar f84 = f83/f82*100
display "wind_share_DOM = " %20.6f f84
* f85 = all_DZA; expected 96367779.633
quietly summarize value if role == "all_DZA"
assert r(N) == 1
scalar f85 = r(mean)
display "all_DZA = " %20.6f f85
* f86 = wind_DZA; expected 24000.0
quietly summarize value if role == "wind_DZA"
assert r(N) == 1
scalar f86 = r(mean)
display "wind_DZA = " %20.6f f86
* f87 = wind_share_DZA; expected 0.024904589574855664
scalar f87 = f86/f85*100
display "wind_share_DZA = " %20.6f f87
* f88 = all_ECU; expected 32658981.64
quietly summarize value if role == "all_ECU"
assert r(N) == 1
scalar f88 = r(mean)
display "all_ECU = " %20.6f f88
* f89 = wind_ECU; expected 225836.998
quietly summarize value if role == "wind_ECU"
assert r(N) == 1
scalar f89 = r(mean)
display "wind_ECU = " %20.6f f89
* f90 = wind_share_ECU; expected 0.6915004285479612
scalar f90 = f89/f88*100
display "wind_share_ECU = " %20.6f f90
* f91 = all_EGY; expected 218504167.127
quietly summarize value if role == "all_EGY"
assert r(N) == 1
scalar f91 = r(mean)
display "all_EGY = " %20.6f f91
* f92 = wind_EGY; expected 6319836.994
quietly summarize value if role == "wind_EGY"
assert r(N) == 1
scalar f92 = r(mean)
display "wind_EGY = " %20.6f f92
* f93 = wind_share_EGY; expected 2.892318749384196
scalar f93 = f92/f91*100
display "wind_share_EGY = " %20.6f f93
* f94 = all_ESP; expected 267179633.09
quietly summarize value if role == "all_ESP"
assert r(N) == 1
scalar f94 = r(mean)
display "all_ESP = " %20.6f f94
* f95 = wind_ESP; expected 61019976.3
quietly summarize value if role == "wind_ESP"
assert r(N) == 1
scalar f95 = r(mean)
display "wind_ESP = " %20.6f f95
* f96 = wind_share_ESP; expected 22.838558311608015
scalar f96 = f95/f94*100
display "wind_share_ESP = " %20.6f f96
* f97 = all_ETH; expected 16644076.497
quietly summarize value if role == "all_ETH"
assert r(N) == 1
scalar f97 = r(mean)
display "all_ETH = " %20.6f f97
* f98 = wind_ETH; expected 561000.0
quietly summarize value if role == "wind_ETH"
assert r(N) == 1
scalar f98 = r(mean)
display "wind_ETH = " %20.6f f98
* f99 = wind_share_ETH; expected 3.3705685028611656
scalar f99 = f98/f97*100
display "wind_share_ETH = " %20.6f f99
* f100 = all_FIN; expected 79278308.28
quietly summarize value if role == "all_FIN"
assert r(N) == 1
scalar f100 = r(mean)
display "all_FIN = " %20.6f f100
* f101 = wind_FIN; expected 19851131.6
quietly summarize value if role == "wind_FIN"
assert r(N) == 1
scalar f101 = r(mean)
display "wind_FIN = " %20.6f f101
* f102 = wind_share_FIN; expected 25.039802224195494
scalar f102 = f101/f100*100
display "wind_share_FIN = " %20.6f f102
* f103 = all_FRA; expected 537226520.875
quietly summarize value if role == "all_FRA"
assert r(N) == 1
scalar f103 = r(mean)
display "all_FRA = " %20.6f f103
* f104 = wind_FRA; expected 46181916.5
quietly summarize value if role == "wind_FRA"
assert r(N) == 1
scalar f104 = r(mean)
display "wind_FRA = " %20.6f f104
* f105 = wind_share_FRA; expected 8.596358278214163
scalar f105 = f104/f103*100
display "wind_share_FRA = " %20.6f f105
* f106 = all_GBR; expected 267980273.578
quietly summarize value if role == "all_GBR"
assert r(N) == 1
scalar f106 = r(mean)
display "all_GBR = " %20.6f f106
* f107 = wind_GBR; expected 82855029.7
quietly summarize value if role == "wind_GBR"
assert r(N) == 1
scalar f107 = r(mean)
display "wind_GBR = " %20.6f f107
* f108 = wind_share_GBR; expected 30.918331634542383
scalar f108 = f107/f106*100
display "wind_share_GBR = " %20.6f f108
* f109 = all_GEO; expected 13934416.864
quietly summarize value if role == "all_GEO"
assert r(N) == 1
scalar f109 = r(mean)
display "all_GEO = " %20.6f f109
* f110 = wind_GEO; expected 88000.0
quietly summarize value if role == "wind_GEO"
assert r(N) == 1
scalar f110 = r(mean)
display "wind_GEO = " %20.6f f110
* f111 = wind_share_GEO; expected 0.6315298362240815
scalar f111 = f110/f109*100
display "wind_share_GEO = " %20.6f f111
* f112 = all_GHA; expected 24270974.318
quietly summarize value if role == "all_GHA"
assert r(N) == 1
scalar f112 = r(mean)
display "all_GHA = " %20.6f f112
* f113 = wind_GHA; expected 0.0
quietly summarize value if role == "wind_GHA"
assert r(N) == 1
scalar f113 = r(mean)
display "wind_GHA = " %20.6f f113
* f114 = wind_share_GHA; expected 0.0
scalar f114 = f113/f112*100
display "wind_share_GHA = " %20.6f f114
* f115 = all_GRC; expected 53528868.755
quietly summarize value if role == "all_GRC"
assert r(N) == 1
scalar f115 = r(mean)
display "all_GRC = " %20.6f f115
* f116 = wind_GRC; expected 11939143.1
quietly summarize value if role == "wind_GRC"
assert r(N) == 1
scalar f116 = r(mean)
display "wind_GRC = " %20.6f f116
* f117 = wind_share_GRC; expected 22.304119959353322
scalar f117 = f116/f115*100
display "wind_share_GRC = " %20.6f f117
* f118 = all_GTM; expected 15789612.296
quietly summarize value if role == "all_GTM"
assert r(N) == 1
scalar f118 = r(mean)
display "all_GTM = " %20.6f f118
* f119 = wind_GTM; expected 372455.701
quietly summarize value if role == "wind_GTM"
assert r(N) == 1
scalar f119 = r(mean)
display "wind_GTM = " %20.6f f119
* f120 = wind_share_GTM; expected 2.3588653984515795
scalar f120 = f119/f118*100
display "wind_share_GTM = " %20.6f f120
* f121 = all_HKG; expected 37435240.787
quietly summarize value if role == "all_HKG"
assert r(N) == 1
scalar f121 = r(mean)
display "all_HKG = " %20.6f f121
* f122 = wind_HKG; expected 1128.363
quietly summarize value if role == "wind_HKG"
assert r(N) == 1
scalar f122 = r(mean)
display "wind_HKG = " %20.6f f122
* f123 = wind_share_HKG; expected 0.003014173212936412
scalar f123 = f122/f121*100
display "wind_share_HKG = " %20.6f f123
* f124 = all_HND; expected 12479897.6
quietly summarize value if role == "all_HND"
assert r(N) == 1
scalar f124 = r(mean)
display "all_HND = " %20.6f f124
* f125 = wind_HND; expected 745994.1220000001
quietly summarize value if role == "wind_HND"
assert r(N) == 1
scalar f125 = r(mean)
display "wind_HND = " %20.6f f125
* f126 = wind_share_HND; expected 5.977566049900923
scalar f126 = f125/f124*100
display "wind_share_HND = " %20.6f f126
* f127 = all_HRV; expected 14696206.771
quietly summarize value if role == "all_HRV"
assert r(N) == 1
scalar f127 = r(mean)
display "all_HRV = " %20.6f f127
* f128 = wind_HRV; expected 2423072.1
quietly summarize value if role == "wind_HRV"
assert r(N) == 1
scalar f128 = r(mean)
display "wind_HRV = " %20.6f f128
* f129 = wind_share_HRV; expected 16.487738215424706
scalar f129 = f128/f127*100
display "wind_share_HRV = " %20.6f f129
* f130 = all_HUN; expected 36982486.619
quietly summarize value if role == "all_HUN"
assert r(N) == 1
scalar f130 = r(mean)
display "all_HUN = " %20.6f f130
* f131 = wind_HUN; expected 641435.3
quietly summarize value if role == "wind_HUN"
assert r(N) == 1
scalar f131 = r(mean)
display "wind_HUN = " %20.6f f131
* f132 = wind_share_HUN; expected 1.7344298846320902
scalar f132 = f131/f130*100
display "wind_share_HUN = " %20.6f f132
* f133 = all_IDN; expected 404857680.0
quietly summarize value if role == "all_IDN"
assert r(N) == 1
scalar f133 = r(mean)
display "all_IDN = " %20.6f f133
* f134 = wind_IDN; expected 467000.0
quietly summarize value if role == "wind_IDN"
assert r(N) == 1
scalar f134 = r(mean)
display "wind_IDN = " %20.6f f134
* f135 = wind_share_IDN; expected 0.11534917653037975
scalar f135 = f134/f133*100
display "wind_share_IDN = " %20.6f f135
* f136 = all_IND; expected 2051784852.148
quietly summarize value if role == "all_IND"
assert r(N) == 1
scalar f136 = r(mean)
display "all_IND = " %20.6f f136
* f137 = wind_IND; expected 90733495.5
quietly summarize value if role == "wind_IND"
assert r(N) == 1
scalar f137 = r(mean)
display "wind_IND = " %20.6f f137
* f138 = wind_share_IND; expected 4.4221739625873395
scalar f138 = f137/f136*100
display "wind_share_IND = " %20.6f f138
* f139 = all_IRL; expected 30580468.337
quietly summarize value if role == "all_IRL"
assert r(N) == 1
scalar f139 = r(mean)
display "all_IRL = " %20.6f f139
* f140 = wind_IRL; expected 11351128.0
quietly summarize value if role == "wind_IRL"
assert r(N) == 1
scalar f140 = r(mean)
display "wind_IRL = " %20.6f f140
* f141 = wind_share_IRL; expected 37.118882140421675
scalar f141 = f140/f139*100
display "wind_share_IRL = " %20.6f f141
* f142 = all_IRN; expected 388865792.837
quietly summarize value if role == "all_IRN"
assert r(N) == 1
scalar f142 = r(mean)
display "all_IRN = " %20.6f f142
* f143 = wind_IRN; expected 896246.833
quietly summarize value if role == "wind_IRN"
assert r(N) == 1
scalar f143 = r(mean)
display "wind_IRN = " %20.6f f143
* f144 = wind_share_IRN; expected 0.23047715934625232
scalar f144 = f143/f142*100
display "wind_share_IRN = " %20.6f f144
* f145 = all_IRQ; expected 149730308.153
quietly summarize value if role == "all_IRQ"
assert r(N) == 1
scalar f145 = r(mean)
display "all_IRQ = " %20.6f f145
* f146 = wind_IRQ; expected 0.0
quietly summarize value if role == "wind_IRQ"
assert r(N) == 1
scalar f146 = r(mean)
display "wind_IRQ = " %20.6f f146
* f147 = wind_share_IRQ; expected 0.0
scalar f147 = f146/f145*100
display "wind_share_IRQ = " %20.6f f147
* f148 = all_ISL; expected 19056900.711
quietly summarize value if role == "all_ISL"
assert r(N) == 1
scalar f148 = r(mean)
display "all_ISL = " %20.6f f148
* f149 = wind_ISL; expected 12734.0
quietly summarize value if role == "wind_ISL"
assert r(N) == 1
scalar f149 = r(mean)
display "wind_ISL = " %20.6f f149
* f150 = wind_share_ISL; expected 0.0668209390032121
scalar f150 = f149/f148*100
display "wind_share_ISL = " %20.6f f150
* f151 = all_ISR; expected 76736321.14999999
quietly summarize value if role == "all_ISR"
assert r(N) == 1
scalar f151 = r(mean)
display "all_ISR = " %20.6f f151
* f152 = wind_ISR; expected 0.0
quietly summarize value if role == "wind_ISR"
assert r(N) == 1
scalar f152 = r(mean)
display "wind_ISR = " %20.6f f152
* f153 = wind_share_ISR; expected 0.0
scalar f153 = f152/f151*100
display "wind_share_ISR = " %20.6f f153
* f154 = all_ITA; expected 258845218.07
quietly summarize value if role == "all_ITA"
assert r(N) == 1
scalar f154 = r(mean)
display "all_ITA = " %20.6f f154
* f155 = wind_ITA; expected 22009792.6
quietly summarize value if role == "wind_ITA"
assert r(N) == 1
scalar f155 = r(mean)
display "wind_ITA = " %20.6f f155
* f156 = wind_share_ITA; expected 8.503070971953537
scalar f156 = f155/f154*100
display "wind_share_ITA = " %20.6f f156
* f157 = all_JOR; expected 23674570.62
quietly summarize value if role == "all_JOR"
assert r(N) == 1
scalar f157 = r(mean)
display "all_JOR = " %20.6f f157
* f158 = wind_JOR; expected 1748000.0
quietly summarize value if role == "wind_JOR"
assert r(N) == 1
scalar f158 = r(mean)
display "wind_JOR = " %20.6f f158
* f159 = wind_share_JOR; expected 7.383449643320289
scalar f159 = f158/f157*100
display "wind_share_JOR = " %20.6f f159
* f160 = all_JPN; expected 907014828.843
quietly summarize value if role == "all_JPN"
assert r(N) == 1
scalar f160 = r(mean)
display "all_JPN = " %20.6f f160
* f161 = wind_JPN; expected 11166180.3
quietly summarize value if role == "wind_JPN"
assert r(N) == 1
scalar f161 = r(mean)
display "wind_JPN = " %20.6f f161
* f162 = wind_share_JPN; expected 1.231091261676915
scalar f162 = f161/f160*100
display "wind_share_JPN = " %20.6f f162
* f163 = all_KAZ; expected 122785776.24
quietly summarize value if role == "all_KAZ"
assert r(N) == 1
scalar f163 = r(mean)
display "all_KAZ = " %20.6f f163
* f164 = wind_KAZ; expected 2652664.149
quietly summarize value if role == "wind_KAZ"
assert r(N) == 1
scalar f164 = r(mean)
display "wind_KAZ = " %20.6f f164
* f165 = wind_share_KAZ; expected 2.160400194738387
scalar f165 = f164/f163*100
display "wind_share_KAZ = " %20.6f f165
* f166 = all_KEN; expected 13262825.786
quietly summarize value if role == "all_KEN"
assert r(N) == 1
scalar f166 = r(mean)
display "all_KEN = " %20.6f f166
* f167 = wind_KEN; expected 2174101.882
quietly summarize value if role == "wind_KEN"
assert r(N) == 1
scalar f167 = r(mean)
display "wind_KEN = " %20.6f f167
* f168 = wind_share_KEN; expected 16.392448465205227
scalar f168 = f167/f166*100
display "wind_share_KEN = " %20.6f f168
* f169 = all_KGZ; expected 15770400.0
quietly summarize value if role == "all_KGZ"
assert r(N) == 1
scalar f169 = r(mean)
display "all_KGZ = " %20.6f f169
* f170 = wind_KGZ; expected 0.0
quietly summarize value if role == "wind_KGZ"
assert r(N) == 1
scalar f170 = r(mean)
display "wind_KGZ = " %20.6f f170
* f171 = wind_share_KGZ; expected 0.0
scalar f171 = f170/f169*100
display "wind_share_KGZ = " %20.6f f171
* f172 = all_KHM; expected 18095402.943
quietly summarize value if role == "all_KHM"
assert r(N) == 1
scalar f172 = r(mean)
display "all_KHM = " %20.6f f172
* f173 = wind_KHM; expected 300.0
quietly summarize value if role == "wind_KHM"
assert r(N) == 1
scalar f173 = r(mean)
display "wind_KHM = " %20.6f f173
* f174 = wind_share_KHM; expected 0.0016578796335455551
scalar f174 = f173/f172*100
display "wind_share_KHM = " %20.6f f174
* f175 = all_KOR; expected 577806857.287
quietly summarize value if role == "all_KOR"
assert r(N) == 1
scalar f175 = r(mean)
display "all_KOR = " %20.6f f175
* f176 = wind_KOR; expected 3324216.2
quietly summarize value if role == "wind_KOR"
assert r(N) == 1
scalar f176 = r(mean)
display "wind_KOR = " %20.6f f176
* f177 = wind_share_KOR; expected 0.57531615592247
scalar f177 = f176/f175*100
display "wind_share_KOR = " %20.6f f177
* f178 = all_KWT; expected 92494598.789
quietly summarize value if role == "all_KWT"
assert r(N) == 1
scalar f178 = r(mean)
display "all_KWT = " %20.6f f178
* f179 = wind_KWT; expected 1864443.944
quietly summarize value if role == "wind_KWT"
assert r(N) == 1
scalar f179 = r(mean)
display "wind_KWT = " %20.6f f179
* f180 = wind_share_KWT; expected 2.015732776195068
scalar f180 = f179/f178*100
display "wind_share_KWT = " %20.6f f180
* f181 = all_LAO; expected 52306104.407
quietly summarize value if role == "all_LAO"
assert r(N) == 1
scalar f181 = r(mean)
display "all_LAO = " %20.6f f181
* f182 = wind_LAO; expected 0.0
quietly summarize value if role == "wind_LAO"
assert r(N) == 1
scalar f182 = r(mean)
display "wind_LAO = " %20.6f f182
* f183 = wind_share_LAO; expected 0.0
scalar f183 = f182/f181*100
display "wind_share_LAO = " %20.6f f183
* f184 = all_LBY; expected 34596422.562
quietly summarize value if role == "all_LBY"
assert r(N) == 1
scalar f184 = r(mean)
display "all_LBY = " %20.6f f184
* f185 = wind_LBY; expected 0.0
quietly summarize value if role == "wind_LBY"
assert r(N) == 1
scalar f185 = r(mean)
display "wind_LBY = " %20.6f f185
* f186 = wind_share_LBY; expected 0.0
scalar f186 = f185/f184*100
display "wind_share_LBY = " %20.6f f186
* f187 = all_LKA; expected 16621418.261999998
quietly summarize value if role == "all_LKA"
assert r(N) == 1
scalar f187 = r(mean)
display "all_LKA = " %20.6f f187
* f188 = wind_LKA; expected 866176.0480000001
quietly summarize value if role == "wind_LKA"
assert r(N) == 1
scalar f188 = r(mean)
display "wind_LKA = " %20.6f f188
* f189 = wind_share_LKA; expected 5.21120420860991
scalar f189 = f188/f187*100
display "wind_share_LKA = " %20.6f f189
* f190 = all_MAR; expected 42296223.148
quietly summarize value if role == "all_MAR"
assert r(N) == 1
scalar f190 = r(mean)
display "all_MAR = " %20.6f f190
* f191 = wind_MAR; expected 7087485.517
quietly summarize value if role == "wind_MAR"
assert r(N) == 1
scalar f191 = r(mean)
display "wind_MAR = " %20.6f f191
* f192 = wind_share_MAR; expected 16.756781077591643
scalar f192 = f191/f190*100
display "wind_share_MAR = " %20.6f f192
* f193 = all_MEX; expected 386833963.495
quietly summarize value if role == "all_MEX"
assert r(N) == 1
scalar f193 = r(mean)
display "all_MEX = " %20.6f f193
* f194 = wind_MEX; expected 19659217.1
quietly summarize value if role == "wind_MEX"
assert r(N) == 1
scalar f194 = r(mean)
display "wind_MEX = " %20.6f f194
* f195 = wind_share_MEX; expected 5.082081449721026
scalar f195 = f194/f193*100
display "wind_share_MEX = " %20.6f f195
* f196 = all_MMR; expected 21710258.605
quietly summarize value if role == "all_MMR"
assert r(N) == 1
scalar f196 = r(mean)
display "all_MMR = " %20.6f f196
* f197 = wind_MMR; expected 0.0
quietly summarize value if role == "wind_MMR"
assert r(N) == 1
scalar f197 = r(mean)
display "wind_MMR = " %20.6f f197
* f198 = wind_share_MMR; expected 0.0
scalar f198 = f197/f196*100
display "wind_share_MMR = " %20.6f f198
* f199 = all_MOZ; expected 19790239.694
quietly summarize value if role == "all_MOZ"
assert r(N) == 1
scalar f199 = r(mean)
display "all_MOZ = " %20.6f f199
* f200 = wind_MOZ; expected 0.0
quietly summarize value if role == "wind_MOZ"
assert r(N) == 1
scalar f200 = r(mean)
display "wind_MOZ = " %20.6f f200
* f201 = wind_share_MOZ; expected 0.0
scalar f201 = f200/f199*100
display "wind_share_MOZ = " %20.6f f201
* f202 = all_MYS; expected 195318087.783
quietly summarize value if role == "all_MYS"
assert r(N) == 1
scalar f202 = r(mean)
display "all_MYS = " %20.6f f202
* f203 = wind_MYS; expected 0.0
quietly summarize value if role == "wind_MYS"
assert r(N) == 1
scalar f203 = r(mean)
display "wind_MYS = " %20.6f f203
* f204 = wind_share_MYS; expected 0.0
scalar f204 = f203/f202*100
display "wind_share_MYS = " %20.6f f204
* f205 = all_NGA; expected 37554635.395
quietly summarize value if role == "all_NGA"
assert r(N) == 1
scalar f205 = r(mean)
display "all_NGA = " %20.6f f205
* f206 = wind_NGA; expected 0.0
quietly summarize value if role == "wind_NGA"
assert r(N) == 1
scalar f206 = r(mean)
display "wind_NGA = " %20.6f f206
* f207 = wind_share_NGA; expected 0.0
scalar f207 = f206/f205*100
display "wind_share_NGA = " %20.6f f207
* f208 = all_NLD; expected 119545590.576
quietly summarize value if role == "all_NLD"
assert r(N) == 1
scalar f208 = r(mean)
display "all_NLD = " %20.6f f208
* f209 = wind_NLD; expected 33022945.9
quietly summarize value if role == "wind_NLD"
assert r(N) == 1
scalar f209 = r(mean)
display "wind_NLD = " %20.6f f209
* f210 = wind_share_NLD; expected 27.623725593631132
scalar f210 = f209/f208*100
display "wind_share_NLD = " %20.6f f210
* f211 = all_NOR; expected 155018590.438
quietly summarize value if role == "all_NOR"
assert r(N) == 1
scalar f211 = r(mean)
display "all_NOR = " %20.6f f211
* f212 = wind_NOR; expected 14533284.8
quietly summarize value if role == "wind_NOR"
assert r(N) == 1
scalar f212 = r(mean)
display "wind_NOR = " %20.6f f212
* f213 = wind_share_NOR; expected 9.375188329952348
scalar f213 = f212/f211*100
display "wind_share_NOR = " %20.6f f213
* f214 = all_NPL; expected 11124510.898
quietly summarize value if role == "all_NPL"
assert r(N) == 1
scalar f214 = r(mean)
display "all_NPL = " %20.6f f214
* f215 = wind_NPL; expected 7000.0
quietly summarize value if role == "wind_NPL"
assert r(N) == 1
scalar f215 = r(mean)
display "wind_NPL = " %20.6f f215
* f216 = wind_share_NPL; expected 0.06292411472452675
scalar f216 = f215/f214*100
display "wind_share_NPL = " %20.6f f216
* f217 = all_NZL; expected 43995170.7
quietly summarize value if role == "all_NZL"
assert r(N) == 1
scalar f217 = r(mean)
display "all_NZL = " %20.6f f217
* f218 = wind_NZL; expected 4306214.8
quietly summarize value if role == "wind_NZL"
assert r(N) == 1
scalar f218 = r(mean)
display "wind_NZL = " %20.6f f218
* f219 = wind_share_NZL; expected 9.787926109808229
scalar f219 = f218/f217*100
display "wind_share_NZL = " %20.6f f219
* f220 = all_OMN; expected 46472271.412
quietly summarize value if role == "all_OMN"
assert r(N) == 1
scalar f220 = r(mean)
display "all_OMN = " %20.6f f220
* f221 = wind_OMN; expected 115000.0
quietly summarize value if role == "wind_OMN"
assert r(N) == 1
scalar f221 = r(mean)
display "wind_OMN = " %20.6f f221
* f222 = wind_share_OMN; expected 0.24745939138732276
scalar f222 = f221/f220*100
display "wind_share_OMN = " %20.6f f222
* f223 = all_PAK; expected 151856842.66300002
quietly summarize value if role == "all_PAK"
assert r(N) == 1
scalar f223 = r(mean)
display "all_PAK = " %20.6f f223
* f224 = wind_PAK; expected 6859031.584
quietly summarize value if role == "wind_PAK"
assert r(N) == 1
scalar f224 = r(mean)
display "wind_PAK = " %20.6f f224
* f225 = wind_share_PAK; expected 4.516774788490453
scalar f225 = f224/f223*100
display "wind_share_PAK = " %20.6f f225
* f226 = all_PAN; expected 13434942.861
quietly summarize value if role == "all_PAN"
assert r(N) == 1
scalar f226 = r(mean)
display "all_PAN = " %20.6f f226
* f227 = wind_PAN; expected 960372.694
quietly summarize value if role == "wind_PAN"
assert r(N) == 1
scalar f227 = r(mean)
display "wind_PAN = " %20.6f f227
* f228 = wind_share_PAN; expected 7.148319899356213
scalar f228 = f227/f226*100
display "wind_share_PAN = " %20.6f f228
* f229 = all_PER; expected 59302934.65
quietly summarize value if role == "all_PER"
assert r(N) == 1
scalar f229 = r(mean)
display "all_PER = " %20.6f f229
* f230 = wind_PER; expected 2091815.157
quietly summarize value if role == "wind_PER"
assert r(N) == 1
scalar f230 = r(mean)
display "wind_PER = " %20.6f f230
* f231 = wind_share_PER; expected 3.527338350699985
scalar f231 = f230/f229*100
display "wind_share_PER = " %20.6f f231
* f232 = all_PHL; expected 124157829.179
quietly summarize value if role == "all_PHL"
assert r(N) == 1
scalar f232 = r(mean)
display "all_PHL = " %20.6f f232
* f233 = wind_PHL; expected 1500000.0
quietly summarize value if role == "wind_PHL"
assert r(N) == 1
scalar f233 = r(mean)
display "wind_PHL = " %20.6f f233
* f234 = wind_share_PHL; expected 1.2081396798887567
scalar f234 = f233/f232*100
display "wind_share_PHL = " %20.6f f234
* f235 = all_POL; expected 167396710.77
quietly summarize value if role == "all_POL"
assert r(N) == 1
scalar f235 = r(mean)
display "all_POL = " %20.6f f235
* f236 = wind_POL; expected 25287770.3
quietly summarize value if role == "wind_POL"
assert r(N) == 1
scalar f236 = r(mean)
display "wind_POL = " %20.6f f236
* f237 = wind_share_POL; expected 15.10649174866102
scalar f237 = f236/f235*100
display "wind_share_POL = " %20.6f f237
* f238 = all_PRI; expected 19999897.489
quietly summarize value if role == "all_PRI"
assert r(N) == 1
scalar f238 = r(mean)
display "all_PRI = " %20.6f f238
* f239 = wind_PRI; expected 176050.282
quietly summarize value if role == "wind_PRI"
assert r(N) == 1
scalar f239 = r(mean)
display "wind_PRI = " %20.6f f239
* f240 = wind_share_PRI; expected 0.88025592179574
scalar f240 = f239/f238*100
display "wind_share_PRI = " %20.6f f240
* f241 = all_PRK; expected 27098343.756
quietly summarize value if role == "all_PRK"
assert r(N) == 1
scalar f241 = r(mean)
display "all_PRK = " %20.6f f241
* f242 = wind_PRK; expected 400.0
quietly summarize value if role == "wind_PRK"
assert r(N) == 1
scalar f242 = r(mean)
display "wind_PRK = " %20.6f f242
* f243 = wind_share_PRK; expected 0.0014761049738009676
scalar f243 = f242/f241*100
display "wind_share_PRK = " %20.6f f243
* f244 = all_PRT; expected 45782130.02
quietly summarize value if role == "all_PRT"
assert r(N) == 1
scalar f244 = r(mean)
display "all_PRT = " %20.6f f244
* f245 = wind_PRT; expected 14304914.6
quietly summarize value if role == "wind_PRT"
assert r(N) == 1
scalar f245 = r(mean)
display "wind_PRT = " %20.6f f245
* f246 = wind_share_PRT; expected 31.245629230773826
scalar f246 = f245/f244*100
display "wind_share_PRT = " %20.6f f246
* f247 = all_PRY; expected 53244240.562
quietly summarize value if role == "all_PRY"
assert r(N) == 1
scalar f247 = r(mean)
display "all_PRY = " %20.6f f247
* f248 = wind_PRY; expected 0.0
quietly summarize value if role == "wind_PRY"
assert r(N) == 1
scalar f248 = r(mean)
display "wind_PRY = " %20.6f f248
* f249 = wind_share_PRY; expected 0.0
scalar f249 = f248/f247*100
display "wind_share_PRY = " %20.6f f249
* f250 = all_QAT; expected 56680537.906
quietly summarize value if role == "all_QAT"
assert r(N) == 1
scalar f250 = r(mean)
display "all_QAT = " %20.6f f250
* f251 = wind_QAT; expected 0.0
quietly summarize value if role == "wind_QAT"
assert r(N) == 1
scalar f251 = r(mean)
display "wind_QAT = " %20.6f f251
* f252 = wind_share_QAT; expected 0.0
scalar f252 = f251/f250*100
display "wind_share_QAT = " %20.6f f252
* f253 = all_ROU; expected 49240916.9
quietly summarize value if role == "all_ROU"
assert r(N) == 1
scalar f253 = r(mean)
display "all_ROU = " %20.6f f253
* f254 = wind_ROU; expected 6318242.1
quietly summarize value if role == "wind_ROU"
assert r(N) == 1
scalar f254 = r(mean)
display "wind_ROU = " %20.6f f254
* f255 = wind_share_ROU; expected 12.831284423137944
scalar f255 = f254/f253*100
display "wind_share_ROU = " %20.6f f255
* f256 = all_RUS; expected 1160215843.225
quietly summarize value if role == "all_RUS"
assert r(N) == 1
scalar f256 = r(mean)
display "all_RUS = " %20.6f f256
* f257 = wind_RUS; expected 8278720.921999999
quietly summarize value if role == "wind_RUS"
assert r(N) == 1
scalar f257 = r(mean)
display "wind_RUS = " %20.6f f257
* f258 = wind_share_RUS; expected 0.7135500665969196
scalar f258 = f257/f256*100
display "wind_share_RUS = " %20.6f f258
* f259 = all_SAU; expected 445756921.713
quietly summarize value if role == "all_SAU"
assert r(N) == 1
scalar f259 = r(mean)
display "all_SAU = " %20.6f f259
* f260 = wind_SAU; expected 1719359.456
quietly summarize value if role == "wind_SAU"
assert r(N) == 1
scalar f260 = r(mean)
display "wind_SAU = " %20.6f f260
* f261 = wind_share_SAU; expected 0.3857168273220909
scalar f261 = f260/f259*100
display "wind_share_SAU = " %20.6f f261
* f262 = all_SDN; expected 14766678.696
quietly summarize value if role == "all_SDN"
assert r(N) == 1
scalar f262 = r(mean)
display "all_SDN = " %20.6f f262
* f263 = wind_SDN; expected 0.0
quietly summarize value if role == "wind_SDN"
assert r(N) == 1
scalar f263 = r(mean)
display "wind_SDN = " %20.6f f263
* f264 = wind_share_SDN; expected 0.0
scalar f264 = f263/f262*100
display "wind_share_SDN = " %20.6f f264
* f265 = all_SGP; expected 59255392.867
quietly summarize value if role == "all_SGP"
assert r(N) == 1
scalar f265 = r(mean)
display "all_SGP = " %20.6f f265
* f266 = wind_SGP; expected 350.0
quietly summarize value if role == "wind_SGP"
assert r(N) == 1
scalar f266 = r(mean)
display "wind_SGP = " %20.6f f266
* f267 = wind_share_SGP; expected 0.0005906635380607171
scalar f267 = f266/f265*100
display "wind_share_SGP = " %20.6f f267
* f268 = all_SRB; expected 36992694.72400001
quietly summarize value if role == "all_SRB"
assert r(N) == 1
scalar f268 = r(mean)
display "all_SRB = " %20.6f f268
* f269 = wind_SRB; expected 1352647.5
quietly summarize value if role == "wind_SRB"
assert r(N) == 1
scalar f269 = r(mean)
display "wind_SRB = " %20.6f f269
* f270 = wind_share_SRB; expected 3.6565259981518285
scalar f270 = f269/f268*100
display "wind_share_SRB = " %20.6f f270
* f271 = all_SVK; expected 28551083.024
quietly summarize value if role == "all_SVK"
assert r(N) == 1
scalar f271 = r(mean)
display "all_SVK = " %20.6f f271
* f272 = wind_SVK; expected 4000.0
quietly summarize value if role == "wind_SVK"
assert r(N) == 1
scalar f272 = r(mean)
display "wind_SVK = " %20.6f f272
* f273 = wind_share_SVK; expected 0.014009976422392123
scalar f273 = f272/f271*100
display "wind_share_SVK = " %20.6f f273
* f274 = all_SVN; expected 16753990.979
quietly summarize value if role == "all_SVN"
assert r(N) == 1
scalar f274 = r(mean)
display "all_SVN = " %20.6f f274
* f275 = wind_SVN; expected 6673.9
quietly summarize value if role == "wind_SVN"
assert r(N) == 1
scalar f275 = r(mean)
display "wind_SVN = " %20.6f f275
* f276 = wind_share_SVN; expected 0.03983468779686753
scalar f276 = f275/f274*100
display "wind_share_SVN = " %20.6f f276
* f277 = all_SWE; expected 169523907.666
quietly summarize value if role == "all_SWE"
assert r(N) == 1
scalar f277 = r(mean)
display "all_SWE = " %20.6f f277
* f278 = wind_SWE; expected 40837513.7
quietly summarize value if role == "wind_SWE"
assert r(N) == 1
scalar f278 = r(mean)
display "wind_SWE = " %20.6f f278
* f279 = wind_share_SWE; expected 24.08953065219511
scalar f279 = f278/f277*100
display "wind_share_SWE = " %20.6f f279
* f280 = all_SYR; expected 24890000.0
quietly summarize value if role == "all_SYR"
assert r(N) == 1
scalar f280 = r(mean)
display "all_SYR = " %20.6f f280
* f281 = wind_SYR; expected 1000.0
quietly summarize value if role == "wind_SYR"
assert r(N) == 1
scalar f281 = r(mean)
display "wind_SYR = " %20.6f f281
* f282 = wind_share_SYR; expected 0.004017677782241864
scalar f282 = f281/f280*100
display "wind_share_SYR = " %20.6f f282
* f283 = all_THA; expected 206144811.569
quietly summarize value if role == "all_THA"
assert r(N) == 1
scalar f283 = r(mean)
display "all_THA = " %20.6f f283
* f284 = wind_THA; expected 3812257.333
quietly summarize value if role == "wind_THA"
assert r(N) == 1
scalar f284 = r(mean)
display "wind_THA = " %20.6f f284
* f285 = wind_share_THA; expected 1.8493103483829259
scalar f285 = f284/f283*100
display "wind_share_THA = " %20.6f f285
* f286 = all_TJK; expected 22201140.562
quietly summarize value if role == "all_TJK"
assert r(N) == 1
scalar f286 = r(mean)
display "all_TJK = " %20.6f f286
* f287 = wind_TJK; expected 0.0
quietly summarize value if role == "wind_TJK"
assert r(N) == 1
scalar f287 = r(mean)
display "wind_TJK = " %20.6f f287
* f288 = wind_share_TJK; expected 0.0
scalar f288 = f287/f286*100
display "wind_share_TJK = " %20.6f f288
* f289 = all_TKM; expected 33006000.0
quietly summarize value if role == "all_TKM"
assert r(N) == 1
scalar f289 = r(mean)
display "all_TKM = " %20.6f f289
* f290 = wind_TKM; expected 0.0
quietly summarize value if role == "wind_TKM"
assert r(N) == 1
scalar f290 = r(mean)
display "wind_TKM = " %20.6f f290
* f291 = wind_share_TKM; expected 0.0
scalar f291 = f290/f289*100
display "wind_share_TKM = " %20.6f f291
* f292 = all_TUN; expected 21362642.681
quietly summarize value if role == "all_TUN"
assert r(N) == 1
scalar f292 = r(mean)
display "all_TUN = " %20.6f f292
* f293 = wind_TUN; expected 365959.38
quietly summarize value if role == "wind_TUN"
assert r(N) == 1
scalar f293 = r(mean)
display "wind_TUN = " %20.6f f293
* f294 = wind_share_TUN; expected 1.713081033394269
scalar f294 = f293/f292*100
display "wind_share_TUN = " %20.6f f294
* f295 = all_TUR; expected 332919334.345
quietly summarize value if role == "all_TUR"
assert r(N) == 1
scalar f295 = r(mean)
display "all_TUR = " %20.6f f295
* f296 = wind_TUR; expected 36463955.2
quietly summarize value if role == "wind_TUR"
assert r(N) == 1
scalar f296 = r(mean)
display "wind_TUR = " %20.6f f296
* f297 = wind_share_TUR; expected 10.952789891803903
scalar f297 = f296/f295*100
display "wind_share_TUR = " %20.6f f297
* f298 = all_TWN; expected 285480966.84900004
quietly summarize value if role == "all_TWN"
assert r(N) == 1
scalar f298 = r(mean)
display "all_TWN = " %20.6f f298
* f299 = wind_TWN; expected 10509811.451
quietly summarize value if role == "wind_TWN"
assert r(N) == 1
scalar f299 = r(mean)
display "wind_TWN = " %20.6f f299
* f300 = wind_share_TWN; expected 3.6814403310322867
scalar f300 = f299/f298*100
display "wind_share_TWN = " %20.6f f300
* f301 = all_UKR; expected 96912049.823
quietly summarize value if role == "all_UKR"
assert r(N) == 1
scalar f301 = r(mean)
display "all_UKR = " %20.6f f301
* f302 = wind_UKR; expected 1118449.823
quietly summarize value if role == "wind_UKR"
assert r(N) == 1
scalar f302 = r(mean)
display "wind_UKR = " %20.6f f302
* f303 = wind_share_UKR; expected 1.1540874690430498
scalar f303 = f302/f301*100
display "wind_share_UKR = " %20.6f f303
* f304 = all_URY; expected 13370430.089
quietly summarize value if role == "all_URY"
assert r(N) == 1
scalar f304 = r(mean)
display "all_URY = " %20.6f f304
* f305 = wind_URY; expected 5159161.089000001
quietly summarize value if role == "wind_URY"
assert r(N) == 1
scalar f305 = r(mean)
display "wind_URY = " %20.6f f305
* f306 = wind_share_URY; expected 38.58635103476962
scalar f306 = f305/f304*100
display "wind_share_URY = " %20.6f f306
* f307 = all_USA; expected 4392552346.23
quietly summarize value if role == "all_USA"
assert r(N) == 1
scalar f307 = r(mean)
display "all_USA = " %20.6f f307
* f308 = wind_USA; expected 451904356.59
quietly summarize value if role == "wind_USA"
assert r(N) == 1
scalar f308 = r(mean)
display "wind_USA = " %20.6f f308
* f309 = wind_share_USA; expected 10.287967472439034
scalar f309 = f308/f307*100
display "wind_share_USA = " %20.6f f309
* f310 = all_UZB; expected 75514852.95300001
quietly summarize value if role == "all_UZB"
assert r(N) == 1
scalar f310 = r(mean)
display "all_UZB = " %20.6f f310
* f311 = wind_UZB; expected 1600.0
quietly summarize value if role == "wind_UZB"
assert r(N) == 1
scalar f311 = r(mean)
display "wind_UZB = " %20.6f f311
* f312 = wind_share_UZB; expected 0.0021187884733031665
scalar f312 = f311/f310*100
display "wind_share_UZB = " %20.6f f312
* f313 = all_VEN; expected 80129574.082
quietly summarize value if role == "all_VEN"
assert r(N) == 1
scalar f313 = r(mean)
display "all_VEN = " %20.6f f313
* f314 = wind_VEN; expected 20000.0
quietly summarize value if role == "wind_VEN"
assert r(N) == 1
scalar f314 = r(mean)
display "wind_VEN = " %20.6f f314
* f315 = wind_share_VEN; expected 0.024959573577082977
scalar f315 = f314/f313*100
display "wind_share_VEN = " %20.6f f315
* f316 = all_VNM; expected 316473698.596
quietly summarize value if role == "all_VNM"
assert r(N) == 1
scalar f316 = r(mean)
display "all_VNM = " %20.6f f316
* f317 = wind_VNM; expected 13492352.13
quietly summarize value if role == "wind_VNM"
assert r(N) == 1
scalar f317 = r(mean)
display "wind_VNM = " %20.6f f317
* f318 = wind_share_VNM; expected 4.263340742013414
scalar f318 = f317/f316*100
display "wind_share_VNM = " %20.6f f318
* f319 = all_ZAF; expected 242771999.632
quietly summarize value if role == "all_ZAF"
assert r(N) == 1
scalar f319 = r(mean)
display "all_ZAF = " %20.6f f319
* f320 = wind_ZAF; expected 12573628.064
quietly summarize value if role == "wind_ZAF"
assert r(N) == 1
scalar f320 = r(mean)
display "wind_ZAF = " %20.6f f320
* f321 = wind_share_ZAF; expected 5.179192033290258
scalar f321 = f320/f319*100
display "wind_share_ZAF = " %20.6f f321
* f322 = all_ZMB; expected 19716876.631
quietly summarize value if role == "all_ZMB"
assert r(N) == 1
scalar f322 = r(mean)
display "all_ZMB = " %20.6f f322
* f323 = wind_ZMB; expected 0.0
quietly summarize value if role == "wind_ZMB"
assert r(N) == 1
scalar f323 = r(mean)
display "wind_ZMB = " %20.6f f323
* f324 = wind_share_ZMB; expected 0.0
scalar f324 = f323/f322*100
display "wind_share_ZMB = " %20.6f f324
* f325 = all_ZWE; expected 10257514.503
quietly summarize value if role == "all_ZWE"
assert r(N) == 1
scalar f325 = r(mean)
display "all_ZWE = " %20.6f f325
* f326 = wind_ZWE; expected 0.0
quietly summarize value if role == "wind_ZWE"
assert r(N) == 1
scalar f326 = r(mean)
display "wind_ZWE = " %20.6f f326
* f327 = wind_share_ZWE; expected 0.0
scalar f327 = f326/f325*100
display "wind_share_ZWE = " %20.6f f327
