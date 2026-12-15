* Reprint the figures of question q184 of chain 920 from q184.csv (Stata; not run here).
* In which states do businesses buy far more electricity than five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q184.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_21; expected 1883961.1
quietly summarize value if role == "AK_21"
scalar f1 = r(sum)
display "AK_21 = " %20.6f f1
* f2 = AK_26; expected 1997084.13
quietly summarize value if role == "AK_26"
scalar f2 = r(sum)
display "AK_26 = " %20.6f f2
* f3 = AK_pct; expected 6.004531091432819
scalar f3 = (f2/f1-1)*100
display "AK_pct = " %20.6f f3
* f4 = AK_add; expected 113123.0299999998
scalar f4 = f2-f1
display "AK_add = " %20.6f f4
* f5 = AL_21; expected 16729108.18
quietly summarize value if role == "AL_21"
scalar f5 = r(sum)
display "AL_21 = " %20.6f f5
* f6 = AL_26; expected 18082569.42
quietly summarize value if role == "AL_26"
scalar f6 = r(sum)
display "AL_26 = " %20.6f f6
* f7 = AL_pct; expected 8.090456618710217
scalar f7 = (f6/f5-1)*100
display "AL_pct = " %20.6f f7
* f8 = AL_add; expected 1353461.240000002
scalar f8 = f6-f5
display "AL_add = " %20.6f f8
* f9 = AR_21; expected 8804748.870000001
quietly summarize value if role == "AR_21"
scalar f9 = r(sum)
display "AR_21 = " %20.6f f9
* f10 = AR_26; expected 9361753.74
quietly summarize value if role == "AR_26"
scalar f10 = r(sum)
display "AR_26 = " %20.6f f10
* f11 = AR_pct; expected 6.326186904635689
scalar f11 = (f10/f9-1)*100
display "AR_pct = " %20.6f f11
* f12 = AR_add; expected 557004.8699999992
scalar f12 = f10-f9
display "AR_add = " %20.6f f12
* f13 = AZ_21; expected 23146759.45
quietly summarize value if role == "AZ_21"
scalar f13 = r(sum)
display "AZ_21 = " %20.6f f13
* f14 = AZ_26; expected 32637610.75
quietly summarize value if role == "AZ_26"
scalar f14 = r(sum)
display "AZ_26 = " %20.6f f14
* f15 = AZ_pct; expected 41.00293745438306
scalar f15 = (f14/f13-1)*100
display "AZ_pct = " %20.6f f15
* f16 = AZ_add; expected 9490851.3
scalar f16 = f14-f13
display "AZ_add = " %20.6f f16
* f17 = CA_21; expected 80426684.0
quietly summarize value if role == "CA_21"
scalar f17 = r(sum)
display "CA_21 = " %20.6f f17
* f18 = CA_26; expected 85292590.87
quietly summarize value if role == "CA_26"
scalar f18 = r(sum)
display "CA_26 = " %20.6f f18
* f19 = CA_pct; expected 6.050114996659572
scalar f19 = (f18/f17-1)*100
display "CA_pct = " %20.6f f19
* f20 = CA_add; expected 4865906.870000005
scalar f20 = f18-f17
display "CA_add = " %20.6f f20
* f21 = CO_21; expected 15627896.31
quietly summarize value if role == "CO_21"
scalar f21 = r(sum)
display "CO_21 = " %20.6f f21
* f22 = CO_26; expected 16399858.61
quietly summarize value if role == "CO_26"
scalar f22 = r(sum)
display "CO_26 = " %20.6f f22
* f23 = CO_pct; expected 4.939643088788825
scalar f23 = (f22/f21-1)*100
display "CO_pct = " %20.6f f23
* f24 = CO_add; expected 771962.2999999989
scalar f24 = f22-f21
display "CO_add = " %20.6f f24
* f25 = CT_21; expected 8920369.6
quietly summarize value if role == "CT_21"
scalar f25 = r(sum)
display "CT_21 = " %20.6f f25
* f26 = CT_26; expected 8836859.38
quietly summarize value if role == "CT_26"
scalar f26 = r(sum)
display "CT_26 = " %20.6f f26
* f27 = CT_pct; expected -0.9361744383326709
scalar f27 = (f26/f25-1)*100
display "CT_pct = " %20.6f f27
* f28 = CT_add; expected -83510.21999999881
scalar f28 = f26-f25
display "CT_add = " %20.6f f28
* f29 = DC_21; expected 5280909.53
quietly summarize value if role == "DC_21"
scalar f29 = r(sum)
display "DC_21 = " %20.6f f29
* f30 = DC_26; expected 5404135.37
quietly summarize value if role == "DC_26"
scalar f30 = r(sum)
display "DC_26 = " %20.6f f30
* f31 = DC_pct; expected 2.333420773447714
scalar f31 = (f30/f29-1)*100
display "DC_pct = " %20.6f f31
* f32 = DC_add; expected 123225.83999999985
scalar f32 = f30-f29
display "DC_add = " %20.6f f32
* f33 = DE_21; expected 3193947.29
quietly summarize value if role == "DE_21"
scalar f33 = r(sum)
display "DE_21 = " %20.6f f33
* f34 = DE_26; expected 3258683.29
quietly summarize value if role == "DE_26"
scalar f34 = r(sum)
display "DE_26 = " %20.6f f34
* f35 = DE_pct; expected 2.0268336989368363
scalar f35 = (f34/f33-1)*100
display "DE_pct = " %20.6f f35
* f36 = DE_add; expected 64736.0
scalar f36 = f34-f33
display "DE_add = " %20.6f f36
* f37 = FL_21; expected 71186392.85
quietly summarize value if role == "FL_21"
scalar f37 = r(sum)
display "FL_21 = " %20.6f f37
* f38 = FL_26; expected 78237005.34
quietly summarize value if role == "FL_26"
scalar f38 = r(sum)
display "FL_26 = " %20.6f f38
* f39 = FL_pct; expected 9.904438485676149
scalar f39 = (f38/f37-1)*100
display "FL_pct = " %20.6f f39
* f40 = FL_add; expected 7050612.49000001
scalar f40 = f38-f37
display "FL_add = " %20.6f f40
* f41 = GA_21; expected 34940650.44
quietly summarize value if role == "GA_21"
scalar f41 = r(sum)
display "GA_21 = " %20.6f f41
* f42 = GA_26; expected 46708833.94
quietly summarize value if role == "GA_26"
scalar f42 = r(sum)
display "GA_26 = " %20.6f f42
* f43 = GA_pct; expected 33.68049349913591
scalar f43 = (f42/f41-1)*100
display "GA_pct = " %20.6f f43
* f44 = GA_add; expected 11768183.5
scalar f44 = f42-f41
display "GA_add = " %20.6f f44
* f45 = HI_21; expected 2072926.47
quietly summarize value if role == "HI_21"
scalar f45 = r(sum)
display "HI_21 = " %20.6f f45
* f46 = HI_26; expected 2051418.91
quietly summarize value if role == "HI_26"
scalar f46 = r(sum)
display "HI_26 = " %20.6f f46
* f47 = HI_pct; expected -1.0375457263566146
scalar f47 = (f46/f45-1)*100
display "HI_pct = " %20.6f f47
* f48 = HI_add; expected -21507.560000000056
scalar f48 = f46-f45
display "HI_add = " %20.6f f48
* f49 = IA_21; expected 9095529.43
quietly summarize value if role == "IA_21"
scalar f49 = r(sum)
display "IA_21 = " %20.6f f49
* f50 = IA_26; expected 10341144.67
quietly summarize value if role == "IA_26"
scalar f50 = r(sum)
display "IA_26 = " %20.6f f50
* f51 = IA_pct; expected 13.694807428048762
scalar f51 = (f50/f49-1)*100
display "IA_pct = " %20.6f f51
* f52 = IA_add; expected 1245615.2400000002
scalar f52 = f50-f49
display "IA_add = " %20.6f f52
* f53 = ID_21; expected 4977778.1
quietly summarize value if role == "ID_21"
scalar f53 = r(sum)
display "ID_21 = " %20.6f f53
* f54 = ID_26; expected 5508306.9399999995
quietly summarize value if role == "ID_26"
scalar f54 = r(sum)
display "ID_26 = " %20.6f f54
* f55 = ID_pct; expected 10.657944756516958
scalar f55 = (f54/f53-1)*100
display "ID_pct = " %20.6f f55
* f56 = ID_add; expected 530528.8399999999
scalar f56 = f54-f53
display "ID_add = " %20.6f f56
* f57 = IL_21; expected 35653792.72
quietly summarize value if role == "IL_21"
scalar f57 = r(sum)
display "IL_21 = " %20.6f f57
* f58 = IL_26; expected 35181218.19
quietly summarize value if role == "IL_26"
scalar f58 = r(sum)
display "IL_26 = " %20.6f f58
* f59 = IL_pct; expected -1.3254537426390267
scalar f59 = (f58/f57-1)*100
display "IL_pct = " %20.6f f59
* f60 = IL_add; expected -472574.5300000012
scalar f60 = f58-f57
display "IL_add = " %20.6f f60
* f61 = IN_21; expected 17486427.95
quietly summarize value if role == "IN_21"
scalar f61 = r(sum)
display "IN_21 = " %20.6f f61
* f62 = IN_26; expected 21870876.8
quietly summarize value if role == "IN_26"
scalar f62 = r(sum)
display "IN_26 = " %20.6f f62
* f63 = IN_pct; expected 25.073439026751032
scalar f63 = (f62/f61-1)*100
display "IN_pct = " %20.6f f63
* f64 = IN_add; expected 4384448.8500000015
scalar f64 = f62-f61
display "IN_add = " %20.6f f64
* f65 = KS_21; expected 11757928.56
quietly summarize value if role == "KS_21"
scalar f65 = r(sum)
display "KS_21 = " %20.6f f65
* f66 = KS_26; expected 13081920.66
quietly summarize value if role == "KS_26"
scalar f66 = r(sum)
display "KS_26 = " %20.6f f66
* f67 = KS_pct; expected 11.260419666982568
scalar f67 = (f66/f65-1)*100
display "KS_pct = " %20.6f f67
* f68 = KS_add; expected 1323992.0999999996
scalar f68 = f66-f65
display "KS_add = " %20.6f f68
* f69 = KY_21; expected 14287916.5
quietly summarize value if role == "KY_21"
scalar f69 = r(sum)
display "KY_21 = " %20.6f f69
* f70 = KY_26; expected 15984906.99
quietly summarize value if role == "KY_26"
scalar f70 = r(sum)
display "KY_26 = " %20.6f f70
* f71 = KY_pct; expected 11.87710251526175
scalar f71 = (f70/f69-1)*100
display "KY_pct = " %20.6f f71
* f72 = KY_add; expected 1696990.4900000002
scalar f72 = f70-f69
display "KY_add = " %20.6f f72
* f73 = LA_21; expected 17062429.79
quietly summarize value if role == "LA_21"
scalar f73 = r(sum)
display "LA_21 = " %20.6f f73
* f74 = LA_26; expected 18524704.08
quietly summarize value if role == "LA_26"
scalar f74 = r(sum)
display "LA_26 = " %20.6f f74
* f75 = LA_pct; expected 8.570140993969178
scalar f75 = (f74/f73-1)*100
display "LA_pct = " %20.6f f75
* f76 = LA_add; expected 1462274.289999999
scalar f76 = f74-f73
display "LA_add = " %20.6f f76
* f77 = MA_21; expected 18205106.18
quietly summarize value if role == "MA_21"
scalar f77 = r(sum)
display "MA_21 = " %20.6f f77
* f78 = MA_26; expected 18602356.52
quietly summarize value if role == "MA_26"
scalar f78 = r(sum)
display "MA_26 = " %20.6f f78
* f79 = MA_pct; expected 2.1820819723447515
scalar f79 = (f78/f77-1)*100
display "MA_pct = " %20.6f f79
* f80 = MA_add; expected 397250.33999999985
scalar f80 = f78-f77
display "MA_add = " %20.6f f80
* f81 = MD_21; expected 20867532.1
quietly summarize value if role == "MD_21"
scalar f81 = r(sum)
display "MD_21 = " %20.6f f81
* f82 = MD_26; expected 21222694.84
quietly summarize value if role == "MD_26"
scalar f82 = r(sum)
display "MD_26 = " %20.6f f82
* f83 = MD_pct; expected 1.7019872704544525
scalar f83 = (f82/f81-1)*100
display "MD_pct = " %20.6f f83
* f84 = MD_add; expected 355162.73999999836
scalar f84 = f82-f81
display "MD_add = " %20.6f f84
* f85 = ME_21; expected 2990905.85
quietly summarize value if role == "ME_21"
scalar f85 = r(sum)
display "ME_21 = " %20.6f f85
* f86 = ME_26; expected 3052565.31
quietly summarize value if role == "ME_26"
scalar f86 = r(sum)
display "ME_26 = " %20.6f f86
* f87 = ME_pct; expected 2.061564726285181
scalar f87 = (f86/f85-1)*100
display "ME_pct = " %20.6f f87
* f88 = ME_add; expected 61659.45999999996
scalar f88 = f86-f85
display "ME_add = " %20.6f f88
* f89 = MI_21; expected 28084276.9
quietly summarize value if role == "MI_21"
scalar f89 = r(sum)
display "MI_21 = " %20.6f f89
* f90 = MI_26; expected 28580360.89
quietly summarize value if role == "MI_26"
scalar f90 = r(sum)
display "MI_26 = " %20.6f f90
* f91 = MI_pct; expected 1.766411831667991
scalar f91 = (f90/f89-1)*100
display "MI_pct = " %20.6f f91
* f92 = MI_add; expected 496083.9900000021
scalar f92 = f90-f89
display "MI_add = " %20.6f f92
* f93 = MN_21; expected 16682039.3
quietly summarize value if role == "MN_21"
scalar f93 = r(sum)
display "MN_21 = " %20.6f f93
* f94 = MN_26; expected 17990414.47
quietly summarize value if role == "MN_26"
scalar f94 = r(sum)
display "MN_26 = " %20.6f f94
* f95 = MN_pct; expected 7.843016950571502
scalar f95 = (f94/f93-1)*100
display "MN_pct = " %20.6f f95
* f96 = MN_add; expected 1308375.169999998
scalar f96 = f94-f93
display "MN_add = " %20.6f f96
* f97 = MO_21; expected 22205498.14
quietly summarize value if role == "MO_21"
scalar f97 = r(sum)
display "MO_21 = " %20.6f f97
* f98 = MO_26; expected 24306402.88
quietly summarize value if role == "MO_26"
scalar f98 = r(sum)
display "MO_26 = " %20.6f f98
* f99 = MO_pct; expected 9.461191668632374
scalar f99 = (f98/f97-1)*100
display "MO_pct = " %20.6f f99
* f100 = MO_add; expected 2100904.7399999984
scalar f100 = f98-f97
display "MO_add = " %20.6f f100
* f101 = MS_21; expected 10432518.07
quietly summarize value if role == "MS_21"
scalar f101 = r(sum)
display "MS_21 = " %20.6f f101
* f102 = MS_26; expected 11246692.58
quietly summarize value if role == "MS_26"
scalar f102 = r(sum)
display "MS_26 = " %20.6f f102
* f103 = MS_pct; expected 7.804199374849485
scalar f103 = (f102/f101-1)*100
display "MS_pct = " %20.6f f103
* f104 = MS_add; expected 814174.5099999998
scalar f104 = f102-f101
display "MS_add = " %20.6f f104
* f105 = MT_21; expected 3707174.1799999997
quietly summarize value if role == "MT_21"
scalar f105 = r(sum)
display "MT_21 = " %20.6f f105
* f106 = MT_26; expected 3882494.93
quietly summarize value if role == "MT_26"
scalar f106 = r(sum)
display "MT_26 = " %20.6f f106
* f107 = MT_pct; expected 4.729228827332865
scalar f107 = (f106/f105-1)*100
display "MT_pct = " %20.6f f107
* f108 = MT_add; expected 175320.75000000047
scalar f108 = f106-f105
display "MT_add = " %20.6f f108
* f109 = NC_21; expected 36488898.34
quietly summarize value if role == "NC_21"
scalar f109 = r(sum)
display "NC_21 = " %20.6f f109
* f110 = NC_26; expected 39748501.019999996
quietly summarize value if role == "NC_26"
scalar f110 = r(sum)
display "NC_26 = " %20.6f f110
* f111 = NC_pct; expected 8.933135359767054
scalar f111 = (f110/f109-1)*100
display "NC_pct = " %20.6f f111
* f112 = NC_add; expected 3259602.6799999923
scalar f112 = f110-f109
display "NC_add = " %20.6f f112
* f113 = ND_21; expected 5046355.83
quietly summarize value if role == "ND_21"
scalar f113 = r(sum)
display "ND_21 = " %20.6f f113
* f114 = ND_26; expected 8557541.96
quietly summarize value if role == "ND_26"
scalar f114 = r(sum)
display "ND_26 = " %20.6f f114
* f115 = ND_pct; expected 69.57864740980821
scalar f115 = (f114/f113-1)*100
display "ND_pct = " %20.6f f115
* f116 = ND_add; expected 3511186.130000001
scalar f116 = f114-f113
display "ND_add = " %20.6f f116
* f117 = NE_21; expected 6989625.5200000005
quietly summarize value if role == "NE_21"
scalar f117 = r(sum)
display "NE_21 = " %20.6f f117
* f118 = NE_26; expected 13326159.96
quietly summarize value if role == "NE_26"
scalar f118 = r(sum)
display "NE_26 = " %20.6f f118
* f119 = NE_pct; expected 90.65627939392095
scalar f119 = (f118/f117-1)*100
display "NE_pct = " %20.6f f119
* f120 = NE_add; expected 6336534.44
scalar f120 = f118-f117
display "NE_add = " %20.6f f120
* f121 = NH_21; expected 3106402.04
quietly summarize value if role == "NH_21"
scalar f121 = r(sum)
display "NH_21 = " %20.6f f121
* f122 = NH_26; expected 3262315.03
quietly summarize value if role == "NH_26"
scalar f122 = r(sum)
display "NH_26 = " %20.6f f122
* f123 = NH_pct; expected 5.019086003433082
scalar f123 = (f122/f121-1)*100
display "NH_pct = " %20.6f f123
* f124 = NH_add; expected 155912.98999999976
scalar f124 = f122-f121
display "NH_add = " %20.6f f124
* f125 = NJ_21; expected 27472282.25
quietly summarize value if role == "NJ_21"
scalar f125 = r(sum)
display "NJ_21 = " %20.6f f125
* f126 = NJ_26; expected 28352907.75
quietly summarize value if role == "NJ_26"
scalar f126 = r(sum)
display "NJ_26 = " %20.6f f126
* f127 = NJ_pct; expected 3.205505432662048
scalar f127 = (f126/f125-1)*100
display "NJ_pct = " %20.6f f127
* f128 = NJ_add; expected 880625.5
scalar f128 = f126-f125
display "NJ_add = " %20.6f f128
* f129 = NM_21; expected 6606745.45
quietly summarize value if role == "NM_21"
scalar f129 = r(sum)
display "NM_21 = " %20.6f f129
* f130 = NM_26; expected 7164297.03
quietly summarize value if role == "NM_26"
scalar f130 = r(sum)
display "NM_26 = " %20.6f f130
* f131 = NM_pct; expected 8.439126105577444
scalar f131 = (f130/f129-1)*100
display "NM_pct = " %20.6f f131
* f132 = NM_add; expected 557551.5800000001
scalar f132 = f130-f129
display "NM_add = " %20.6f f132
* f133 = NV_21; expected 9534372.28
quietly summarize value if role == "NV_21"
scalar f133 = r(sum)
display "NV_21 = " %20.6f f133
* f134 = NV_26; expected 11728965.23
quietly summarize value if role == "NV_26"
scalar f134 = r(sum)
display "NV_26 = " %20.6f f134
* f135 = NV_pct; expected 23.017697290922246
scalar f135 = (f134/f133-1)*100
display "NV_pct = " %20.6f f135
* f136 = NV_add; expected 2194592.950000001
scalar f136 = f134-f133
display "NV_add = " %20.6f f136
* f137 = NY_21; expected 52925040.21
quietly summarize value if role == "NY_21"
scalar f137 = r(sum)
display "NY_21 = " %20.6f f137
* f138 = NY_26; expected 55100387.74
quietly summarize value if role == "NY_26"
scalar f138 = r(sum)
display "NY_26 = " %20.6f f138
* f139 = NY_pct; expected 4.110242564518596
scalar f139 = (f138/f137-1)*100
display "NY_pct = " %20.6f f139
* f140 = NY_add; expected 2175347.530000001
scalar f140 = f138-f137
display "NY_add = " %20.6f f140
* f141 = OH_21; expected 34029646.47
quietly summarize value if role == "OH_21"
scalar f141 = r(sum)
display "OH_21 = " %20.6f f141
* f142 = OH_26; expected 49198964.7
quietly summarize value if role == "OH_26"
scalar f142 = r(sum)
display "OH_26 = " %20.6f f142
* f143 = OH_pct; expected 44.57677291291591
scalar f143 = (f142/f141-1)*100
display "OH_pct = " %20.6f f143
* f144 = OH_add; expected 15169318.230000004
scalar f144 = f142-f141
display "OH_add = " %20.6f f144
* f145 = OK_21; expected 15372647.83
quietly summarize value if role == "OK_21"
scalar f145 = r(sum)
display "OK_21 = " %20.6f f145
* f146 = OK_26; expected 21820246.59
quietly summarize value if role == "OK_26"
scalar f146 = r(sum)
display "OK_26 = " %20.6f f146
* f147 = OK_pct; expected 41.94201826062387
scalar f147 = (f146/f145-1)*100
display "OK_pct = " %20.6f f147
* f148 = OK_add; expected 6447598.76
scalar f148 = f146-f145
display "OK_add = " %20.6f f148
* f149 = OR_21; expected 12363449.83
quietly summarize value if role == "OR_21"
scalar f149 = r(sum)
display "OR_21 = " %20.6f f149
* f150 = OR_26; expected 21573613.06
quietly summarize value if role == "OR_26"
scalar f150 = r(sum)
display "OR_26 = " %20.6f f150
* f151 = OR_pct; expected 74.49509122972677
scalar f151 = (f150/f149-1)*100
display "OR_pct = " %20.6f f151
* f152 = OR_add; expected 9210163.229999999
scalar f152 = f150-f149
display "OR_add = " %20.6f f152
* f153 = PA_21; expected 28094963.75
quietly summarize value if role == "PA_21"
scalar f153 = r(sum)
display "PA_21 = " %20.6f f153
* f154 = PA_26; expected 30799046.54
quietly summarize value if role == "PA_26"
scalar f154 = r(sum)
display "PA_26 = " %20.6f f154
* f155 = PA_pct; expected 9.624795440428358
scalar f155 = (f154/f153-1)*100
display "PA_pct = " %20.6f f155
* f156 = PA_add; expected 2704082.789999999
scalar f156 = f154-f153
display "PA_add = " %20.6f f156
* f157 = RI_21; expected 2747616.33
quietly summarize value if role == "RI_21"
scalar f157 = r(sum)
display "RI_21 = " %20.6f f157
* f158 = RI_26; expected 2801277.57
quietly summarize value if role == "RI_26"
scalar f158 = r(sum)
display "RI_26 = " %20.6f f158
* f159 = RI_pct; expected 1.9530106665219815
scalar f159 = (f158/f157-1)*100
display "RI_pct = " %20.6f f159
* f160 = RI_add; expected 53661.23999999976
scalar f160 = f158-f157
display "RI_add = " %20.6f f160
* f161 = SC_21; expected 16258502.540000001
quietly summarize value if role == "SC_21"
scalar f161 = r(sum)
display "SC_21 = " %20.6f f161
* f162 = SC_26; expected 21468272.650000002
quietly summarize value if role == "SC_26"
scalar f162 = r(sum)
display "SC_26 = " %20.6f f162
* f163 = SC_pct; expected 32.04335760432215
scalar f163 = (f162/f161-1)*100
display "SC_pct = " %20.6f f163
* f164 = SC_add; expected 5209770.110000001
scalar f164 = f162-f161
display "SC_add = " %20.6f f164
* f165 = SD_21; expected 3626622.08
quietly summarize value if role == "SD_21"
scalar f165 = r(sum)
display "SD_21 = " %20.6f f165
* f166 = SD_26; expected 4122673.77
quietly summarize value if role == "SD_26"
scalar f166 = r(sum)
display "SD_26 = " %20.6f f166
* f167 = SD_pct; expected 13.678064023698887
scalar f167 = (f166/f165-1)*100
display "SD_pct = " %20.6f f167
* f168 = SD_add; expected 496051.68999999994
scalar f168 = f166-f165
display "SD_add = " %20.6f f168
* f169 = TN_21; expected 26683122.06
quietly summarize value if role == "TN_21"
scalar f169 = r(sum)
display "TN_21 = " %20.6f f169
* f170 = TN_26; expected 28561826.91
quietly summarize value if role == "TN_26"
scalar f170 = r(sum)
display "TN_26 = " %20.6f f170
* f171 = TN_pct; expected 7.040798470941745
scalar f171 = (f170/f169-1)*100
display "TN_pct = " %20.6f f171
* f172 = TN_add; expected 1878704.8500000015
scalar f172 = f170-f169
display "TN_add = " %20.6f f172
* f173 = TX_21; expected 111277526.3
quietly summarize value if role == "TX_21"
scalar f173 = r(sum)
display "TX_21 = " %20.6f f173
* f174 = TX_26; expected 142668598.49
quietly summarize value if role == "TX_26"
scalar f174 = r(sum)
display "TX_26 = " %20.6f f174
* f175 = TX_pct; expected 28.209714246676242
scalar f175 = (f174/f173-1)*100
display "TX_pct = " %20.6f f175
* f176 = TX_add; expected 31391072.190000013
scalar f176 = f174-f173
display "TX_add = " %20.6f f176
* f177 = UT_21; expected 9263067.69
quietly summarize value if role == "UT_21"
scalar f177 = r(sum)
display "UT_21 = " %20.6f f177
* f178 = UT_26; expected 12072990.47
quietly summarize value if role == "UT_26"
scalar f178 = r(sum)
display "UT_26 = " %20.6f f178
* f179 = UT_pct; expected 30.334689047273944
scalar f179 = (f178/f177-1)*100
display "UT_pct = " %20.6f f179
* f180 = UT_add; expected 2809922.780000001
scalar f180 = f178-f177
display "UT_add = " %20.6f f180
* f181 = VA_21; expected 44143245.49
quietly summarize value if role == "VA_21"
scalar f181 = r(sum)
display "VA_21 = " %20.6f f181
* f182 = VA_26; expected 67870712.75999999
quietly summarize value if role == "VA_26"
scalar f182 = r(sum)
display "VA_26 = " %20.6f f182
* f183 = VA_pct; expected 53.751071101863346
scalar f183 = (f182/f181-1)*100
display "VA_pct = " %20.6f f183
* f184 = VA_add; expected 23727467.26999999
scalar f184 = f182-f181
display "VA_add = " %20.6f f184
* f185 = VT_21; expected 1414296.89
quietly summarize value if role == "VT_21"
scalar f185 = r(sum)
display "VT_21 = " %20.6f f185
* f186 = VT_26; expected 1503419.71
quietly summarize value if role == "VT_26"
scalar f186 = r(sum)
display "VT_26 = " %20.6f f186
* f187 = VT_pct; expected 6.301563740269556
scalar f187 = (f186/f185-1)*100
display "VT_pct = " %20.6f f187
* f188 = VT_add; expected 89122.82000000007
scalar f188 = f186-f185
display "VT_add = " %20.6f f188
* f189 = WA_21; expected 21406595.59
quietly summarize value if role == "WA_21"
scalar f189 = r(sum)
display "WA_21 = " %20.6f f189
* f190 = WA_26; expected 25673192.32
quietly summarize value if role == "WA_26"
scalar f190 = r(sum)
display "WA_26 = " %20.6f f190
* f191 = WA_pct; expected 19.931224991203745
scalar f191 = (f190/f189-1)*100
display "WA_pct = " %20.6f f191
* f192 = WA_add; expected 4266596.73
scalar f192 = f190-f189
display "WA_add = " %20.6f f192
* f193 = WI_21; expected 17618176.16
quietly summarize value if role == "WI_21"
scalar f193 = r(sum)
display "WI_21 = " %20.6f f193
* f194 = WI_26; expected 18432609.29
quietly summarize value if role == "WI_26"
scalar f194 = r(sum)
display "WI_26 = " %20.6f f194
* f195 = WI_pct; expected 4.622686948999144
scalar f195 = (f194/f193-1)*100
display "WI_pct = " %20.6f f195
* f196 = WI_add; expected 814433.129999999
scalar f196 = f194-f193
display "WI_add = " %20.6f f196
* f197 = WV_21; expected 5412757.84
quietly summarize value if role == "WV_21"
scalar f197 = r(sum)
display "WV_21 = " %20.6f f197
* f198 = WV_26; expected 6291376.1
quietly summarize value if role == "WV_26"
scalar f198 = r(sum)
display "WV_26 = " %20.6f f198
* f199 = WV_pct; expected 16.232358549408143
scalar f199 = (f198/f197-1)*100
display "WV_pct = " %20.6f f199
* f200 = WV_add; expected 878618.2599999998
scalar f200 = f198-f197
display "WV_add = " %20.6f f200
* f201 = WY_21; expected 2578210.64
quietly summarize value if role == "WY_21"
scalar f201 = r(sum)
display "WY_21 = " %20.6f f201
* f202 = WY_26; expected 4504605.23
quietly summarize value if role == "WY_26"
scalar f202 = r(sum)
display "WY_26 = " %20.6f f202
* f203 = WY_pct; expected 74.71827786731964
scalar f203 = (f202/f201-1)*100
display "WY_pct = " %20.6f f203
* f204 = WY_add; expected 1926394.5900000003
scalar f204 = f202-f201
display "WY_add = " %20.6f f204
* f205 = US_21; expected 1006171376.97
quietly summarize value if role == "US_21"
scalar f205 = r(sum)
display "US_21 = " %20.6f f205
* f206 = US_26; expected 1184249966.17
quietly summarize value if role == "US_26"
scalar f206 = r(sum)
display "US_26 = " %20.6f f206
* f207 = US_pct; expected 17.69863397786853
scalar f207 = (f206/f205-1)*100
display "US_pct = " %20.6f f207
* f208 = US_add; expected 178078589.20000005
scalar f208 = f206-f205
display "US_add = " %20.6f f208
