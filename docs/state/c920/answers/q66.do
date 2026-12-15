* Reprint the figures of question q66 of chain 920 from q66.csv (Stata; not run here).
* Which state's homes use the most electricity each, and which the least?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q66.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_mwh; expected 1580359.69
quietly summarize value if role == "AK_mwh"
scalar f1 = r(sum)
display "AK_mwh = " %20.6f f1
* f2 = AK_cust; expected 304998.8888888889
quietly summarize value if role == "AK_cust"
scalar f2 = r(mean)
display "AK_cust = " %20.6f f2
* f3 = AK_mwh_per_home; expected 5.181526056561226
scalar f3 = f1/f2
display "AK_mwh_per_home = " %20.6f f3
* f4 = AL_mwh; expected 26725274.15
quietly summarize value if role == "AL_mwh"
scalar f4 = r(sum)
display "AL_mwh = " %20.6f f4
* f5 = AL_cust; expected 2449342.222222222
quietly summarize value if role == "AL_cust"
scalar f5 = r(mean)
display "AL_cust = " %20.6f f5
* f6 = AL_mwh_per_home; expected 10.911204611396801
scalar f6 = f4/f5
display "AL_mwh_per_home = " %20.6f f6
* f7 = AR_mwh; expected 15509023.62
quietly summarize value if role == "AR_mwh"
scalar f7 = r(sum)
display "AR_mwh = " %20.6f f7
* f8 = AR_cust; expected 1506214.6666666667
quietly summarize value if role == "AR_cust"
scalar f8 = r(mean)
display "AR_cust = " %20.6f f8
* f9 = AR_mwh_per_home; expected 10.296688754413934
scalar f9 = f7/f8
display "AR_mwh_per_home = " %20.6f f9
* f10 = AZ_mwh; expected 33505709.09
quietly summarize value if role == "AZ_mwh"
scalar f10 = r(sum)
display "AZ_mwh = " %20.6f f10
* f11 = AZ_cust; expected 3206688.5555555555
quietly summarize value if role == "AZ_cust"
scalar f11 = r(mean)
display "AZ_cust = " %20.6f f11
* f12 = AZ_mwh_per_home; expected 10.448694505099878
scalar f12 = f10/f11
display "AZ_mwh_per_home = " %20.6f f12
* f13 = CA_mwh; expected 67971743.2
quietly summarize value if role == "CA_mwh"
scalar f13 = r(sum)
display "CA_mwh = " %20.6f f13
* f14 = CA_cust; expected 14303813.666666666
quietly summarize value if role == "CA_cust"
scalar f14 = r(mean)
display "CA_cust = " %20.6f f14
* f15 = CA_mwh_per_home; expected 4.752001444090401
scalar f15 = f13/f14
display "CA_mwh_per_home = " %20.6f f15
* f16 = CT_mwh; expected 10382082.6
quietly summarize value if role == "CT_mwh"
scalar f16 = r(sum)
display "CT_mwh = " %20.6f f16
* f17 = CT_cust; expected 1607822.0
quietly summarize value if role == "CT_cust"
scalar f17 = r(mean)
display "CT_cust = " %20.6f f17
* f18 = CT_mwh_per_home; expected 6.45723382314709
scalar f18 = f16/f17
display "CT_mwh_per_home = " %20.6f f18
* f19 = DC_mwh; expected 1957448.96
quietly summarize value if role == "DC_mwh"
scalar f19 = r(sum)
display "DC_mwh = " %20.6f f19
* f20 = DC_cust; expected 326777.6666666667
quietly summarize value if role == "DC_cust"
scalar f20 = r(mean)
display "DC_cust = " %20.6f f20
* f21 = DC_mwh_per_home; expected 5.990155263568603
scalar f21 = f19/f20
display "DC_mwh_per_home = " %20.6f f21
* f22 = DE_mwh; expected 4265258.97
quietly summarize value if role == "DE_mwh"
scalar f22 = r(sum)
display "DE_mwh = " %20.6f f22
* f23 = DE_cust; expected 482082.77777777775
quietly summarize value if role == "DE_cust"
scalar f23 = r(mean)
display "DE_cust = " %20.6f f23
* f24 = DE_mwh_per_home; expected 8.847565535656049
scalar f24 = f22/f23
display "DE_mwh_per_home = " %20.6f f24
* f25 = FL_mwh; expected 112216289.08
quietly summarize value if role == "FL_mwh"
scalar f25 = r(sum)
display "FL_mwh = " %20.6f f25
* f26 = FL_cust; expected 10768701.333333334
quietly summarize value if role == "FL_cust"
scalar f26 = r(mean)
display "FL_cust = " %20.6f f26
* f27 = FL_mwh_per_home; expected 10.420596282361995
scalar f27 = f25/f26
display "FL_mwh_per_home = " %20.6f f27
* f28 = GA_mwh; expected 50853846.22
quietly summarize value if role == "GA_mwh"
scalar f28 = r(sum)
display "GA_mwh = " %20.6f f28
* f29 = GA_cust; expected 4906851.777777778
quietly summarize value if role == "GA_cust"
scalar f29 = r(mean)
display "GA_cust = " %20.6f f29
* f30 = GA_mwh_per_home; expected 10.363843972281298
scalar f30 = f28/f29
display "GA_mwh_per_home = " %20.6f f30
* f31 = HI_mwh; expected 2063896.42
quietly summarize value if role == "HI_mwh"
scalar f31 = r(sum)
display "HI_mwh = " %20.6f f31
* f32 = HI_cust; expected 451185.8888888889
quietly summarize value if role == "HI_cust"
scalar f32 = r(mean)
display "HI_cust = " %20.6f f32
* f33 = HI_mwh_per_home; expected 4.574381581575271
scalar f33 = f31/f32
display "HI_mwh_per_home = " %20.6f f33
* f34 = IA_mwh; expected 11742063.69
quietly summarize value if role == "IA_mwh"
scalar f34 = r(sum)
display "IA_mwh = " %20.6f f34
* f35 = IA_cust; expected 1485097.4444444445
quietly summarize value if role == "IA_cust"
scalar f35 = r(mean)
display "IA_cust = " %20.6f f35
* f36 = IA_mwh_per_home; expected 7.906594771895626
scalar f36 = f34/f35
display "IA_mwh_per_home = " %20.6f f36
* f37 = ID_mwh; expected 7373157.22
quietly summarize value if role == "ID_mwh"
scalar f37 = r(sum)
display "ID_mwh = " %20.6f f37
* f38 = ID_cust; expected 905020.2222222222
quietly summarize value if role == "ID_cust"
scalar f38 = r(mean)
display "ID_cust = " %20.6f f38
* f39 = ID_mwh_per_home; expected 8.14695300608384
scalar f39 = f37/f38
display "ID_mwh_per_home = " %20.6f f39
* f40 = IL_mwh; expected 36227983.480000004
quietly summarize value if role == "IL_mwh"
scalar f40 = r(sum)
display "IL_mwh = " %20.6f f40
* f41 = IL_cust; expected 5416957.888888889
quietly summarize value if role == "IL_cust"
scalar f41 = r(mean)
display "IL_cust = " %20.6f f41
* f42 = IL_mwh_per_home; expected 6.687883535943637
scalar f42 = f40/f41
display "IL_mwh_per_home = " %20.6f f42
* f43 = IN_mwh; expected 26668394.93
quietly summarize value if role == "IN_mwh"
scalar f43 = r(sum)
display "IN_mwh = " %20.6f f43
* f44 = IN_cust; expected 3035720.222222222
quietly summarize value if role == "IN_cust"
scalar f44 = r(mean)
display "IN_cust = " %20.6f f44
* f45 = IN_mwh_per_home; expected 8.784865856471477
scalar f45 = f43/f44
display "IN_mwh_per_home = " %20.6f f45
* f46 = KS_mwh; expected 11827857.21
quietly summarize value if role == "KS_mwh"
scalar f46 = r(sum)
display "KS_mwh = " %20.6f f46
* f47 = KS_cust; expected 1357588.6666666667
quietly summarize value if role == "KS_cust"
scalar f47 = r(mean)
display "KS_cust = " %20.6f f47
* f48 = KS_mwh_per_home; expected 8.71240125997909
scalar f48 = f46/f47
display "KS_mwh_per_home = " %20.6f f48
* f49 = KY_mwh; expected 21439255.75
quietly summarize value if role == "KY_mwh"
scalar f49 = r(sum)
display "KY_mwh = " %20.6f f49
* f50 = KY_cust; expected 2029650.0
quietly summarize value if role == "KY_cust"
scalar f50 = r(mean)
display "KY_cust = " %20.6f f50
* f51 = KY_mwh_per_home; expected 10.563030941295297
scalar f51 = f49/f50
display "KY_mwh_per_home = " %20.6f f51
* f52 = LA_mwh; expected 25356337.0
quietly summarize value if role == "LA_mwh"
scalar f52 = r(sum)
display "LA_mwh = " %20.6f f52
* f53 = LA_cust; expected 2176801.0
quietly summarize value if role == "LA_cust"
scalar f53 = r(mean)
display "LA_cust = " %20.6f f53
* f54 = LA_mwh_per_home; expected 11.648440532689943
scalar f54 = f52/f53
display "LA_mwh_per_home = " %20.6f f54
* f55 = MA_mwh; expected 16737355.28
quietly summarize value if role == "MA_mwh"
scalar f55 = r(sum)
display "MA_mwh = " %20.6f f55
* f56 = MA_cust; expected 2939363.888888889
quietly summarize value if role == "MA_cust"
scalar f56 = r(mean)
display "MA_cust = " %20.6f f56
* f57 = MA_mwh_per_home; expected 5.694210010291342
scalar f57 = f55/f56
display "MA_mwh_per_home = " %20.6f f57
* f58 = MD_mwh; expected 22006676.37
quietly summarize value if role == "MD_mwh"
scalar f58 = r(sum)
display "MD_mwh = " %20.6f f58
* f59 = MD_cust; expected 2481959.888888889
quietly summarize value if role == "MD_cust"
scalar f59 = r(mean)
display "MD_cust = " %20.6f f59
* f60 = MD_mwh_per_home; expected 8.866652708014486
scalar f60 = f58/f59
display "MD_mwh_per_home = " %20.6f f60
* f61 = ME_mwh; expected 3624203.0
quietly summarize value if role == "ME_mwh"
scalar f61 = r(sum)
display "ME_mwh = " %20.6f f61
* f62 = ME_cust; expected 756073.6666666666
quietly summarize value if role == "ME_cust"
scalar f62 = r(mean)
display "ME_cust = " %20.6f f62
* f63 = ME_mwh_per_home; expected 4.793452225334304
scalar f63 = f61/f62
display "ME_mwh_per_home = " %20.6f f63
* f64 = MI_mwh; expected 26568824.21
quietly summarize value if role == "MI_mwh"
scalar f64 = r(sum)
display "MI_mwh = " %20.6f f64
* f65 = MI_cust; expected 4558929.666666667
quietly summarize value if role == "MI_cust"
scalar f65 = r(mean)
display "MI_cust = " %20.6f f65
* f66 = MI_mwh_per_home; expected 5.827864466579107
scalar f66 = f64/f65
display "MI_mwh_per_home = " %20.6f f66
* f67 = MN_mwh; expected 18041782.31
quietly summarize value if role == "MN_mwh"
scalar f67 = r(sum)
display "MN_mwh = " %20.6f f67
* f68 = MN_cust; expected 2638849.777777778
quietly summarize value if role == "MN_cust"
scalar f68 = r(mean)
display "MN_cust = " %20.6f f68
* f69 = MN_mwh_per_home; expected 6.836987259348011
scalar f69 = f67/f68
display "MN_mwh_per_home = " %20.6f f69
* f70 = MO_mwh; expected 29104654.45
quietly summarize value if role == "MO_mwh"
scalar f70 = r(sum)
display "MO_mwh = " %20.6f f70
* f71 = MO_cust; expected 2909998.3333333335
quietly summarize value if role == "MO_cust"
scalar f71 = r(mean)
display "MO_cust = " %20.6f f71
* f72 = MO_mwh_per_home; expected 10.001605195650168
scalar f72 = f70/f71
display "MO_mwh_per_home = " %20.6f f72
* f73 = MS_mwh; expected 15323555.52
quietly summarize value if role == "MS_mwh"
scalar f73 = r(sum)
display "MS_mwh = " %20.6f f73
* f74 = MS_cust; expected 1358536.0
quietly summarize value if role == "MS_cust"
scalar f74 = r(mean)
display "MS_cust = " %20.6f f74
* f75 = MS_mwh_per_home; expected 11.279462244651596
scalar f75 = f73/f74
display "MS_mwh_per_home = " %20.6f f75
* f76 = MT_mwh; expected 4274520.13
quietly summarize value if role == "MT_mwh"
scalar f76 = r(sum)
display "MT_mwh = " %20.6f f76
* f77 = MT_cust; expected 573057.5555555555
quietly summarize value if role == "MT_cust"
scalar f77 = r(mean)
display "MT_cust = " %20.6f f77
* f78 = MT_mwh_per_home; expected 7.459146273459443
scalar f78 = f76/f77
display "MT_mwh_per_home = " %20.6f f78
* f79 = NC_mwh; expected 51829787.78
quietly summarize value if role == "NC_mwh"
scalar f79 = r(sum)
display "NC_mwh = " %20.6f f79
* f80 = NC_cust; expected 5236271.111111111
quietly summarize value if role == "NC_cust"
scalar f80 = r(mean)
display "NC_cust = " %20.6f f80
* f81 = NC_mwh_per_home; expected 9.898224648838317
scalar f81 = f79/f80
display "NC_mwh_per_home = " %20.6f f81
* f82 = ND_mwh; expected 3816111.7800000003
quietly summarize value if role == "ND_mwh"
scalar f82 = r(sum)
display "ND_mwh = " %20.6f f82
* f83 = ND_cust; expected 401778.6666666667
quietly summarize value if role == "ND_cust"
scalar f83 = r(mean)
display "ND_cust = " %20.6f f83
* f84 = ND_mwh_per_home; expected 9.49804481074157
scalar f84 = f82/f83
display "ND_mwh_per_home = " %20.6f f84
* f85 = NE_mwh; expected 8311969.65
quietly summarize value if role == "NE_mwh"
scalar f85 = r(sum)
display "NE_mwh = " %20.6f f85
* f86 = NE_cust; expected 931855.1111111111
quietly summarize value if role == "NE_cust"
scalar f86 = r(mean)
display "NE_cust = " %20.6f f86
* f87 = NE_mwh_per_home; expected 8.919809046375354
scalar f87 = f85/f86
display "NE_mwh_per_home = " %20.6f f87
* f88 = NH_mwh; expected 3917766.66
quietly summarize value if role == "NH_mwh"
scalar f88 = r(sum)
display "NH_mwh = " %20.6f f88
* f89 = NH_cust; expected 663348.7777777778
quietly summarize value if role == "NH_cust"
scalar f89 = r(mean)
display "NH_cust = " %20.6f f89
* f90 = NH_mwh_per_home; expected 5.906043383579512
scalar f90 = f88/f89
display "NH_mwh_per_home = " %20.6f f90
* f91 = NJ_mwh; expected 24487093.68
quietly summarize value if role == "NJ_mwh"
scalar f91 = r(sum)
display "NJ_mwh = " %20.6f f91
* f92 = NJ_cust; expected 3811989.777777778
quietly summarize value if role == "NJ_cust"
scalar f92 = r(mean)
display "NJ_cust = " %20.6f f92
* f93 = NJ_mwh_per_home; expected 6.423703920390599
scalar f93 = f91/f92
display "NJ_mwh_per_home = " %20.6f f93
* f94 = NV_mwh; expected 12230290.48
quietly summarize value if role == "NV_mwh"
scalar f94 = r(sum)
display "NV_mwh = " %20.6f f94
* f95 = NV_cust; expected 1350749.2222222222
quietly summarize value if role == "NV_cust"
scalar f95 = r(mean)
display "NV_cust = " %20.6f f95
* f96 = NV_mwh_per_home; expected 9.054449396520104
scalar f96 = f94/f95
display "NV_mwh_per_home = " %20.6f f96
* f97 = NY_mwh; expected 41366994.68
quietly summarize value if role == "NY_mwh"
scalar f97 = r(sum)
display "NY_mwh = " %20.6f f97
* f98 = NY_cust; expected 7499126.0
quietly summarize value if role == "NY_cust"
scalar f98 = r(mean)
display "NY_cust = " %20.6f f98
* f99 = NY_mwh_per_home; expected 5.516242116748005
scalar f99 = f97/f98
display "NY_mwh_per_home = " %20.6f f99
* f100 = OH_mwh; expected 41553351.57
quietly summarize value if role == "OH_mwh"
scalar f100 = r(sum)
display "OH_mwh = " %20.6f f100
* f101 = OH_cust; expected 5126517.444444444
quietly summarize value if role == "OH_cust"
scalar f101 = r(mean)
display "OH_cust = " %20.6f f101
* f102 = OH_mwh_per_home; expected 8.105571086085146
scalar f102 = f100/f101
display "OH_mwh_per_home = " %20.6f f102
* f103 = OK_mwh; expected 20371802.64
quietly summarize value if role == "OK_mwh"
scalar f103 = r(sum)
display "OK_mwh = " %20.6f f103
* f104 = OK_cust; expected 1921316.111111111
quietly summarize value if role == "OK_cust"
scalar f104 = r(mean)
display "OK_cust = " %20.6f f104
* f105 = OK_mwh_per_home; expected 10.603045757118458
scalar f105 = f103/f104
display "OK_mwh_per_home = " %20.6f f105
* f106 = OR_mwh; expected 14213509.29
quietly summarize value if role == "OR_mwh"
scalar f106 = r(sum)
display "OR_mwh = " %20.6f f106
* f107 = OR_cust; expected 1903891.6666666667
quietly summarize value if role == "OR_cust"
scalar f107 = r(mean)
display "OR_cust = " %20.6f f107
* f108 = OR_mwh_per_home; expected 7.465503179014911
scalar f108 = f106/f107
display "OR_mwh_per_home = " %20.6f f108
* f109 = PA_mwh; expected 42982470.0
quietly summarize value if role == "PA_mwh"
scalar f109 = r(sum)
display "PA_mwh = " %20.6f f109
* f110 = PA_cust; expected 5562472.777777778
quietly summarize value if role == "PA_cust"
scalar f110 = r(mean)
display "PA_cust = " %20.6f f110
* f111 = PA_mwh_per_home; expected 7.727223434102199
scalar f111 = f109/f110
display "PA_mwh_per_home = " %20.6f f111
* f112 = RI_mwh; expected 2500618.65
quietly summarize value if role == "RI_mwh"
scalar f112 = r(sum)
display "RI_mwh = " %20.6f f112
* f113 = RI_cust; expected 483989.1111111111
quietly summarize value if role == "RI_cust"
scalar f113 = r(mean)
display "RI_cust = " %20.6f f113
* f114 = RI_mwh_per_home; expected 5.166683697199799
scalar f114 = f112/f113
display "RI_mwh_per_home = " %20.6f f114
* f115 = SC_mwh; expected 27375595.89
quietly summarize value if role == "SC_mwh"
scalar f115 = r(sum)
display "SC_mwh = " %20.6f f115
* f116 = SC_cust; expected 2660575.6666666665
quietly summarize value if role == "SC_cust"
scalar f116 = r(mean)
display "SC_cust = " %20.6f f116
* f117 = SC_mwh_per_home; expected 10.28935062173888
scalar f117 = f115/f116
display "SC_mwh_per_home = " %20.6f f117
* f118 = SD_mwh; expected 4056695.75
quietly summarize value if role == "SD_mwh"
scalar f118 = r(sum)
display "SD_mwh = " %20.6f f118
* f119 = SD_cust; expected 448712.8888888889
quietly summarize value if role == "SD_cust"
scalar f119 = r(mean)
display "SD_cust = " %20.6f f119
* f120 = SD_mwh_per_home; expected 9.040738187942996
scalar f120 = f118/f119
display "SD_mwh_per_home = " %20.6f f120
* f121 = TN_mwh; expected 36307236.58
quietly summarize value if role == "TN_mwh"
scalar f121 = r(sum)
display "TN_mwh = " %20.6f f121
* f122 = TN_cust; expected 3147596.777777778
quietly summarize value if role == "TN_cust"
scalar f122 = r(mean)
display "TN_cust = " %20.6f f122
* f123 = TN_mwh_per_home; expected 11.534907150855938
scalar f123 = f121/f122
display "TN_mwh_per_home = " %20.6f f123
* f124 = TX_mwh; expected 138964799.19
quietly summarize value if role == "TX_mwh"
scalar f124 = r(sum)
display "TX_mwh = " %20.6f f124
* f125 = TX_cust; expected 12892143.333333334
quietly summarize value if role == "TX_cust"
scalar f125 = r(mean)
display "TX_cust = " %20.6f f125
* f126 = TX_mwh_per_home; expected 10.779029956229154
scalar f126 = f124/f125
display "TX_mwh_per_home = " %20.6f f126
* f127 = UT_mwh; expected 9729479.02
quietly summarize value if role == "UT_mwh"
scalar f127 = r(sum)
display "UT_mwh = " %20.6f f127
* f128 = UT_cust; expected 1282353.2222222222
quietly summarize value if role == "UT_cust"
scalar f128 = r(mean)
display "UT_cust = " %20.6f f128
* f129 = UT_mwh_per_home; expected 7.587206747248266
scalar f129 = f127/f128
display "UT_mwh_per_home = " %20.6f f129
* f130 = VA_mwh; expected 36987917.48
quietly summarize value if role == "VA_mwh"
scalar f130 = r(sum)
display "VA_mwh = " %20.6f f130
* f131 = VA_cust; expected 3719088.0
quietly summarize value if role == "VA_cust"
scalar f131 = r(mean)
display "VA_cust = " %20.6f f131
* f132 = VA_mwh_per_home; expected 9.945426803560443
scalar f132 = f130/f131
display "VA_mwh_per_home = " %20.6f f132
* f133 = VT_mwh; expected 1661314.69
quietly summarize value if role == "VT_mwh"
scalar f133 = r(sum)
display "VT_mwh = " %20.6f f133
* f134 = VT_cust; expected 313589.22222222225
quietly summarize value if role == "VT_cust"
scalar f134 = r(mean)
display "VT_cust = " %20.6f f134
* f135 = VT_mwh_per_home; expected 5.297741670543523
scalar f135 = f133/f134
display "VT_mwh_per_home = " %20.6f f135
* f136 = WA_mwh; expected 28372061.32
quietly summarize value if role == "WA_mwh"
scalar f136 = r(sum)
display "WA_mwh = " %20.6f f136
* f137 = WA_cust; expected 3433460.3333333335
quietly summarize value if role == "WA_cust"
scalar f137 = r(mean)
display "WA_cust = " %20.6f f137
* f138 = WA_mwh_per_home; expected 8.263401514953669
scalar f138 = f136/f137
display "WA_mwh_per_home = " %20.6f f138
* f139 = WI_mwh; expected 17661087.17
quietly summarize value if role == "WI_mwh"
scalar f139 = r(sum)
display "WI_mwh = " %20.6f f139
* f140 = WI_cust; expected 2895082.222222222
quietly summarize value if role == "WI_cust"
scalar f140 = r(mean)
display "WI_cust = " %20.6f f140
* f141 = WI_mwh_per_home; expected 6.100374985703727
scalar f141 = f139/f140
display "WI_mwh_per_home = " %20.6f f141
* f142 = WV_mwh; expected 8354956.13
quietly summarize value if role == "WV_mwh"
scalar f142 = r(sum)
display "WV_mwh = " %20.6f f142
* f143 = WV_cust; expected 868326.1111111111
quietly summarize value if role == "WV_cust"
scalar f143 = r(mean)
display "WV_cust = " %20.6f f143
* f144 = WV_mwh_per_home; expected 9.621910504693897
scalar f144 = f142/f143
display "WV_mwh_per_home = " %20.6f f144
* f145 = WY_mwh; expected 2182671.67
quietly summarize value if role == "WY_mwh"
scalar f145 = r(sum)
display "WY_mwh = " %20.6f f145
* f146 = WY_cust; expected 292223.77777777775
quietly summarize value if role == "WY_cust"
scalar f146 = r(mean)
display "WY_cust = " %20.6f f146
* f147 = WY_mwh_per_home; expected 7.469178882697963
scalar f147 = f145/f146
display "WY_mwh_per_home = " %20.6f f147
* f148 = US_mwh; expected 1204880777.0
quietly summarize value if role == "US_mwh"
scalar f148 = r(sum)
display "US_mwh = " %20.6f f148
* f149 = US_cust; expected 145254094.66666666
quietly summarize value if role == "US_cust"
scalar f149 = r(mean)
display "US_cust = " %20.6f f149
* f150 = US_mwh_per_home; expected 8.294986656073247
scalar f150 = f148/f149
display "US_mwh_per_home = " %20.6f f150
