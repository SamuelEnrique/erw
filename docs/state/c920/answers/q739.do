* Reprint the figures of question q739 of chain 920 from q739.csv (Stata; not run here).
* In which state do small utilities charge homes the most for a kWh?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q739.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rev_AK; expected 188576300.0
quietly summarize value if role == "rev_AK"
scalar f1 = r(sum)
display "rev_AK = " %20.6f f1
* f2 = sal_AK; expected 643670.0
quietly summarize value if role == "sal_AK"
scalar f2 = r(sum)
display "sal_AK = " %20.6f f2
* f3 = usd_mwh_AK; expected 292.9704662326969
scalar f3 = f1/f2
display "usd_mwh_AK = " %20.6f f3
* f4 = cents_AK; expected 29.29704662326969
scalar f4 = f3*0.1
display "cents_AK = " %20.6f f4
* f5 = rev_AL; expected 186796200.0
quietly summarize value if role == "rev_AL"
scalar f5 = r(sum)
display "rev_AL = " %20.6f f5
* f6 = sal_AL; expected 1435393.0
quietly summarize value if role == "sal_AL"
scalar f6 = r(sum)
display "sal_AL = " %20.6f f6
* f7 = usd_mwh_AL; expected 130.13592793053888
scalar f7 = f5/f6
display "usd_mwh_AL = " %20.6f f7
* f8 = cents_AL; expected 13.013592793053888
scalar f8 = f7*0.1
display "cents_AL = " %20.6f f8
* f9 = rev_AR; expected 80625400.0
quietly summarize value if role == "rev_AR"
scalar f9 = r(sum)
display "rev_AR = " %20.6f f9
* f10 = sal_AR; expected 637936.0
quietly summarize value if role == "sal_AR"
scalar f10 = r(sum)
display "sal_AR = " %20.6f f10
* f11 = usd_mwh_AR; expected 126.38477841037346
scalar f11 = f9/f10
display "usd_mwh_AR = " %20.6f f11
* f12 = cents_AR; expected 12.638477841037346
scalar f12 = f11*0.1
display "cents_AR = " %20.6f f12
* f13 = rev_AZ; expected 149858100.0
quietly summarize value if role == "rev_AZ"
scalar f13 = r(sum)
display "rev_AZ = " %20.6f f13
* f14 = sal_AZ; expected 1445398.0
quietly summarize value if role == "sal_AZ"
scalar f14 = r(sum)
display "sal_AZ = " %20.6f f14
* f15 = usd_mwh_AZ; expected 103.67947098307872
scalar f15 = f13/f14
display "usd_mwh_AZ = " %20.6f f15
* f16 = cents_AZ; expected 10.367947098307873
scalar f16 = f15*0.1
display "cents_AZ = " %20.6f f16
* f17 = rev_CA; expected 373537500.0
quietly summarize value if role == "rev_CA"
scalar f17 = r(sum)
display "rev_CA = " %20.6f f17
* f18 = sal_CA; expected 1802651.0
quietly summarize value if role == "sal_CA"
scalar f18 = r(sum)
display "sal_CA = " %20.6f f18
* f19 = usd_mwh_CA; expected 207.21565072773376
scalar f19 = f17/f18
display "usd_mwh_CA = " %20.6f f19
* f20 = cents_CA; expected 20.721565072773377
scalar f20 = f19*0.1
display "cents_CA = " %20.6f f20
* f21 = rev_CO; expected 183718800.0
quietly summarize value if role == "rev_CO"
scalar f21 = r(sum)
display "rev_CO = " %20.6f f21
* f22 = sal_CO; expected 1187322.0
quietly summarize value if role == "sal_CO"
scalar f22 = r(sum)
display "sal_CO = " %20.6f f22
* f23 = usd_mwh_CO; expected 154.73376219761784
scalar f23 = f21/f22
display "usd_mwh_CO = " %20.6f f23
* f24 = cents_CO; expected 15.473376219761784
scalar f24 = f23*0.1
display "cents_CO = " %20.6f f24
* f25 = rev_CT; expected 51845500.0
quietly summarize value if role == "rev_CT"
scalar f25 = r(sum)
display "rev_CT = " %20.6f f25
* f26 = sal_CT; expected 320060.0
quietly summarize value if role == "sal_CT"
scalar f26 = r(sum)
display "sal_CT = " %20.6f f26
* f27 = usd_mwh_CT; expected 161.98681497219272
scalar f27 = f25/f26
display "usd_mwh_CT = " %20.6f f27
* f28 = cents_CT; expected 16.198681497219273
scalar f28 = f27*0.1
display "cents_CT = " %20.6f f28
* f29 = rev_DE; expected 62834700.0
quietly summarize value if role == "rev_DE"
scalar f29 = r(sum)
display "rev_DE = " %20.6f f29
* f30 = sal_DE; expected 409478.0
quietly summarize value if role == "sal_DE"
scalar f30 = r(sum)
display "sal_DE = " %20.6f f30
* f31 = usd_mwh_DE; expected 153.4507348380133
scalar f31 = f29/f30
display "usd_mwh_DE = " %20.6f f31
* f32 = cents_DE; expected 15.345073483801329
scalar f32 = f31*0.1
display "cents_DE = " %20.6f f32
* f33 = rev_FL; expected 116010100.0
quietly summarize value if role == "rev_FL"
scalar f33 = r(sum)
display "rev_FL = " %20.6f f33
* f34 = sal_FL; expected 1003702.0
quietly summarize value if role == "sal_FL"
scalar f34 = r(sum)
display "sal_FL = " %20.6f f34
* f35 = usd_mwh_FL; expected 115.58221464139754
scalar f35 = f33/f34
display "usd_mwh_FL = " %20.6f f35
* f36 = cents_FL; expected 11.558221464139756
scalar f36 = f35*0.1
display "cents_FL = " %20.6f f36
* f37 = rev_GA; expected 487034900.0
quietly summarize value if role == "rev_GA"
scalar f37 = r(sum)
display "rev_GA = " %20.6f f37
* f38 = sal_GA; expected 3801795.0
quietly summarize value if role == "sal_GA"
scalar f38 = r(sum)
display "sal_GA = " %20.6f f38
* f39 = usd_mwh_GA; expected 128.1065654513197
scalar f39 = f37/f38
display "usd_mwh_GA = " %20.6f f39
* f40 = cents_GA; expected 12.810656545131971
scalar f40 = f39*0.1
display "cents_GA = " %20.6f f40
* f41 = rev_IA; expected 639038900.0
quietly summarize value if role == "rev_IA"
scalar f41 = r(sum)
display "rev_IA = " %20.6f f41
* f42 = sal_IA; expected 5582710.0
quietly summarize value if role == "sal_IA"
scalar f42 = r(sum)
display "sal_IA = " %20.6f f42
* f43 = usd_mwh_IA; expected 114.46750771578678
scalar f43 = f41/f42
display "usd_mwh_IA = " %20.6f f43
* f44 = cents_IA; expected 11.446750771578678
scalar f44 = f43*0.1
display "cents_IA = " %20.6f f44
* f45 = rev_ID; expected 91933800.0
quietly summarize value if role == "rev_ID"
scalar f45 = r(sum)
display "rev_ID = " %20.6f f45
* f46 = sal_ID; expected 961844.0
quietly summarize value if role == "sal_ID"
scalar f46 = r(sum)
display "sal_ID = " %20.6f f46
* f47 = usd_mwh_ID; expected 95.58078025126736
scalar f47 = f45/f46
display "usd_mwh_ID = " %20.6f f47
* f48 = cents_ID; expected 9.558078025126736
scalar f48 = f47*0.1
display "cents_ID = " %20.6f f48
* f49 = rev_IL; expected 495039700.0
quietly summarize value if role == "rev_IL"
scalar f49 = r(sum)
display "rev_IL = " %20.6f f49
* f50 = sal_IL; expected 3194878.0
quietly summarize value if role == "sal_IL"
scalar f50 = r(sum)
display "sal_IL = " %20.6f f50
* f51 = usd_mwh_IL; expected 154.94791976407237
scalar f51 = f49/f50
display "usd_mwh_IL = " %20.6f f51
* f52 = cents_IL; expected 15.494791976407237
scalar f52 = f51*0.1
display "cents_IL = " %20.6f f52
* f53 = rev_IN; expected 503121300.0
quietly summarize value if role == "rev_IN"
scalar f53 = r(sum)
display "rev_IN = " %20.6f f53
* f54 = sal_IN; expected 3931572.0
quietly summarize value if role == "sal_IN"
scalar f54 = r(sum)
display "sal_IN = " %20.6f f54
* f55 = usd_mwh_IN; expected 127.96949922321149
scalar f55 = f53/f54
display "usd_mwh_IN = " %20.6f f55
* f56 = cents_IN; expected 12.796949922321149
scalar f56 = f55*0.1
display "cents_IN = " %20.6f f56
* f57 = rev_KS; expected 581286700.0
quietly summarize value if role == "rev_KS"
scalar f57 = r(sum)
display "rev_KS = " %20.6f f57
* f58 = sal_KS; expected 4153483.0
quietly summarize value if role == "sal_KS"
scalar f58 = r(sum)
display "sal_KS = " %20.6f f58
* f59 = usd_mwh_KS; expected 139.95162614124098
scalar f59 = f57/f58
display "usd_mwh_KS = " %20.6f f59
* f60 = cents_KS; expected 13.995162614124098
scalar f60 = f59*0.1
display "cents_KS = " %20.6f f60
* f61 = rev_KY; expected 88646600.0
quietly summarize value if role == "rev_KY"
scalar f61 = r(sum)
display "rev_KY = " %20.6f f61
* f62 = sal_KY; expected 819256.0
quietly summarize value if role == "sal_KY"
scalar f62 = r(sum)
display "sal_KY = " %20.6f f62
* f63 = usd_mwh_KY; expected 108.20378489751677
scalar f63 = f61/f62
display "usd_mwh_KY = " %20.6f f63
* f64 = cents_KY; expected 10.820378489751677
scalar f64 = f63*0.1
display "cents_KY = " %20.6f f64
* f65 = rev_LA; expected 120044100.0
quietly summarize value if role == "rev_LA"
scalar f65 = r(sum)
display "rev_LA = " %20.6f f65
* f66 = sal_LA; expected 1032075.0
quietly summarize value if role == "sal_LA"
scalar f66 = r(sum)
display "sal_LA = " %20.6f f66
* f67 = usd_mwh_LA; expected 116.31334932054357
scalar f67 = f65/f66
display "usd_mwh_LA = " %20.6f f67
* f68 = cents_LA; expected 11.631334932054358
scalar f68 = f67*0.1
display "cents_LA = " %20.6f f68
* f69 = rev_MA; expected 342076500.0
quietly summarize value if role == "rev_MA"
scalar f69 = r(sum)
display "rev_MA = " %20.6f f69
* f70 = sal_MA; expected 1800683.0
quietly summarize value if role == "sal_MA"
scalar f70 = r(sum)
display "sal_MA = " %20.6f f70
* f71 = usd_mwh_MA; expected 189.97041678074376
scalar f71 = f69/f70
display "usd_mwh_MA = " %20.6f f71
* f72 = cents_MA; expected 18.99704167807438
scalar f72 = f71*0.1
display "cents_MA = " %20.6f f72
* f73 = rev_MD; expected 16250900.0
quietly summarize value if role == "rev_MD"
scalar f73 = r(sum)
display "rev_MD = " %20.6f f73
* f74 = sal_MD; expected 142556.0
quietly summarize value if role == "sal_MD"
scalar f74 = r(sum)
display "sal_MD = " %20.6f f74
* f75 = usd_mwh_MD; expected 113.99660484300907
scalar f75 = f73/f74
display "usd_mwh_MD = " %20.6f f75
* f76 = cents_MD; expected 11.399660484300908
scalar f76 = f75*0.1
display "cents_MD = " %20.6f f76
* f77 = rev_ME; expected 5879600.0
quietly summarize value if role == "rev_ME"
scalar f77 = r(sum)
display "rev_ME = " %20.6f f77
* f78 = sal_ME; expected 26809.0
quietly summarize value if role == "sal_ME"
scalar f78 = r(sum)
display "sal_ME = " %20.6f f78
* f79 = usd_mwh_ME; expected 219.31440934014697
scalar f79 = f77/f78
display "usd_mwh_ME = " %20.6f f79
* f80 = cents_ME; expected 21.9314409340147
scalar f80 = f79*0.1
display "cents_ME = " %20.6f f80
* f81 = rev_MI; expected 225210900.0
quietly summarize value if role == "rev_MI"
scalar f81 = r(sum)
display "rev_MI = " %20.6f f81
* f82 = sal_MI; expected 1697118.0
quietly summarize value if role == "sal_MI"
scalar f82 = r(sum)
display "sal_MI = " %20.6f f82
* f83 = usd_mwh_MI; expected 132.70196886722078
scalar f83 = f81/f82
display "usd_mwh_MI = " %20.6f f83
* f84 = cents_MI; expected 13.27019688672208
scalar f84 = f83*0.1
display "cents_MI = " %20.6f f84
* f85 = rev_MN; expected 811723400.0
quietly summarize value if role == "rev_MN"
scalar f85 = r(sum)
display "rev_MN = " %20.6f f85
* f86 = sal_MN; expected 6412763.0
quietly summarize value if role == "sal_MN"
scalar f86 = r(sum)
display "sal_MN = " %20.6f f86
* f87 = usd_mwh_MN; expected 126.57935432823574
scalar f87 = f85/f86
display "usd_mwh_MN = " %20.6f f87
* f88 = cents_MN; expected 12.657935432823574
scalar f88 = f87*0.1
display "cents_MN = " %20.6f f88
* f89 = rev_MO; expected 614846900.0
quietly summarize value if role == "rev_MO"
scalar f89 = r(sum)
display "rev_MO = " %20.6f f89
* f90 = sal_MO; expected 4939169.0
quietly summarize value if role == "sal_MO"
scalar f90 = r(sum)
display "sal_MO = " %20.6f f90
* f91 = usd_mwh_MO; expected 124.48387572889285
scalar f91 = f89/f90
display "usd_mwh_MO = " %20.6f f91
* f92 = cents_MO; expected 12.448387572889287
scalar f92 = f91*0.1
display "cents_MO = " %20.6f f92
* f93 = rev_MS; expected 114389600.0
quietly summarize value if role == "rev_MS"
scalar f93 = r(sum)
display "rev_MS = " %20.6f f93
* f94 = sal_MS; expected 870951.0
quietly summarize value if role == "sal_MS"
scalar f94 = r(sum)
display "sal_MS = " %20.6f f94
* f95 = usd_mwh_MS; expected 131.33873202970088
scalar f95 = f93/f94
display "usd_mwh_MS = " %20.6f f95
* f96 = cents_MS; expected 13.133873202970088
scalar f96 = f95*0.1
display "cents_MS = " %20.6f f96
* f97 = rev_MT; expected 226940900.0
quietly summarize value if role == "rev_MT"
scalar f97 = r(sum)
display "rev_MT = " %20.6f f97
* f98 = sal_MT; expected 1924233.0
quietly summarize value if role == "sal_MT"
scalar f98 = r(sum)
display "sal_MT = " %20.6f f98
* f99 = usd_mwh_MT; expected 117.93836817059056
scalar f99 = f97/f98
display "usd_mwh_MT = " %20.6f f99
* f100 = cents_MT; expected 11.793836817059058
scalar f100 = f99*0.1
display "cents_MT = " %20.6f f100
* f101 = rev_NC; expected 424229500.0
quietly summarize value if role == "rev_NC"
scalar f101 = r(sum)
display "rev_NC = " %20.6f f101
* f102 = sal_NC; expected 3323582.0
quietly summarize value if role == "sal_NC"
scalar f102 = r(sum)
display "sal_NC = " %20.6f f102
* f103 = usd_mwh_NC; expected 127.64225465175825
scalar f103 = f101/f102
display "usd_mwh_NC = " %20.6f f103
* f104 = cents_NC; expected 12.764225465175826
scalar f104 = f103*0.1
display "cents_NC = " %20.6f f104
* f105 = rev_ND; expected 78620700.0
quietly summarize value if role == "rev_ND"
scalar f105 = r(sum)
display "rev_ND = " %20.6f f105
* f106 = sal_ND; expected 712305.0
quietly summarize value if role == "sal_ND"
scalar f106 = r(sum)
display "sal_ND = " %20.6f f106
* f107 = usd_mwh_ND; expected 110.37505001368795
scalar f107 = f105/f106
display "usd_mwh_ND = " %20.6f f107
* f108 = cents_ND; expected 11.037505001368796
scalar f108 = f107*0.1
display "cents_ND = " %20.6f f108
* f109 = rev_NE; expected 520381200.0
quietly summarize value if role == "rev_NE"
scalar f109 = r(sum)
display "rev_NE = " %20.6f f109
* f110 = sal_NE; expected 4363284.0
quietly summarize value if role == "sal_NE"
scalar f110 = r(sum)
display "sal_NE = " %20.6f f110
* f111 = usd_mwh_NE; expected 119.26365554018487
scalar f111 = f109/f110
display "usd_mwh_NE = " %20.6f f111
* f112 = cents_NE; expected 11.926365554018489
scalar f112 = f111*0.1
display "cents_NE = " %20.6f f112
* f113 = rev_NH; expected 31838000.0
quietly summarize value if role == "rev_NH"
scalar f113 = r(sum)
display "rev_NH = " %20.6f f113
* f114 = sal_NH; expected 191596.0
quietly summarize value if role == "sal_NH"
scalar f114 = r(sum)
display "sal_NH = " %20.6f f114
* f115 = usd_mwh_NH; expected 166.17257145243116
scalar f115 = f113/f114
display "usd_mwh_NH = " %20.6f f115
* f116 = cents_NH; expected 16.617257145243116
scalar f116 = f115*0.1
display "cents_NH = " %20.6f f116
* f117 = rev_NJ; expected 110431400.0
quietly summarize value if role == "rev_NJ"
scalar f117 = r(sum)
display "rev_NJ = " %20.6f f117
* f118 = sal_NJ; expected 648051.0
quietly summarize value if role == "sal_NJ"
scalar f118 = r(sum)
display "sal_NJ = " %20.6f f118
* f119 = usd_mwh_NJ; expected 170.40541562315312
scalar f119 = f117/f118
display "usd_mwh_NJ = " %20.6f f119
* f120 = cents_NJ; expected 17.040541562315312
scalar f120 = f119*0.1
display "cents_NJ = " %20.6f f120
* f121 = rev_NM; expected 119602800.0
quietly summarize value if role == "rev_NM"
scalar f121 = r(sum)
display "rev_NM = " %20.6f f121
* f122 = sal_NM; expected 760031.0
quietly summarize value if role == "sal_NM"
scalar f122 = r(sum)
display "sal_NM = " %20.6f f122
* f123 = usd_mwh_NM; expected 157.3656863996337
scalar f123 = f121/f122
display "usd_mwh_NM = " %20.6f f123
* f124 = cents_NM; expected 15.73656863996337
scalar f124 = f123*0.1
display "cents_NM = " %20.6f f124
* f125 = rev_NV; expected 36961100.0
quietly summarize value if role == "rev_NV"
scalar f125 = r(sum)
display "rev_NV = " %20.6f f125
* f126 = sal_NV; expected 318770.0
quietly summarize value if role == "sal_NV"
scalar f126 = r(sum)
display "sal_NV = " %20.6f f126
* f127 = usd_mwh_NV; expected 115.94911691815416
scalar f127 = f125/f126
display "usd_mwh_NV = " %20.6f f127
* f128 = cents_NV; expected 11.594911691815417
scalar f128 = f127*0.1
display "cents_NV = " %20.6f f128
* f129 = rev_NY; expected 200071700.0
quietly summarize value if role == "rev_NY"
scalar f129 = r(sum)
display "rev_NY = " %20.6f f129
* f130 = sal_NY; expected 2385902.0
quietly summarize value if role == "sal_NY"
scalar f130 = r(sum)
display "sal_NY = " %20.6f f130
* f131 = usd_mwh_NY; expected 83.85579122696574
scalar f131 = f129/f130
display "usd_mwh_NY = " %20.6f f131
* f132 = cents_NY; expected 8.385579122696575
scalar f132 = f131*0.1
display "cents_NY = " %20.6f f132
* f133 = rev_OH; expected 610856400.0
quietly summarize value if role == "rev_OH"
scalar f133 = r(sum)
display "rev_OH = " %20.6f f133
* f134 = sal_OH; expected 4579159.0
quietly summarize value if role == "sal_OH"
scalar f134 = r(sum)
display "sal_OH = " %20.6f f134
* f135 = usd_mwh_OH; expected 133.39925519074572
scalar f135 = f133/f134
display "usd_mwh_OH = " %20.6f f135
* f136 = cents_OH; expected 13.339925519074573
scalar f136 = f135*0.1
display "cents_OH = " %20.6f f136
* f137 = rev_OK; expected 284750900.0
quietly summarize value if role == "rev_OK"
scalar f137 = r(sum)
display "rev_OK = " %20.6f f137
* f138 = sal_OK; expected 2455014.0
quietly summarize value if role == "sal_OK"
scalar f138 = r(sum)
display "sal_OK = " %20.6f f138
* f139 = usd_mwh_OK; expected 115.98748520375037
scalar f139 = f137/f138
display "usd_mwh_OK = " %20.6f f139
* f140 = cents_OK; expected 11.598748520375038
scalar f140 = f139*0.1
display "cents_OK = " %20.6f f140
* f141 = rev_OR; expected 177602200.0
quietly summarize value if role == "rev_OR"
scalar f141 = r(sum)
display "rev_OR = " %20.6f f141
* f142 = sal_OR; expected 1694249.0
quietly summarize value if role == "sal_OR"
scalar f142 = r(sum)
display "sal_OR = " %20.6f f142
* f143 = usd_mwh_OR; expected 104.82650425055586
scalar f143 = f141/f142
display "usd_mwh_OR = " %20.6f f143
* f144 = cents_OR; expected 10.482650425055587
scalar f144 = f143*0.1
display "cents_OR = " %20.6f f144
* f145 = rev_PA; expected 246352800.0
quietly summarize value if role == "rev_PA"
scalar f145 = r(sum)
display "rev_PA = " %20.6f f145
* f146 = sal_PA; expected 1427456.0
quietly summarize value if role == "sal_PA"
scalar f146 = r(sum)
display "sal_PA = " %20.6f f146
* f147 = usd_mwh_PA; expected 172.58171180057388
scalar f147 = f145/f146
display "usd_mwh_PA = " %20.6f f147
* f148 = cents_PA; expected 17.25817118005739
scalar f148 = f147*0.1
display "cents_PA = " %20.6f f148
* f149 = rev_SC; expected 252073400.0
quietly summarize value if role == "rev_SC"
scalar f149 = r(sum)
display "rev_SC = " %20.6f f149
* f150 = sal_SC; expected 1655733.0
quietly summarize value if role == "sal_SC"
scalar f150 = r(sum)
display "sal_SC = " %20.6f f150
* f151 = usd_mwh_SC; expected 152.2427831057302
scalar f151 = f149/f150
display "usd_mwh_SC = " %20.6f f151
* f152 = cents_SC; expected 15.224278310573021
scalar f152 = f151*0.1
display "cents_SC = " %20.6f f152
* f153 = rev_SD; expected 287992800.0
quietly summarize value if role == "rev_SD"
scalar f153 = r(sum)
display "rev_SD = " %20.6f f153
* f154 = sal_SD; expected 2420364.0
quietly summarize value if role == "sal_SD"
scalar f154 = r(sum)
display "sal_SD = " %20.6f f154
* f155 = usd_mwh_SD; expected 118.98739197905769
scalar f155 = f153/f154
display "usd_mwh_SD = " %20.6f f155
* f156 = cents_SD; expected 11.898739197905769
scalar f156 = f155*0.1
display "cents_SD = " %20.6f f156
* f157 = rev_TX; expected 447482500.0
quietly summarize value if role == "rev_TX"
scalar f157 = r(sum)
display "rev_TX = " %20.6f f157
* f158 = sal_TX; expected 3730020.0
quietly summarize value if role == "sal_TX"
scalar f158 = r(sum)
display "sal_TX = " %20.6f f158
* f159 = usd_mwh_TX; expected 119.96785540023915
scalar f159 = f157/f158
display "usd_mwh_TX = " %20.6f f159
* f160 = cents_TX; expected 11.996785540023915
scalar f160 = f159*0.1
display "cents_TX = " %20.6f f160
* f161 = rev_UT; expected 186640200.0
quietly summarize value if role == "rev_UT"
scalar f161 = r(sum)
display "rev_UT = " %20.6f f161
* f162 = sal_UT; expected 1580503.0
quietly summarize value if role == "sal_UT"
scalar f162 = r(sum)
display "sal_UT = " %20.6f f162
* f163 = usd_mwh_UT; expected 118.08911466792534
scalar f163 = f161/f162
display "usd_mwh_UT = " %20.6f f163
* f164 = cents_UT; expected 11.808911466792535
scalar f164 = f163*0.1
display "cents_UT = " %20.6f f164
* f165 = rev_VA; expected 216618800.0
quietly summarize value if role == "rev_VA"
scalar f165 = r(sum)
display "rev_VA = " %20.6f f165
* f166 = sal_VA; expected 1519454.0
quietly summarize value if role == "sal_VA"
scalar f166 = r(sum)
display "sal_VA = " %20.6f f166
* f167 = usd_mwh_VA; expected 142.5635787592122
scalar f167 = f165/f166
display "usd_mwh_VA = " %20.6f f167
* f168 = cents_VA; expected 14.25635787592122
scalar f168 = f167*0.1
display "cents_VA = " %20.6f f168
* f169 = rev_VT; expected 101657400.0
quietly summarize value if role == "rev_VT"
scalar f169 = r(sum)
display "rev_VT = " %20.6f f169
* f170 = sal_VT; expected 540780.0
quietly summarize value if role == "sal_VT"
scalar f170 = r(sum)
display "sal_VT = " %20.6f f170
* f171 = usd_mwh_VT; expected 187.9829135692888
scalar f171 = f169/f170
display "usd_mwh_VT = " %20.6f f171
* f172 = cents_VT; expected 18.798291356928882
scalar f172 = f171*0.1
display "cents_VT = " %20.6f f172
* f173 = rev_WA; expected 159884400.0
quietly summarize value if role == "rev_WA"
scalar f173 = r(sum)
display "rev_WA = " %20.6f f173
* f174 = sal_WA; expected 1506810.0
quietly summarize value if role == "sal_WA"
scalar f174 = r(sum)
display "sal_WA = " %20.6f f174
* f175 = usd_mwh_WA; expected 106.10787026897884
scalar f175 = f173/f174
display "usd_mwh_WA = " %20.6f f175
* f176 = cents_WA; expected 10.610787026897885
scalar f176 = f175*0.1
display "cents_WA = " %20.6f f176
* f177 = rev_WI; expected 418974700.0
quietly summarize value if role == "rev_WI"
scalar f177 = r(sum)
display "rev_WI = " %20.6f f177
* f178 = sal_WI; expected 3150870.0
quietly summarize value if role == "sal_WI"
scalar f178 = r(sum)
display "sal_WI = " %20.6f f178
* f179 = usd_mwh_WI; expected 132.9711159140174
scalar f179 = f177/f178
display "usd_mwh_WI = " %20.6f f179
* f180 = cents_WI; expected 13.29711159140174
scalar f180 = f179*0.1
display "cents_WI = " %20.6f f180
* f181 = rev_WV; expected 25148500.0
quietly summarize value if role == "rev_WV"
scalar f181 = r(sum)
display "rev_WV = " %20.6f f181
* f182 = sal_WV; expected 159615.0
quietly summarize value if role == "sal_WV"
scalar f182 = r(sum)
display "sal_WV = " %20.6f f182
* f183 = usd_mwh_WV; expected 157.55724712589668
scalar f183 = f181/f182
display "usd_mwh_WV = " %20.6f f183
* f184 = cents_WV; expected 15.755724712589668
scalar f184 = f183*0.1
display "cents_WV = " %20.6f f184
* f185 = rev_WY; expected 153499700.0
quietly summarize value if role == "rev_WY"
scalar f185 = r(sum)
display "rev_WY = " %20.6f f185
* f186 = sal_WY; expected 1214498.0
quietly summarize value if role == "sal_WY"
scalar f186 = r(sum)
display "sal_WY = " %20.6f f186
* f187 = usd_mwh_WY; expected 126.38942180225904
scalar f187 = f185/f186
display "usd_mwh_WY = " %20.6f f187
* f188 = cents_WY; expected 12.638942180225904
scalar f188 = f187*0.1
display "cents_WY = " %20.6f f188
