* Reprint the figures of question q49 of chain 920 from q49.csv (Stata; not run here).
* Where in the country is a unit of household electricity cheapest, and where dearest, and how far apart are they?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q49.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_usd; expected 432702705.39100003
quietly summarize value if role == "AK_usd"
scalar f1 = r(sum)
display "AK_usd = " %20.6f f1
* f2 = AK_mwh; expected 1580359.69
quietly summarize value if role == "AK_mwh"
scalar f2 = r(sum)
display "AK_mwh = " %20.6f f2
* f3 = AK_usd_mwh; expected 273.8001406445643
scalar f3 = f1/f2
display "AK_usd_mwh = " %20.6f f3
* f4 = AL_usd; expected 4416717887.8619995
quietly summarize value if role == "AL_usd"
scalar f4 = r(sum)
display "AL_usd = " %20.6f f4
* f5 = AL_mwh; expected 26725274.15
quietly summarize value if role == "AL_mwh"
scalar f5 = r(sum)
display "AL_mwh = " %20.6f f5
* f6 = AL_usd_mwh; expected 165.26370742064023
scalar f6 = f4/f5
display "AL_usd_mwh = " %20.6f f6
* f7 = AR_usd; expected 2148366471.587
quietly summarize value if role == "AR_usd"
scalar f7 = r(sum)
display "AR_usd = " %20.6f f7
* f8 = AR_mwh; expected 15509023.62
quietly summarize value if role == "AR_mwh"
scalar f8 = r(sum)
display "AR_mwh = " %20.6f f8
* f9 = AR_usd_mwh; expected 138.523644313529
scalar f9 = f7/f8
display "AR_usd_mwh = " %20.6f f9
* f10 = AZ_usd; expected 5127358356.64
quietly summarize value if role == "AZ_usd"
scalar f10 = r(sum)
display "AZ_usd = " %20.6f f10
* f11 = AZ_mwh; expected 33505709.09
quietly summarize value if role == "AZ_mwh"
scalar f11 = r(sum)
display "AZ_mwh = " %20.6f f11
* f12 = AZ_usd_mwh; expected 153.0293939718558
scalar f12 = f10/f11
display "AZ_usd_mwh = " %20.6f f12
* f13 = CA_usd; expected 21989440018.179
quietly summarize value if role == "CA_usd"
scalar f13 = r(sum)
display "CA_usd = " %20.6f f13
* f14 = CA_mwh; expected 67971743.2
quietly summarize value if role == "CA_mwh"
scalar f14 = r(sum)
display "CA_mwh = " %20.6f f14
* f15 = CA_usd_mwh; expected 323.5085490374624
scalar f15 = f13/f14
display "CA_usd_mwh = " %20.6f f15
* f16 = CT_usd; expected 2848482754.578
quietly summarize value if role == "CT_usd"
scalar f16 = r(sum)
display "CT_usd = " %20.6f f16
* f17 = CT_mwh; expected 10382082.6
quietly summarize value if role == "CT_mwh"
scalar f17 = r(sum)
display "CT_mwh = " %20.6f f17
* f18 = CT_usd_mwh; expected 274.3652564060702
scalar f18 = f16/f17
display "CT_usd_mwh = " %20.6f f18
* f19 = DC_usd; expected 488553436.47
quietly summarize value if role == "DC_usd"
scalar f19 = r(sum)
display "DC_usd = " %20.6f f19
* f20 = DC_mwh; expected 1957448.96
quietly summarize value if role == "DC_mwh"
scalar f20 = r(sum)
display "DC_mwh = " %20.6f f20
* f21 = DC_usd_mwh; expected 249.58680734643525
scalar f21 = f19/f20
display "DC_usd_mwh = " %20.6f f21
* f22 = DE_usd; expected 771198531.858
quietly summarize value if role == "DE_usd"
scalar f22 = r(sum)
display "DE_usd = " %20.6f f22
* f23 = DE_mwh; expected 4265258.97
quietly summarize value if role == "DE_mwh"
scalar f23 = r(sum)
display "DE_mwh = " %20.6f f23
* f24 = DE_usd_mwh; expected 180.8093101221472
scalar f24 = f22/f23
display "DE_usd_mwh = " %20.6f f24
* f25 = FL_usd; expected 17110254307.556
quietly summarize value if role == "FL_usd"
scalar f25 = r(sum)
display "FL_usd = " %20.6f f25
* f26 = FL_mwh; expected 112216289.08
quietly summarize value if role == "FL_mwh"
scalar f26 = r(sum)
display "FL_mwh = " %20.6f f26
* f27 = FL_usd_mwh; expected 152.47567396706503
scalar f27 = f25/f26
display "FL_usd_mwh = " %20.6f f27
* f28 = GA_usd; expected 7920987984.4
quietly summarize value if role == "GA_usd"
scalar f28 = r(sum)
display "GA_usd = " %20.6f f28
* f29 = GA_mwh; expected 50853846.22
quietly summarize value if role == "GA_mwh"
scalar f29 = r(sum)
display "GA_mwh = " %20.6f f29
* f30 = GA_usd_mwh; expected 155.7598603286137
scalar f30 = f28/f29
display "GA_usd_mwh = " %20.6f f30
* f31 = HI_usd; expected 962502431.973
quietly summarize value if role == "HI_usd"
scalar f31 = r(sum)
display "HI_usd = " %20.6f f31
* f32 = HI_mwh; expected 2063896.42
quietly summarize value if role == "HI_mwh"
scalar f32 = r(sum)
display "HI_mwh = " %20.6f f32
* f33 = HI_usd_mwh; expected 466.352101125792
scalar f33 = f31/f32
display "HI_usd_mwh = " %20.6f f33
* f34 = IA_usd; expected 1713972542.049
quietly summarize value if role == "IA_usd"
scalar f34 = r(sum)
display "IA_usd = " %20.6f f34
* f35 = IA_mwh; expected 11742063.69
quietly summarize value if role == "IA_mwh"
scalar f35 = r(sum)
display "IA_mwh = " %20.6f f35
* f36 = IA_usd_mwh; expected 145.96859524009275
scalar f36 = f34/f35
display "IA_usd_mwh = " %20.6f f36
* f37 = ID_usd; expected 968673343.58
quietly summarize value if role == "ID_usd"
scalar f37 = r(sum)
display "ID_usd = " %20.6f f37
* f38 = ID_mwh; expected 7373157.22
quietly summarize value if role == "ID_mwh"
scalar f38 = r(sum)
display "ID_mwh = " %20.6f f38
* f39 = ID_usd_mwh; expected 131.37836542430327
scalar f39 = f37/f38
display "ID_usd_mwh = " %20.6f f39
* f40 = IL_usd; expected 6963081300.46
quietly summarize value if role == "IL_usd"
scalar f40 = r(sum)
display "IL_usd = " %20.6f f40
* f41 = IL_mwh; expected 36227983.480000004
quietly summarize value if role == "IL_mwh"
scalar f41 = r(sum)
display "IL_mwh = " %20.6f f41
* f42 = IL_usd_mwh; expected 192.20173555351303
scalar f42 = f40/f41
display "IL_usd_mwh = " %20.6f f42
* f43 = IN_usd; expected 4544636709.544
quietly summarize value if role == "IN_usd"
scalar f43 = r(sum)
display "IN_usd = " %20.6f f43
* f44 = IN_mwh; expected 26668394.93
quietly summarize value if role == "IN_mwh"
scalar f44 = r(sum)
display "IN_mwh = " %20.6f f44
* f45 = IN_usd_mwh; expected 170.41283217354842
scalar f45 = f43/f44
display "IN_usd_mwh = " %20.6f f45
* f46 = KS_usd; expected 1813404324.766
quietly summarize value if role == "KS_usd"
scalar f46 = r(sum)
display "KS_usd = " %20.6f f46
* f47 = KS_mwh; expected 11827857.21
quietly summarize value if role == "KS_mwh"
scalar f47 = r(sum)
display "KS_mwh = " %20.6f f47
* f48 = KS_usd_mwh; expected 153.31638627094992
scalar f48 = f46/f47
display "KS_usd_mwh = " %20.6f f48
* f49 = KY_usd; expected 3027544142.075
quietly summarize value if role == "KY_usd"
scalar f49 = r(sum)
display "KY_usd = " %20.6f f49
* f50 = KY_mwh; expected 21439255.75
quietly summarize value if role == "KY_mwh"
scalar f50 = r(sum)
display "KY_mwh = " %20.6f f50
* f51 = KY_usd_mwh; expected 141.2149832708162
scalar f51 = f49/f50
display "KY_usd_mwh = " %20.6f f51
* f52 = LA_usd; expected 3366322397.133
quietly summarize value if role == "LA_usd"
scalar f52 = r(sum)
display "LA_usd = " %20.6f f52
* f53 = LA_mwh; expected 25356337.0
quietly summarize value if role == "LA_mwh"
scalar f53 = r(sum)
display "LA_mwh = " %20.6f f53
* f54 = LA_usd_mwh; expected 132.76059539408234
scalar f54 = f52/f53
display "LA_usd_mwh = " %20.6f f54
* f55 = MA_usd; expected 5067326912.608
quietly summarize value if role == "MA_usd"
scalar f55 = r(sum)
display "MA_usd = " %20.6f f55
* f56 = MA_mwh; expected 16737355.28
quietly summarize value if role == "MA_mwh"
scalar f56 = r(sum)
display "MA_mwh = " %20.6f f56
* f57 = MA_usd_mwh; expected 302.75553262964496
scalar f57 = f55/f56
display "MA_usd_mwh = " %20.6f f57
* f58 = MD_usd; expected 4694781830.337
quietly summarize value if role == "MD_usd"
scalar f58 = r(sum)
display "MD_usd = " %20.6f f58
* f59 = MD_mwh; expected 22006676.37
quietly summarize value if role == "MD_mwh"
scalar f59 = r(sum)
display "MD_mwh = " %20.6f f59
* f60 = MD_usd_mwh; expected 213.33443321486894
scalar f60 = f58/f59
display "MD_usd_mwh = " %20.6f f60
* f61 = ME_usd; expected 1099196204.242
quietly summarize value if role == "ME_usd"
scalar f61 = r(sum)
display "ME_usd = " %20.6f f61
* f62 = ME_mwh; expected 3624203.0
quietly summarize value if role == "ME_mwh"
scalar f62 = r(sum)
display "ME_mwh = " %20.6f f62
* f63 = ME_usd_mwh; expected 303.2932217764844
scalar f63 = f61/f62
display "ME_usd_mwh = " %20.6f f63
* f64 = MI_usd; expected 5812571699.65
quietly summarize value if role == "MI_usd"
scalar f64 = r(sum)
display "MI_usd = " %20.6f f64
* f65 = MI_mwh; expected 26568824.21
quietly summarize value if role == "MI_mwh"
scalar f65 = r(sum)
display "MI_mwh = " %20.6f f65
* f66 = MI_usd_mwh; expected 218.77414121556265
scalar f66 = f64/f65
display "MI_usd_mwh = " %20.6f f66
* f67 = MN_usd; expected 2983706983.277
quietly summarize value if role == "MN_usd"
scalar f67 = r(sum)
display "MN_usd = " %20.6f f67
* f68 = MN_mwh; expected 18041782.31
quietly summarize value if role == "MN_mwh"
scalar f68 = r(sum)
display "MN_mwh = " %20.6f f68
* f69 = MN_usd_mwh; expected 165.3776180207664
scalar f69 = f67/f68
display "MN_usd_mwh = " %20.6f f69
* f70 = MO_usd; expected 4218100799.956
quietly summarize value if role == "MO_usd"
scalar f70 = r(sum)
display "MO_usd = " %20.6f f70
* f71 = MO_mwh; expected 29104654.45
quietly summarize value if role == "MO_mwh"
scalar f71 = r(sum)
display "MO_mwh = " %20.6f f71
* f72 = MO_usd_mwh; expected 144.9287366459697
scalar f72 = f70/f71
display "MO_usd_mwh = " %20.6f f72
* f73 = MS_usd; expected 2295186663.009
quietly summarize value if role == "MS_usd"
scalar f73 = r(sum)
display "MS_usd = " %20.6f f73
* f74 = MS_mwh; expected 15323555.52
quietly summarize value if role == "MS_mwh"
scalar f74 = r(sum)
display "MS_mwh = " %20.6f f74
* f75 = MS_usd_mwh; expected 149.78159996962637
scalar f75 = f73/f74
display "MS_usd_mwh = " %20.6f f75
* f76 = MT_usd; expected 610170008.775
quietly summarize value if role == "MT_usd"
scalar f76 = r(sum)
display "MT_usd = " %20.6f f76
* f77 = MT_mwh; expected 4274520.13
quietly summarize value if role == "MT_mwh"
scalar f77 = r(sum)
display "MT_mwh = " %20.6f f77
* f78 = MT_usd_mwh; expected 142.7458498774224
scalar f78 = f76/f77
display "MT_usd_mwh = " %20.6f f78
* f79 = NC_usd; expected 7773377518.072
quietly summarize value if role == "NC_usd"
scalar f79 = r(sum)
display "NC_usd = " %20.6f f79
* f80 = NC_mwh; expected 51829787.78
quietly summarize value if role == "NC_mwh"
scalar f80 = r(sum)
display "NC_mwh = " %20.6f f80
* f81 = NC_usd_mwh; expected 149.97895710218552
scalar f81 = f79/f80
display "NC_usd_mwh = " %20.6f f81
* f82 = ND_usd; expected 481503506.852
quietly summarize value if role == "ND_usd"
scalar f82 = r(sum)
display "ND_usd = " %20.6f f82
* f83 = ND_mwh; expected 3816111.7800000003
quietly summarize value if role == "ND_mwh"
scalar f83 = r(sum)
display "ND_mwh = " %20.6f f83
* f84 = ND_usd_mwh; expected 126.1764682511475
scalar f84 = f82/f83
display "ND_usd_mwh = " %20.6f f84
* f85 = NE_usd; expected 1082996445.323
quietly summarize value if role == "NE_usd"
scalar f85 = r(sum)
display "NE_usd = " %20.6f f85
* f86 = NE_mwh; expected 8311969.65
quietly summarize value if role == "NE_mwh"
scalar f86 = r(sum)
display "NE_mwh = " %20.6f f86
* f87 = NE_usd_mwh; expected 130.2935995829821
scalar f87 = f85/f86
display "NE_usd_mwh = " %20.6f f87
* f88 = NH_usd; expected 1062597847.6489999
quietly summarize value if role == "NH_usd"
scalar f88 = r(sum)
display "NH_usd = " %20.6f f88
* f89 = NH_mwh; expected 3917766.66
quietly summarize value if role == "NH_mwh"
scalar f89 = r(sum)
display "NH_mwh = " %20.6f f89
* f90 = NH_usd_mwh; expected 271.22540464137796
scalar f90 = f88/f89
display "NH_usd_mwh = " %20.6f f90
* f91 = NJ_usd; expected 5911472779.273001
quietly summarize value if role == "NJ_usd"
scalar f91 = r(sum)
display "NJ_usd = " %20.6f f91
* f92 = NJ_mwh; expected 24487093.68
quietly summarize value if role == "NJ_mwh"
scalar f92 = r(sum)
display "NJ_mwh = " %20.6f f92
* f93 = NJ_usd_mwh; expected 241.4117762003433
scalar f93 = f91/f92
display "NJ_usd_mwh = " %20.6f f93
* f94 = NV_usd; expected 1632477195.993
quietly summarize value if role == "NV_usd"
scalar f94 = r(sum)
display "NV_usd = " %20.6f f94
* f95 = NV_mwh; expected 12230290.48
quietly summarize value if role == "NV_mwh"
scalar f95 = r(sum)
display "NV_mwh = " %20.6f f95
* f96 = NV_usd_mwh; expected 133.47820304534582
scalar f96 = f94/f95
display "NV_usd_mwh = " %20.6f f96
* f97 = NY_usd; expected 12066350196.5
quietly summarize value if role == "NY_usd"
scalar f97 = r(sum)
display "NY_usd = " %20.6f f97
* f98 = NY_mwh; expected 41366994.68
quietly summarize value if role == "NY_mwh"
scalar f98 = r(sum)
display "NY_mwh = " %20.6f f98
* f99 = NY_usd_mwh; expected 291.6902784415665
scalar f99 = f97/f98
display "NY_usd_mwh = " %20.6f f99
* f100 = OH_usd; expected 7829786096.889
quietly summarize value if role == "OH_usd"
scalar f100 = r(sum)
display "OH_usd = " %20.6f f100
* f101 = OH_mwh; expected 41553351.57
quietly summarize value if role == "OH_mwh"
scalar f101 = r(sum)
display "OH_mwh = " %20.6f f101
* f102 = OH_usd_mwh; expected 188.42730612713848
scalar f102 = f100/f101
display "OH_usd_mwh = " %20.6f f102
* f103 = OK_usd; expected 2853204629.36
quietly summarize value if role == "OK_usd"
scalar f103 = r(sum)
display "OK_usd = " %20.6f f103
* f104 = OK_mwh; expected 20371802.64
quietly summarize value if role == "OK_mwh"
scalar f104 = r(sum)
display "OK_mwh = " %20.6f f104
* f105 = OK_usd_mwh; expected 140.05656150220784
scalar f105 = f103/f104
display "OK_usd_mwh = " %20.6f f105
* f106 = OR_usd; expected 2201323515.049
quietly summarize value if role == "OR_usd"
scalar f106 = r(sum)
display "OR_usd = " %20.6f f106
* f107 = OR_mwh; expected 14213509.29
quietly summarize value if role == "OR_mwh"
scalar f107 = r(sum)
display "OR_mwh = " %20.6f f107
* f108 = OR_usd_mwh; expected 154.875440690622
scalar f108 = f106/f107
display "OR_usd_mwh = " %20.6f f108
* f109 = PA_usd; expected 9131065464.712
quietly summarize value if role == "PA_usd"
scalar f109 = r(sum)
display "PA_usd = " %20.6f f109
* f110 = PA_mwh; expected 42982470.0
quietly summarize value if role == "PA_mwh"
scalar f110 = r(sum)
display "PA_mwh = " %20.6f f110
* f111 = PA_usd_mwh; expected 212.43696476056402
scalar f111 = f109/f110
display "PA_usd_mwh = " %20.6f f111
* f112 = RI_usd; expected 728610020.161
quietly summarize value if role == "RI_usd"
scalar f112 = r(sum)
display "RI_usd = " %20.6f f112
* f113 = RI_mwh; expected 2500618.65
quietly summarize value if role == "RI_mwh"
scalar f113 = r(sum)
display "RI_mwh = " %20.6f f113
* f114 = RI_usd_mwh; expected 291.371905172746
scalar f114 = f112/f113
display "RI_usd_mwh = " %20.6f f114
* f115 = SC_usd; expected 4372340362.316
quietly summarize value if role == "SC_usd"
scalar f115 = r(sum)
display "SC_usd = " %20.6f f115
* f116 = SC_mwh; expected 27375595.89
quietly summarize value if role == "SC_mwh"
scalar f116 = r(sum)
display "SC_mwh = " %20.6f f116
* f117 = SC_usd_mwh; expected 159.71671922265506
scalar f117 = f115/f116
display "SC_usd_mwh = " %20.6f f117
* f118 = SD_usd; expected 598385289.147
quietly summarize value if role == "SD_usd"
scalar f118 = r(sum)
display "SD_usd = " %20.6f f118
* f119 = SD_mwh; expected 4056695.75
quietly summarize value if role == "SD_mwh"
scalar f119 = r(sum)
display "SD_mwh = " %20.6f f119
* f120 = SD_usd_mwh; expected 147.50558731129885
scalar f120 = f118/f119
display "SD_usd_mwh = " %20.6f f120
* f121 = TN_usd; expected 4985341580.976
quietly summarize value if role == "TN_usd"
scalar f121 = r(sum)
display "TN_usd = " %20.6f f121
* f122 = TN_mwh; expected 36307236.58
quietly summarize value if role == "TN_mwh"
scalar f122 = r(sum)
display "TN_mwh = " %20.6f f122
* f123 = TN_usd_mwh; expected 137.3098602530989
scalar f123 = f121/f122
display "TN_usd_mwh = " %20.6f f123
* f124 = TX_usd; expected 22254527158.26
quietly summarize value if role == "TX_usd"
scalar f124 = r(sum)
display "TX_usd = " %20.6f f124
* f125 = TX_mwh; expected 138964799.19
quietly summarize value if role == "TX_mwh"
scalar f125 = r(sum)
display "TX_mwh = " %20.6f f125
* f126 = TX_usd_mwh; expected 160.1450675852986
scalar f126 = f124/f125
display "TX_usd_mwh = " %20.6f f126
* f127 = UT_usd; expected 1285420902.428
quietly summarize value if role == "UT_usd"
scalar f127 = r(sum)
display "UT_usd = " %20.6f f127
* f128 = UT_mwh; expected 9729479.02
quietly summarize value if role == "UT_mwh"
scalar f128 = r(sum)
display "UT_mwh = " %20.6f f128
* f129 = UT_usd_mwh; expected 132.1161081477927
scalar f129 = f127/f128
display "UT_usd_mwh = " %20.6f f129
* f130 = VA_usd; expected 6298451703.877
quietly summarize value if role == "VA_usd"
scalar f130 = r(sum)
display "VA_usd = " %20.6f f130
* f131 = VA_mwh; expected 36987917.48
quietly summarize value if role == "VA_mwh"
scalar f131 = r(sum)
display "VA_mwh = " %20.6f f131
* f132 = VA_usd_mwh; expected 170.2840314619681
scalar f132 = f130/f131
display "VA_usd_mwh = " %20.6f f132
* f133 = VT_usd; expected 398998515.805
quietly summarize value if role == "VT_usd"
scalar f133 = r(sum)
display "VT_usd = " %20.6f f133
* f134 = VT_mwh; expected 1661314.69
quietly summarize value if role == "VT_mwh"
scalar f134 = r(sum)
display "VT_mwh = " %20.6f f134
* f135 = VT_usd_mwh; expected 240.17034112001986
scalar f135 = f133/f134
display "VT_usd_mwh = " %20.6f f135
* f136 = WA_usd; expected 4104682045.5950003
quietly summarize value if role == "WA_usd"
scalar f136 = r(sum)
display "WA_usd = " %20.6f f136
* f137 = WA_mwh; expected 28372061.32
quietly summarize value if role == "WA_mwh"
scalar f137 = r(sum)
display "WA_mwh = " %20.6f f137
* f138 = WA_usd_mwh; expected 144.67338129928305
scalar f138 = f136/f137
display "WA_usd_mwh = " %20.6f f138
* f139 = WI_usd; expected 3371918743.656
quietly summarize value if role == "WI_usd"
scalar f139 = r(sum)
display "WI_usd = " %20.6f f139
* f140 = WI_mwh; expected 17661087.17
quietly summarize value if role == "WI_mwh"
scalar f140 = r(sum)
display "WI_mwh = " %20.6f f140
* f141 = WI_usd_mwh; expected 190.92362271920092
scalar f141 = f139/f140
display "WI_usd_mwh = " %20.6f f141
* f142 = WV_usd; expected 1306549097.453
quietly summarize value if role == "WV_usd"
scalar f142 = r(sum)
display "WV_usd = " %20.6f f142
* f143 = WV_mwh; expected 8354956.13
quietly summarize value if role == "WV_mwh"
scalar f143 = r(sum)
display "WV_mwh = " %20.6f f143
* f144 = WV_usd_mwh; expected 156.3801266127055
scalar f144 = f142/f143
display "WV_usd_mwh = " %20.6f f144
* f145 = WY_usd; expected 307625758.425
quietly summarize value if role == "WY_usd"
scalar f145 = r(sum)
display "WY_usd = " %20.6f f145
* f146 = WY_mwh; expected 2182671.67
quietly summarize value if role == "WY_mwh"
scalar f146 = r(sum)
display "WY_mwh = " %20.6f f146
* f147 = WY_usd_mwh; expected 140.9400060729244
scalar f147 = f145/f146
display "WY_usd_mwh = " %20.6f f147
