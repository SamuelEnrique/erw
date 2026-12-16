* Reprint the figures of question q309 of chain 920 from q309.csv (Stata; not run here).
* Do homes of a co-op pay bigger electricity bills than other homes, although their kilowatt-hour is cheaper?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q309.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s_iou; expected 805088589.0
quietly summarize value if role == "s_iou"
scalar f1 = r(sum)
display "s_iou = " %20.6f f1
* f2 = r_iou; expected 143161994000.0
quietly summarize value if role == "r_iou"
scalar f2 = r(sum)
display "r_iou = " %20.6f f2
* f3 = c_iou; expected 81926478.0
quietly summarize value if role == "c_iou"
scalar f3 = r(sum)
display "c_iou = " %20.6f f3
* f4 = usd_mwh_iou; expected 177.82141736454298
scalar f4 = f2/f1
display "usd_mwh_iou = " %20.6f f4
* f5 = usd_cust_iou; expected 1747.4447516223022
scalar f5 = f2/f3
display "usd_cust_iou = " %20.6f f5
* f6 = bill_month_iou; expected 145.62039596852517
scalar f6 = f5*0.08333333333333333
display "bill_month_iou = " %20.6f f6
* f7 = mwh_cust_iou; expected 9.8269644766128
scalar f7 = f1/f3
display "mwh_cust_iou = " %20.6f f7
* f8 = s_iou_AK; expected 197565.0
quietly summarize value if role == "s_iou_AK"
scalar f8 = r(sum)
display "s_iou_AK = " %20.6f f8
* f9 = r_iou_AK; expected 35157700.0
quietly summarize value if role == "r_iou_AK"
scalar f9 = r(sum)
display "r_iou_AK = " %20.6f f9
* f10 = c_iou_AK; expected 21314.0
quietly summarize value if role == "c_iou_AK"
scalar f10 = r(sum)
display "c_iou_AK = " %20.6f f10
* f11 = usd_mwh_iou_AK; expected 177.9551033836965
scalar f11 = f9/f8
display "usd_mwh_iou_AK = " %20.6f f11
* f12 = usd_cust_iou_AK; expected 1649.5120578023834
scalar f12 = f9/f10
display "usd_cust_iou_AK = " %20.6f f12
* f13 = bill_month_iou_AK; expected 137.45933815019862
scalar f13 = f12*0.08333333333333333
display "bill_month_iou_AK = " %20.6f f13
* f14 = mwh_cust_iou_AK; expected 9.269259641550155
scalar f14 = f8/f10
display "mwh_cust_iou_AK = " %20.6f f14
* f15 = s_iou_AL; expected 18189758.0
quietly summarize value if role == "s_iou_AL"
scalar f15 = r(sum)
display "s_iou_AL = " %20.6f f15
* f16 = r_iou_AL; expected 3257038000.0
quietly summarize value if role == "r_iou_AL"
scalar f16 = r(sum)
display "r_iou_AL = " %20.6f f16
* f17 = c_iou_AL; expected 1342827.0
quietly summarize value if role == "c_iou_AL"
scalar f17 = r(sum)
display "c_iou_AL = " %20.6f f17
* f18 = usd_mwh_iou_AL; expected 179.05889677036936
scalar f18 = f16/f15
display "usd_mwh_iou_AL = " %20.6f f18
* f19 = usd_cust_iou_AL; expected 2425.5082747070173
scalar f19 = f16/f17
display "usd_cust_iou_AL = " %20.6f f19
* f20 = bill_month_iou_AL; expected 202.1256895589181
scalar f20 = f19*0.08333333333333333
display "bill_month_iou_AL = " %20.6f f20
* f21 = mwh_cust_iou_AL; expected 13.545868529602101
scalar f21 = f15/f17
display "mwh_cust_iou_AL = " %20.6f f21
* f22 = s_iou_AR; expected 9927287.0
quietly summarize value if role == "s_iou_AR"
scalar f22 = r(sum)
display "s_iou_AR = " %20.6f f22
* f23 = r_iou_AR; expected 1299692200.0
quietly summarize value if role == "r_iou_AR"
scalar f23 = r(sum)
display "r_iou_AR = " %20.6f f23
* f24 = c_iou_AR; expected 785498.0
quietly summarize value if role == "c_iou_AR"
scalar f24 = r(sum)
display "c_iou_AR = " %20.6f f24
* f25 = usd_mwh_iou_AR; expected 130.92118722869603
scalar f25 = f23/f22
display "usd_mwh_iou_AR = " %20.6f f25
* f26 = usd_cust_iou_AR; expected 1654.6091778718724
scalar f26 = f23/f24
display "usd_cust_iou_AR = " %20.6f f26
* f27 = bill_month_iou_AR; expected 137.88409815598936
scalar f27 = f26*0.08333333333333333
display "bill_month_iou_AR = " %20.6f f27
* f28 = mwh_cust_iou_AR; expected 12.638207863037207
scalar f28 = f22/f24
display "mwh_cust_iou_AR = " %20.6f f28
* f29 = s_iou_AZ; expected 19833732.0
quietly summarize value if role == "s_iou_AZ"
scalar f29 = r(sum)
display "s_iou_AZ = " %20.6f f29
* f30 = r_iou_AZ; expected 3290660700.0
quietly summarize value if role == "r_iou_AZ"
scalar f30 = r(sum)
display "r_iou_AZ = " %20.6f f30
* f31 = c_iou_AZ; expected 1801702.0
quietly summarize value if role == "c_iou_AZ"
scalar f31 = r(sum)
display "c_iou_AZ = " %20.6f f31
* f32 = usd_mwh_iou_AZ; expected 165.91233056895192
scalar f32 = f30/f29
display "usd_mwh_iou_AZ = " %20.6f f32
* f33 = usd_cust_iou_AZ; expected 1826.4178537849211
scalar f33 = f30/f31
display "usd_cust_iou_AZ = " %20.6f f33
* f34 = bill_month_iou_AZ; expected 152.20148781541008
scalar f34 = f33*0.08333333333333333
display "bill_month_iou_AZ = " %20.6f f34
* f35 = mwh_cust_iou_AZ; expected 11.008331011454725
scalar f35 = f29/f31
display "mwh_cust_iou_AZ = " %20.6f f35
* f36 = s_iou_CA; expected 30180726.0
quietly summarize value if role == "s_iou_CA"
scalar f36 = r(sum)
display "s_iou_CA = " %20.6f f36
* f37 = r_iou_CA; expected 10234519100.0
quietly summarize value if role == "r_iou_CA"
scalar f37 = r(sum)
display "r_iou_CA = " %20.6f f37
* f38 = c_iou_CA; expected 5389278.0
quietly summarize value if role == "c_iou_CA"
scalar f38 = r(sum)
display "c_iou_CA = " %20.6f f38
* f39 = usd_mwh_iou_CA; expected 339.10778355696283
scalar f39 = f37/f36
display "usd_mwh_iou_CA = " %20.6f f39
* f40 = usd_cust_iou_CA; expected 1899.0519880399563
scalar f40 = f37/f38
display "usd_cust_iou_CA = " %20.6f f40
* f41 = bill_month_iou_CA; expected 158.25433233666303
scalar f41 = f40*0.08333333333333333
display "bill_month_iou_CA = " %20.6f f41
* f42 = mwh_cust_iou_CA; expected 5.600142727838497
scalar f42 = f36/f38
display "mwh_cust_iou_CA = " %20.6f f42
* f43 = s_iou_CO; expected 10269249.0
quietly summarize value if role == "s_iou_CO"
scalar f43 = r(sum)
display "s_iou_CO = " %20.6f f43
* f44 = r_iou_CO; expected 1649804200.0
quietly summarize value if role == "r_iou_CO"
scalar f44 = r(sum)
display "r_iou_CO = " %20.6f f44
* f45 = c_iou_CO; expected 1477798.0
quietly summarize value if role == "c_iou_CO"
scalar f45 = r(sum)
display "c_iou_CO = " %20.6f f45
* f46 = usd_mwh_iou_CO; expected 160.65480542929672
scalar f46 = f44/f43
display "usd_mwh_iou_CO = " %20.6f f46
* f47 = usd_cust_iou_CO; expected 1116.3935801780758
scalar f47 = f44/f45
display "usd_cust_iou_CO = " %20.6f f47
* f48 = bill_month_iou_CO; expected 93.03279834817297
scalar f48 = f47*0.08333333333333333
display "bill_month_iou_CO = " %20.6f f48
* f49 = mwh_cust_iou_CO; expected 6.949020772798447
scalar f49 = f43/f45
display "mwh_cust_iou_CO = " %20.6f f49
* f50 = s_iou_DE; expected 2979085.0
quietly summarize value if role == "s_iou_DE"
scalar f50 = r(sum)
display "s_iou_DE = " %20.6f f50
* f51 = r_iou_DE; expected 541027900.0
quietly summarize value if role == "r_iou_DE"
scalar f51 = r(sum)
display "r_iou_DE = " %20.6f f51
* f52 = c_iou_DE; expected 278793.0
quietly summarize value if role == "c_iou_DE"
scalar f52 = r(sum)
display "c_iou_DE = " %20.6f f52
* f53 = usd_mwh_iou_DE; expected 181.60874899507735
scalar f53 = f51/f50
display "usd_mwh_iou_DE = " %20.6f f53
* f54 = usd_cust_iou_DE; expected 1940.6079062243314
scalar f54 = f51/f52
display "usd_cust_iou_DE = " %20.6f f54
* f55 = bill_month_iou_DE; expected 161.71732551869428
scalar f55 = f54*0.08333333333333333
display "bill_month_iou_DE = " %20.6f f55
* f56 = mwh_cust_iou_DE; expected 10.685652078782466
scalar f56 = f50/f52
display "mwh_cust_iou_DE = " %20.6f f56
* f57 = s_iou_FL; expected 103814830.0
quietly summarize value if role == "s_iou_FL"
scalar f57 = r(sum)
display "s_iou_FL = " %20.6f f57
* f58 = r_iou_FL; expected 16288100000.0
quietly summarize value if role == "r_iou_FL"
scalar f58 = r(sum)
display "r_iou_FL = " %20.6f f58
* f59 = c_iou_FL; expected 7951939.0
quietly summarize value if role == "c_iou_FL"
scalar f59 = r(sum)
display "c_iou_FL = " %20.6f f59
* f60 = usd_mwh_iou_FL; expected 156.89569592321251
scalar f60 = f58/f57
display "usd_mwh_iou_FL = " %20.6f f60
* f61 = usd_cust_iou_FL; expected 2048.3180265844594
scalar f61 = f58/f59
display "usd_cust_iou_FL = " %20.6f f61
* f62 = bill_month_iou_FL; expected 170.69316888203826
scalar f62 = f61*0.08333333333333333
display "bill_month_iou_FL = " %20.6f f62
* f63 = mwh_cust_iou_FL; expected 13.0552850065877
scalar f63 = f57/f59
display "mwh_cust_iou_FL = " %20.6f f63
* f64 = s_iou_GA; expected 29462359.0
quietly summarize value if role == "s_iou_GA"
scalar f64 = r(sum)
display "s_iou_GA = " %20.6f f64
* f65 = r_iou_GA; expected 4796297400.0
quietly summarize value if role == "r_iou_GA"
scalar f65 = r(sum)
display "r_iou_GA = " %20.6f f65
* f66 = c_iou_GA; expected 2480484.0
quietly summarize value if role == "c_iou_GA"
scalar f66 = r(sum)
display "c_iou_GA = " %20.6f f66
* f67 = usd_mwh_iou_GA; expected 162.79407226013367
scalar f67 = f65/f64
display "usd_mwh_iou_GA = " %20.6f f67
* f68 = usd_cust_iou_GA; expected 1933.6135205871112
scalar f68 = f65/f66
display "usd_cust_iou_GA = " %20.6f f68
* f69 = bill_month_iou_GA; expected 161.13446004892592
scalar f69 = f68*0.08333333333333333
display "bill_month_iou_GA = " %20.6f f69
* f70 = mwh_cust_iou_GA; expected 11.877665407235039
scalar f70 = f64/f66
display "mwh_cust_iou_GA = " %20.6f f70
* f71 = s_iou_HI; expected 2357541.0
quietly summarize value if role == "s_iou_HI"
scalar f71 = r(sum)
display "s_iou_HI = " %20.6f f71
* f72 = r_iou_HI; expected 983583000.0
quietly summarize value if role == "r_iou_HI"
scalar f72 = r(sum)
display "r_iou_HI = " %20.6f f72
* f73 = c_iou_HI; expected 418048.0
quietly summarize value if role == "c_iou_HI"
scalar f73 = r(sum)
display "c_iou_HI = " %20.6f f73
* f74 = usd_mwh_iou_HI; expected 417.20716628045915
scalar f74 = f72/f71
display "usd_mwh_iou_HI = " %20.6f f74
* f75 = usd_cust_iou_HI; expected 2352.7992000918553
scalar f75 = f72/f73
display "usd_cust_iou_HI = " %20.6f f75
* f76 = bill_month_iou_HI; expected 196.06660000765459
scalar f76 = f75*0.08333333333333333
display "bill_month_iou_HI = " %20.6f f76
* f77 = mwh_cust_iou_HI; expected 5.639402652327005
scalar f77 = f71/f73
display "mwh_cust_iou_HI = " %20.6f f77
* f78 = s_iou_IA; expected 10083789.0
quietly summarize value if role == "s_iou_IA"
scalar f78 = r(sum)
display "s_iou_IA = " %20.6f f78
* f79 = r_iou_IA; expected 1375047600.0
quietly summarize value if role == "r_iou_IA"
scalar f79 = r(sum)
display "r_iou_IA = " %20.6f f79
* f80 = c_iou_IA; expected 1059718.0
quietly summarize value if role == "c_iou_IA"
scalar f80 = r(sum)
display "c_iou_IA = " %20.6f f80
* f81 = usd_mwh_iou_IA; expected 136.3621948059405
scalar f81 = f79/f78
display "usd_mwh_iou_IA = " %20.6f f81
* f82 = usd_cust_iou_IA; expected 1297.5599168835483
scalar f82 = f79/f80
display "usd_cust_iou_IA = " %20.6f f82
* f83 = bill_month_iou_IA; expected 108.12999307362902
scalar f83 = f82*0.08333333333333333
display "bill_month_iou_IA = " %20.6f f83
* f84 = mwh_cust_iou_IA; expected 9.51553998327857
scalar f84 = f78/f80
display "mwh_cust_iou_IA = " %20.6f f84
* f85 = s_iou_ID; expected 8028650.0
quietly summarize value if role == "s_iou_ID"
scalar f85 = r(sum)
display "s_iou_ID = " %20.6f f85
* f86 = r_iou_ID; expected 960675800.0
quietly summarize value if role == "r_iou_ID"
scalar f86 = r(sum)
display "r_iou_ID = " %20.6f f86
* f87 = c_iou_ID; expected 744812.0
quietly summarize value if role == "c_iou_ID"
scalar f87 = r(sum)
display "c_iou_ID = " %20.6f f87
* f88 = usd_mwh_iou_ID; expected 119.65595710362265
scalar f88 = f86/f85
display "usd_mwh_iou_ID = " %20.6f f88
* f89 = usd_cust_iou_ID; expected 1289.8232037077812
scalar f89 = f86/f87
display "usd_cust_iou_ID = " %20.6f f89
* f90 = bill_month_iou_ID; expected 107.48526697564843
scalar f90 = f89*0.08333333333333333
display "bill_month_iou_ID = " %20.6f f90
* f91 = mwh_cust_iou_ID; expected 10.779431588105455
scalar f91 = f85/f87
display "mwh_cust_iou_ID = " %20.6f f91
* f92 = s_iou_IL; expected 28923565.0
quietly summarize value if role == "s_iou_IL"
scalar f92 = r(sum)
display "s_iou_IL = " %20.6f f92
* f93 = r_iou_IL; expected 5009962900.0
quietly summarize value if role == "r_iou_IL"
scalar f93 = r(sum)
display "r_iou_IL = " %20.6f f93
* f94 = c_iou_IL; expected 3685607.0
quietly summarize value if role == "c_iou_IL"
scalar f94 = r(sum)
display "c_iou_IL = " %20.6f f94
* f95 = usd_mwh_iou_IL; expected 173.21387940940198
scalar f95 = f93/f92
display "usd_mwh_iou_IL = " %20.6f f95
* f96 = usd_cust_iou_IL; expected 1359.3318278373142
scalar f96 = f93/f94
display "usd_cust_iou_IL = " %20.6f f96
* f97 = bill_month_iou_IL; expected 113.27765231977618
scalar f97 = f96*0.08333333333333333
display "bill_month_iou_IL = " %20.6f f97
* f98 = mwh_cust_iou_IL; expected 7.847707311170182
scalar f98 = f92/f94
display "mwh_cust_iou_IL = " %20.6f f98
* f99 = s_iou_IN; expected 24223018.0
quietly summarize value if role == "s_iou_IN"
scalar f99 = r(sum)
display "s_iou_IN = " %20.6f f99
* f100 = r_iou_IN; expected 4024670800.0
quietly summarize value if role == "r_iou_IN"
scalar f100 = r(sum)
display "r_iou_IN = " %20.6f f100
* f101 = c_iou_IN; expected 2271802.0
quietly summarize value if role == "c_iou_IN"
scalar f101 = r(sum)
display "c_iou_IN = " %20.6f f101
* f102 = usd_mwh_iou_IN; expected 166.15067536175715
scalar f102 = f100/f99
display "usd_mwh_iou_IN = " %20.6f f102
* f103 = usd_cust_iou_IN; expected 1771.5763961824139
scalar f103 = f100/f101
display "usd_cust_iou_IN = " %20.6f f103
* f104 = bill_month_iou_IN; expected 147.63136634853447
scalar f104 = f103*0.08333333333333333
display "bill_month_iou_IN = " %20.6f f104
* f105 = mwh_cust_iou_IN; expected 10.662468824307751
scalar f105 = f99/f101
display "mwh_cust_iou_IN = " %20.6f f105
* f106 = s_iou_KS; expected 9664376.0
quietly summarize value if role == "s_iou_KS"
scalar f106 = r(sum)
display "s_iou_KS = " %20.6f f106
* f107 = r_iou_KS; expected 1365706400.0
quietly summarize value if role == "r_iou_KS"
scalar f107 = r(sum)
display "r_iou_KS = " %20.6f f107
* f108 = c_iou_KS; expected 905268.0
quietly summarize value if role == "c_iou_KS"
scalar f108 = r(sum)
display "c_iou_KS = " %20.6f f108
* f109 = usd_mwh_iou_KS; expected 141.31345883065808
scalar f109 = f107/f106
display "usd_mwh_iou_KS = " %20.6f f109
* f110 = usd_cust_iou_KS; expected 1508.6210934220585
scalar f110 = f107/f108
display "usd_cust_iou_KS = " %20.6f f110
* f111 = bill_month_iou_KS; expected 125.7184244518382
scalar f111 = f110*0.08333333333333333
display "bill_month_iou_KS = " %20.6f f111
* f112 = mwh_cust_iou_KS; expected 10.675707083427229
scalar f112 = f106/f108
display "mwh_cust_iou_KS = " %20.6f f112
* f113 = s_iou_KY; expected 14202505.0
quietly summarize value if role == "s_iou_KY"
scalar f113 = r(sum)
display "s_iou_KY = " %20.6f f113
* f114 = r_iou_KY; expected 1821603600.0
quietly summarize value if role == "r_iou_KY"
scalar f114 = r(sum)
display "r_iou_KY = " %20.6f f114
* f115 = c_iou_KY; expected 1113439.0
quietly summarize value if role == "c_iou_KY"
scalar f115 = r(sum)
display "c_iou_KY = " %20.6f f115
* f116 = usd_mwh_iou_KY; expected 128.25931763445956
scalar f116 = f114/f113
display "usd_mwh_iou_KY = " %20.6f f116
* f117 = usd_cust_iou_KY; expected 1636.0156236668556
scalar f117 = f114/f115
display "usd_cust_iou_KY = " %20.6f f117
* f118 = bill_month_iou_KY; expected 136.33463530557128
scalar f118 = f117*0.08333333333333333
display "bill_month_iou_KY = " %20.6f f118
* f119 = mwh_cust_iou_KY; expected 12.755530388283507
scalar f119 = f113/f115
display "mwh_cust_iou_KY = " %20.6f f119
* f120 = s_iou_LA; expected 23297571.0
quietly summarize value if role == "s_iou_LA"
scalar f120 = r(sum)
display "s_iou_LA = " %20.6f f120
* f121 = r_iou_LA; expected 2949485300.0
quietly summarize value if role == "r_iou_LA"
scalar f121 = r(sum)
display "r_iou_LA = " %20.6f f121
* f122 = c_iou_LA; expected 1610056.0
quietly summarize value if role == "c_iou_LA"
scalar f122 = r(sum)
display "c_iou_LA = " %20.6f f122
* f123 = usd_mwh_iou_LA; expected 126.60054990282035
scalar f123 = f121/f120
display "usd_mwh_iou_LA = " %20.6f f123
* f124 = usd_cust_iou_LA; expected 1831.914728431806
scalar f124 = f121/f122
display "usd_cust_iou_LA = " %20.6f f124
* f125 = bill_month_iou_LA; expected 152.65956070265048
scalar f125 = f124*0.08333333333333333
display "bill_month_iou_LA = " %20.6f f125
* f126 = mwh_cust_iou_LA; expected 14.470037688130102
scalar f126 = f120/f122
display "mwh_cust_iou_LA = " %20.6f f126
* f127 = s_iou_MD; expected 22888143.0
quietly summarize value if role == "s_iou_MD"
scalar f127 = r(sum)
display "s_iou_MD = " %20.6f f127
* f128 = r_iou_MD; expected 4577555900.0
quietly summarize value if role == "r_iou_MD"
scalar f128 = r(sum)
display "r_iou_MD = " %20.6f f128
* f129 = c_iou_MD; expected 2109222.0
quietly summarize value if role == "c_iou_MD"
scalar f129 = r(sum)
display "c_iou_MD = " %20.6f f129
* f130 = usd_mwh_iou_MD; expected 199.99682368289993
scalar f130 = f128/f127
display "usd_mwh_iou_MD = " %20.6f f130
* f131 = usd_cust_iou_MD; expected 2170.257990861085
scalar f131 = f128/f129
display "usd_cust_iou_MD = " %20.6f f131
* f132 = bill_month_iou_MD; expected 180.85483257175707
scalar f132 = f131*0.08333333333333333
display "bill_month_iou_MD = " %20.6f f132
* f133 = mwh_cust_iou_MD; expected 10.851462292731632
scalar f133 = f127/f129
display "mwh_cust_iou_MD = " %20.6f f133
* f134 = s_iou_ME; expected 4251023.0
quietly summarize value if role == "s_iou_ME"
scalar f134 = r(sum)
display "s_iou_ME = " %20.6f f134
* f135 = r_iou_ME; expected 1186521600.0
quietly summarize value if role == "r_iou_ME"
scalar f135 = r(sum)
display "r_iou_ME = " %20.6f f135
* f136 = c_iou_ME; expected 669172.0
quietly summarize value if role == "c_iou_ME"
scalar f136 = r(sum)
display "c_iou_ME = " %20.6f f136
* f137 = usd_mwh_iou_ME; expected 279.1143684708363
scalar f137 = f135/f134
display "usd_mwh_iou_ME = " %20.6f f137
* f138 = usd_cust_iou_ME; expected 1773.1190187276216
scalar f138 = f135/f136
display "usd_cust_iou_ME = " %20.6f f138
* f139 = bill_month_iou_ME; expected 147.7599182273018
scalar f139 = f138*0.08333333333333333
display "bill_month_iou_ME = " %20.6f f139
* f140 = mwh_cust_iou_ME; expected 6.352661199213356
scalar f140 = f134/f136
display "mwh_cust_iou_ME = " %20.6f f140
* f141 = s_iou_MI; expected 30223697.0
quietly summarize value if role == "s_iou_MI"
scalar f141 = r(sum)
display "s_iou_MI = " %20.6f f141
* f142 = r_iou_MI; expected 6147948700.0
quietly summarize value if role == "r_iou_MI"
scalar f142 = r(sum)
display "r_iou_MI = " %20.6f f142
* f143 = c_iou_MI; expected 3956494.0
quietly summarize value if role == "c_iou_MI"
scalar f143 = r(sum)
display "c_iou_MI = " %20.6f f143
* f144 = usd_mwh_iou_MI; expected 203.414846965942
scalar f144 = f142/f141
display "usd_mwh_iou_MI = " %20.6f f144
* f145 = usd_cust_iou_MI; expected 1553.8880382480045
scalar f145 = f142/f143
display "usd_cust_iou_MI = " %20.6f f145
* f146 = bill_month_iou_MI; expected 129.49066985400037
scalar f146 = f145*0.08333333333333333
display "bill_month_iou_MI = " %20.6f f146
* f147 = mwh_cust_iou_MI; expected 7.63900994163014
scalar f147 = f141/f143
display "mwh_cust_iou_MI = " %20.6f f147
* f148 = s_iou_MN; expected 10741898.0
quietly summarize value if role == "s_iou_MN"
scalar f148 = r(sum)
display "s_iou_MN = " %20.6f f148
* f149 = r_iou_MN; expected 1789924800.0
quietly summarize value if role == "r_iou_MN"
scalar f149 = r(sum)
display "r_iou_MN = " %20.6f f149
* f150 = c_iou_MN; expected 1420026.0
quietly summarize value if role == "c_iou_MN"
scalar f150 = r(sum)
display "c_iou_MN = " %20.6f f150
* f151 = usd_mwh_iou_MN; expected 166.6302174904286
scalar f151 = f149/f148
display "usd_mwh_iou_MN = " %20.6f f151
* f152 = usd_cust_iou_MN; expected 1260.487343189491
scalar f152 = f149/f150
display "usd_cust_iou_MN = " %20.6f f152
* f153 = bill_month_iou_MN; expected 105.04061193245758
scalar f153 = f152*0.08333333333333333
display "bill_month_iou_MN = " %20.6f f153
* f154 = mwh_cust_iou_MN; expected 7.564578395043471
scalar f154 = f148/f150
display "mwh_cust_iou_MN = " %20.6f f154
* f155 = s_iou_MO; expected 21836917.0
quietly summarize value if role == "s_iou_MO"
scalar f155 = r(sum)
display "s_iou_MO = " %20.6f f155
* f156 = r_iou_MO; expected 2890585100.0
quietly summarize value if role == "r_iou_MO"
scalar f156 = r(sum)
display "r_iou_MO = " %20.6f f156
* f157 = c_iou_MO; expected 1829448.0
quietly summarize value if role == "c_iou_MO"
scalar f157 = r(sum)
display "c_iou_MO = " %20.6f f157
* f158 = usd_mwh_iou_MO; expected 132.37148357526843
scalar f158 = f156/f155
display "usd_mwh_iou_MO = " %20.6f f158
* f159 = usd_cust_iou_MO; expected 1580.031299058514
scalar f159 = f156/f157
display "usd_cust_iou_MO = " %20.6f f159
* f160 = bill_month_iou_MO; expected 131.6692749215428
scalar f160 = f159*0.08333333333333333
display "bill_month_iou_MO = " %20.6f f160
* f161 = mwh_cust_iou_MO; expected 11.936342000428544
scalar f161 = f155/f157
display "mwh_cust_iou_MO = " %20.6f f161
* f162 = s_iou_MS; expected 7745788.0
quietly summarize value if role == "s_iou_MS"
scalar f162 = r(sum)
display "s_iou_MS = " %20.6f f162
* f163 = r_iou_MS; expected 1113388000.0
quietly summarize value if role == "r_iou_MS"
scalar f163 = r(sum)
display "r_iou_MS = " %20.6f f163
* f164 = c_iou_MS; expected 542699.0
quietly summarize value if role == "c_iou_MS"
scalar f164 = r(sum)
display "c_iou_MS = " %20.6f f164
* f165 = usd_mwh_iou_MS; expected 143.74108870524213
scalar f165 = f163/f162
display "usd_mwh_iou_MS = " %20.6f f165
* f166 = usd_cust_iou_MS; expected 2051.5755510881722
scalar f166 = f163/f164
display "usd_cust_iou_MS = " %20.6f f166
* f167 = bill_month_iou_MS; expected 170.96462925734767
scalar f167 = f166*0.08333333333333333
display "bill_month_iou_MS = " %20.6f f167
* f168 = mwh_cust_iou_MS; expected 14.272714709258723
scalar f168 = f162/f164
display "mwh_cust_iou_MS = " %20.6f f168
* f169 = s_iou_MT; expected 3013445.0
quietly summarize value if role == "s_iou_MT"
scalar f169 = r(sum)
display "s_iou_MT = " %20.6f f169
* f170 = r_iou_MT; expected 430824600.0
quietly summarize value if role == "r_iou_MT"
scalar f170 = r(sum)
display "r_iou_MT = " %20.6f f170
* f171 = c_iou_MT; expected 353360.0
quietly summarize value if role == "c_iou_MT"
scalar f171 = r(sum)
display "c_iou_MT = " %20.6f f171
* f172 = usd_mwh_iou_MT; expected 142.96746746663703
scalar f172 = f170/f169
display "usd_mwh_iou_MT = " %20.6f f172
* f173 = usd_cust_iou_MT; expected 1219.2228888385782
scalar f173 = f170/f171
display "usd_cust_iou_MT = " %20.6f f173
* f174 = bill_month_iou_MT; expected 101.60190740321485
scalar f174 = f173*0.08333333333333333
display "bill_month_iou_MT = " %20.6f f174
* f175 = mwh_cust_iou_MT; expected 8.527974303826126
scalar f175 = f169/f171
display "mwh_cust_iou_MT = " %20.6f f175
* f176 = s_iou_NC; expected 42498704.0
quietly summarize value if role == "s_iou_NC"
scalar f176 = r(sum)
display "s_iou_NC = " %20.6f f176
* f177 = r_iou_NC; expected 5997875400.0
quietly summarize value if role == "r_iou_NC"
scalar f177 = r(sum)
display "r_iou_NC = " %20.6f f177
* f178 = c_iou_NC; expected 3454106.0
quietly summarize value if role == "c_iou_NC"
scalar f178 = r(sum)
display "c_iou_NC = " %20.6f f178
* f179 = usd_mwh_iou_NC; expected 141.1307836587205
scalar f179 = f177/f176
display "usd_mwh_iou_NC = " %20.6f f179
* f180 = usd_cust_iou_NC; expected 1736.4479839356407
scalar f180 = f177/f178
display "usd_cust_iou_NC = " %20.6f f180
* f181 = bill_month_iou_NC; expected 144.7039986613034
scalar f181 = f180*0.08333333333333333
display "bill_month_iou_NC = " %20.6f f181
* f182 = mwh_cust_iou_NC; expected 12.30382159667364
scalar f182 = f176/f178
display "mwh_cust_iou_NC = " %20.6f f182
* f183 = s_iou_ND; expected 2151514.0
quietly summarize value if role == "s_iou_ND"
scalar f183 = r(sum)
display "s_iou_ND = " %20.6f f183
* f184 = r_iou_ND; expected 257109200.0
quietly summarize value if role == "r_iou_ND"
scalar f184 = r(sum)
display "r_iou_ND = " %20.6f f184
* f185 = c_iou_ND; expected 208582.0
quietly summarize value if role == "c_iou_ND"
scalar f185 = r(sum)
display "c_iou_ND = " %20.6f f185
* f186 = usd_mwh_iou_ND; expected 119.50152311349125
scalar f186 = f184/f183
display "usd_mwh_iou_ND = " %20.6f f186
* f187 = usd_cust_iou_ND; expected 1232.652865539692
scalar f187 = f184/f185
display "usd_cust_iou_ND = " %20.6f f187
* f188 = bill_month_iou_ND; expected 102.72107212830765
scalar f188 = f187*0.08333333333333333
display "bill_month_iou_ND = " %20.6f f188
* f189 = mwh_cust_iou_ND; expected 10.314955269390456
scalar f189 = f183/f185
display "mwh_cust_iou_ND = " %20.6f f189
* f190 = s_iou_NH; expected 2335381.0
quietly summarize value if role == "s_iou_NH"
scalar f190 = r(sum)
display "s_iou_NH = " %20.6f f190
* f191 = r_iou_NH; expected 556978500.0
quietly summarize value if role == "r_iou_NH"
scalar f191 = r(sum)
display "r_iou_NH = " %20.6f f191
* f192 = c_iou_NH; expected 311342.0
quietly summarize value if role == "c_iou_NH"
scalar f192 = r(sum)
display "c_iou_NH = " %20.6f f192
* f193 = usd_mwh_iou_NH; expected 238.49577435116584
scalar f193 = f191/f190
display "usd_mwh_iou_NH = " %20.6f f193
* f194 = usd_cust_iou_NH; expected 1788.9603715528262
scalar f194 = f191/f192
display "usd_cust_iou_NH = " %20.6f f194
* f195 = bill_month_iou_NH; expected 149.08003096273552
scalar f195 = f194*0.08333333333333333
display "bill_month_iou_NH = " %20.6f f195
* f196 = mwh_cust_iou_NH; expected 7.501014961039629
scalar f196 = f190/f192
display "mwh_cust_iou_NH = " %20.6f f196
* f197 = s_iou_NM; expected 5331992.0
quietly summarize value if role == "s_iou_NM"
scalar f197 = r(sum)
display "s_iou_NM = " %20.6f f197
* f198 = r_iou_NM; expected 780211500.0
quietly summarize value if role == "r_iou_NM"
scalar f198 = r(sum)
display "r_iou_NM = " %20.6f f198
* f199 = c_iou_NM; expected 695375.0
quietly summarize value if role == "c_iou_NM"
scalar f199 = r(sum)
display "c_iou_NM = " %20.6f f199
* f200 = usd_mwh_iou_NM; expected 146.32645735402454
scalar f200 = f198/f197
display "usd_mwh_iou_NM = " %20.6f f200
* f201 = usd_cust_iou_NM; expected 1122.0010785547368
scalar f201 = f198/f199
display "usd_cust_iou_NM = " %20.6f f201
* f202 = bill_month_iou_NM; expected 93.50008987956139
scalar f202 = f201*0.08333333333333333
display "bill_month_iou_NM = " %20.6f f202
* f203 = mwh_cust_iou_NM; expected 7.667793636527054
scalar f203 = f197/f199
display "mwh_cust_iou_NM = " %20.6f f203
* f204 = s_iou_NV; expected 12505103.0
quietly summarize value if role == "s_iou_NV"
scalar f204 = r(sum)
display "s_iou_NV = " %20.6f f204
* f205 = r_iou_NV; expected 1651111800.0
quietly summarize value if role == "r_iou_NV"
scalar f205 = r(sum)
display "r_iou_NV = " %20.6f f205
* f206 = c_iou_NV; expected 1268318.0
quietly summarize value if role == "c_iou_NV"
scalar f206 = r(sum)
display "c_iou_NV = " %20.6f f206
* f207 = usd_mwh_iou_NV; expected 132.035042014448
scalar f207 = f205/f204
display "usd_mwh_iou_NV = " %20.6f f207
* f208 = usd_cust_iou_NV; expected 1301.8121638264222
scalar f208 = f205/f206
display "usd_cust_iou_NV = " %20.6f f208
* f209 = bill_month_iou_NV; expected 108.48434698553518
scalar f209 = f208*0.08333333333333333
display "bill_month_iou_NV = " %20.6f f209
* f210 = mwh_cust_iou_NV; expected 9.859595937296483
scalar f210 = f204/f206
display "mwh_cust_iou_NV = " %20.6f f210
* f211 = s_iou_OH; expected 15281768.0
quietly summarize value if role == "s_iou_OH"
scalar f211 = r(sum)
display "s_iou_OH = " %20.6f f211
* f212 = r_iou_OH; expected 2659735900.0
quietly summarize value if role == "r_iou_OH"
scalar f212 = r(sum)
display "r_iou_OH = " %20.6f f212
* f213 = c_iou_OH; expected 1447028.0
quietly summarize value if role == "c_iou_OH"
scalar f213 = r(sum)
display "c_iou_OH = " %20.6f f213
* f214 = usd_mwh_iou_OH; expected 174.04634725510817
scalar f214 = f212/f211
display "usd_mwh_iou_OH = " %20.6f f214
* f215 = usd_cust_iou_OH; expected 1838.068026327065
scalar f215 = f212/f213
display "usd_cust_iou_OH = " %20.6f f215
* f216 = bill_month_iou_OH; expected 153.1723355272554
scalar f216 = f215*0.08333333333333333
display "bill_month_iou_OH = " %20.6f f216
* f217 = mwh_cust_iou_OH; expected 10.560796335661784
scalar f217 = f211/f213
display "mwh_cust_iou_OH = " %20.6f f217
* f218 = s_iou_OK; expected 15241469.0
quietly summarize value if role == "s_iou_OK"
scalar f218 = r(sum)
display "s_iou_OK = " %20.6f f218
* f219 = r_iou_OK; expected 2013190500.0
quietly summarize value if role == "r_iou_OK"
scalar f219 = r(sum)
display "r_iou_OK = " %20.6f f219
* f220 = c_iou_OK; expected 1226491.0
quietly summarize value if role == "c_iou_OK"
scalar f220 = r(sum)
display "c_iou_OK = " %20.6f f220
* f221 = usd_mwh_iou_OK; expected 132.08638222470552
scalar f221 = f219/f218
display "usd_mwh_iou_OK = " %20.6f f221
* f222 = usd_cust_iou_OK; expected 1641.422970082944
scalar f222 = f219/f220
display "usd_cust_iou_OK = " %20.6f f222
* f223 = bill_month_iou_OK; expected 136.785247506912
scalar f223 = f222*0.08333333333333333
display "bill_month_iou_OK = " %20.6f f223
* f224 = mwh_cust_iou_OK; expected 12.42689020954903
scalar f224 = f218/f220
display "mwh_cust_iou_OK = " %20.6f f224
* f225 = s_iou_OR; expected 13594920.0
quietly summarize value if role == "s_iou_OR"
scalar f225 = r(sum)
display "s_iou_OR = " %20.6f f225
* f226 = r_iou_OR; expected 2332070200.0
quietly summarize value if role == "r_iou_OR"
scalar f226 = r(sum)
display "r_iou_OR = " %20.6f f226
* f227 = c_iou_OR; expected 1407392.0
quietly summarize value if role == "c_iou_OR"
scalar f227 = r(sum)
display "c_iou_OR = " %20.6f f227
* f228 = usd_mwh_iou_OR; expected 171.53982516998997
scalar f228 = f226/f225
display "usd_mwh_iou_OR = " %20.6f f228
* f229 = usd_cust_iou_OR; expected 1657.0153873263455
scalar f229 = f226/f227
display "usd_cust_iou_OR = " %20.6f f229
* f230 = bill_month_iou_OR; expected 138.08461561052877
scalar f230 = f229*0.08333333333333333
display "bill_month_iou_OR = " %20.6f f230
* f231 = mwh_cust_iou_OR; expected 9.659654168845638
scalar f231 = f225/f227
display "mwh_cust_iou_OR = " %20.6f f231
* f232 = s_iou_PA; expected 39483241.0
quietly summarize value if role == "s_iou_PA"
scalar f232 = r(sum)
display "s_iou_PA = " %20.6f f232
* f233 = r_iou_PA; expected 7466194200.0
quietly summarize value if role == "r_iou_PA"
scalar f233 = r(sum)
display "r_iou_PA = " %20.6f f233
* f234 = c_iou_PA; expected 4040269.0
quietly summarize value if role == "c_iou_PA"
scalar f234 = r(sum)
display "c_iou_PA = " %20.6f f234
* f235 = usd_mwh_iou_PA; expected 189.09780481293316
scalar f235 = f233/f232
display "usd_mwh_iou_PA = " %20.6f f235
* f236 = usd_cust_iou_PA; expected 1847.944827435995
scalar f236 = f233/f234
display "usd_cust_iou_PA = " %20.6f f236
* f237 = bill_month_iou_PA; expected 153.9954022863329
scalar f237 = f236*0.08333333333333333
display "bill_month_iou_PA = " %20.6f f237
* f238 = mwh_cust_iou_PA; expected 9.772428766500449
scalar f238 = f232/f234
display "mwh_cust_iou_PA = " %20.6f f238
* f239 = s_iou_SC; expected 18315773.0
quietly summarize value if role == "s_iou_SC"
scalar f239 = r(sum)
display "s_iou_SC = " %20.6f f239
* f240 = r_iou_SC; expected 2739844300.0
quietly summarize value if role == "r_iou_SC"
scalar f240 = r(sum)
display "r_iou_SC = " %20.6f f240
* f241 = c_iou_SC; expected 1443586.0
quietly summarize value if role == "c_iou_SC"
scalar f241 = r(sum)
display "c_iou_SC = " %20.6f f241
* f242 = usd_mwh_iou_SC; expected 149.5893348317868
scalar f242 = f240/f239
display "usd_mwh_iou_SC = " %20.6f f242
* f243 = usd_cust_iou_SC; expected 1897.9432468865728
scalar f243 = f240/f241
display "usd_cust_iou_SC = " %20.6f f243
* f244 = bill_month_iou_SC; expected 158.16193724054773
scalar f244 = f243*0.08333333333333333
display "bill_month_iou_SC = " %20.6f f244
* f245 = mwh_cust_iou_SC; expected 12.687690930779324
scalar f245 = f239/f241
display "mwh_cust_iou_SC = " %20.6f f245
* f246 = s_iou_SD; expected 2261829.0
quietly summarize value if role == "s_iou_SD"
scalar f246 = r(sum)
display "s_iou_SD = " %20.6f f246
* f247 = r_iou_SD; expected 305098900.0
quietly summarize value if role == "r_iou_SD"
scalar f247 = r(sum)
display "r_iou_SD = " %20.6f f247
* f248 = c_iou_SD; expected 233210.0
quietly summarize value if role == "c_iou_SD"
scalar f248 = r(sum)
display "c_iou_SD = " %20.6f f248
* f249 = usd_mwh_iou_SD; expected 134.8903475903793
scalar f249 = f247/f246
display "usd_mwh_iou_SD = " %20.6f f249
* f250 = usd_cust_iou_SD; expected 1308.2582222031645
scalar f250 = f247/f248
display "usd_cust_iou_SD = " %20.6f f250
* f251 = bill_month_iou_SD; expected 109.02151851693037
scalar f251 = f250*0.08333333333333333
display "bill_month_iou_SD = " %20.6f f251
* f252 = mwh_cust_iou_SD; expected 9.698679301916727
scalar f252 = f246/f248
display "mwh_cust_iou_SD = " %20.6f f252
* f253 = s_iou_TN; expected 671411.0
quietly summarize value if role == "s_iou_TN"
scalar f253 = r(sum)
display "s_iou_TN = " %20.6f f253
* f254 = r_iou_TN; expected 82456300.0
quietly summarize value if role == "r_iou_TN"
scalar f254 = r(sum)
display "r_iou_TN = " %20.6f f254
* f255 = c_iou_TN; expected 43365.0
quietly summarize value if role == "c_iou_TN"
scalar f255 = r(sum)
display "c_iou_TN = " %20.6f f255
* f256 = usd_mwh_iou_TN; expected 122.81046929526028
scalar f256 = f254/f253
display "usd_mwh_iou_TN = " %20.6f f256
* f257 = usd_cust_iou_TN; expected 1901.4481724893346
scalar f257 = f254/f255
display "usd_cust_iou_TN = " %20.6f f257
* f258 = bill_month_iou_TN; expected 158.4540143741112
scalar f258 = f257*0.08333333333333333
display "bill_month_iou_TN = " %20.6f f258
* f259 = mwh_cust_iou_TN; expected 15.482785656635535
scalar f259 = f253/f255
display "mwh_cust_iou_TN = " %20.6f f259
* f260 = s_iou_TX; expected 14295034.0
quietly summarize value if role == "s_iou_TX"
scalar f260 = r(sum)
display "s_iou_TX = " %20.6f f260
* f261 = r_iou_TX; expected 1958270200.0
quietly summarize value if role == "r_iou_TX"
scalar f261 = r(sum)
display "r_iou_TX = " %20.6f f261
* f262 = c_iou_TX; expected 1170218.0
quietly summarize value if role == "c_iou_TX"
scalar f262 = r(sum)
display "c_iou_TX = " %20.6f f262
* f263 = usd_mwh_iou_TX; expected 136.98954476078896
scalar f263 = f261/f260
display "usd_mwh_iou_TX = " %20.6f f263
* f264 = usd_cust_iou_TX; expected 1673.4234134152782
scalar f264 = f261/f262
display "usd_cust_iou_TX = " %20.6f f264
* f265 = bill_month_iou_TX; expected 139.45195111793984
scalar f265 = f264*0.08333333333333333
display "bill_month_iou_TX = " %20.6f f265
* f266 = mwh_cust_iou_TX; expected 12.215701689770624
scalar f266 = f260/f262
display "mwh_cust_iou_TX = " %20.6f f266
* f267 = s_iou_UT; expected 8669972.0
quietly summarize value if role == "s_iou_UT"
scalar f267 = r(sum)
display "s_iou_UT = " %20.6f f267
* f268 = r_iou_UT; expected 1172554700.0
quietly summarize value if role == "r_iou_UT"
scalar f268 = r(sum)
display "r_iou_UT = " %20.6f f268
* f269 = c_iou_UT; expected 969037.0
quietly summarize value if role == "c_iou_UT"
scalar f269 = r(sum)
display "c_iou_UT = " %20.6f f269
* f270 = usd_mwh_iou_UT; expected 135.24319340362345
scalar f270 = f268/f267
display "usd_mwh_iou_UT = " %20.6f f270
* f271 = usd_cust_iou_UT; expected 1210.0205668101423
scalar f271 = f268/f269
display "usd_cust_iou_UT = " %20.6f f271
* f272 = bill_month_iou_UT; expected 100.83504723417852
scalar f272 = f271*0.08333333333333333
display "bill_month_iou_UT = " %20.6f f272
* f273 = mwh_cust_iou_UT; expected 8.946997895849178
scalar f273 = f267/f269
display "mwh_cust_iou_UT = " %20.6f f273
* f274 = s_iou_VA; expected 36424322.0
quietly summarize value if role == "s_iou_VA"
scalar f274 = r(sum)
display "s_iou_VA = " %20.6f f274
* f275 = r_iou_VA; expected 5655332200.0
quietly summarize value if role == "r_iou_VA"
scalar f275 = r(sum)
display "r_iou_VA = " %20.6f f275
* f276 = c_iou_VA; expected 2899241.0
quietly summarize value if role == "c_iou_VA"
scalar f276 = r(sum)
display "c_iou_VA = " %20.6f f276
* f277 = usd_mwh_iou_VA; expected 155.2625248590763
scalar f277 = f275/f274
display "usd_mwh_iou_VA = " %20.6f f277
* f278 = usd_cust_iou_VA; expected 1950.6250773909446
scalar f278 = f275/f276
display "usd_cust_iou_VA = " %20.6f f278
* f279 = bill_month_iou_VA; expected 162.55208978257872
scalar f279 = f278*0.08333333333333333
display "bill_month_iou_VA = " %20.6f f279
* f280 = mwh_cust_iou_VA; expected 12.563399179302445
scalar f280 = f274/f276
display "mwh_cust_iou_VA = " %20.6f f280
* f281 = s_iou_VT; expected 1641614.0
quietly summarize value if role == "s_iou_VT"
scalar f281 = r(sum)
display "s_iou_VT = " %20.6f f281
* f282 = r_iou_VT; expected 382311000.0
quietly summarize value if role == "r_iou_VT"
scalar f282 = r(sum)
display "r_iou_VT = " %20.6f f282
* f283 = c_iou_VT; expected 227727.0
quietly summarize value if role == "c_iou_VT"
scalar f283 = r(sum)
display "c_iou_VT = " %20.6f f283
* f284 = usd_mwh_iou_VT; expected 232.8872682616011
scalar f284 = f282/f281
display "usd_mwh_iou_VT = " %20.6f f284
* f285 = usd_cust_iou_VT; expected 1678.812788997352
scalar f285 = f282/f283
display "usd_cust_iou_VT = " %20.6f f285
* f286 = bill_month_iou_VT; expected 139.90106574977932
scalar f286 = f285*0.08333333333333333
display "bill_month_iou_VT = " %20.6f f286
* f287 = mwh_cust_iou_VT; expected 7.208692864702034
scalar f287 = f281/f283
display "mwh_cust_iou_VT = " %20.6f f287
* f288 = s_iou_WA; expected 15758669.0
quietly summarize value if role == "s_iou_WA"
scalar f288 = r(sum)
display "s_iou_WA = " %20.6f f288
* f289 = r_iou_WA; expected 2559663200.0
quietly summarize value if role == "r_iou_WA"
scalar f289 = r(sum)
display "r_iou_WA = " %20.6f f289
* f290 = c_iou_WA; expected 1466495.0
quietly summarize value if role == "c_iou_WA"
scalar f290 = r(sum)
display "c_iou_WA = " %20.6f f290
* f291 = usd_mwh_iou_WA; expected 162.42889548603375
scalar f291 = f289/f288
display "usd_mwh_iou_WA = " %20.6f f291
* f292 = usd_cust_iou_WA; expected 1745.4292036454267
scalar f292 = f289/f290
display "usd_cust_iou_WA = " %20.6f f292
* f293 = bill_month_iou_WA; expected 145.45243363711887
scalar f293 = f292*0.08333333333333333
display "bill_month_iou_WA = " %20.6f f293
* f294 = mwh_cust_iou_WA; expected 10.745804793061007
scalar f294 = f288/f290
display "mwh_cust_iou_WA = " %20.6f f294
* f295 = s_iou_WI; expected 17990422.0
quietly summarize value if role == "s_iou_WI"
scalar f295 = r(sum)
display "s_iou_WI = " %20.6f f295
* f296 = r_iou_WI; expected 3407594600.0
quietly summarize value if role == "r_iou_WI"
scalar f296 = r(sum)
display "r_iou_WI = " %20.6f f296
* f297 = c_iou_WI; expected 2328769.0
quietly summarize value if role == "c_iou_WI"
scalar f297 = r(sum)
display "c_iou_WI = " %20.6f f297
* f298 = usd_mwh_iou_WI; expected 189.41159912758022
scalar f298 = f296/f295
display "usd_mwh_iou_WI = " %20.6f f298
* f299 = usd_cust_iou_WI; expected 1463.2600313727983
scalar f299 = f296/f297
display "usd_cust_iou_WI = " %20.6f f299
* f300 = bill_month_iou_WI; expected 121.93833594773318
scalar f300 = f299*0.08333333333333333
display "bill_month_iou_WI = " %20.6f f300
* f301 = mwh_cust_iou_WI; expected 7.725292633146525
scalar f301 = f295/f297
display "mwh_cust_iou_WI = " %20.6f f301
* f302 = s_iou_WY; expected 1463627.0
quietly summarize value if role == "s_iou_WY"
scalar f302 = r(sum)
display "s_iou_WY = " %20.6f f302
* f303 = r_iou_WY; expected 222341600.0
quietly summarize value if role == "r_iou_WY"
scalar f303 = r(sum)
display "r_iou_WY = " %20.6f f303
* f304 = c_iou_WY; expected 180060.0
quietly summarize value if role == "c_iou_WY"
scalar f304 = r(sum)
display "c_iou_WY = " %20.6f f304
* f305 = usd_mwh_iou_WY; expected 151.9113817933121
scalar f305 = f303/f302
display "usd_mwh_iou_WY = " %20.6f f305
* f306 = usd_cust_iou_WY; expected 1234.8195046095746
scalar f306 = f303/f304
display "usd_cust_iou_WY = " %20.6f f306
* f307 = bill_month_iou_WY; expected 102.90162538413121
scalar f307 = f306*0.08333333333333333
display "bill_month_iou_WY = " %20.6f f307
* f308 = mwh_cust_iou_WY; expected 8.12855159391314
scalar f308 = f302/f304
display "mwh_cust_iou_WY = " %20.6f f308
* f309 = s_coop; expected 252580542.0
quietly summarize value if role == "s_coop"
scalar f309 = r(sum)
display "s_coop = " %20.6f f309
* f310 = r_coop; expected 35622999900.0
quietly summarize value if role == "r_coop"
scalar f310 = r(sum)
display "r_coop = " %20.6f f310
* f311 = c_coop; expected 18642973.0
quietly summarize value if role == "c_coop"
scalar f311 = r(sum)
display "c_coop = " %20.6f f311
* f312 = usd_mwh_coop; expected 141.03620024696914
scalar f312 = f310/f309
display "usd_mwh_coop = " %20.6f f312
* f313 = usd_cust_coop; expected 1910.8003803899733
scalar f313 = f310/f311
display "usd_cust_coop = " %20.6f f313
* f314 = bill_month_coop; expected 159.23336503249777
scalar f314 = f313*0.08333333333333333
display "bill_month_coop = " %20.6f f314
* f315 = mwh_cust_coop; expected 13.548297366519813
scalar f315 = f309/f311
display "mwh_cust_coop = " %20.6f f315
* f316 = s_coop_AK; expected 1579546.0
quietly summarize value if role == "s_coop_AK"
scalar f316 = r(sum)
display "s_coop_AK = " %20.6f f316
* f317 = r_coop_AK; expected 428924100.0
quietly summarize value if role == "r_coop_AK"
scalar f317 = r(sum)
display "r_coop_AK = " %20.6f f317
* f318 = c_coop_AK; expected 247933.0
quietly summarize value if role == "c_coop_AK"
scalar f318 = r(sum)
display "c_coop_AK = " %20.6f f318
* f319 = usd_mwh_coop_AK; expected 271.54897673128863
scalar f319 = f317/f316
display "usd_mwh_coop_AK = " %20.6f f319
* f320 = usd_cust_coop_AK; expected 1730.0000403334773
scalar f320 = f317/f318
display "usd_cust_coop_AK = " %20.6f f320
* f321 = bill_month_coop_AK; expected 144.16667002778976
scalar f321 = f320*0.08333333333333333
display "bill_month_coop_AK = " %20.6f f321
* f322 = mwh_cust_coop_AK; expected 6.370858256061113
scalar f322 = f316/f318
display "mwh_cust_coop_AK = " %20.6f f322
* f323 = s_coop_AL; expected 7207177.0
quietly summarize value if role == "s_coop_AL"
scalar f323 = r(sum)
display "s_coop_AL = " %20.6f f323
* f324 = r_coop_AL; expected 1094963900.0
quietly summarize value if role == "r_coop_AL"
scalar f324 = r(sum)
display "r_coop_AL = " %20.6f f324
* f325 = c_coop_AL; expected 512163.0
quietly summarize value if role == "c_coop_AL"
scalar f325 = r(sum)
display "c_coop_AL = " %20.6f f325
* f326 = usd_mwh_coop_AL; expected 151.92687788852695
scalar f326 = f324/f323
display "usd_mwh_coop_AL = " %20.6f f326
* f327 = usd_cust_coop_AL; expected 2137.9207400768896
scalar f327 = f324/f325
display "usd_cust_coop_AL = " %20.6f f327
* f328 = bill_month_coop_AL; expected 178.16006167307413
scalar f328 = f327*0.08333333333333333
display "bill_month_coop_AL = " %20.6f f328
* f329 = mwh_cust_coop_AL; expected 14.072037613025541
scalar f329 = f323/f325
display "mwh_cust_coop_AL = " %20.6f f329
* f330 = s_coop_AR; expected 6664755.0
quietly summarize value if role == "s_coop_AR"
scalar f330 = r(sum)
display "s_coop_AR = " %20.6f f330
* f331 = r_coop_AR; expected 904704000.0
quietly summarize value if role == "r_coop_AR"
scalar f331 = r(sum)
display "r_coop_AR = " %20.6f f331
* f332 = c_coop_AR; expected 499847.0
quietly summarize value if role == "c_coop_AR"
scalar f332 = r(sum)
display "c_coop_AR = " %20.6f f332
* f333 = usd_mwh_coop_AR; expected 135.7445247424699
scalar f333 = f331/f330
display "usd_mwh_coop_AR = " %20.6f f333
* f334 = usd_cust_coop_AR; expected 1809.9618483255877
scalar f334 = f331/f332
display "usd_cust_coop_AR = " %20.6f f334
* f335 = bill_month_coop_AR; expected 150.8301540271323
scalar f335 = f334*0.08333333333333333
display "bill_month_coop_AR = " %20.6f f335
* f336 = mwh_cust_coop_AR; expected 13.33359007856404
scalar f336 = f330/f332
display "mwh_cust_coop_AR = " %20.6f f336
* f337 = s_coop_AZ; expected 1860275.0
quietly summarize value if role == "s_coop_AZ"
scalar f337 = r(sum)
display "s_coop_AZ = " %20.6f f337
* f338 = r_coop_AZ; expected 248768100.0
quietly summarize value if role == "r_coop_AZ"
scalar f338 = r(sum)
display "r_coop_AZ = " %20.6f f338
* f339 = c_coop_AZ; expected 189667.0
quietly summarize value if role == "c_coop_AZ"
scalar f339 = r(sum)
display "c_coop_AZ = " %20.6f f339
* f340 = usd_mwh_coop_AZ; expected 133.72651892865304
scalar f340 = f338/f337
display "usd_mwh_coop_AZ = " %20.6f f340
* f341 = usd_cust_coop_AZ; expected 1311.604549025397
scalar f341 = f338/f339
display "usd_cust_coop_AZ = " %20.6f f341
* f342 = bill_month_coop_AZ; expected 109.30037908544975
scalar f342 = f341*0.08333333333333333
display "bill_month_coop_AZ = " %20.6f f342
* f343 = mwh_cust_coop_AZ; expected 9.808111057801304
scalar f343 = f337/f339
display "mwh_cust_coop_AZ = " %20.6f f343
* f344 = s_coop_CA; expected 31787.0
quietly summarize value if role == "s_coop_CA"
scalar f344 = r(sum)
display "s_coop_CA = " %20.6f f344
* f345 = r_coop_CA; expected 4295600.0
quietly summarize value if role == "r_coop_CA"
scalar f345 = r(sum)
display "r_coop_CA = " %20.6f f345
* f346 = c_coop_CA; expected 2800.0
quietly summarize value if role == "c_coop_CA"
scalar f346 = r(sum)
display "c_coop_CA = " %20.6f f346
* f347 = usd_mwh_coop_CA; expected 135.1370056941517
scalar f347 = f345/f344
display "usd_mwh_coop_CA = " %20.6f f347
* f348 = usd_cust_coop_CA; expected 1534.142857142857
scalar f348 = f345/f346
display "usd_cust_coop_CA = " %20.6f f348
* f349 = bill_month_coop_CA; expected 127.84523809523809
scalar f349 = f348*0.08333333333333333
display "bill_month_coop_CA = " %20.6f f349
* f350 = mwh_cust_coop_CA; expected 11.3525
scalar f350 = f344/f346
display "mwh_cust_coop_CA = " %20.6f f350
* f351 = s_coop_CO; expected 6530653.0
quietly summarize value if role == "s_coop_CO"
scalar f351 = r(sum)
display "s_coop_CO = " %20.6f f351
* f352 = r_coop_CO; expected 1012703900.0
quietly summarize value if role == "r_coop_CO"
scalar f352 = r(sum)
display "r_coop_CO = " %20.6f f352
* f353 = c_coop_CO; expected 658589.0
quietly summarize value if role == "c_coop_CO"
scalar f353 = r(sum)
display "c_coop_CO = " %20.6f f353
* f354 = usd_mwh_coop_CO; expected 155.06931695804386
scalar f354 = f352/f351
display "usd_mwh_coop_CO = " %20.6f f354
* f355 = usd_cust_coop_CO; expected 1537.6872374121037
scalar f355 = f352/f353
display "usd_cust_coop_CO = " %20.6f f355
* f356 = bill_month_coop_CO; expected 128.1406031176753
scalar f356 = f355*0.08333333333333333
display "bill_month_coop_CO = " %20.6f f356
* f357 = mwh_cust_coop_CO; expected 9.916128268161176
scalar f357 = f351/f353
display "mwh_cust_coop_CO = " %20.6f f357
* f358 = s_coop_DE; expected 1376315.0
quietly summarize value if role == "s_coop_DE"
scalar f358 = r(sum)
display "s_coop_DE = " %20.6f f358
* f359 = r_coop_DE; expected 191105000.0
quietly summarize value if role == "r_coop_DE"
scalar f359 = r(sum)
display "r_coop_DE = " %20.6f f359
* f360 = c_coop_DE; expected 108801.0
quietly summarize value if role == "c_coop_DE"
scalar f360 = r(sum)
display "c_coop_DE = " %20.6f f360
* f361 = usd_mwh_coop_DE; expected 138.85266090974812
scalar f361 = f359/f358
display "usd_mwh_coop_DE = " %20.6f f361
* f362 = usd_cust_coop_DE; expected 1756.4636354445272
scalar f362 = f359/f360
display "usd_cust_coop_DE = " %20.6f f362
* f363 = bill_month_coop_DE; expected 146.37196962037726
scalar f363 = f362*0.08333333333333333
display "bill_month_coop_DE = " %20.6f f363
* f364 = mwh_cust_coop_DE; expected 12.649837777226312
scalar f364 = f358/f360
display "mwh_cust_coop_DE = " %20.6f f364
* f365 = s_coop_FL; expected 17373058.0
quietly summarize value if role == "s_coop_FL"
scalar f365 = r(sum)
display "s_coop_FL = " %20.6f f365
* f366 = r_coop_FL; expected 2506123400.0
quietly summarize value if role == "r_coop_FL"
scalar f366 = r(sum)
display "r_coop_FL = " %20.6f f366
* f367 = c_coop_FL; expected 1251289.0
quietly summarize value if role == "c_coop_FL"
scalar f367 = r(sum)
display "c_coop_FL = " %20.6f f367
* f368 = usd_mwh_coop_FL; expected 144.2534411615963
scalar f368 = f366/f365
display "usd_mwh_coop_FL = " %20.6f f368
* f369 = usd_cust_coop_FL; expected 2002.8333981997764
scalar f369 = f366/f367
display "usd_cust_coop_FL = " %20.6f f369
* f370 = bill_month_coop_FL; expected 166.90278318331468
scalar f370 = f369*0.08333333333333333
display "bill_month_coop_FL = " %20.6f f370
* f371 = mwh_cust_coop_FL; expected 13.884129086086428
scalar f371 = f365/f367
display "mwh_cust_coop_FL = " %20.6f f371
* f372 = s_coop_GA; expected 29226397.0
quietly summarize value if role == "s_coop_GA"
scalar f372 = r(sum)
display "s_coop_GA = " %20.6f f372
* f373 = r_coop_GA; expected 3899999000.0
quietly summarize value if role == "r_coop_GA"
scalar f373 = r(sum)
display "r_coop_GA = " %20.6f f373
* f374 = c_coop_GA; expected 2029337.0
quietly summarize value if role == "c_coop_GA"
scalar f374 = r(sum)
display "c_coop_GA = " %20.6f f374
* f375 = usd_mwh_coop_GA; expected 133.44097803092185
scalar f375 = f373/f372
display "usd_mwh_coop_GA = " %20.6f f375
* f376 = usd_cust_coop_GA; expected 1921.809438254957
scalar f376 = f373/f374
display "usd_cust_coop_GA = " %20.6f f376
* f377 = bill_month_coop_GA; expected 160.1507865212464
scalar f377 = f376*0.08333333333333333
display "bill_month_coop_GA = " %20.6f f377
* f378 = mwh_cust_coop_GA; expected 14.401943590443578
scalar f378 = f372/f374
display "mwh_cust_coop_GA = " %20.6f f378
* f379 = s_coop_HI; expected 201377.0
quietly summarize value if role == "s_coop_HI"
scalar f379 = r(sum)
display "s_coop_HI = " %20.6f f379
* f380 = r_coop_HI; expected 77384400.0
quietly summarize value if role == "r_coop_HI"
scalar f380 = r(sum)
display "r_coop_HI = " %20.6f f380
* f381 = c_coop_HI; expected 30335.0
quietly summarize value if role == "c_coop_HI"
scalar f381 = r(sum)
display "c_coop_HI = " %20.6f f381
* f382 = usd_mwh_coop_HI; expected 384.2762579639184
scalar f382 = f380/f379
display "usd_mwh_coop_HI = " %20.6f f382
* f383 = usd_cust_coop_HI; expected 2550.993901433987
scalar f383 = f380/f381
display "usd_cust_coop_HI = " %20.6f f383
* f384 = bill_month_coop_HI; expected 212.58282511949892
scalar f384 = f383*0.08333333333333333
display "bill_month_coop_HI = " %20.6f f384
* f385 = mwh_cust_coop_HI; expected 6.638437448491841
scalar f385 = f379/f381
display "mwh_cust_coop_HI = " %20.6f f385
* f386 = s_coop_IA; expected 2045939.0
quietly summarize value if role == "s_coop_IA"
scalar f386 = r(sum)
display "s_coop_IA = " %20.6f f386
* f387 = r_coop_IA; expected 278472300.0
quietly summarize value if role == "r_coop_IA"
scalar f387 = r(sum)
display "r_coop_IA = " %20.6f f387
* f388 = c_coop_IA; expected 135129.0
quietly summarize value if role == "c_coop_IA"
scalar f388 = r(sum)
display "c_coop_IA = " %20.6f f388
* f389 = usd_mwh_coop_IA; expected 136.10977648893734
scalar f389 = f387/f386
display "usd_mwh_coop_IA = " %20.6f f389
* f390 = usd_cust_coop_IA; expected 2060.788579801523
scalar f390 = f387/f388
display "usd_cust_coop_IA = " %20.6f f390
* f391 = bill_month_coop_IA; expected 171.7323816501269
scalar f391 = f390*0.08333333333333333
display "bill_month_coop_IA = " %20.6f f391
* f392 = mwh_cust_coop_IA; expected 15.140635984873713
scalar f392 = f386/f388
display "mwh_cust_coop_IA = " %20.6f f392
* f393 = s_coop_ID; expected 1102386.0
quietly summarize value if role == "s_coop_ID"
scalar f393 = r(sum)
display "s_coop_ID = " %20.6f f393
* f394 = r_coop_ID; expected 130162400.0
quietly summarize value if role == "r_coop_ID"
scalar f394 = r(sum)
display "r_coop_ID = " %20.6f f394
* f395 = c_coop_ID; expected 78003.0
quietly summarize value if role == "c_coop_ID"
scalar f395 = r(sum)
display "c_coop_ID = " %20.6f f395
* f396 = usd_mwh_coop_ID; expected 118.07334273113048
scalar f396 = f394/f393
display "usd_mwh_coop_ID = " %20.6f f396
* f397 = usd_cust_coop_ID; expected 1668.6845377741881
scalar f397 = f394/f395
display "usd_cust_coop_ID = " %20.6f f397
* f398 = bill_month_coop_ID; expected 139.05704481451568
scalar f398 = f397*0.08333333333333333
display "bill_month_coop_ID = " %20.6f f398
* f399 = mwh_cust_coop_ID; expected 14.132610284219838
scalar f399 = f393/f395
display "mwh_cust_coop_ID = " %20.6f f399
* f400 = s_coop_IL; expected 2684449.0
quietly summarize value if role == "s_coop_IL"
scalar f400 = r(sum)
display "s_coop_IL = " %20.6f f400
* f401 = r_coop_IL; expected 442272000.0
quietly summarize value if role == "r_coop_IL"
scalar f401 = r(sum)
display "r_coop_IL = " %20.6f f401
* f402 = c_coop_IL; expected 206961.0
quietly summarize value if role == "c_coop_IL"
scalar f402 = r(sum)
display "c_coop_IL = " %20.6f f402
* f403 = usd_mwh_coop_IL; expected 164.75336279437605
scalar f403 = f401/f400
display "usd_mwh_coop_IL = " %20.6f f403
* f404 = usd_cust_coop_IL; expected 2136.9823300042035
scalar f404 = f401/f402
display "usd_cust_coop_IL = " %20.6f f404
* f405 = bill_month_coop_IL; expected 178.0818608336836
scalar f405 = f404*0.08333333333333333
display "bill_month_coop_IL = " %20.6f f405
* f406 = mwh_cust_coop_IL; expected 12.970796430245311
scalar f406 = f400/f402
display "mwh_cust_coop_IL = " %20.6f f406
* f407 = s_coop_IN; expected 7149040.0
quietly summarize value if role == "s_coop_IN"
scalar f407 = r(sum)
display "s_coop_IN = " %20.6f f407
* f408 = r_coop_IN; expected 1071128700.0
quietly summarize value if role == "r_coop_IN"
scalar f408 = r(sum)
display "r_coop_IN = " %20.6f f408
* f409 = c_coop_IN; expected 516069.0
quietly summarize value if role == "c_coop_IN"
scalar f409 = r(sum)
display "c_coop_IN = " %20.6f f409
* f410 = usd_mwh_coop_IN; expected 149.82832660049462
scalar f410 = f408/f407
display "usd_mwh_coop_IN = " %20.6f f410
* f411 = usd_cust_coop_IN; expected 2075.5532690396053
scalar f411 = f408/f409
display "usd_cust_coop_IN = " %20.6f f411
* f412 = bill_month_coop_IN; expected 172.9627724199671
scalar f412 = f411*0.08333333333333333
display "bill_month_coop_IN = " %20.6f f412
* f413 = mwh_cust_coop_IN; expected 13.852876262670302
scalar f413 = f407/f409
display "mwh_cust_coop_IN = " %20.6f f413
* f414 = s_coop_KS; expected 1312146.0
quietly summarize value if role == "s_coop_KS"
scalar f414 = r(sum)
display "s_coop_KS = " %20.6f f414
* f415 = r_coop_KS; expected 190841900.0
quietly summarize value if role == "r_coop_KS"
scalar f415 = r(sum)
display "r_coop_KS = " %20.6f f415
* f416 = c_coop_KS; expected 123141.0
quietly summarize value if role == "c_coop_KS"
scalar f416 = r(sum)
display "c_coop_KS = " %20.6f f416
* f417 = usd_mwh_coop_KS; expected 145.44258032261655
scalar f417 = f415/f414
display "usd_mwh_coop_KS = " %20.6f f417
* f418 = usd_cust_coop_KS; expected 1549.7835814229218
scalar f418 = f415/f416
display "usd_cust_coop_KS = " %20.6f f418
* f419 = bill_month_coop_KS; expected 129.14863178524348
scalar f419 = f418*0.08333333333333333
display "bill_month_coop_KS = " %20.6f f419
* f420 = mwh_cust_coop_KS; expected 10.655638658123614
scalar f420 = f414/f416
display "mwh_cust_coop_KS = " %20.6f f420
* f421 = s_coop_KY; expected 11259800.0
quietly summarize value if role == "s_coop_KY"
scalar f421 = r(sum)
display "s_coop_KY = " %20.6f f421
* f422 = r_coop_KY; expected 1531881600.0
quietly summarize value if role == "r_coop_KY"
scalar f422 = r(sum)
display "r_coop_KY = " %20.6f f422
* f423 = c_coop_KY; expected 800952.0
quietly summarize value if role == "c_coop_KY"
scalar f423 = r(sum)
display "c_coop_KY = " %20.6f f423
* f424 = usd_mwh_coop_KY; expected 136.04873976447183
scalar f424 = f422/f421
display "usd_mwh_coop_KY = " %20.6f f424
* f425 = usd_cust_coop_KY; expected 1912.5760345189224
scalar f425 = f422/f423
display "usd_cust_coop_KY = " %20.6f f425
* f426 = bill_month_coop_KY; expected 159.3813362099102
scalar f426 = f425*0.08333333333333333
display "bill_month_coop_KY = " %20.6f f426
* f427 = mwh_cust_coop_KY; expected 14.058020955063474
scalar f427 = f421/f423
display "mwh_cust_coop_KY = " %20.6f f427
* f428 = s_coop_LA; expected 6342150.0
quietly summarize value if role == "s_coop_LA"
scalar f428 = r(sum)
display "s_coop_LA = " %20.6f f428
* f429 = r_coop_LA; expected 788557400.0
quietly summarize value if role == "r_coop_LA"
scalar f429 = r(sum)
display "r_coop_LA = " %20.6f f429
* f430 = c_coop_LA; expected 400815.0
quietly summarize value if role == "c_coop_LA"
scalar f430 = r(sum)
display "c_coop_LA = " %20.6f f430
* f431 = usd_mwh_coop_LA; expected 124.33597439354162
scalar f431 = f429/f428
display "usd_mwh_coop_LA = " %20.6f f431
* f432 = usd_cust_coop_LA; expected 1967.3849531579408
scalar f432 = f429/f430
display "usd_cust_coop_LA = " %20.6f f432
* f433 = bill_month_coop_LA; expected 163.94874609649506
scalar f433 = f432*0.08333333333333333
display "bill_month_coop_LA = " %20.6f f433
* f434 = mwh_cust_coop_LA; expected 15.823135361700535
scalar f434 = f428/f430
display "mwh_cust_coop_LA = " %20.6f f434
* f435 = s_coop_MD; expected 3005800.0
quietly summarize value if role == "s_coop_MD"
scalar f435 = r(sum)
display "s_coop_MD = " %20.6f f435
* f436 = r_coop_MD; expected 498544300.0
quietly summarize value if role == "r_coop_MD"
scalar f436 = r(sum)
display "r_coop_MD = " %20.6f f436
* f437 = c_coop_MD; expected 214067.0
quietly summarize value if role == "c_coop_MD"
scalar f437 = r(sum)
display "c_coop_MD = " %20.6f f437
* f438 = usd_mwh_coop_MD; expected 165.86076917958613
scalar f438 = f436/f435
display "usd_mwh_coop_MD = " %20.6f f438
* f439 = usd_cust_coop_MD; expected 2328.917114735106
scalar f439 = f436/f437
display "usd_cust_coop_MD = " %20.6f f439
* f440 = bill_month_coop_MD; expected 194.0764262279255
scalar f440 = f439*0.08333333333333333
display "bill_month_coop_MD = " %20.6f f440
* f441 = mwh_cust_coop_MD; expected 14.04139825381773
scalar f441 = f435/f437
display "mwh_cust_coop_MD = " %20.6f f441
* f442 = s_coop_ME; expected 67495.0
quietly summarize value if role == "s_coop_ME"
scalar f442 = r(sum)
display "s_coop_ME = " %20.6f f442
* f443 = r_coop_ME; expected 13065100.0
quietly summarize value if role == "r_coop_ME"
scalar f443 = r(sum)
display "r_coop_ME = " %20.6f f443
* f444 = c_coop_ME; expected 10808.0
quietly summarize value if role == "c_coop_ME"
scalar f444 = r(sum)
display "c_coop_ME = " %20.6f f444
* f445 = usd_mwh_coop_ME; expected 193.57137565745612
scalar f445 = f443/f442
display "usd_mwh_coop_ME = " %20.6f f445
* f446 = usd_cust_coop_ME; expected 1208.836047372317
scalar f446 = f443/f444
display "usd_cust_coop_ME = " %20.6f f446
* f447 = bill_month_coop_ME; expected 100.73633728102641
scalar f447 = f446*0.08333333333333333
display "bill_month_coop_ME = " %20.6f f447
* f448 = mwh_cust_coop_ME; expected 6.244911176905996
scalar f448 = f442/f444
display "mwh_cust_coop_ME = " %20.6f f448
* f449 = s_coop_MI; expected 2343374.0
quietly summarize value if role == "s_coop_MI"
scalar f449 = r(sum)
display "s_coop_MI = " %20.6f f449
* f450 = r_coop_MI; expected 449088500.0
quietly summarize value if role == "r_coop_MI"
scalar f450 = r(sum)
display "r_coop_MI = " %20.6f f450
* f451 = c_coop_MI; expected 289820.0
quietly summarize value if role == "c_coop_MI"
scalar f451 = r(sum)
display "c_coop_MI = " %20.6f f451
* f452 = usd_mwh_coop_MI; expected 191.6418377945646
scalar f452 = f450/f449
display "usd_mwh_coop_MI = " %20.6f f452
* f453 = usd_cust_coop_MI; expected 1549.5428196811815
scalar f453 = f450/f451
display "usd_cust_coop_MI = " %20.6f f453
* f454 = bill_month_coop_MI; expected 129.12856830676512
scalar f454 = f453*0.08333333333333333
display "bill_month_coop_MI = " %20.6f f454
* f455 = mwh_cust_coop_MI; expected 8.085618659857843
scalar f455 = f449/f451
display "mwh_cust_coop_MI = " %20.6f f455
* f456 = s_coop_MN; expected 8226331.0
quietly summarize value if role == "s_coop_MN"
scalar f456 = r(sum)
display "s_coop_MN = " %20.6f f456
* f457 = r_coop_MN; expected 1252200600.0
quietly summarize value if role == "r_coop_MN"
scalar f457 = r(sum)
display "r_coop_MN = " %20.6f f457
* f458 = c_coop_MN; expected 736638.0
quietly summarize value if role == "c_coop_MN"
scalar f458 = r(sum)
display "c_coop_MN = " %20.6f f458
* f459 = usd_mwh_coop_MN; expected 152.21860146400624
scalar f459 = f457/f456
display "usd_mwh_coop_MN = " %20.6f f459
* f460 = usd_cust_coop_MN; expected 1699.8859684132506
scalar f460 = f457/f458
display "usd_cust_coop_MN = " %20.6f f460
* f461 = bill_month_coop_MN; expected 141.65716403443753
scalar f461 = f460*0.08333333333333333
display "bill_month_coop_MN = " %20.6f f461
* f462 = mwh_cust_coop_MN; expected 11.167399726867199
scalar f462 = f456/f458
display "mwh_cust_coop_MN = " %20.6f f462
* f463 = s_coop_MO; expected 9477490.0
quietly summarize value if role == "s_coop_MO"
scalar f463 = r(sum)
display "s_coop_MO = " %20.6f f463
* f464 = r_coop_MO; expected 1258352500.0
quietly summarize value if role == "r_coop_MO"
scalar f464 = r(sum)
display "r_coop_MO = " %20.6f f464
* f465 = c_coop_MO; expected 650036.0
quietly summarize value if role == "c_coop_MO"
scalar f465 = r(sum)
display "c_coop_MO = " %20.6f f465
* f466 = usd_mwh_coop_MO; expected 132.7727594542437
scalar f466 = f464/f463
display "usd_mwh_coop_MO = " %20.6f f466
* f467 = usd_cust_coop_MO; expected 1935.8197084469168
scalar f467 = f464/f465
display "usd_cust_coop_MO = " %20.6f f467
* f468 = bill_month_coop_MO; expected 161.31830903724307
scalar f468 = f467*0.08333333333333333
display "bill_month_coop_MO = " %20.6f f468
* f469 = mwh_cust_coop_MO; expected 14.579946341433397
scalar f469 = f463/f465
display "mwh_cust_coop_MO = " %20.6f f469
* f470 = s_coop_MS; expected 9852795.0
quietly summarize value if role == "s_coop_MS"
scalar f470 = r(sum)
display "s_coop_MS = " %20.6f f470
* f471 = r_coop_MS; expected 1375447700.0
quietly summarize value if role == "r_coop_MS"
scalar f471 = r(sum)
display "r_coop_MS = " %20.6f f471
* f472 = c_coop_MS; expected 682813.0
quietly summarize value if role == "c_coop_MS"
scalar f472 = r(sum)
display "c_coop_MS = " %20.6f f472
* f473 = usd_mwh_coop_MS; expected 139.59974809178513
scalar f473 = f471/f470
display "usd_mwh_coop_MS = " %20.6f f473
* f474 = usd_cust_coop_MS; expected 2014.384172533329
scalar f474 = f471/f472
display "usd_cust_coop_MS = " %20.6f f474
* f475 = bill_month_coop_MS; expected 167.86534771111076
scalar f475 = f474*0.08333333333333333
display "bill_month_coop_MS = " %20.6f f475
* f476 = mwh_cust_coop_MS; expected 14.429712088082681
scalar f476 = f470/f472
display "mwh_cust_coop_MS = " %20.6f f476
* f477 = s_coop_MT; expected 1525245.0
quietly summarize value if role == "s_coop_MT"
scalar f477 = r(sum)
display "s_coop_MT = " %20.6f f477
* f478 = r_coop_MT; expected 170197600.0
quietly summarize value if role == "r_coop_MT"
scalar f478 = r(sum)
display "r_coop_MT = " %20.6f f478
* f479 = c_coop_MT; expected 117075.0
quietly summarize value if role == "c_coop_MT"
scalar f479 = r(sum)
display "c_coop_MT = " %20.6f f479
* f480 = usd_mwh_coop_MT; expected 111.58705650567613
scalar f480 = f478/f477
display "usd_mwh_coop_MT = " %20.6f f480
* f481 = usd_cust_coop_MT; expected 1453.7484518471065
scalar f481 = f478/f479
display "usd_cust_coop_MT = " %20.6f f481
* f482 = bill_month_coop_MT; expected 121.1457043205922
scalar f482 = f481*0.08333333333333333
display "bill_month_coop_MT = " %20.6f f482
* f483 = mwh_cust_coop_MT; expected 13.027930813581039
scalar f483 = f477/f479
display "mwh_cust_coop_MT = " %20.6f f483
* f484 = s_coop_NC; expected 14887444.0
quietly summarize value if role == "s_coop_NC"
scalar f484 = r(sum)
display "s_coop_NC = " %20.6f f484
* f485 = r_coop_NC; expected 2104036200.0
quietly summarize value if role == "r_coop_NC"
scalar f485 = r(sum)
display "r_coop_NC = " %20.6f f485
* f486 = c_coop_NC; expected 1094546.0
quietly summarize value if role == "c_coop_NC"
scalar f486 = r(sum)
display "c_coop_NC = " %20.6f f486
* f487 = usd_mwh_coop_NC; expected 141.32957947650382
scalar f487 = f485/f484
display "usd_mwh_coop_NC = " %20.6f f487
* f488 = usd_cust_coop_NC; expected 1922.2912513498748
scalar f488 = f485/f486
display "usd_cust_coop_NC = " %20.6f f488
* f489 = bill_month_coop_NC; expected 160.19093761248956
scalar f489 = f488*0.08333333333333333
display "bill_month_coop_NC = " %20.6f f489
* f490 = mwh_cust_coop_NC; expected 13.601478603914318
scalar f490 = f484/f486
display "mwh_cust_coop_NC = " %20.6f f490
* f491 = s_coop_ND; expected 2658601.0
quietly summarize value if role == "s_coop_ND"
scalar f491 = r(sum)
display "s_coop_ND = " %20.6f f491
* f492 = r_coop_ND; expected 308951500.0
quietly summarize value if role == "r_coop_ND"
scalar f492 = r(sum)
display "r_coop_ND = " %20.6f f492
* f493 = c_coop_ND; expected 167359.0
quietly summarize value if role == "c_coop_ND"
scalar f493 = r(sum)
display "c_coop_ND = " %20.6f f493
* f494 = usd_mwh_coop_ND; expected 116.20829902644286
scalar f494 = f492/f491
display "usd_mwh_coop_ND = " %20.6f f494
* f495 = usd_cust_coop_ND; expected 1846.0405475654134
scalar f495 = f492/f493
display "usd_cust_coop_ND = " %20.6f f495
* f496 = bill_month_coop_ND; expected 153.83671229711777
scalar f496 = f495*0.08333333333333333
display "bill_month_coop_ND = " %20.6f f496
* f497 = mwh_cust_coop_ND; expected 15.885617146373962
scalar f497 = f491/f493
display "mwh_cust_coop_ND = " %20.6f f497
* f498 = s_coop_NH; expected 513437.0
quietly summarize value if role == "s_coop_NH"
scalar f498 = r(sum)
display "s_coop_NH = " %20.6f f498
* f499 = r_coop_NH; expected 126799300.0
quietly summarize value if role == "r_coop_NH"
scalar f499 = r(sum)
display "r_coop_NH = " %20.6f f499
* f500 = c_coop_NH; expected 70173.0
quietly summarize value if role == "c_coop_NH"
scalar f500 = r(sum)
display "c_coop_NH = " %20.6f f500
* f501 = usd_mwh_coop_NH; expected 246.96174993231887
scalar f501 = f499/f498
display "usd_mwh_coop_NH = " %20.6f f501
* f502 = usd_cust_coop_NH; expected 1806.952816610377
scalar f502 = f499/f500
display "usd_cust_coop_NH = " %20.6f f502
* f503 = bill_month_coop_NH; expected 150.5794013841981
scalar f503 = f502*0.08333333333333333
display "bill_month_coop_NH = " %20.6f f503
* f504 = mwh_cust_coop_NH; expected 7.316731506419848
scalar f504 = f498/f500
display "mwh_cust_coop_NH = " %20.6f f504
* f505 = s_coop_NM; expected 1101269.0
quietly summarize value if role == "s_coop_NM"
scalar f505 = r(sum)
display "s_coop_NM = " %20.6f f505
* f506 = r_coop_NM; expected 170512800.0
quietly summarize value if role == "r_coop_NM"
scalar f506 = r(sum)
display "r_coop_NM = " %20.6f f506
* f507 = c_coop_NM; expected 144049.0
quietly summarize value if role == "c_coop_NM"
scalar f507 = r(sum)
display "c_coop_NM = " %20.6f f507
* f508 = usd_mwh_coop_NM; expected 154.83301536681773
scalar f508 = f506/f505
display "usd_mwh_coop_NM = " %20.6f f508
* f509 = usd_cust_coop_NM; expected 1183.7138751397094
scalar f509 = f506/f507
display "usd_cust_coop_NM = " %20.6f f509
* f510 = bill_month_coop_NM; expected 98.64282292830912
scalar f510 = f509*0.08333333333333333
display "bill_month_coop_NM = " %20.6f f510
* f511 = mwh_cust_coop_NM; expected 7.6450999312733865
scalar f511 = f505/f507
display "mwh_cust_coop_NM = " %20.6f f511
* f512 = s_coop_NV; expected 461891.0
quietly summarize value if role == "s_coop_NV"
scalar f512 = r(sum)
display "s_coop_NV = " %20.6f f512
* f513 = r_coop_NV; expected 62479900.0
quietly summarize value if role == "r_coop_NV"
scalar f513 = r(sum)
display "r_coop_NV = " %20.6f f513
* f514 = c_coop_NV; expected 34130.0
quietly summarize value if role == "c_coop_NV"
scalar f514 = r(sum)
display "c_coop_NV = " %20.6f f514
* f515 = usd_mwh_coop_NV; expected 135.26979308971164
scalar f515 = f513/f512
display "usd_mwh_coop_NV = " %20.6f f515
* f516 = usd_cust_coop_NV; expected 1830.6445941986522
scalar f516 = f513/f514
display "usd_cust_coop_NV = " %20.6f f516
* f517 = bill_month_coop_NV; expected 152.553716183221
scalar f517 = f516*0.08333333333333333
display "bill_month_coop_NV = " %20.6f f517
* f518 = mwh_cust_coop_NV; expected 13.533284500439496
scalar f518 = f512/f514
display "mwh_cust_coop_NV = " %20.6f f518
* f519 = s_coop_OH; expected 4227540.0
quietly summarize value if role == "s_coop_OH"
scalar f519 = r(sum)
display "s_coop_OH = " %20.6f f519
* f520 = r_coop_OH; expected 705397700.0
quietly summarize value if role == "r_coop_OH"
scalar f520 = r(sum)
display "r_coop_OH = " %20.6f f520
* f521 = c_coop_OH; expected 303962.0
quietly summarize value if role == "c_coop_OH"
scalar f521 = r(sum)
display "c_coop_OH = " %20.6f f521
* f522 = usd_mwh_coop_OH; expected 166.85772340415465
scalar f522 = f520/f519
display "usd_mwh_coop_OH = " %20.6f f522
* f523 = usd_cust_coop_OH; expected 2320.677255709595
scalar f523 = f520/f521
display "usd_cust_coop_OH = " %20.6f f523
* f524 = bill_month_coop_OH; expected 193.38977130913293
scalar f524 = f523*0.08333333333333333
display "bill_month_coop_OH = " %20.6f f524
* f525 = mwh_cust_coop_OH; expected 13.908120093959113
scalar f525 = f519/f521
display "mwh_cust_coop_OH = " %20.6f f525
* f526 = s_coop_OK; expected 6748171.0
quietly summarize value if role == "s_coop_OK"
scalar f526 = r(sum)
display "s_coop_OK = " %20.6f f526
* f527 = r_coop_OK; expected 905249000.0
quietly summarize value if role == "r_coop_OK"
scalar f527 = r(sum)
display "r_coop_OK = " %20.6f f527
* f528 = c_coop_OK; expected 474341.0
quietly summarize value if role == "c_coop_OK"
scalar f528 = r(sum)
display "c_coop_OK = " %20.6f f528
* f529 = usd_mwh_coop_OK; expected 134.14731191607325
scalar f529 = f527/f526
display "usd_mwh_coop_OK = " %20.6f f529
* f530 = usd_cust_coop_OK; expected 1908.4350709721487
scalar f530 = f527/f528
display "usd_cust_coop_OK = " %20.6f f530
* f531 = bill_month_coop_OK; expected 159.0362559143457
scalar f531 = f530*0.08333333333333333
display "bill_month_coop_OK = " %20.6f f531
* f532 = mwh_cust_coop_OK; expected 14.226413065705895
scalar f532 = f526/f528
display "mwh_cust_coop_OK = " %20.6f f532
* f533 = s_coop_OR; expected 2173119.0
quietly summarize value if role == "s_coop_OR"
scalar f533 = r(sum)
display "s_coop_OR = " %20.6f f533
* f534 = r_coop_OR; expected 254566300.0
quietly summarize value if role == "r_coop_OR"
scalar f534 = r(sum)
display "r_coop_OR = " %20.6f f534
* f535 = c_coop_OR; expected 160035.0
quietly summarize value if role == "c_coop_OR"
scalar f535 = r(sum)
display "c_coop_OR = " %20.6f f535
* f536 = usd_mwh_coop_OR; expected 117.14328575655544
scalar f536 = f534/f533
display "usd_mwh_coop_OR = " %20.6f f536
* f537 = usd_cust_coop_OR; expected 1590.6914112537881
scalar f537 = f534/f535
display "usd_cust_coop_OR = " %20.6f f537
* f538 = bill_month_coop_OR; expected 132.55761760448235
scalar f538 = f537*0.08333333333333333
display "bill_month_coop_OR = " %20.6f f538
* f539 = mwh_cust_coop_OR; expected 13.57902333864467
scalar f539 = f533/f535
display "mwh_cust_coop_OR = " %20.6f f539
* f540 = s_coop_PA; expected 1881170.0
quietly summarize value if role == "s_coop_PA"
scalar f540 = r(sum)
display "s_coop_PA = " %20.6f f540
* f541 = r_coop_PA; expected 310234000.0
quietly summarize value if role == "r_coop_PA"
scalar f541 = r(sum)
display "r_coop_PA = " %20.6f f541
* f542 = c_coop_PA; expected 169645.0
quietly summarize value if role == "c_coop_PA"
scalar f542 = r(sum)
display "c_coop_PA = " %20.6f f542
* f543 = usd_mwh_coop_PA; expected 164.91545155408602
scalar f543 = f541/f540
display "usd_mwh_coop_PA = " %20.6f f543
* f544 = usd_cust_coop_PA; expected 1828.7246897933921
scalar f544 = f541/f542
display "usd_cust_coop_PA = " %20.6f f544
* f545 = bill_month_coop_PA; expected 152.39372414944933
scalar f545 = f544*0.08333333333333333
display "bill_month_coop_PA = " %20.6f f545
* f546 = mwh_cust_coop_PA; expected 11.08886203542692
scalar f546 = f540/f542
display "mwh_cust_coop_PA = " %20.6f f546
* f547 = s_coop_SC; expected 10955082.0
quietly summarize value if role == "s_coop_SC"
scalar f547 = r(sum)
display "s_coop_SC = " %20.6f f547
* f548 = r_coop_SC; expected 1748477300.0
quietly summarize value if role == "r_coop_SC"
scalar f548 = r(sum)
display "r_coop_SC = " %20.6f f548
* f549 = c_coop_SC; expected 806913.0
quietly summarize value if role == "c_coop_SC"
scalar f549 = r(sum)
display "c_coop_SC = " %20.6f f549
* f550 = usd_mwh_coop_SC; expected 159.60421838923708
scalar f550 = f548/f547
display "usd_mwh_coop_SC = " %20.6f f550
* f551 = usd_cust_coop_SC; expected 2166.8721411106276
scalar f551 = f548/f549
display "usd_cust_coop_SC = " %20.6f f551
* f552 = bill_month_coop_SC; expected 180.5726784258856
scalar f552 = f551*0.08333333333333333
display "bill_month_coop_SC = " %20.6f f552
* f553 = mwh_cust_coop_SC; expected 13.57653427321161
scalar f553 = f547/f549
display "mwh_cust_coop_SC = " %20.6f f553
* f554 = s_coop_SD; expected 1418441.0
quietly summarize value if role == "s_coop_SD"
scalar f554 = r(sum)
display "s_coop_SD = " %20.6f f554
* f555 = r_coop_SD; expected 194268300.0
quietly summarize value if role == "r_coop_SD"
scalar f555 = r(sum)
display "r_coop_SD = " %20.6f f555
* f556 = c_coop_SD; expected 95153.0
quietly summarize value if role == "c_coop_SD"
scalar f556 = r(sum)
display "c_coop_SD = " %20.6f f556
* f557 = usd_mwh_coop_SD; expected 136.95902755208007
scalar f557 = f555/f554
display "usd_mwh_coop_SD = " %20.6f f557
* f558 = usd_cust_coop_SD; expected 2041.6413565520793
scalar f558 = f555/f556
display "usd_cust_coop_SD = " %20.6f f558
* f559 = bill_month_coop_SD; expected 170.13677971267327
scalar f559 = f558*0.08333333333333333
display "bill_month_coop_SD = " %20.6f f559
* f560 = mwh_cust_coop_SD; expected 14.906949859699642
scalar f560 = f554/f556
display "mwh_cust_coop_SD = " %20.6f f560
* f561 = s_coop_TN; expected 16022331.0
quietly summarize value if role == "s_coop_TN"
scalar f561 = r(sum)
display "s_coop_TN = " %20.6f f561
* f562 = r_coop_TN; expected 2110675400.0
quietly summarize value if role == "r_coop_TN"
scalar f562 = r(sum)
display "r_coop_TN = " %20.6f f562
* f563 = c_coop_TN; expected 1042938.0
quietly summarize value if role == "c_coop_TN"
scalar f563 = r(sum)
display "c_coop_TN = " %20.6f f563
* f564 = usd_mwh_coop_TN; expected 131.73335390462225
scalar f564 = f562/f561
display "usd_mwh_coop_TN = " %20.6f f564
* f565 = usd_cust_coop_TN; expected 2023.778402934786
scalar f565 = f562/f563
display "usd_cust_coop_TN = " %20.6f f565
* f566 = bill_month_coop_TN; expected 168.6482002445655
scalar f566 = f565*0.08333333333333333
display "bill_month_coop_TN = " %20.6f f566
* f567 = mwh_cust_coop_TN; expected 15.362687906663675
scalar f567 = f561/f563
display "mwh_cust_coop_TN = " %20.6f f567
* f568 = s_coop_TX; expected 36441757.0
quietly summarize value if role == "s_coop_TX"
scalar f568 = r(sum)
display "s_coop_TX = " %20.6f f568
* f569 = r_coop_TX; expected 4797861700.0
quietly summarize value if role == "r_coop_TX"
scalar f569 = r(sum)
display "r_coop_TX = " %20.6f f569
* f570 = c_coop_TX; expected 2503684.0
quietly summarize value if role == "c_coop_TX"
scalar f570 = r(sum)
display "c_coop_TX = " %20.6f f570
* f571 = usd_mwh_coop_TX; expected 131.6583528066443
scalar f571 = f569/f568
display "usd_mwh_coop_TX = " %20.6f f571
* f572 = usd_cust_coop_TX; expected 1916.3207896843212
scalar f572 = f569/f570
display "usd_cust_coop_TX = " %20.6f f572
* f573 = bill_month_coop_TX; expected 159.6933991403601
scalar f573 = f572*0.08333333333333333
display "bill_month_coop_TX = " %20.6f f573
* f574 = mwh_cust_coop_TX; expected 14.555254177444118
scalar f574 = f568/f570
display "mwh_cust_coop_TX = " %20.6f f574
* f575 = s_coop_UT; expected 758405.0
quietly summarize value if role == "s_coop_UT"
scalar f575 = r(sum)
display "s_coop_UT = " %20.6f f575
* f576 = r_coop_UT; expected 73557900.0
quietly summarize value if role == "r_coop_UT"
scalar f576 = r(sum)
display "r_coop_UT = " %20.6f f576
* f577 = c_coop_UT; expected 55802.0
quietly summarize value if role == "c_coop_UT"
scalar f577 = r(sum)
display "c_coop_UT = " %20.6f f577
* f578 = usd_mwh_coop_UT; expected 96.99026245871269
scalar f578 = f576/f575
display "usd_mwh_coop_UT = " %20.6f f578
* f579 = usd_cust_coop_UT; expected 1318.1946883624244
scalar f579 = f576/f577
display "usd_cust_coop_UT = " %20.6f f579
* f580 = bill_month_coop_UT; expected 109.84955736353535
scalar f580 = f579*0.08333333333333333
display "bill_month_coop_UT = " %20.6f f580
* f581 = mwh_cust_coop_UT; expected 13.591000322569084
scalar f581 = f575/f577
display "mwh_cust_coop_UT = " %20.6f f581
* f582 = s_coop_VA; expected 8674760.0
quietly summarize value if role == "s_coop_VA"
scalar f582 = r(sum)
display "s_coop_VA = " %20.6f f582
* f583 = r_coop_VA; expected 1253951400.0
quietly summarize value if role == "r_coop_VA"
scalar f583 = r(sum)
display "r_coop_VA = " %20.6f f583
* f584 = c_coop_VA; expected 620023.0
quietly summarize value if role == "c_coop_VA"
scalar f584 = r(sum)
display "c_coop_VA = " %20.6f f584
* f585 = usd_mwh_coop_VA; expected 144.55171094070613
scalar f585 = f583/f582
display "usd_mwh_coop_VA = " %20.6f f585
* f586 = usd_cust_coop_VA; expected 2022.4272325381478
scalar f586 = f583/f584
display "usd_cust_coop_VA = " %20.6f f586
* f587 = bill_month_coop_VA; expected 168.5356027115123
scalar f587 = f586*0.08333333333333333
display "bill_month_coop_VA = " %20.6f f587
* f588 = mwh_cust_coop_VA; expected 13.991029365039685
scalar f588 = f582/f584
display "mwh_cust_coop_VA = " %20.6f f588
* f589 = s_coop_VT; expected 245185.0
quietly summarize value if role == "s_coop_VT"
scalar f589 = r(sum)
display "s_coop_VT = " %20.6f f589
* f590 = r_coop_VT; expected 59658000.0
quietly summarize value if role == "r_coop_VT"
scalar f590 = r(sum)
display "r_coop_VT = " %20.6f f590
* f591 = c_coop_VT; expected 36019.0
quietly summarize value if role == "c_coop_VT"
scalar f591 = r(sum)
display "c_coop_VT = " %20.6f f591
* f592 = usd_mwh_coop_VT; expected 243.31831066337662
scalar f592 = f590/f589
display "usd_mwh_coop_VT = " %20.6f f592
* f593 = usd_cust_coop_VT; expected 1656.2925122851827
scalar f593 = f590/f591
display "usd_cust_coop_VT = " %20.6f f593
* f594 = bill_month_coop_VT; expected 138.02437602376523
scalar f594 = f593*0.08333333333333333
display "bill_month_coop_VT = " %20.6f f594
* f595 = mwh_cust_coop_VT; expected 6.807101807379438
scalar f595 = f589/f591
display "mwh_cust_coop_VT = " %20.6f f595
* f596 = s_coop_WA; expected 2270776.0
quietly summarize value if role == "s_coop_WA"
scalar f596 = r(sum)
display "s_coop_WA = " %20.6f f596
* f597 = r_coop_WA; expected 242598200.0
quietly summarize value if role == "r_coop_WA"
scalar f597 = r(sum)
display "r_coop_WA = " %20.6f f597
* f598 = c_coop_WA; expected 150169.0
quietly summarize value if role == "c_coop_WA"
scalar f598 = r(sum)
display "c_coop_WA = " %20.6f f598
* f599 = usd_mwh_coop_WA; expected 106.8349321993891
scalar f599 = f597/f596
display "usd_mwh_coop_WA = " %20.6f f599
* f600 = usd_cust_coop_WA; expected 1615.5012019791036
scalar f600 = f597/f598
display "usd_cust_coop_WA = " %20.6f f600
* f601 = bill_month_coop_WA; expected 134.6251001649253
scalar f601 = f600*0.08333333333333333
display "bill_month_coop_WA = " %20.6f f601
* f602 = mwh_cust_coop_WA; expected 15.121469810679967
scalar f602 = f596/f598
display "mwh_cust_coop_WA = " %20.6f f602
* f603 = s_coop_WI; expected 1659184.0
quietly summarize value if role == "s_coop_WI"
scalar f603 = r(sum)
display "s_coop_WI = " %20.6f f603
* f604 = r_coop_WI; expected 270309500.0
quietly summarize value if role == "r_coop_WI"
scalar f604 = r(sum)
display "r_coop_WI = " %20.6f f604
* f605 = c_coop_WI; expected 157820.0
quietly summarize value if role == "c_coop_WI"
scalar f605 = r(sum)
display "c_coop_WI = " %20.6f f605
* f606 = usd_mwh_coop_WI; expected 162.91713275923587
scalar f606 = f604/f603
display "usd_mwh_coop_WI = " %20.6f f606
* f607 = usd_cust_coop_WI; expected 1712.7708782156888
scalar f607 = f604/f605
display "usd_cust_coop_WI = " %20.6f f607
* f608 = bill_month_coop_WI; expected 142.73090651797406
scalar f608 = f607*0.08333333333333333
display "bill_month_coop_WI = " %20.6f f608
* f609 = mwh_cust_coop_WI; expected 10.513141553668737
scalar f609 = f603/f605
display "mwh_cust_coop_WI = " %20.6f f609
* f610 = s_coop_WY; expected 974728.0
quietly summarize value if role == "s_coop_WY"
scalar f610 = r(sum)
display "s_coop_WY = " %20.6f f610
* f611 = r_coop_WY; expected 96089500.0
quietly summarize value if role == "r_coop_WY"
scalar f611 = r(sum)
display "r_coop_WY = " %20.6f f611
* f612 = c_coop_WY; expected 58200.0
quietly summarize value if role == "c_coop_WY"
scalar f612 = r(sum)
display "c_coop_WY = " %20.6f f612
* f613 = usd_mwh_coop_WY; expected 98.58083485854516
scalar f613 = f611/f610
display "usd_mwh_coop_WY = " %20.6f f613
* f614 = usd_cust_coop_WY; expected 1651.0223367697595
scalar f614 = f611/f612
display "usd_cust_coop_WY = " %20.6f f614
* f615 = bill_month_coop_WY; expected 137.58519473081327
scalar f615 = f614*0.08333333333333333
display "bill_month_coop_WY = " %20.6f f615
* f616 = mwh_cust_coop_WY; expected 16.74790378006873
scalar f616 = f610/f612
display "mwh_cust_coop_WY = " %20.6f f616
