* Reprint the figures of question q105 of chain 920 from q105.csv (Stata; not run here).
* How many electric cars are registered for every thousand people in each state?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q105.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_ev; expected 5689100.0
quietly summarize value if role == "us_ev"
scalar f1 = r(sum)
display "us_ev = " %20.6f f1
* f2 = us_pop; expected 341784857.0
quietly summarize value if role == "us_pop"
scalar f2 = r(sum)
display "us_pop = " %20.6f f2
* f3 = us_per_person; expected 0.016645266410969167
scalar f3 = f1/f2
display "us_per_person = " %20.6f f3
* f4 = us_per1000; expected 16.645266410969167
scalar f4 = f3*1000
display "us_per1000 = " %20.6f f4
* f5 = AK_ev; expected 4100.0
quietly summarize value if role == "AK_ev"
scalar f5 = r(sum)
display "AK_ev = " %20.6f f5
* f6 = AK_pop; expected 737270.0
quietly summarize value if role == "AK_pop"
scalar f6 = r(sum)
display "AK_pop = " %20.6f f6
* f7 = AK_pp; expected 0.0055610563294315515
scalar f7 = f5/f6
display "AK_pp = " %20.6f f7
* f8 = AK_per1000; expected 5.561056329431551
scalar f8 = f7*1000
display "AK_per1000 = " %20.6f f8
* f9 = AL_ev; expected 24400.0
quietly summarize value if role == "AL_ev"
scalar f9 = r(sum)
display "AL_ev = " %20.6f f9
* f10 = AL_pop; expected 5193088.0
quietly summarize value if role == "AL_pop"
scalar f10 = r(sum)
display "AL_pop = " %20.6f f10
* f11 = AL_pp; expected 0.004698553153730497
scalar f11 = f9/f10
display "AL_pp = " %20.6f f11
* f12 = AL_per1000; expected 4.698553153730497
scalar f12 = f11*1000
display "AL_per1000 = " %20.6f f12
* f13 = AR_ev; expected 12300.0
quietly summarize value if role == "AR_ev"
scalar f13 = r(sum)
display "AR_ev = " %20.6f f13
* f14 = AR_pop; expected 3114791.0
quietly summarize value if role == "AR_pop"
scalar f14 = r(sum)
display "AR_pop = " %20.6f f14
* f15 = AR_pp; expected 0.003948900584340971
scalar f15 = f13/f14
display "AR_pp = " %20.6f f15
* f16 = AR_per1000; expected 3.9489005843409712
scalar f16 = f15*1000
display "AR_per1000 = " %20.6f f16
* f17 = AZ_ev; expected 141800.0
quietly summarize value if role == "AZ_ev"
scalar f17 = r(sum)
display "AZ_ev = " %20.6f f17
* f18 = AZ_pop; expected 7623818.0
quietly summarize value if role == "AZ_pop"
scalar f18 = r(sum)
display "AZ_pop = " %20.6f f18
* f19 = AZ_pp; expected 0.018599604555092998
scalar f19 = f17/f18
display "AZ_pp = " %20.6f f19
* f20 = AZ_per1000; expected 18.599604555093
scalar f20 = f19*1000
display "AZ_per1000 = " %20.6f f20
* f21 = CA_ev; expected 1843100.0
quietly summarize value if role == "CA_ev"
scalar f21 = r(sum)
display "CA_ev = " %20.6f f21
* f22 = CA_pop; expected 39355309.0
quietly summarize value if role == "CA_pop"
scalar f22 = r(sum)
display "CA_pop = " %20.6f f22
* f23 = CA_pp; expected 0.046832309206364
scalar f23 = f21/f22
display "CA_pp = " %20.6f f23
* f24 = CA_per1000; expected 46.832309206363995
scalar f24 = f23*1000
display "CA_per1000 = " %20.6f f24
* f25 = CO_ev; expected 162800.0
quietly summarize value if role == "CO_ev"
scalar f25 = r(sum)
display "CO_ev = " %20.6f f25
* f26 = CO_pop; expected 6012561.0
quietly summarize value if role == "CO_pop"
scalar f26 = r(sum)
display "CO_pop = " %20.6f f26
* f27 = CO_pp; expected 0.0270766483699708
scalar f27 = f25/f26
display "CO_pp = " %20.6f f27
* f28 = CO_per1000; expected 27.076648369970798
scalar f28 = f27*1000
display "CO_per1000 = " %20.6f f28
* f29 = CT_ev; expected 48800.0
quietly summarize value if role == "CT_ev"
scalar f29 = r(sum)
display "CT_ev = " %20.6f f29
* f30 = CT_pop; expected 3688496.0
quietly summarize value if role == "CT_pop"
scalar f30 = r(sum)
display "CT_pop = " %20.6f f30
* f31 = CT_pp; expected 0.013230324771939566
scalar f31 = f29/f30
display "CT_pp = " %20.6f f31
* f32 = CT_per1000; expected 13.230324771939566
scalar f32 = f31*1000
display "CT_per1000 = " %20.6f f32
* f33 = DC_ev; expected 12900.0
quietly summarize value if role == "DC_ev"
scalar f33 = r(sum)
display "DC_ev = " %20.6f f33
* f34 = DC_pop; expected 693645.0
quietly summarize value if role == "DC_pop"
scalar f34 = r(sum)
display "DC_pop = " %20.6f f34
* f35 = DC_pp; expected 0.01859740933762948
scalar f35 = f33/f34
display "DC_pp = " %20.6f f35
* f36 = DC_per1000; expected 18.59740933762948
scalar f36 = f35*1000
display "DC_per1000 = " %20.6f f36
* f37 = DE_ev; expected 16000.0
quietly summarize value if role == "DE_ev"
scalar f37 = r(sum)
display "DE_ev = " %20.6f f37
* f38 = DE_pop; expected 1059952.0
quietly summarize value if role == "DE_pop"
scalar f38 = r(sum)
display "DE_pop = " %20.6f f38
* f39 = DE_pp; expected 0.015095023170860568
scalar f39 = f37/f38
display "DE_pp = " %20.6f f39
* f40 = DE_per1000; expected 15.095023170860568
scalar f40 = f39*1000
display "DE_per1000 = " %20.6f f40
* f41 = FL_ev; expected 450400.0
quietly summarize value if role == "FL_ev"
scalar f41 = r(sum)
display "FL_ev = " %20.6f f41
* f42 = FL_pop; expected 23462518.0
quietly summarize value if role == "FL_pop"
scalar f42 = r(sum)
display "FL_pop = " %20.6f f42
* f43 = FL_pp; expected 0.019196575576415114
scalar f43 = f41/f42
display "FL_pp = " %20.6f f43
* f44 = FL_per1000; expected 19.196575576415114
scalar f44 = f43*1000
display "FL_per1000 = " %20.6f f44
* f45 = GA_ev; expected 161200.0
quietly summarize value if role == "GA_ev"
scalar f45 = r(sum)
display "GA_ev = " %20.6f f45
* f46 = GA_pop; expected 11302748.0
quietly summarize value if role == "GA_pop"
scalar f46 = r(sum)
display "GA_pop = " %20.6f f46
* f47 = GA_pp; expected 0.01426201840472777
scalar f47 = f45/f46
display "GA_pp = " %20.6f f47
* f48 = GA_per1000; expected 14.26201840472777
scalar f48 = f47*1000
display "GA_per1000 = " %20.6f f48
* f49 = HI_ev; expected 35100.0
quietly summarize value if role == "HI_ev"
scalar f49 = r(sum)
display "HI_ev = " %20.6f f49
* f50 = HI_pop; expected 1432820.0
quietly summarize value if role == "HI_pop"
scalar f50 = r(sum)
display "HI_pop = " %20.6f f50
* f51 = HI_pp; expected 0.024497145489314778
scalar f51 = f49/f50
display "HI_pp = " %20.6f f51
* f52 = HI_per1000; expected 24.49714548931478
scalar f52 = f51*1000
display "HI_per1000 = " %20.6f f52
* f53 = IA_ev; expected 15100.0
quietly summarize value if role == "IA_ev"
scalar f53 = r(sum)
display "IA_ev = " %20.6f f53
* f54 = IA_pop; expected 3238387.0
quietly summarize value if role == "IA_pop"
scalar f54 = r(sum)
display "IA_pop = " %20.6f f54
* f55 = IA_pp; expected 0.004662815160757501
scalar f55 = f53/f54
display "IA_pp = " %20.6f f55
* f56 = IA_per1000; expected 4.662815160757501
scalar f56 = f55*1000
display "IA_per1000 = " %20.6f f56
* f57 = ID_ev; expected 14100.0
quietly summarize value if role == "ID_ev"
scalar f57 = r(sum)
display "ID_ev = " %20.6f f57
* f58 = ID_pop; expected 2029733.0
quietly summarize value if role == "ID_pop"
scalar f58 = r(sum)
display "ID_pop = " %20.6f f58
* f59 = ID_pp; expected 0.006946726490627092
scalar f59 = f57/f58
display "ID_pp = " %20.6f f59
* f60 = ID_per1000; expected 6.946726490627092
scalar f60 = f59*1000
display "ID_per1000 = " %20.6f f60
* f61 = IL_ev; expected 164900.0
quietly summarize value if role == "IL_ev"
scalar f61 = r(sum)
display "IL_ev = " %20.6f f61
* f62 = IL_pop; expected 12719141.0
quietly summarize value if role == "IL_pop"
scalar f62 = r(sum)
display "IL_pop = " %20.6f f62
* f63 = IL_pp; expected 0.01296471200374302
scalar f63 = f61/f62
display "IL_pp = " %20.6f f63
* f64 = IL_per1000; expected 12.964712003743019
scalar f64 = f63*1000
display "IL_per1000 = " %20.6f f64
* f65 = IN_ev; expected 47200.0
quietly summarize value if role == "IN_ev"
scalar f65 = r(sum)
display "IN_ev = " %20.6f f65
* f66 = IN_pop; expected 6973333.0
quietly summarize value if role == "IN_pop"
scalar f66 = r(sum)
display "IN_pop = " %20.6f f66
* f67 = IN_pp; expected 0.0067686427709676275
scalar f67 = f65/f66
display "IN_pp = " %20.6f f67
* f68 = IN_per1000; expected 6.768642770967627
scalar f68 = f67*1000
display "IN_per1000 = " %20.6f f68
* f69 = KS_ev; expected 18700.0
quietly summarize value if role == "KS_ev"
scalar f69 = r(sum)
display "KS_ev = " %20.6f f69
* f70 = KS_pop; expected 2977220.0
quietly summarize value if role == "KS_pop"
scalar f70 = r(sum)
display "KS_pop = " %20.6f f70
* f71 = KS_pp; expected 0.006281027267047783
scalar f71 = f69/f70
display "KS_pp = " %20.6f f71
* f72 = KS_per1000; expected 6.281027267047783
scalar f72 = f71*1000
display "KS_per1000 = " %20.6f f72
* f73 = KY_ev; expected 20700.0
quietly summarize value if role == "KY_ev"
scalar f73 = r(sum)
display "KY_ev = " %20.6f f73
* f74 = KY_pop; expected 4606864.0
quietly summarize value if role == "KY_pop"
scalar f74 = r(sum)
display "KY_pop = " %20.6f f74
* f75 = KY_pp; expected 0.004493295222086
scalar f75 = f73/f74
display "KY_pp = " %20.6f f75
* f76 = KY_per1000; expected 4.493295222086
scalar f76 = f75*1000
display "KY_per1000 = " %20.6f f76
* f77 = LA_ev; expected 22600.0
quietly summarize value if role == "LA_ev"
scalar f77 = r(sum)
display "LA_ev = " %20.6f f77
* f78 = LA_pop; expected 4618189.0
quietly summarize value if role == "LA_pop"
scalar f78 = r(sum)
display "LA_pop = " %20.6f f78
* f79 = LA_pp; expected 0.004893693177130689
scalar f79 = f77/f78
display "LA_pp = " %20.6f f79
* f80 = LA_per1000; expected 4.893693177130689
scalar f80 = f79*1000
display "LA_per1000 = " %20.6f f80
* f81 = MA_ev; expected 113900.0
quietly summarize value if role == "MA_ev"
scalar f81 = r(sum)
display "MA_ev = " %20.6f f81
* f82 = MA_pop; expected 7154084.0
quietly summarize value if role == "MA_pop"
scalar f82 = r(sum)
display "MA_pop = " %20.6f f82
* f83 = MA_pp; expected 0.015920976046688858
scalar f83 = f81/f82
display "MA_pp = " %20.6f f83
* f84 = MA_per1000; expected 15.920976046688857
scalar f84 = f83*1000
display "MA_per1000 = " %20.6f f84
* f85 = MD_ev; expected 120500.0
quietly summarize value if role == "MD_ev"
scalar f85 = r(sum)
display "MD_ev = " %20.6f f85
* f86 = MD_pop; expected 6265347.0
quietly summarize value if role == "MD_pop"
scalar f86 = r(sum)
display "MD_pop = " %20.6f f86
* f87 = MD_pp; expected 0.019232773539917262
scalar f87 = f85/f86
display "MD_pp = " %20.6f f87
* f88 = MD_per1000; expected 19.23277353991726
scalar f88 = f87*1000
display "MD_per1000 = " %20.6f f88
* f89 = ME_ev; expected 11900.0
quietly summarize value if role == "ME_ev"
scalar f89 = r(sum)
display "ME_ev = " %20.6f f89
* f90 = ME_pop; expected 1414874.0
quietly summarize value if role == "ME_pop"
scalar f90 = r(sum)
display "ME_pop = " %20.6f f90
* f91 = ME_pp; expected 0.008410642926507943
scalar f91 = f89/f90
display "ME_pp = " %20.6f f91
* f92 = ME_per1000; expected 8.410642926507943
scalar f92 = f91*1000
display "ME_per1000 = " %20.6f f92
* f93 = MI_ev; expected 112600.0
quietly summarize value if role == "MI_ev"
scalar f93 = r(sum)
display "MI_ev = " %20.6f f93
* f94 = MI_pop; expected 10127884.0
quietly summarize value if role == "MI_pop"
scalar f94 = r(sum)
display "MI_pop = " %20.6f f94
* f95 = MI_pp; expected 0.011117820859717588
scalar f95 = f93/f94
display "MI_pp = " %20.6f f95
* f96 = MI_per1000; expected 11.117820859717588
scalar f96 = f95*1000
display "MI_per1000 = " %20.6f f96
* f97 = MN_ev; expected 59800.0
quietly summarize value if role == "MN_ev"
scalar f97 = r(sum)
display "MN_ev = " %20.6f f97
* f98 = MN_pop; expected 5830405.0
quietly summarize value if role == "MN_pop"
scalar f98 = r(sum)
display "MN_pop = " %20.6f f98
* f99 = MN_pp; expected 0.010256577373269953
scalar f99 = f97/f98
display "MN_pp = " %20.6f f99
* f100 = MN_per1000; expected 10.256577373269952
scalar f100 = f99*1000
display "MN_per1000 = " %20.6f f100
* f101 = MO_ev; expected 43700.0
quietly summarize value if role == "MO_ev"
scalar f101 = r(sum)
display "MO_ev = " %20.6f f101
* f102 = MO_pop; expected 6270541.0
quietly summarize value if role == "MO_pop"
scalar f102 = r(sum)
display "MO_pop = " %20.6f f102
* f103 = MO_pp; expected 0.00696909564900381
scalar f103 = f101/f102
display "MO_pp = " %20.6f f103
* f104 = MO_per1000; expected 6.96909564900381
scalar f104 = f103*1000
display "MO_per1000 = " %20.6f f104
* f105 = MS_ev; expected 7200.0
quietly summarize value if role == "MS_ev"
scalar f105 = r(sum)
display "MS_ev = " %20.6f f105
* f106 = MS_pop; expected 2954160.0
quietly summarize value if role == "MS_pop"
scalar f106 = r(sum)
display "MS_pop = " %20.6f f106
* f107 = MS_pp; expected 0.0024372410431391664
scalar f107 = f105/f106
display "MS_pp = " %20.6f f107
* f108 = MS_per1000; expected 2.4372410431391662
scalar f108 = f107*1000
display "MS_per1000 = " %20.6f f108
* f109 = MT_ev; expected 6900.0
quietly summarize value if role == "MT_ev"
scalar f109 = r(sum)
display "MT_ev = " %20.6f f109
* f110 = MT_pop; expected 1144694.0
quietly summarize value if role == "MT_pop"
scalar f110 = r(sum)
display "MT_pop = " %20.6f f110
* f111 = MT_pp; expected 0.0060278117994852776
scalar f111 = f109/f110
display "MT_pp = " %20.6f f111
* f112 = MT_per1000; expected 6.027811799485278
scalar f112 = f111*1000
display "MT_per1000 = " %20.6f f112
* f113 = NC_ev; expected 121000.0
quietly summarize value if role == "NC_ev"
scalar f113 = r(sum)
display "NC_ev = " %20.6f f113
* f114 = NC_pop; expected 11197968.0
quietly summarize value if role == "NC_pop"
scalar f114 = r(sum)
display "NC_pop = " %20.6f f114
* f115 = NC_pp; expected 0.010805531860780456
scalar f115 = f113/f114
display "NC_pp = " %20.6f f115
* f116 = NC_per1000; expected 10.805531860780455
scalar f116 = f115*1000
display "NC_per1000 = " %20.6f f116
* f117 = ND_ev; expected 1900.0
quietly summarize value if role == "ND_ev"
scalar f117 = r(sum)
display "ND_ev = " %20.6f f117
* f118 = ND_pop; expected 799358.0
quietly summarize value if role == "ND_pop"
scalar f118 = r(sum)
display "ND_pop = " %20.6f f118
* f119 = ND_pp; expected 0.002376907468243265
scalar f119 = f117/f118
display "ND_pp = " %20.6f f119
* f120 = ND_per1000; expected 2.376907468243265
scalar f120 = f119*1000
display "ND_per1000 = " %20.6f f120
* f121 = NE_ev; expected 11800.0
quietly summarize value if role == "NE_ev"
scalar f121 = r(sum)
display "NE_ev = " %20.6f f121
* f122 = NE_pop; expected 2018006.0
quietly summarize value if role == "NE_pop"
scalar f122 = r(sum)
display "NE_pop = " %20.6f f122
* f123 = NE_pp; expected 0.005847356251666248
scalar f123 = f121/f122
display "NE_pp = " %20.6f f123
* f124 = NE_per1000; expected 5.847356251666248
scalar f124 = f123*1000
display "NE_per1000 = " %20.6f f124
* f125 = NH_ev; expected 16100.0
quietly summarize value if role == "NH_ev"
scalar f125 = r(sum)
display "NH_ev = " %20.6f f125
* f126 = NH_pop; expected 1415342.0
quietly summarize value if role == "NH_pop"
scalar f126 = r(sum)
display "NH_pop = " %20.6f f126
* f127 = NH_pp; expected 0.011375342496725173
scalar f127 = f125/f126
display "NH_pp = " %20.6f f127
* f128 = NH_per1000; expected 11.375342496725173
scalar f128 = f127*1000
display "NH_per1000 = " %20.6f f128
* f129 = NJ_ev; expected 210000.0
quietly summarize value if role == "NJ_ev"
scalar f129 = r(sum)
display "NJ_ev = " %20.6f f129
* f130 = NJ_pop; expected 9548215.0
quietly summarize value if role == "NJ_pop"
scalar f130 = r(sum)
display "NJ_pop = " %20.6f f130
* f131 = NJ_pp; expected 0.02199363964887678
scalar f131 = f129/f130
display "NJ_pp = " %20.6f f131
* f132 = NJ_per1000; expected 21.99363964887678
scalar f132 = f131*1000
display "NJ_per1000 = " %20.6f f132
* f133 = NM_ev; expected 16600.0
quietly summarize value if role == "NM_ev"
scalar f133 = r(sum)
display "NM_ev = " %20.6f f133
* f134 = NM_pop; expected 2125498.0
quietly summarize value if role == "NM_pop"
scalar f134 = r(sum)
display "NM_pop = " %20.6f f134
* f135 = NM_pp; expected 0.00780993442477951
scalar f135 = f133/f134
display "NM_pp = " %20.6f f135
* f136 = NM_per1000; expected 7.80993442477951
scalar f136 = f135*1000
display "NM_per1000 = " %20.6f f136
* f137 = NV_ev; expected 85600.0
quietly summarize value if role == "NV_ev"
scalar f137 = r(sum)
display "NV_ev = " %20.6f f137
* f138 = NV_pop; expected 3282188.0
quietly summarize value if role == "NV_pop"
scalar f138 = r(sum)
display "NV_pop = " %20.6f f138
* f139 = NV_pp; expected 0.026080163598185113
scalar f139 = f137/f138
display "NV_pp = " %20.6f f139
* f140 = NV_per1000; expected 26.080163598185113
scalar f140 = f139*1000
display "NV_per1000 = " %20.6f f140
* f141 = NY_ev; expected 209300.0
quietly summarize value if role == "NY_ev"
scalar f141 = r(sum)
display "NY_ev = " %20.6f f141
* f142 = NY_pop; expected 20002427.0
quietly summarize value if role == "NY_pop"
scalar f142 = r(sum)
display "NY_pop = " %20.6f f142
* f143 = NY_pp; expected 0.010463730226337033
scalar f143 = f141/f142
display "NY_pp = " %20.6f f143
* f144 = NY_per1000; expected 10.463730226337033
scalar f144 = f143*1000
display "NY_per1000 = " %20.6f f144
* f145 = OH_ev; expected 94200.0
quietly summarize value if role == "OH_ev"
scalar f145 = r(sum)
display "OH_ev = " %20.6f f145
* f146 = OH_pop; expected 11900510.0
quietly summarize value if role == "OH_pop"
scalar f146 = r(sum)
display "OH_pop = " %20.6f f146
* f147 = OH_pp; expected 0.007915627145391247
scalar f147 = f145/f146
display "OH_pp = " %20.6f f147
* f148 = OH_per1000; expected 7.915627145391247
scalar f148 = f147*1000
display "OH_per1000 = " %20.6f f148
* f149 = OK_ev; expected 26800.0
quietly summarize value if role == "OK_ev"
scalar f149 = r(sum)
display "OK_ev = " %20.6f f149
* f150 = OK_pop; expected 4123288.0
quietly summarize value if role == "OK_pop"
scalar f150 = r(sum)
display "OK_pop = " %20.6f f150
* f151 = OK_pp; expected 0.006499667255840485
scalar f151 = f149/f150
display "OK_pp = " %20.6f f151
* f152 = OK_per1000; expected 6.499667255840484
scalar f152 = f151*1000
display "OK_per1000 = " %20.6f f152
* f153 = OR_ev; expected 98000.0
quietly summarize value if role == "OR_ev"
scalar f153 = r(sum)
display "OR_ev = " %20.6f f153
* f154 = OR_pop; expected 4273586.0
quietly summarize value if role == "OR_pop"
scalar f154 = r(sum)
display "OR_pop = " %20.6f f154
* f155 = OR_pp; expected 0.0229315614568187
scalar f155 = f153/f154
display "OR_pp = " %20.6f f155
* f156 = OR_per1000; expected 22.931561456818702
scalar f156 = f155*1000
display "OR_per1000 = " %20.6f f156
* f157 = PA_ev; expected 113400.0
quietly summarize value if role == "PA_ev"
scalar f157 = r(sum)
display "PA_ev = " %20.6f f157
* f158 = PA_pop; expected 13059432.0
quietly summarize value if role == "PA_pop"
scalar f158 = r(sum)
display "PA_pop = " %20.6f f158
* f159 = PA_pp; expected 0.008683379185250936
scalar f159 = f157/f158
display "PA_pp = " %20.6f f159
* f160 = PA_per1000; expected 8.683379185250935
scalar f160 = f159*1000
display "PA_per1000 = " %20.6f f160
* f161 = RI_ev; expected 9800.0
quietly summarize value if role == "RI_ev"
scalar f161 = r(sum)
display "RI_ev = " %20.6f f161
* f162 = RI_pop; expected 1114521.0
quietly summarize value if role == "RI_pop"
scalar f162 = r(sum)
display "RI_pop = " %20.6f f162
* f163 = RI_pp; expected 0.008793015115910782
scalar f163 = f161/f162
display "RI_pp = " %20.6f f163
* f164 = RI_per1000; expected 8.793015115910782
scalar f164 = f163*1000
display "RI_per1000 = " %20.6f f164
* f165 = SC_ev; expected 35700.0
quietly summarize value if role == "SC_ev"
scalar f165 = r(sum)
display "SC_ev = " %20.6f f165
* f166 = SC_pop; expected 5570274.0
quietly summarize value if role == "SC_pop"
scalar f166 = r(sum)
display "SC_pop = " %20.6f f166
* f167 = SC_pp; expected 0.006409020453930991
scalar f167 = f165/f166
display "SC_pp = " %20.6f f167
* f168 = SC_per1000; expected 6.409020453930991
scalar f168 = f167*1000
display "SC_per1000 = " %20.6f f168
* f169 = SD_ev; expected 3000.0
quietly summarize value if role == "SD_ev"
scalar f169 = r(sum)
display "SD_ev = " %20.6f f169
* f170 = SD_pop; expected 935094.0
quietly summarize value if role == "SD_pop"
scalar f170 = r(sum)
display "SD_pop = " %20.6f f170
* f171 = SD_pp; expected 0.0032082336107385995
scalar f171 = f169/f170
display "SD_pp = " %20.6f f171
* f172 = SD_per1000; expected 3.2082336107385996
scalar f172 = f171*1000
display "SD_per1000 = " %20.6f f172
* f173 = TN_ev; expected 55400.0
quietly summarize value if role == "TN_ev"
scalar f173 = r(sum)
display "TN_ev = " %20.6f f173
* f174 = TN_pop; expected 7315076.0
quietly summarize value if role == "TN_pop"
scalar f174 = r(sum)
display "TN_pop = " %20.6f f174
* f175 = TN_pp; expected 0.0075734004677463366
scalar f175 = f173/f174
display "TN_pp = " %20.6f f175
* f176 = TN_per1000; expected 7.573400467746336
scalar f176 = f175*1000
display "TN_per1000 = " %20.6f f176
* f177 = TX_ev; expected 387400.0
quietly summarize value if role == "TX_ev"
scalar f177 = r(sum)
display "TX_ev = " %20.6f f177
* f178 = TX_pop; expected 31709821.0
quietly summarize value if role == "TX_pop"
scalar f178 = r(sum)
display "TX_pop = " %20.6f f178
* f179 = TX_pp; expected 0.012217035220728619
scalar f179 = f177/f178
display "TX_pp = " %20.6f f179
* f180 = TX_per1000; expected 12.217035220728619
scalar f180 = f179*1000
display "TX_per1000 = " %20.6f f180
* f181 = UT_ev; expected 68400.0
quietly summarize value if role == "UT_ev"
scalar f181 = r(sum)
display "UT_ev = " %20.6f f181
* f182 = UT_pop; expected 3538904.0
quietly summarize value if role == "UT_pop"
scalar f182 = r(sum)
display "UT_pop = " %20.6f f182
* f183 = UT_pp; expected 0.019328017940017587
scalar f183 = f181/f182
display "UT_pp = " %20.6f f183
* f184 = UT_per1000; expected 19.328017940017588
scalar f184 = f183*1000
display "UT_per1000 = " %20.6f f184
* f185 = VA_ev; expected 134900.0
quietly summarize value if role == "VA_ev"
scalar f185 = r(sum)
display "VA_ev = " %20.6f f185
* f186 = VA_pop; expected 8880107.0
quietly summarize value if role == "VA_pop"
scalar f186 = r(sum)
display "VA_pop = " %20.6f f186
* f187 = VA_pp; expected 0.015191258393620708
scalar f187 = f185/f186
display "VA_pp = " %20.6f f187
* f188 = VA_per1000; expected 15.191258393620709
scalar f188 = f187*1000
display "VA_per1000 = " %20.6f f188
* f189 = VT_ev; expected 11900.0
quietly summarize value if role == "VT_ev"
scalar f189 = r(sum)
display "VT_ev = " %20.6f f189
* f190 = VT_pop; expected 644663.0
quietly summarize value if role == "VT_pop"
scalar f190 = r(sum)
display "VT_pop = " %20.6f f190
* f191 = VT_pp; expected 0.018459257007149472
scalar f191 = f189/f190
display "VT_pp = " %20.6f f191
* f192 = VT_per1000; expected 18.45925700714947
scalar f192 = f191*1000
display "VT_per1000 = " %20.6f f192
* f193 = WA_ev; expected 236400.0
quietly summarize value if role == "WA_ev"
scalar f193 = r(sum)
display "WA_ev = " %20.6f f193
* f194 = WA_pop; expected 8001020.0
quietly summarize value if role == "WA_pop"
scalar f194 = r(sum)
display "WA_pop = " %20.6f f194
* f195 = WA_pp; expected 0.02954623285531095
scalar f195 = f193/f194
display "WA_pp = " %20.6f f195
* f196 = WA_per1000; expected 29.54623285531095
scalar f196 = f195*1000
display "WA_per1000 = " %20.6f f196
* f197 = WI_ev; expected 41900.0
quietly summarize value if role == "WI_ev"
scalar f197 = r(sum)
display "WI_ev = " %20.6f f197
* f198 = WI_pop; expected 5972787.0
quietly summarize value if role == "WI_pop"
scalar f198 = r(sum)
display "WI_pop = " %20.6f f198
* f199 = WI_pp; expected 0.0070151505486467204
scalar f199 = f197/f198
display "WI_pp = " %20.6f f199
* f200 = WI_per1000; expected 7.01515054864672
scalar f200 = f199*1000
display "WI_per1000 = " %20.6f f200
* f201 = WV_ev; expected 5000.0
quietly summarize value if role == "WV_ev"
scalar f201 = r(sum)
display "WV_ev = " %20.6f f201
* f202 = WV_pop; expected 1766147.0
quietly summarize value if role == "WV_pop"
scalar f202 = r(sum)
display "WV_pop = " %20.6f f202
* f203 = WV_pp; expected 0.002831021426868771
scalar f203 = f201/f202
display "WV_pp = " %20.6f f203
* f204 = WV_per1000; expected 2.8310214268687712
scalar f204 = f203*1000
display "WV_per1000 = " %20.6f f204
* f205 = WY_ev; expected 1900.0
quietly summarize value if role == "WY_ev"
scalar f205 = r(sum)
display "WY_ev = " %20.6f f205
* f206 = WY_pop; expected 588753.0
quietly summarize value if role == "WY_pop"
scalar f206 = r(sum)
display "WY_pop = " %20.6f f206
* f207 = WY_pp; expected 0.0032271597766805435
scalar f207 = f205/f206
display "WY_pp = " %20.6f f207
* f208 = WY_per1000; expected 3.2271597766805433
scalar f208 = f207*1000
display "WY_per1000 = " %20.6f f208
