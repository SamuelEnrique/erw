* Reprint the figures of question q204 of chain 920 from q204.csv (Stata; not run here).
* Which state uses the most electricity for each person who lives there, and which the least?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q204.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_all; expected 6052069.97
quietly summarize value if role == "AK_all"
scalar f1 = r(sum)
display "AK_all = " %20.6f f1
* f2 = AK_res; expected 2039337.02
quietly summarize value if role == "AK_res"
scalar f2 = r(sum)
display "AK_res = " %20.6f f2
* f3 = AK_pop; expected 737270.0
quietly summarize value if role == "AK_pop"
scalar f3 = r(sum)
display "AK_pop = " %20.6f f3
* f4 = AK_mwh_pp; expected 8.208756588495396
scalar f4 = f1/f3
display "AK_mwh_pp = " %20.6f f4
* f5 = AK_res_mwh_pp; expected 2.766065376320751
scalar f5 = f2/f3
display "AK_res_mwh_pp = " %20.6f f5
* f6 = AL_all; expected 88781780.99000001
quietly summarize value if role == "AL_all"
scalar f6 = r(sum)
display "AL_all = " %20.6f f6
* f7 = AL_res; expected 33304290.0
quietly summarize value if role == "AL_res"
scalar f7 = r(sum)
display "AL_res = " %20.6f f7
* f8 = AL_pop; expected 5193088.0
quietly summarize value if role == "AL_pop"
scalar f8 = r(sum)
display "AL_pop = " %20.6f f8
* f9 = AL_mwh_pp; expected 17.096144141982574
scalar f9 = f6/f8
display "AL_mwh_pp = " %20.6f f9
* f10 = AL_res_mwh_pp; expected 6.41319577099406
scalar f10 = f7/f8
display "AL_res_mwh_pp = " %20.6f f10
* f11 = AR_all; expected 52936686.0
quietly summarize value if role == "AR_all"
scalar f11 = r(sum)
display "AR_all = " %20.6f f11
* f12 = AR_res; expected 19246458.01
quietly summarize value if role == "AR_res"
scalar f12 = r(sum)
display "AR_res = " %20.6f f12
* f13 = AR_pop; expected 3114791.0
quietly summarize value if role == "AR_pop"
scalar f13 = r(sum)
display "AR_pop = " %20.6f f13
* f14 = AR_mwh_pp; expected 16.995260998249965
scalar f14 = f11/f13
display "AR_mwh_pp = " %20.6f f14
* f15 = AR_res_mwh_pp; expected 6.179052787169348
scalar f15 = f12/f13
display "AR_res_mwh_pp = " %20.6f f15
* f16 = AZ_all; expected 92082779.01
quietly summarize value if role == "AZ_all"
scalar f16 = r(sum)
display "AZ_all = " %20.6f f16
* f17 = AZ_res; expected 39595028.01
quietly summarize value if role == "AZ_res"
scalar f17 = r(sum)
display "AZ_res = " %20.6f f17
* f18 = AZ_pop; expected 7623818.0
quietly summarize value if role == "AZ_pop"
scalar f18 = r(sum)
display "AZ_pop = " %20.6f f18
* f19 = AZ_mwh_pp; expected 12.078302368970508
scalar f19 = f16/f18
display "AZ_mwh_pp = " %20.6f f19
* f20 = AZ_res_mwh_pp; expected 5.193595651155365
scalar f20 = f17/f18
display "AZ_res_mwh_pp = " %20.6f f20
* f21 = CA_all; expected 242973989.0
quietly summarize value if role == "CA_all"
scalar f21 = r(sum)
display "CA_all = " %20.6f f21
* f22 = CA_res; expected 85113825.0
quietly summarize value if role == "CA_res"
scalar f22 = r(sum)
display "CA_res = " %20.6f f22
* f23 = CA_pop; expected 39355309.0
quietly summarize value if role == "CA_pop"
scalar f23 = r(sum)
display "CA_pop = " %20.6f f23
* f24 = CA_mwh_pp; expected 6.173855451115884
scalar f24 = f21/f23
display "CA_mwh_pp = " %20.6f f24
* f25 = CA_res_mwh_pp; expected 2.162702495869109
scalar f25 = f22/f23
display "CA_res_mwh_pp = " %20.6f f25
* f26 = CO_all; expected 56894225.98
quietly summarize value if role == "CO_all"
scalar f26 = r(sum)
display "CO_all = " %20.6f f26
* f27 = CO_res; expected 20548680.990000002
quietly summarize value if role == "CO_res"
scalar f27 = r(sum)
display "CO_res = " %20.6f f27
* f28 = CO_pop; expected 6012561.0
quietly summarize value if role == "CO_pop"
scalar f28 = r(sum)
display "CO_pop = " %20.6f f28
* f29 = CO_mwh_pp; expected 9.46256112495158
scalar f29 = f26/f28
display "CO_mwh_pp = " %20.6f f29
* f30 = CO_res_mwh_pp; expected 3.41762536629566
scalar f30 = f27/f28
display "CO_res_mwh_pp = " %20.6f f30
* f31 = CT_all; expected 27719996.03
quietly summarize value if role == "CT_all"
scalar f31 = r(sum)
display "CT_all = " %20.6f f31
* f32 = CT_res; expected 13367238.02
quietly summarize value if role == "CT_res"
scalar f32 = r(sum)
display "CT_res = " %20.6f f32
* f33 = CT_pop; expected 3688496.0
quietly summarize value if role == "CT_pop"
scalar f33 = r(sum)
display "CT_pop = " %20.6f f33
* f34 = CT_mwh_pp; expected 7.515257175282283
scalar f34 = f31/f33
display "CT_mwh_pp = " %20.6f f34
* f35 = CT_res_mwh_pp; expected 3.6240348423856226
scalar f35 = f32/f33
display "CT_res_mwh_pp = " %20.6f f35
* f36 = DC_all; expected 10250948.01
quietly summarize value if role == "DC_all"
scalar f36 = r(sum)
display "DC_all = " %20.6f f36
* f37 = DC_res; expected 2489890.02
quietly summarize value if role == "DC_res"
scalar f37 = r(sum)
display "DC_res = " %20.6f f37
* f38 = DC_pop; expected 693645.0
quietly summarize value if role == "DC_pop"
scalar f38 = r(sum)
display "DC_pop = " %20.6f f38
* f39 = DC_mwh_pp; expected 14.778378003157234
scalar f39 = f36/f38
display "DC_mwh_pp = " %20.6f f39
* f40 = DC_res_mwh_pp; expected 3.5895739463270115
scalar f40 = f37/f38
display "DC_res_mwh_pp = " %20.6f f40
* f41 = DE_all; expected 11569836.98
quietly summarize value if role == "DE_all"
scalar f41 = r(sum)
display "DE_all = " %20.6f f41
* f42 = DE_res; expected 5320069.01
quietly summarize value if role == "DE_res"
scalar f42 = r(sum)
display "DE_res = " %20.6f f42
* f43 = DE_pop; expected 1059952.0
quietly summarize value if role == "DE_pop"
scalar f43 = r(sum)
display "DE_pop = " %20.6f f43
* f44 = DE_mwh_pp; expected 10.915434831011217
scalar f44 = f41/f43
display "DE_mwh_pp = " %20.6f f44
* f45 = DE_res_mwh_pp; expected 5.019160311032953
scalar f45 = f42/f43
display "DE_res_mwh_pp = " %20.6f f45
* f46 = FL_all; expected 259077420.01
quietly summarize value if role == "FL_all"
scalar f46 = r(sum)
display "FL_all = " %20.6f f46
* f47 = FL_res; expected 141435638.99
quietly summarize value if role == "FL_res"
scalar f47 = r(sum)
display "FL_res = " %20.6f f47
* f48 = FL_pop; expected 23462518.0
quietly summarize value if role == "FL_pop"
scalar f48 = r(sum)
display "FL_pop = " %20.6f f48
* f49 = FL_mwh_pp; expected 11.0421831113779
scalar f49 = f46/f48
display "FL_mwh_pp = " %20.6f f49
* f50 = FL_res_mwh_pp; expected 6.0281526045073255
scalar f50 = f47/f48
display "FL_res_mwh_pp = " %20.6f f50
* f51 = GA_all; expected 153163001.98
quietly summarize value if role == "GA_all"
scalar f51 = r(sum)
display "GA_all = " %20.6f f51
* f52 = GA_res; expected 62917702.99
quietly summarize value if role == "GA_res"
scalar f52 = r(sum)
display "GA_res = " %20.6f f52
* f53 = GA_pop; expected 11302748.0
quietly summarize value if role == "GA_pop"
scalar f53 = r(sum)
display "GA_pop = " %20.6f f53
* f54 = GA_mwh_pp; expected 13.55095256304042
scalar f54 = f51/f53
display "GA_mwh_pp = " %20.6f f54
* f55 = GA_res_mwh_pp; expected 5.566584603142528
scalar f55 = f52/f53
display "GA_res_mwh_pp = " %20.6f f55
* f56 = HI_all; expected 9178678.02
quietly summarize value if role == "HI_all"
scalar f56 = r(sum)
display "HI_all = " %20.6f f56
* f57 = HI_res; expected 2772081.0
quietly summarize value if role == "HI_res"
scalar f57 = r(sum)
display "HI_res = " %20.6f f57
* f58 = HI_pop; expected 1432820.0
quietly summarize value if role == "HI_pop"
scalar f58 = r(sum)
display "HI_pop = " %20.6f f58
* f59 = HI_mwh_pp; expected 6.406023101296743
scalar f59 = f56/f58
display "HI_mwh_pp = " %20.6f f59
* f60 = HI_res_mwh_pp; expected 1.9347028935944501
scalar f60 = f57/f58
display "HI_res_mwh_pp = " %20.6f f60
* f61 = IA_all; expected 58952691.99
quietly summarize value if role == "IA_all"
scalar f61 = r(sum)
display "IA_all = " %20.6f f61
* f62 = IA_res; expected 15089329.0
quietly summarize value if role == "IA_res"
scalar f62 = r(sum)
display "IA_res = " %20.6f f62
* f63 = IA_pop; expected 3238387.0
quietly summarize value if role == "IA_pop"
scalar f63 = r(sum)
display "IA_pop = " %20.6f f63
* f64 = IA_mwh_pp; expected 18.204338144267503
scalar f64 = f61/f63
display "IA_mwh_pp = " %20.6f f64
* f65 = IA_res_mwh_pp; expected 4.659520001778663
scalar f65 = f62/f63
display "IA_res_mwh_pp = " %20.6f f65
* f66 = ID_all; expected 26808107.009999998
quietly summarize value if role == "ID_all"
scalar f66 = r(sum)
display "ID_all = " %20.6f f66
* f67 = ID_res; expected 9936216.01
quietly summarize value if role == "ID_res"
scalar f67 = r(sum)
display "ID_res = " %20.6f f67
* f68 = ID_pop; expected 2029733.0
quietly summarize value if role == "ID_pop"
scalar f68 = r(sum)
display "ID_pop = " %20.6f f68
* f69 = ID_mwh_pp; expected 13.207701214888854
scalar f69 = f66/f68
display "ID_mwh_pp = " %20.6f f69
* f70 = ID_res_mwh_pp; expected 4.895331558387236
scalar f70 = f67/f68
display "ID_res_mwh_pp = " %20.6f f70
* f71 = IL_all; expected 136323455.98
quietly summarize value if role == "IL_all"
scalar f71 = r(sum)
display "IL_all = " %20.6f f71
* f72 = IL_res; expected 46625606.0
quietly summarize value if role == "IL_res"
scalar f72 = r(sum)
display "IL_res = " %20.6f f72
* f73 = IL_pop; expected 12719141.0
quietly summarize value if role == "IL_pop"
scalar f73 = r(sum)
display "IL_pop = " %20.6f f73
* f74 = IL_mwh_pp; expected 10.717976629082104
scalar f74 = f71/f73
display "IL_mwh_pp = " %20.6f f74
* f75 = IL_res_mwh_pp; expected 3.665782618496013
scalar f75 = f72/f73
display "IL_res_mwh_pp = " %20.6f f75
* f76 = IN_all; expected 103504028.98
quietly summarize value if role == "IN_all"
scalar f76 = r(sum)
display "IN_all = " %20.6f f76
* f77 = IN_res; expected 34713250.0
quietly summarize value if role == "IN_res"
scalar f77 = r(sum)
display "IN_res = " %20.6f f77
* f78 = IN_pop; expected 6973333.0
quietly summarize value if role == "IN_pop"
scalar f78 = r(sum)
display "IN_pop = " %20.6f f78
* f79 = IN_mwh_pp; expected 14.842834693252136
scalar f79 = f76/f78
display "IN_mwh_pp = " %20.6f f79
* f80 = IN_res_mwh_pp; expected 4.9779997599426276
scalar f80 = f77/f78
display "IN_res_mwh_pp = " %20.6f f80
* f81 = KS_all; expected 41529087.95
quietly summarize value if role == "KS_all"
scalar f81 = r(sum)
display "KS_all = " %20.6f f81
* f82 = KS_res; expected 13943811.98
quietly summarize value if role == "KS_res"
scalar f82 = r(sum)
display "KS_res = " %20.6f f82
* f83 = KS_pop; expected 2977220.0
quietly summarize value if role == "KS_pop"
scalar f83 = r(sum)
display "KS_pop = " %20.6f f83
* f84 = KS_mwh_pp; expected 13.948948330993344
scalar f84 = f81/f83
display "KS_mwh_pp = " %20.6f f84
* f85 = KS_res_mwh_pp; expected 4.683500708714842
scalar f85 = f82/f83
display "KS_res_mwh_pp = " %20.6f f85
* f86 = KY_all; expected 76156122.98
quietly summarize value if role == "KY_all"
scalar f86 = r(sum)
display "KY_all = " %20.6f f86
* f87 = KY_res; expected 27428973.0
quietly summarize value if role == "KY_res"
scalar f87 = r(sum)
display "KY_res = " %20.6f f87
* f88 = KY_pop; expected 4606864.0
quietly summarize value if role == "KY_pop"
scalar f88 = r(sum)
display "KY_pop = " %20.6f f88
* f89 = KY_mwh_pp; expected 16.53101176418492
scalar f89 = f86/f88
display "KY_mwh_pp = " %20.6f f89
* f90 = KY_res_mwh_pp; expected 5.953935909547146
scalar f90 = f87/f88
display "KY_res_mwh_pp = " %20.6f f90
* f91 = LA_all; expected 97288589.01
quietly summarize value if role == "LA_all"
scalar f91 = r(sum)
display "LA_all = " %20.6f f91
* f92 = LA_res; expected 31699833.03
quietly summarize value if role == "LA_res"
scalar f92 = r(sum)
display "LA_res = " %20.6f f92
* f93 = LA_pop; expected 4618189.0
quietly summarize value if role == "LA_pop"
scalar f93 = r(sum)
display "LA_pop = " %20.6f f93
* f94 = LA_mwh_pp; expected 21.066393993403043
scalar f94 = f91/f93
display "LA_mwh_pp = " %20.6f f94
* f95 = LA_res_mwh_pp; expected 6.864126398897923
scalar f95 = f92/f93
display "LA_res_mwh_pp = " %20.6f f95
* f96 = MA_all; expected 51640516.980000004
quietly summarize value if role == "MA_all"
scalar f96 = r(sum)
display "MA_all = " %20.6f f96
* f97 = MA_res; expected 20861216.0
quietly summarize value if role == "MA_res"
scalar f97 = r(sum)
display "MA_res = " %20.6f f97
* f98 = MA_pop; expected 7154084.0
quietly summarize value if role == "MA_pop"
scalar f98 = r(sum)
display "MA_pop = " %20.6f f98
* f99 = MA_mwh_pp; expected 7.2183268997121095
scalar f99 = f96/f98
display "MA_mwh_pp = " %20.6f f99
* f100 = MA_res_mwh_pp; expected 2.9159870082598975
scalar f100 = f97/f98
display "MA_res_mwh_pp = " %20.6f f100
* f101 = MD_all; expected 59635939.02
quietly summarize value if role == "MD_all"
scalar f101 = r(sum)
display "MD_all = " %20.6f f101
* f102 = MD_res; expected 28008354.01
quietly summarize value if role == "MD_res"
scalar f102 = r(sum)
display "MD_res = " %20.6f f102
* f103 = MD_pop; expected 6265347.0
quietly summarize value if role == "MD_pop"
scalar f103 = r(sum)
display "MD_pop = " %20.6f f103
* f104 = MD_mwh_pp; expected 9.51837767644793
scalar f104 = f101/f103
display "MD_mwh_pp = " %20.6f f104
* f105 = MD_res_mwh_pp; expected 4.470359584233723
scalar f105 = f102/f103
display "MD_res_mwh_pp = " %20.6f f105
* f106 = ME_all; expected 11220316.0
quietly summarize value if role == "ME_all"
scalar f106 = r(sum)
display "ME_all = " %20.6f f106
* f107 = ME_res; expected 4793977.02
quietly summarize value if role == "ME_res"
scalar f107 = r(sum)
display "ME_res = " %20.6f f107
* f108 = ME_pop; expected 1414874.0
quietly summarize value if role == "ME_pop"
scalar f108 = r(sum)
display "ME_pop = " %20.6f f108
* f109 = ME_mwh_pp; expected 7.930258100721336
scalar f109 = f106/f108
display "ME_mwh_pp = " %20.6f f109
* f110 = ME_res_mwh_pp; expected 3.388271337235683
scalar f110 = f107/f108
display "ME_res_mwh_pp = " %20.6f f110
* f111 = MI_all; expected 100460616.02
quietly summarize value if role == "MI_all"
scalar f111 = r(sum)
display "MI_all = " %20.6f f111
* f112 = MI_res; expected 34574788.01
quietly summarize value if role == "MI_res"
scalar f112 = r(sum)
display "MI_res = " %20.6f f112
* f113 = MI_pop; expected 10127884.0
quietly summarize value if role == "MI_pop"
scalar f113 = r(sum)
display "MI_pop = " %20.6f f113
* f114 = MI_mwh_pp; expected 9.919210767026952
scalar f114 = f111/f113
display "MI_mwh_pp = " %20.6f f114
* f115 = MI_res_mwh_pp; expected 3.413821486304543
scalar f115 = f112/f113
display "MI_res_mwh_pp = " %20.6f f115
* f116 = MN_all; expected 65061536.0
quietly summarize value if role == "MN_all"
scalar f116 = r(sum)
display "MN_all = " %20.6f f116
* f117 = MN_res; expected 23246776.0
quietly summarize value if role == "MN_res"
scalar f117 = r(sum)
display "MN_res = " %20.6f f117
* f118 = MN_pop; expected 5830405.0
quietly summarize value if role == "MN_pop"
scalar f118 = r(sum)
display "MN_pop = " %20.6f f118
* f119 = MN_mwh_pp; expected 11.159007993441278
scalar f119 = f116/f118
display "MN_mwh_pp = " %20.6f f119
* f120 = MN_res_mwh_pp; expected 3.987163155904264
scalar f120 = f117/f118
display "MN_res_mwh_pp = " %20.6f f120
* f121 = MO_all; expected 80043851.98
quietly summarize value if role == "MO_all"
scalar f121 = r(sum)
display "MO_all = " %20.6f f121
* f122 = MO_res; expected 36770042.02
quietly summarize value if role == "MO_res"
scalar f122 = r(sum)
display "MO_res = " %20.6f f122
* f123 = MO_pop; expected 6270541.0
quietly summarize value if role == "MO_pop"
scalar f123 = r(sum)
display "MO_pop = " %20.6f f123
* f124 = MO_mwh_pp; expected 12.765063170785425
scalar f124 = f121/f123
display "MO_mwh_pp = " %20.6f f124
* f125 = MO_res_mwh_pp; expected 5.863934550463828
scalar f125 = f122/f123
display "MO_res_mwh_pp = " %20.6f f125
* f126 = MS_all; expected 49466436.0
quietly summarize value if role == "MS_all"
scalar f126 = r(sum)
display "MS_all = " %20.6f f126
* f127 = MS_res; expected 19147827.009999998
quietly summarize value if role == "MS_res"
scalar f127 = r(sum)
display "MS_res = " %20.6f f127
* f128 = MS_pop; expected 2954160.0
quietly summarize value if role == "MS_pop"
scalar f128 = r(sum)
display "MS_pop = " %20.6f f128
* f129 = MS_mwh_pp; expected 16.744670566252335
scalar f129 = f126/f128
display "MS_mwh_pp = " %20.6f f129
* f130 = MS_res_mwh_pp; expected 6.48164859384732
scalar f130 = f127/f128
display "MS_res_mwh_pp = " %20.6f f130
* f131 = MT_all; expected 15352668.0
quietly summarize value if role == "MT_all"
scalar f131 = r(sum)
display "MT_all = " %20.6f f131
* f132 = MT_res; expected 5790124.99
quietly summarize value if role == "MT_res"
scalar f132 = r(sum)
display "MT_res = " %20.6f f132
* f133 = MT_pop; expected 1144694.0
quietly summarize value if role == "MT_pop"
scalar f133 = r(sum)
display "MT_pop = " %20.6f f133
* f134 = MT_mwh_pp; expected 13.41202801796812
scalar f134 = f131/f133
display "MT_mwh_pp = " %20.6f f134
* f135 = MT_res_mwh_pp; expected 5.0582295268429815
scalar f135 = f132/f133
display "MT_res_mwh_pp = " %20.6f f135
* f136 = NC_all; expected 140436905.01
quietly summarize value if role == "NC_all"
scalar f136 = r(sum)
display "NC_all = " %20.6f f136
* f137 = NC_res; expected 64684660.03
quietly summarize value if role == "NC_res"
scalar f137 = r(sum)
display "NC_res = " %20.6f f137
* f138 = NC_pop; expected 11197968.0
quietly summarize value if role == "NC_pop"
scalar f138 = r(sum)
display "NC_pop = " %20.6f f138
* f139 = NC_mwh_pp; expected 12.541284723264077
scalar f139 = f136/f138
display "NC_mwh_pp = " %20.6f f139
* f140 = NC_res_mwh_pp; expected 5.776464089734852
scalar f140 = f137/f138
display "NC_res_mwh_pp = " %20.6f f140
* f141 = ND_all; expected 30276856.02
quietly summarize value if role == "ND_all"
scalar f141 = r(sum)
display "ND_all = " %20.6f f141
* f142 = ND_res; expected 5137259.02
quietly summarize value if role == "ND_res"
scalar f142 = r(sum)
display "ND_res = " %20.6f f142
* f143 = ND_pop; expected 799358.0
quietly summarize value if role == "ND_pop"
scalar f143 = r(sum)
display "ND_pop = " %20.6f f143
* f144 = ND_mwh_pp; expected 37.87646588887582
scalar f144 = f141/f143
display "ND_mwh_pp = " %20.6f f144
* f145 = ND_res_mwh_pp; expected 6.4267312268095145
scalar f145 = f142/f143
display "ND_res_mwh_pp = " %20.6f f145
* f146 = NE_all; expected 37554507.99
quietly summarize value if role == "NE_all"
scalar f146 = r(sum)
display "NE_all = " %20.6f f146
* f147 = NE_res; expected 10687424.02
quietly summarize value if role == "NE_res"
scalar f147 = r(sum)
display "NE_res = " %20.6f f147
* f148 = NE_pop; expected 2018006.0
quietly summarize value if role == "NE_pop"
scalar f148 = r(sum)
display "NE_pop = " %20.6f f148
* f149 = NE_mwh_pp; expected 18.60971076894717
scalar f149 = f146/f148
display "NE_mwh_pp = " %20.6f f149
* f150 = NE_res_mwh_pp; expected 5.296031835386019
scalar f150 = f147/f148
display "NE_res_mwh_pp = " %20.6f f150
* f151 = NH_all; expected 11110327.01
quietly summarize value if role == "NH_all"
scalar f151 = r(sum)
display "NH_all = " %20.6f f151
* f152 = NH_res; expected 5053198.02
quietly summarize value if role == "NH_res"
scalar f152 = r(sum)
display "NH_res = " %20.6f f152
* f153 = NH_pop; expected 1415342.0
quietly summarize value if role == "NH_pop"
scalar f153 = r(sum)
display "NH_pop = " %20.6f f153
* f154 = NH_mwh_pp; expected 7.849923912383014
scalar f154 = f151/f153
display "NH_mwh_pp = " %20.6f f154
* f155 = NH_res_mwh_pp; expected 3.570301750389658
scalar f155 = f152/f153
display "NH_res_mwh_pp = " %20.6f f155
* f156 = NJ_all; expected 74000549.01
quietly summarize value if role == "NJ_all"
scalar f156 = r(sum)
display "NJ_all = " %20.6f f156
* f157 = NJ_res; expected 30403688.0
quietly summarize value if role == "NJ_res"
scalar f157 = r(sum)
display "NJ_res = " %20.6f f157
* f158 = NJ_pop; expected 9548215.0
quietly summarize value if role == "NJ_pop"
scalar f158 = r(sum)
display "NJ_pop = " %20.6f f158
* f159 = NJ_mwh_pp; expected 7.750197184499931
scalar f159 = f156/f158
display "NJ_mwh_pp = " %20.6f f159
* f160 = NJ_res_mwh_pp; expected 3.184227418423234
scalar f160 = f157/f158
display "NJ_res_mwh_pp = " %20.6f f160
* f161 = NM_all; expected 31509274.009999998
quietly summarize value if role == "NM_all"
scalar f161 = r(sum)
display "NM_all = " %20.6f f161
* f162 = NM_res; expected 7239364.01
quietly summarize value if role == "NM_res"
scalar f162 = r(sum)
display "NM_res = " %20.6f f162
* f163 = NM_pop; expected 2125498.0
quietly summarize value if role == "NM_pop"
scalar f163 = r(sum)
display "NM_pop = " %20.6f f163
* f164 = NM_mwh_pp; expected 14.824419505452369
scalar f164 = f161/f163
display "NM_mwh_pp = " %20.6f f164
* f165 = NM_res_mwh_pp; expected 3.4059613370607735
scalar f165 = f162/f163
display "NM_res_mwh_pp = " %20.6f f165
* f166 = NV_all; expected 39842342.03
quietly summarize value if role == "NV_all"
scalar f166 = r(sum)
display "NV_all = " %20.6f f166
* f167 = NV_res; expected 13905209.02
quietly summarize value if role == "NV_res"
scalar f167 = r(sum)
display "NV_res = " %20.6f f167
* f168 = NV_pop; expected 3282188.0
quietly summarize value if role == "NV_pop"
scalar f168 = r(sum)
display "NV_pop = " %20.6f f168
* f169 = NV_mwh_pp; expected 12.138957923799612
scalar f169 = f166/f168
display "NV_mwh_pp = " %20.6f f169
* f170 = NV_res_mwh_pp; expected 4.23656689379158
scalar f170 = f167/f168
display "NV_res_mwh_pp = " %20.6f f170
* f171 = NY_all; expected 143761123.01
quietly summarize value if role == "NY_all"
scalar f171 = r(sum)
display "NY_all = " %20.6f f171
* f172 = NY_res; expected 52505369.04
quietly summarize value if role == "NY_res"
scalar f172 = r(sum)
display "NY_res = " %20.6f f172
* f173 = NY_pop; expected 20002427.0
quietly summarize value if role == "NY_pop"
scalar f173 = r(sum)
display "NY_pop = " %20.6f f173
* f174 = NY_mwh_pp; expected 7.187183985723332
scalar f174 = f171/f173
display "NY_mwh_pp = " %20.6f f174
* f175 = NY_res_mwh_pp; expected 2.6249499143278965
scalar f175 = f172/f173
display "NY_res_mwh_pp = " %20.6f f175
* f176 = OH_all; expected 161909384.04
quietly summarize value if role == "OH_all"
scalar f176 = r(sum)
display "OH_all = " %20.6f f176
* f177 = OH_res; expected 54014836.019999996
quietly summarize value if role == "OH_res"
scalar f177 = r(sum)
display "OH_res = " %20.6f f177
* f178 = OH_pop; expected 11900510.0
quietly summarize value if role == "OH_pop"
scalar f178 = r(sum)
display "OH_pop = " %20.6f f178
* f179 = OH_mwh_pp; expected 13.605247509560513
scalar f179 = f176/f178
display "OH_mwh_pp = " %20.6f f179
* f180 = OH_res_mwh_pp; expected 4.538867327534702
scalar f180 = f177/f178
display "OH_res_mwh_pp = " %20.6f f180
* f181 = OK_all; expected 74470647.0
quietly summarize value if role == "OK_all"
scalar f181 = r(sum)
display "OK_all = " %20.6f f181
* f182 = OK_res; expected 24229540.03
quietly summarize value if role == "OK_res"
scalar f182 = r(sum)
display "OK_res = " %20.6f f182
* f183 = OK_pop; expected 4123288.0
quietly summarize value if role == "OK_pop"
scalar f183 = r(sum)
display "OK_pop = " %20.6f f183
* f184 = OK_mwh_pp; expected 18.060986038326696
scalar f184 = f181/f183
display "OK_mwh_pp = " %20.6f f184
* f185 = OK_res_mwh_pp; expected 5.8762667148159435
scalar f185 = f182/f183
display "OK_res_mwh_pp = " %20.6f f185
* f186 = OR_all; expected 61544832.99
quietly summarize value if role == "OR_all"
scalar f186 = r(sum)
display "OR_all = " %20.6f f186
* f187 = OR_res; expected 19630147.990000002
quietly summarize value if role == "OR_res"
scalar f187 = r(sum)
display "OR_res = " %20.6f f187
* f188 = OR_pop; expected 4273586.0
quietly summarize value if role == "OR_pop"
scalar f188 = r(sum)
display "OR_pop = " %20.6f f188
* f189 = OR_mwh_pp; expected 14.401215510814572
scalar f189 = f186/f188
display "OR_mwh_pp = " %20.6f f189
* f190 = OR_res_mwh_pp; expected 4.593366786113583
scalar f190 = f187/f188
display "OR_res_mwh_pp = " %20.6f f190
* f191 = PA_all; expected 143390782.06
quietly summarize value if role == "PA_all"
scalar f191 = r(sum)
display "PA_all = " %20.6f f191
* f192 = PA_res; expected 56056917.019999996
quietly summarize value if role == "PA_res"
scalar f192 = r(sum)
display "PA_res = " %20.6f f192
* f193 = PA_pop; expected 13059432.0
quietly summarize value if role == "PA_pop"
scalar f193 = r(sum)
display "PA_pop = " %20.6f f193
* f194 = PA_mwh_pp; expected 10.979863600499623
scalar f194 = f191/f193
display "PA_mwh_pp = " %20.6f f194
* f195 = PA_res_mwh_pp; expected 4.292446794010643
scalar f195 = f192/f193
display "PA_res_mwh_pp = " %20.6f f195
* f196 = RI_all; expected 7438310.99
quietly summarize value if role == "RI_all"
scalar f196 = r(sum)
display "RI_all = " %20.6f f196
* f197 = RI_res; expected 3134178.0100000002
quietly summarize value if role == "RI_res"
scalar f197 = r(sum)
display "RI_res = " %20.6f f197
* f198 = RI_pop; expected 1114521.0
quietly summarize value if role == "RI_pop"
scalar f198 = r(sum)
display "RI_pop = " %20.6f f198
* f199 = RI_mwh_pp; expected 6.673998058358703
scalar f199 = f196/f198
display "RI_mwh_pp = " %20.6f f199
* f200 = RI_res_mwh_pp; expected 2.8121300630495076
scalar f200 = f197/f198
display "RI_res_mwh_pp = " %20.6f f200
* f201 = SC_all; expected 84955054.03
quietly summarize value if role == "SC_all"
scalar f201 = r(sum)
display "SC_all = " %20.6f f201
* f202 = SC_res; expected 33649192.01
quietly summarize value if role == "SC_res"
scalar f202 = r(sum)
display "SC_res = " %20.6f f202
* f203 = SC_pop; expected 5570274.0
quietly summarize value if role == "SC_pop"
scalar f203 = r(sum)
display "SC_pop = " %20.6f f203
* f204 = SC_mwh_pp; expected 15.251503611851051
scalar f204 = f201/f203
display "SC_mwh_pp = " %20.6f f204
* f205 = SC_res_mwh_pp; expected 6.040850415975946
scalar f205 = f202/f203
display "SC_res_mwh_pp = " %20.6f f205
* f206 = SD_all; expected 13852628.99
quietly summarize value if role == "SD_all"
scalar f206 = r(sum)
display "SD_all = " %20.6f f206
* f207 = SD_res; expected 5266829.01
quietly summarize value if role == "SD_res"
scalar f207 = r(sum)
display "SD_res = " %20.6f f207
* f208 = SD_pop; expected 935094.0
quietly summarize value if role == "SD_pop"
scalar f208 = r(sum)
display "SD_pop = " %20.6f f208
* f209 = SD_mwh_pp; expected 14.814156640936634
scalar f209 = f206/f208
display "SD_mwh_pp = " %20.6f f209
* f210 = SD_res_mwh_pp; expected 5.632405950631701
scalar f210 = f207/f208
display "SD_res_mwh_pp = " %20.6f f210
* f211 = TN_all; expected 107052930.98
quietly summarize value if role == "TN_all"
scalar f211 = r(sum)
display "TN_all = " %20.6f f211
* f212 = TN_res; expected 45320108.0
quietly summarize value if role == "TN_res"
scalar f212 = r(sum)
display "TN_res = " %20.6f f212
* f213 = TN_pop; expected 7315076.0
quietly summarize value if role == "TN_pop"
scalar f213 = r(sum)
display "TN_pop = " %20.6f f213
* f214 = TN_mwh_pp; expected 14.63456168876441
scalar f214 = f211/f213
display "TN_mwh_pp = " %20.6f f214
* f215 = TN_res_mwh_pp; expected 6.19543911778907
scalar f215 = f212/f213
display "TN_res_mwh_pp = " %20.6f f215
* f216 = TX_all; expected 533260492.95
quietly summarize value if role == "TX_all"
scalar f216 = r(sum)
display "TX_all = " %20.6f f216
* f217 = TX_res; expected 170458129.01
quietly summarize value if role == "TX_res"
scalar f217 = r(sum)
display "TX_res = " %20.6f f217
* f218 = TX_pop; expected 31709821.0
quietly summarize value if role == "TX_pop"
scalar f218 = r(sum)
display "TX_pop = " %20.6f f218
* f219 = TX_mwh_pp; expected 16.816887517277376
scalar f219 = f216/f218
display "TX_mwh_pp = " %20.6f f219
* f220 = TX_res_mwh_pp; expected 5.375562637518515
scalar f220 = f217/f218
display "TX_res_mwh_pp = " %20.6f f220
* f221 = UT_all; expected 35294350.01
quietly summarize value if role == "UT_all"
scalar f221 = r(sum)
display "UT_all = " %20.6f f221
* f222 = UT_res; expected 11922485.01
quietly summarize value if role == "UT_res"
scalar f222 = r(sum)
display "UT_res = " %20.6f f222
* f223 = UT_pop; expected 3538904.0
quietly summarize value if role == "UT_pop"
scalar f223 = r(sum)
display "UT_pop = " %20.6f f223
* f224 = UT_mwh_pp; expected 9.973243131206724
scalar f224 = f221/f223
display "UT_mwh_pp = " %20.6f f224
* f225 = UT_res_mwh_pp; expected 3.368976669047818
scalar f225 = f222/f223
display "UT_res_mwh_pp = " %20.6f f225
* f226 = VA_all; expected 147590481.02
quietly summarize value if role == "VA_all"
scalar f226 = r(sum)
display "VA_all = " %20.6f f226
* f227 = VA_res; expected 47172714.01
quietly summarize value if role == "VA_res"
scalar f227 = r(sum)
display "VA_res = " %20.6f f227
* f228 = VA_pop; expected 8880107.0
quietly summarize value if role == "VA_pop"
scalar f228 = r(sum)
display "VA_pop = " %20.6f f228
* f229 = VA_mwh_pp; expected 16.62034939669083
scalar f229 = f226/f228
display "VA_mwh_pp = " %20.6f f229
* f230 = VA_res_mwh_pp; expected 5.312178559334927
scalar f230 = f227/f228
display "VA_res_mwh_pp = " %20.6f f230
* f231 = VT_all; expected 5486548.0
quietly summarize value if role == "VT_all"
scalar f231 = r(sum)
display "VT_all = " %20.6f f231
* f232 = VT_res; expected 2228407.0
quietly summarize value if role == "VT_res"
scalar f232 = r(sum)
display "VT_res = " %20.6f f232
* f233 = VT_pop; expected 644663.0
quietly summarize value if role == "VT_pop"
scalar f233 = r(sum)
display "VT_pop = " %20.6f f233
* f234 = VT_mwh_pp; expected 8.510722656643859
scalar f234 = f231/f233
display "VT_mwh_pp = " %20.6f f234
* f235 = VT_res_mwh_pp; expected 3.4567006327336918
scalar f235 = f232/f233
display "VT_res_mwh_pp = " %20.6f f235
* f236 = WA_all; expected 90115305.01
quietly summarize value if role == "WA_all"
scalar f236 = r(sum)
display "WA_all = " %20.6f f236
* f237 = WA_res; expected 38623803.99
quietly summarize value if role == "WA_res"
scalar f237 = r(sum)
display "WA_res = " %20.6f f237
* f238 = WA_pop; expected 8001020.0
quietly summarize value if role == "WA_pop"
scalar f238 = r(sum)
display "WA_pop = " %20.6f f238
* f239 = WA_mwh_pp; expected 11.262977096670175
scalar f239 = f236/f238
display "WA_mwh_pp = " %20.6f f239
* f240 = WA_res_mwh_pp; expected 4.827360010348681
scalar f240 = f237/f238
display "WA_res_mwh_pp = " %20.6f f240
* f241 = WI_all; expected 69937923.01
quietly summarize value if role == "WI_all"
scalar f241 = r(sum)
display "WI_all = " %20.6f f241
* f242 = WI_res; expected 22954686.0
quietly summarize value if role == "WI_res"
scalar f242 = r(sum)
display "WI_res = " %20.6f f242
* f243 = WI_pop; expected 5972787.0
quietly summarize value if role == "WI_pop"
scalar f243 = r(sum)
display "WI_pop = " %20.6f f243
* f244 = WI_mwh_pp; expected 11.709428615150683
scalar f244 = f241/f243
display "WI_mwh_pp = " %20.6f f244
* f245 = WI_res_mwh_pp; expected 3.843211887515828
scalar f245 = f242/f243
display "WI_res_mwh_pp = " %20.6f f245
* f246 = WV_all; expected 33677743.019999996
quietly summarize value if role == "WV_all"
scalar f246 = r(sum)
display "WV_all = " %20.6f f246
* f247 = WV_res; expected 11161711.01
quietly summarize value if role == "WV_res"
scalar f247 = r(sum)
display "WV_res = " %20.6f f247
* f248 = WV_pop; expected 1766147.0
quietly summarize value if role == "WV_pop"
scalar f248 = r(sum)
display "WV_pop = " %20.6f f248
* f249 = WV_mwh_pp; expected 19.068482419640038
scalar f249 = f246/f248
display "WV_mwh_pp = " %20.6f f249
* f250 = WV_res_mwh_pp; expected 6.319808605965415
scalar f250 = f247/f248
display "WV_res_mwh_pp = " %20.6f f250
* f251 = WY_all; expected 17314680.0
quietly summarize value if role == "WY_all"
scalar f251 = r(sum)
display "WY_all = " %20.6f f251
* f252 = WY_res; expected 2930750.99
quietly summarize value if role == "WY_res"
scalar f252 = r(sum)
display "WY_res = " %20.6f f252
* f253 = WY_pop; expected 588753.0
quietly summarize value if role == "WY_pop"
scalar f253 = r(sum)
display "WY_pop = " %20.6f f253
* f254 = WY_mwh_pp; expected 29.409073074786882
scalar f254 = f251/f253
display "WY_mwh_pp = " %20.6f f254
* f255 = WY_res_mwh_pp; expected 4.977895637049833
scalar f255 = f252/f253
display "WY_res_mwh_pp = " %20.6f f255
* f256 = us_all; expected 4079909354.07
quietly summarize value if role == "us_all"
scalar f256 = r(sum)
display "us_all = " %20.6f f256
* f257 = us_res; expected 1519150969.41
quietly summarize value if role == "us_res"
scalar f257 = r(sum)
display "us_res = " %20.6f f257
* f258 = us_pop; expected 341784857.0
quietly summarize value if role == "us_pop"
scalar f258 = r(sum)
display "us_pop = " %20.6f f258
* f259 = us_mwh_pp; expected 11.937068803694835
scalar f259 = f256/f258
display "us_mwh_pp = " %20.6f f259
* f260 = us_res_mwh_pp; expected 4.444757976536099
scalar f260 = f257/f258
display "us_res_mwh_pp = " %20.6f f260
