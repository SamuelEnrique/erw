* Reprint the figures of question q124 of chain 920 from q124.csv (Stata; not run here).
* In which state is a kilowatt-hour dearest for a household this year, and in which cheapest, and by how much?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q124.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_pq; expected 432702705.39100003
quietly summarize value if role == "AK_pq"
scalar f1 = r(sum)
display "AK_pq = " %20.6f f1
* f2 = AK_q; expected 1580359.69
quietly summarize value if role == "AK_q"
scalar f2 = r(sum)
display "AK_q = " %20.6f f2
* f3 = AK_p; expected 273.8001406445643
scalar f3 = f1/f2
display "AK_p = " %20.6f f3
* f4 = AK_cents; expected 27.380014064456432
scalar f4 = f3*0.1
display "AK_cents = " %20.6f f4
* f5 = AL_pq; expected 4416717887.8619995
quietly summarize value if role == "AL_pq"
scalar f5 = r(sum)
display "AL_pq = " %20.6f f5
* f6 = AL_q; expected 26725274.15
quietly summarize value if role == "AL_q"
scalar f6 = r(sum)
display "AL_q = " %20.6f f6
* f7 = AL_p; expected 165.26370742064023
scalar f7 = f5/f6
display "AL_p = " %20.6f f7
* f8 = AL_cents; expected 16.526370742064024
scalar f8 = f7*0.1
display "AL_cents = " %20.6f f8
* f9 = AR_pq; expected 2148366471.587
quietly summarize value if role == "AR_pq"
scalar f9 = r(sum)
display "AR_pq = " %20.6f f9
* f10 = AR_q; expected 15509023.62
quietly summarize value if role == "AR_q"
scalar f10 = r(sum)
display "AR_q = " %20.6f f10
* f11 = AR_p; expected 138.523644313529
scalar f11 = f9/f10
display "AR_p = " %20.6f f11
* f12 = AR_cents; expected 13.8523644313529
scalar f12 = f11*0.1
display "AR_cents = " %20.6f f12
* f13 = AZ_pq; expected 5127358356.64
quietly summarize value if role == "AZ_pq"
scalar f13 = r(sum)
display "AZ_pq = " %20.6f f13
* f14 = AZ_q; expected 33505709.09
quietly summarize value if role == "AZ_q"
scalar f14 = r(sum)
display "AZ_q = " %20.6f f14
* f15 = AZ_p; expected 153.0293939718558
scalar f15 = f13/f14
display "AZ_p = " %20.6f f15
* f16 = AZ_cents; expected 15.30293939718558
scalar f16 = f15*0.1
display "AZ_cents = " %20.6f f16
* f17 = CA_pq; expected 21989440018.179
quietly summarize value if role == "CA_pq"
scalar f17 = r(sum)
display "CA_pq = " %20.6f f17
* f18 = CA_q; expected 67971743.2
quietly summarize value if role == "CA_q"
scalar f18 = r(sum)
display "CA_q = " %20.6f f18
* f19 = CA_p; expected 323.5085490374624
scalar f19 = f17/f18
display "CA_p = " %20.6f f19
* f20 = CA_cents; expected 32.35085490374624
scalar f20 = f19*0.1
display "CA_cents = " %20.6f f20
* f21 = CT_pq; expected 2848482754.578
quietly summarize value if role == "CT_pq"
scalar f21 = r(sum)
display "CT_pq = " %20.6f f21
* f22 = CT_q; expected 10382082.6
quietly summarize value if role == "CT_q"
scalar f22 = r(sum)
display "CT_q = " %20.6f f22
* f23 = CT_p; expected 274.3652564060702
scalar f23 = f21/f22
display "CT_p = " %20.6f f23
* f24 = CT_cents; expected 27.436525640607023
scalar f24 = f23*0.1
display "CT_cents = " %20.6f f24
* f25 = DC_pq; expected 488553436.47
quietly summarize value if role == "DC_pq"
scalar f25 = r(sum)
display "DC_pq = " %20.6f f25
* f26 = DC_q; expected 1957448.96
quietly summarize value if role == "DC_q"
scalar f26 = r(sum)
display "DC_q = " %20.6f f26
* f27 = DC_p; expected 249.58680734643525
scalar f27 = f25/f26
display "DC_p = " %20.6f f27
* f28 = DC_cents; expected 24.958680734643526
scalar f28 = f27*0.1
display "DC_cents = " %20.6f f28
* f29 = DE_pq; expected 771198531.858
quietly summarize value if role == "DE_pq"
scalar f29 = r(sum)
display "DE_pq = " %20.6f f29
* f30 = DE_q; expected 4265258.97
quietly summarize value if role == "DE_q"
scalar f30 = r(sum)
display "DE_q = " %20.6f f30
* f31 = DE_p; expected 180.8093101221472
scalar f31 = f29/f30
display "DE_p = " %20.6f f31
* f32 = DE_cents; expected 18.08093101221472
scalar f32 = f31*0.1
display "DE_cents = " %20.6f f32
* f33 = FL_pq; expected 17110254307.556
quietly summarize value if role == "FL_pq"
scalar f33 = r(sum)
display "FL_pq = " %20.6f f33
* f34 = FL_q; expected 112216289.08
quietly summarize value if role == "FL_q"
scalar f34 = r(sum)
display "FL_q = " %20.6f f34
* f35 = FL_p; expected 152.47567396706503
scalar f35 = f33/f34
display "FL_p = " %20.6f f35
* f36 = FL_cents; expected 15.247567396706504
scalar f36 = f35*0.1
display "FL_cents = " %20.6f f36
* f37 = GA_pq; expected 7920987984.4
quietly summarize value if role == "GA_pq"
scalar f37 = r(sum)
display "GA_pq = " %20.6f f37
* f38 = GA_q; expected 50853846.22
quietly summarize value if role == "GA_q"
scalar f38 = r(sum)
display "GA_q = " %20.6f f38
* f39 = GA_p; expected 155.7598603286137
scalar f39 = f37/f38
display "GA_p = " %20.6f f39
* f40 = GA_cents; expected 15.575986032861373
scalar f40 = f39*0.1
display "GA_cents = " %20.6f f40
* f41 = HI_pq; expected 962502431.973
quietly summarize value if role == "HI_pq"
scalar f41 = r(sum)
display "HI_pq = " %20.6f f41
* f42 = HI_q; expected 2063896.42
quietly summarize value if role == "HI_q"
scalar f42 = r(sum)
display "HI_q = " %20.6f f42
* f43 = HI_p; expected 466.352101125792
scalar f43 = f41/f42
display "HI_p = " %20.6f f43
* f44 = HI_cents; expected 46.6352101125792
scalar f44 = f43*0.1
display "HI_cents = " %20.6f f44
* f45 = IA_pq; expected 1713972542.049
quietly summarize value if role == "IA_pq"
scalar f45 = r(sum)
display "IA_pq = " %20.6f f45
* f46 = IA_q; expected 11742063.69
quietly summarize value if role == "IA_q"
scalar f46 = r(sum)
display "IA_q = " %20.6f f46
* f47 = IA_p; expected 145.96859524009275
scalar f47 = f45/f46
display "IA_p = " %20.6f f47
* f48 = IA_cents; expected 14.596859524009275
scalar f48 = f47*0.1
display "IA_cents = " %20.6f f48
* f49 = ID_pq; expected 968673343.58
quietly summarize value if role == "ID_pq"
scalar f49 = r(sum)
display "ID_pq = " %20.6f f49
* f50 = ID_q; expected 7373157.22
quietly summarize value if role == "ID_q"
scalar f50 = r(sum)
display "ID_q = " %20.6f f50
* f51 = ID_p; expected 131.37836542430327
scalar f51 = f49/f50
display "ID_p = " %20.6f f51
* f52 = ID_cents; expected 13.137836542430328
scalar f52 = f51*0.1
display "ID_cents = " %20.6f f52
* f53 = IL_pq; expected 6963081300.46
quietly summarize value if role == "IL_pq"
scalar f53 = r(sum)
display "IL_pq = " %20.6f f53
* f54 = IL_q; expected 36227983.480000004
quietly summarize value if role == "IL_q"
scalar f54 = r(sum)
display "IL_q = " %20.6f f54
* f55 = IL_p; expected 192.20173555351303
scalar f55 = f53/f54
display "IL_p = " %20.6f f55
* f56 = IL_cents; expected 19.220173555351305
scalar f56 = f55*0.1
display "IL_cents = " %20.6f f56
* f57 = IN_pq; expected 4544636709.544
quietly summarize value if role == "IN_pq"
scalar f57 = r(sum)
display "IN_pq = " %20.6f f57
* f58 = IN_q; expected 26668394.93
quietly summarize value if role == "IN_q"
scalar f58 = r(sum)
display "IN_q = " %20.6f f58
* f59 = IN_p; expected 170.41283217354842
scalar f59 = f57/f58
display "IN_p = " %20.6f f59
* f60 = IN_cents; expected 17.04128321735484
scalar f60 = f59*0.1
display "IN_cents = " %20.6f f60
* f61 = KS_pq; expected 1813404324.766
quietly summarize value if role == "KS_pq"
scalar f61 = r(sum)
display "KS_pq = " %20.6f f61
* f62 = KS_q; expected 11827857.21
quietly summarize value if role == "KS_q"
scalar f62 = r(sum)
display "KS_q = " %20.6f f62
* f63 = KS_p; expected 153.31638627094992
scalar f63 = f61/f62
display "KS_p = " %20.6f f63
* f64 = KS_cents; expected 15.331638627094993
scalar f64 = f63*0.1
display "KS_cents = " %20.6f f64
* f65 = KY_pq; expected 3027544142.075
quietly summarize value if role == "KY_pq"
scalar f65 = r(sum)
display "KY_pq = " %20.6f f65
* f66 = KY_q; expected 21439255.75
quietly summarize value if role == "KY_q"
scalar f66 = r(sum)
display "KY_q = " %20.6f f66
* f67 = KY_p; expected 141.2149832708162
scalar f67 = f65/f66
display "KY_p = " %20.6f f67
* f68 = KY_cents; expected 14.12149832708162
scalar f68 = f67*0.1
display "KY_cents = " %20.6f f68
* f69 = LA_pq; expected 3366322397.133
quietly summarize value if role == "LA_pq"
scalar f69 = r(sum)
display "LA_pq = " %20.6f f69
* f70 = LA_q; expected 25356337.0
quietly summarize value if role == "LA_q"
scalar f70 = r(sum)
display "LA_q = " %20.6f f70
* f71 = LA_p; expected 132.76059539408234
scalar f71 = f69/f70
display "LA_p = " %20.6f f71
* f72 = LA_cents; expected 13.276059539408235
scalar f72 = f71*0.1
display "LA_cents = " %20.6f f72
* f73 = MA_pq; expected 5067326912.608
quietly summarize value if role == "MA_pq"
scalar f73 = r(sum)
display "MA_pq = " %20.6f f73
* f74 = MA_q; expected 16737355.28
quietly summarize value if role == "MA_q"
scalar f74 = r(sum)
display "MA_q = " %20.6f f74
* f75 = MA_p; expected 302.75553262964496
scalar f75 = f73/f74
display "MA_p = " %20.6f f75
* f76 = MA_cents; expected 30.275553262964497
scalar f76 = f75*0.1
display "MA_cents = " %20.6f f76
* f77 = MD_pq; expected 4694781830.337
quietly summarize value if role == "MD_pq"
scalar f77 = r(sum)
display "MD_pq = " %20.6f f77
* f78 = MD_q; expected 22006676.37
quietly summarize value if role == "MD_q"
scalar f78 = r(sum)
display "MD_q = " %20.6f f78
* f79 = MD_p; expected 213.33443321486894
scalar f79 = f77/f78
display "MD_p = " %20.6f f79
* f80 = MD_cents; expected 21.333443321486897
scalar f80 = f79*0.1
display "MD_cents = " %20.6f f80
* f81 = ME_pq; expected 1099196204.242
quietly summarize value if role == "ME_pq"
scalar f81 = r(sum)
display "ME_pq = " %20.6f f81
* f82 = ME_q; expected 3624203.0
quietly summarize value if role == "ME_q"
scalar f82 = r(sum)
display "ME_q = " %20.6f f82
* f83 = ME_p; expected 303.2932217764844
scalar f83 = f81/f82
display "ME_p = " %20.6f f83
* f84 = ME_cents; expected 30.329322177648443
scalar f84 = f83*0.1
display "ME_cents = " %20.6f f84
* f85 = MI_pq; expected 5812571699.65
quietly summarize value if role == "MI_pq"
scalar f85 = r(sum)
display "MI_pq = " %20.6f f85
* f86 = MI_q; expected 26568824.21
quietly summarize value if role == "MI_q"
scalar f86 = r(sum)
display "MI_q = " %20.6f f86
* f87 = MI_p; expected 218.77414121556265
scalar f87 = f85/f86
display "MI_p = " %20.6f f87
* f88 = MI_cents; expected 21.877414121556267
scalar f88 = f87*0.1
display "MI_cents = " %20.6f f88
* f89 = MN_pq; expected 2983706983.277
quietly summarize value if role == "MN_pq"
scalar f89 = r(sum)
display "MN_pq = " %20.6f f89
* f90 = MN_q; expected 18041782.31
quietly summarize value if role == "MN_q"
scalar f90 = r(sum)
display "MN_q = " %20.6f f90
* f91 = MN_p; expected 165.3776180207664
scalar f91 = f89/f90
display "MN_p = " %20.6f f91
* f92 = MN_cents; expected 16.53776180207664
scalar f92 = f91*0.1
display "MN_cents = " %20.6f f92
* f93 = MO_pq; expected 4218100799.956
quietly summarize value if role == "MO_pq"
scalar f93 = r(sum)
display "MO_pq = " %20.6f f93
* f94 = MO_q; expected 29104654.45
quietly summarize value if role == "MO_q"
scalar f94 = r(sum)
display "MO_q = " %20.6f f94
* f95 = MO_p; expected 144.9287366459697
scalar f95 = f93/f94
display "MO_p = " %20.6f f95
* f96 = MO_cents; expected 14.49287366459697
scalar f96 = f95*0.1
display "MO_cents = " %20.6f f96
* f97 = MS_pq; expected 2295186663.009
quietly summarize value if role == "MS_pq"
scalar f97 = r(sum)
display "MS_pq = " %20.6f f97
* f98 = MS_q; expected 15323555.52
quietly summarize value if role == "MS_q"
scalar f98 = r(sum)
display "MS_q = " %20.6f f98
* f99 = MS_p; expected 149.78159996962637
scalar f99 = f97/f98
display "MS_p = " %20.6f f99
* f100 = MS_cents; expected 14.978159996962638
scalar f100 = f99*0.1
display "MS_cents = " %20.6f f100
* f101 = MT_pq; expected 610170008.775
quietly summarize value if role == "MT_pq"
scalar f101 = r(sum)
display "MT_pq = " %20.6f f101
* f102 = MT_q; expected 4274520.13
quietly summarize value if role == "MT_q"
scalar f102 = r(sum)
display "MT_q = " %20.6f f102
* f103 = MT_p; expected 142.7458498774224
scalar f103 = f101/f102
display "MT_p = " %20.6f f103
* f104 = MT_cents; expected 14.274584987742239
scalar f104 = f103*0.1
display "MT_cents = " %20.6f f104
* f105 = NC_pq; expected 7773377518.072
quietly summarize value if role == "NC_pq"
scalar f105 = r(sum)
display "NC_pq = " %20.6f f105
* f106 = NC_q; expected 51829787.78
quietly summarize value if role == "NC_q"
scalar f106 = r(sum)
display "NC_q = " %20.6f f106
* f107 = NC_p; expected 149.97895710218552
scalar f107 = f105/f106
display "NC_p = " %20.6f f107
* f108 = NC_cents; expected 14.997895710218552
scalar f108 = f107*0.1
display "NC_cents = " %20.6f f108
* f109 = ND_pq; expected 481503506.852
quietly summarize value if role == "ND_pq"
scalar f109 = r(sum)
display "ND_pq = " %20.6f f109
* f110 = ND_q; expected 3816111.7800000003
quietly summarize value if role == "ND_q"
scalar f110 = r(sum)
display "ND_q = " %20.6f f110
* f111 = ND_p; expected 126.1764682511475
scalar f111 = f109/f110
display "ND_p = " %20.6f f111
* f112 = ND_cents; expected 12.61764682511475
scalar f112 = f111*0.1
display "ND_cents = " %20.6f f112
* f113 = NE_pq; expected 1082996445.323
quietly summarize value if role == "NE_pq"
scalar f113 = r(sum)
display "NE_pq = " %20.6f f113
* f114 = NE_q; expected 8311969.65
quietly summarize value if role == "NE_q"
scalar f114 = r(sum)
display "NE_q = " %20.6f f114
* f115 = NE_p; expected 130.2935995829821
scalar f115 = f113/f114
display "NE_p = " %20.6f f115
* f116 = NE_cents; expected 13.02935995829821
scalar f116 = f115*0.1
display "NE_cents = " %20.6f f116
* f117 = NH_pq; expected 1062597847.6489999
quietly summarize value if role == "NH_pq"
scalar f117 = r(sum)
display "NH_pq = " %20.6f f117
* f118 = NH_q; expected 3917766.66
quietly summarize value if role == "NH_q"
scalar f118 = r(sum)
display "NH_q = " %20.6f f118
* f119 = NH_p; expected 271.22540464137796
scalar f119 = f117/f118
display "NH_p = " %20.6f f119
* f120 = NH_cents; expected 27.1225404641378
scalar f120 = f119*0.1
display "NH_cents = " %20.6f f120
* f121 = NJ_pq; expected 5911472779.273001
quietly summarize value if role == "NJ_pq"
scalar f121 = r(sum)
display "NJ_pq = " %20.6f f121
* f122 = NJ_q; expected 24487093.68
quietly summarize value if role == "NJ_q"
scalar f122 = r(sum)
display "NJ_q = " %20.6f f122
* f123 = NJ_p; expected 241.4117762003433
scalar f123 = f121/f122
display "NJ_p = " %20.6f f123
* f124 = NJ_cents; expected 24.14117762003433
scalar f124 = f123*0.1
display "NJ_cents = " %20.6f f124
* f125 = NV_pq; expected 1632477195.993
quietly summarize value if role == "NV_pq"
scalar f125 = r(sum)
display "NV_pq = " %20.6f f125
* f126 = NV_q; expected 12230290.48
quietly summarize value if role == "NV_q"
scalar f126 = r(sum)
display "NV_q = " %20.6f f126
* f127 = NV_p; expected 133.47820304534582
scalar f127 = f125/f126
display "NV_p = " %20.6f f127
* f128 = NV_cents; expected 13.347820304534583
scalar f128 = f127*0.1
display "NV_cents = " %20.6f f128
* f129 = NY_pq; expected 12066350196.5
quietly summarize value if role == "NY_pq"
scalar f129 = r(sum)
display "NY_pq = " %20.6f f129
* f130 = NY_q; expected 41366994.68
quietly summarize value if role == "NY_q"
scalar f130 = r(sum)
display "NY_q = " %20.6f f130
* f131 = NY_p; expected 291.6902784415665
scalar f131 = f129/f130
display "NY_p = " %20.6f f131
* f132 = NY_cents; expected 29.16902784415665
scalar f132 = f131*0.1
display "NY_cents = " %20.6f f132
* f133 = OH_pq; expected 7829786096.889
quietly summarize value if role == "OH_pq"
scalar f133 = r(sum)
display "OH_pq = " %20.6f f133
* f134 = OH_q; expected 41553351.57
quietly summarize value if role == "OH_q"
scalar f134 = r(sum)
display "OH_q = " %20.6f f134
* f135 = OH_p; expected 188.42730612713848
scalar f135 = f133/f134
display "OH_p = " %20.6f f135
* f136 = OH_cents; expected 18.842730612713847
scalar f136 = f135*0.1
display "OH_cents = " %20.6f f136
* f137 = OK_pq; expected 2853204629.36
quietly summarize value if role == "OK_pq"
scalar f137 = r(sum)
display "OK_pq = " %20.6f f137
* f138 = OK_q; expected 20371802.64
quietly summarize value if role == "OK_q"
scalar f138 = r(sum)
display "OK_q = " %20.6f f138
* f139 = OK_p; expected 140.05656150220784
scalar f139 = f137/f138
display "OK_p = " %20.6f f139
* f140 = OK_cents; expected 14.005656150220785
scalar f140 = f139*0.1
display "OK_cents = " %20.6f f140
* f141 = OR_pq; expected 2201323515.049
quietly summarize value if role == "OR_pq"
scalar f141 = r(sum)
display "OR_pq = " %20.6f f141
* f142 = OR_q; expected 14213509.29
quietly summarize value if role == "OR_q"
scalar f142 = r(sum)
display "OR_q = " %20.6f f142
* f143 = OR_p; expected 154.875440690622
scalar f143 = f141/f142
display "OR_p = " %20.6f f143
* f144 = OR_cents; expected 15.487544069062203
scalar f144 = f143*0.1
display "OR_cents = " %20.6f f144
* f145 = PA_pq; expected 9131065464.712
quietly summarize value if role == "PA_pq"
scalar f145 = r(sum)
display "PA_pq = " %20.6f f145
* f146 = PA_q; expected 42982470.0
quietly summarize value if role == "PA_q"
scalar f146 = r(sum)
display "PA_q = " %20.6f f146
* f147 = PA_p; expected 212.43696476056402
scalar f147 = f145/f146
display "PA_p = " %20.6f f147
* f148 = PA_cents; expected 21.243696476056403
scalar f148 = f147*0.1
display "PA_cents = " %20.6f f148
* f149 = RI_pq; expected 728610020.161
quietly summarize value if role == "RI_pq"
scalar f149 = r(sum)
display "RI_pq = " %20.6f f149
* f150 = RI_q; expected 2500618.65
quietly summarize value if role == "RI_q"
scalar f150 = r(sum)
display "RI_q = " %20.6f f150
* f151 = RI_p; expected 291.371905172746
scalar f151 = f149/f150
display "RI_p = " %20.6f f151
* f152 = RI_cents; expected 29.1371905172746
scalar f152 = f151*0.1
display "RI_cents = " %20.6f f152
* f153 = SC_pq; expected 4372340362.316
quietly summarize value if role == "SC_pq"
scalar f153 = r(sum)
display "SC_pq = " %20.6f f153
* f154 = SC_q; expected 27375595.89
quietly summarize value if role == "SC_q"
scalar f154 = r(sum)
display "SC_q = " %20.6f f154
* f155 = SC_p; expected 159.71671922265506
scalar f155 = f153/f154
display "SC_p = " %20.6f f155
* f156 = SC_cents; expected 15.971671922265507
scalar f156 = f155*0.1
display "SC_cents = " %20.6f f156
* f157 = SD_pq; expected 598385289.147
quietly summarize value if role == "SD_pq"
scalar f157 = r(sum)
display "SD_pq = " %20.6f f157
* f158 = SD_q; expected 4056695.75
quietly summarize value if role == "SD_q"
scalar f158 = r(sum)
display "SD_q = " %20.6f f158
* f159 = SD_p; expected 147.50558731129885
scalar f159 = f157/f158
display "SD_p = " %20.6f f159
* f160 = SD_cents; expected 14.750558731129885
scalar f160 = f159*0.1
display "SD_cents = " %20.6f f160
* f161 = TN_pq; expected 4985341580.976
quietly summarize value if role == "TN_pq"
scalar f161 = r(sum)
display "TN_pq = " %20.6f f161
* f162 = TN_q; expected 36307236.58
quietly summarize value if role == "TN_q"
scalar f162 = r(sum)
display "TN_q = " %20.6f f162
* f163 = TN_p; expected 137.3098602530989
scalar f163 = f161/f162
display "TN_p = " %20.6f f163
* f164 = TN_cents; expected 13.730986025309889
scalar f164 = f163*0.1
display "TN_cents = " %20.6f f164
* f165 = TX_pq; expected 22254527158.26
quietly summarize value if role == "TX_pq"
scalar f165 = r(sum)
display "TX_pq = " %20.6f f165
* f166 = TX_q; expected 138964799.19
quietly summarize value if role == "TX_q"
scalar f166 = r(sum)
display "TX_q = " %20.6f f166
* f167 = TX_p; expected 160.1450675852986
scalar f167 = f165/f166
display "TX_p = " %20.6f f167
* f168 = TX_cents; expected 16.01450675852986
scalar f168 = f167*0.1
display "TX_cents = " %20.6f f168
* f169 = UT_pq; expected 1285420902.428
quietly summarize value if role == "UT_pq"
scalar f169 = r(sum)
display "UT_pq = " %20.6f f169
* f170 = UT_q; expected 9729479.02
quietly summarize value if role == "UT_q"
scalar f170 = r(sum)
display "UT_q = " %20.6f f170
* f171 = UT_p; expected 132.1161081477927
scalar f171 = f169/f170
display "UT_p = " %20.6f f171
* f172 = UT_cents; expected 13.21161081477927
scalar f172 = f171*0.1
display "UT_cents = " %20.6f f172
* f173 = VA_pq; expected 6298451703.877
quietly summarize value if role == "VA_pq"
scalar f173 = r(sum)
display "VA_pq = " %20.6f f173
* f174 = VA_q; expected 36987917.48
quietly summarize value if role == "VA_q"
scalar f174 = r(sum)
display "VA_q = " %20.6f f174
* f175 = VA_p; expected 170.2840314619681
scalar f175 = f173/f174
display "VA_p = " %20.6f f175
* f176 = VA_cents; expected 17.028403146196812
scalar f176 = f175*0.1
display "VA_cents = " %20.6f f176
* f177 = VT_pq; expected 398998515.805
quietly summarize value if role == "VT_pq"
scalar f177 = r(sum)
display "VT_pq = " %20.6f f177
* f178 = VT_q; expected 1661314.69
quietly summarize value if role == "VT_q"
scalar f178 = r(sum)
display "VT_q = " %20.6f f178
* f179 = VT_p; expected 240.17034112001986
scalar f179 = f177/f178
display "VT_p = " %20.6f f179
* f180 = VT_cents; expected 24.017034112001987
scalar f180 = f179*0.1
display "VT_cents = " %20.6f f180
* f181 = WA_pq; expected 4104682045.5950003
quietly summarize value if role == "WA_pq"
scalar f181 = r(sum)
display "WA_pq = " %20.6f f181
* f182 = WA_q; expected 28372061.32
quietly summarize value if role == "WA_q"
scalar f182 = r(sum)
display "WA_q = " %20.6f f182
* f183 = WA_p; expected 144.67338129928305
scalar f183 = f181/f182
display "WA_p = " %20.6f f183
* f184 = WA_cents; expected 14.467338129928306
scalar f184 = f183*0.1
display "WA_cents = " %20.6f f184
* f185 = WI_pq; expected 3371918743.656
quietly summarize value if role == "WI_pq"
scalar f185 = r(sum)
display "WI_pq = " %20.6f f185
* f186 = WI_q; expected 17661087.17
quietly summarize value if role == "WI_q"
scalar f186 = r(sum)
display "WI_q = " %20.6f f186
* f187 = WI_p; expected 190.92362271920092
scalar f187 = f185/f186
display "WI_p = " %20.6f f187
* f188 = WI_cents; expected 19.09236227192009
scalar f188 = f187*0.1
display "WI_cents = " %20.6f f188
* f189 = WV_pq; expected 1306549097.453
quietly summarize value if role == "WV_pq"
scalar f189 = r(sum)
display "WV_pq = " %20.6f f189
* f190 = WV_q; expected 8354956.13
quietly summarize value if role == "WV_q"
scalar f190 = r(sum)
display "WV_q = " %20.6f f190
* f191 = WV_p; expected 156.3801266127055
scalar f191 = f189/f190
display "WV_p = " %20.6f f191
* f192 = WV_cents; expected 15.638012661270551
scalar f192 = f191*0.1
display "WV_cents = " %20.6f f192
* f193 = WY_pq; expected 307625758.425
quietly summarize value if role == "WY_pq"
scalar f193 = r(sum)
display "WY_pq = " %20.6f f193
* f194 = WY_q; expected 2182671.67
quietly summarize value if role == "WY_q"
scalar f194 = r(sum)
display "WY_q = " %20.6f f194
* f195 = WY_p; expected 140.9400060729244
scalar f195 = f193/f194
display "WY_p = " %20.6f f195
* f196 = WY_cents; expected 14.094000607292442
scalar f196 = f195*0.1
display "WY_cents = " %20.6f f196
* f197 = US_pq; expected 219115898423.23398
quietly summarize value if role == "US_pq"
scalar f197 = r(sum)
display "US_pq = " %20.6f f197
* f198 = US_q; expected 1204880777.0
quietly summarize value if role == "US_q"
scalar f198 = r(sum)
display "US_q = " %20.6f f198
* f199 = US_p; expected 181.85691282153635
scalar f199 = f197/f198
display "US_p = " %20.6f f199
* f200 = US_cents; expected 18.185691282153638
scalar f200 = f199*0.1
display "US_cents = " %20.6f f200
