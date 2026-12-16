* Reprint the figures of question q221 of chain 920 from q221.csv (Stata; not run here).
* Does a home in the South pay more for electricity over a year than a home in New England, though its kilowatt-hour is cheaper?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q221.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_mwh; expected 2039337.02
quietly summarize value if role == "AK_mwh"
scalar f1 = r(sum)
display "AK_mwh = " %20.6f f1
* f2 = AK_cus; expected 301472.5833333333
quietly summarize value if role == "AK_cus"
scalar f2 = r(mean)
display "AK_cus = " %20.6f f2
* f3 = AK_mwh_home; expected 6.764585347866072
scalar f3 = f1/f2
display "AK_mwh_home = " %20.6f f3
* f4 = AL_mwh; expected 33304290.0
quietly summarize value if role == "AL_mwh"
scalar f4 = r(sum)
display "AL_mwh = " %20.6f f4
* f5 = AL_cus; expected 2422978.9166666665
quietly summarize value if role == "AL_cus"
scalar f5 = r(mean)
display "AL_cus = " %20.6f f5
* f6 = AL_mwh_home; expected 13.745183571723885
scalar f6 = f4/f5
display "AL_mwh_home = " %20.6f f6
* f7 = AR_mwh; expected 19246458.01
quietly summarize value if role == "AR_mwh"
scalar f7 = r(sum)
display "AR_mwh = " %20.6f f7
* f8 = AR_cus; expected 1491029.0833333333
quietly summarize value if role == "AR_cus"
scalar f8 = r(mean)
display "AR_cus = " %20.6f f8
* f9 = AR_mwh_home; expected 12.908170756114808
scalar f9 = f7/f8
display "AR_mwh_home = " %20.6f f9
* f10 = AZ_mwh; expected 39595028.01
quietly summarize value if role == "AZ_mwh"
scalar f10 = r(sum)
display "AZ_mwh = " %20.6f f10
* f11 = AZ_cus; expected 3203579.75
quietly summarize value if role == "AZ_cus"
scalar f11 = r(mean)
display "AZ_cus = " %20.6f f11
* f12 = AZ_mwh_home; expected 12.35961989396393
scalar f12 = f10/f11
display "AZ_mwh_home = " %20.6f f12
* f13 = CA_mwh; expected 85113825.0
quietly summarize value if role == "CA_mwh"
scalar f13 = r(sum)
display "CA_mwh = " %20.6f f13
* f14 = CA_cus; expected 14371584.333333334
quietly summarize value if role == "CA_cus"
scalar f14 = r(mean)
display "CA_cus = " %20.6f f14
* f15 = CA_mwh_home; expected 5.9223689626611105
scalar f15 = f13/f14
display "CA_mwh_home = " %20.6f f15
* f16 = CO_mwh; expected 20548680.990000002
quietly summarize value if role == "CO_mwh"
scalar f16 = r(sum)
display "CO_mwh = " %20.6f f16
* f17 = CO_cus; expected 2601457.3333333335
quietly summarize value if role == "CO_cus"
scalar f17 = r(mean)
display "CO_cus = " %20.6f f17
* f18 = CO_mwh_home; expected 7.898911401199226
scalar f18 = f16/f17
display "CO_mwh_home = " %20.6f f18
* f19 = CT_mwh; expected 13367238.02
quietly summarize value if role == "CT_mwh"
scalar f19 = r(sum)
display "CT_mwh = " %20.6f f19
* f20 = CT_cus; expected 1581524.1666666667
quietly summarize value if role == "CT_cus"
scalar f20 = r(mean)
display "CT_cus = " %20.6f f20
* f21 = CT_mwh_home; expected 8.452123781436578
scalar f21 = f19/f20
display "CT_mwh_home = " %20.6f f21
* f22 = DC_mwh; expected 2489890.02
quietly summarize value if role == "DC_mwh"
scalar f22 = r(sum)
display "DC_mwh = " %20.6f f22
* f23 = DC_cus; expected 324762.25
quietly summarize value if role == "DC_cus"
scalar f23 = r(mean)
display "DC_cus = " %20.6f f23
* f24 = DC_mwh_home; expected 7.666808626926313
scalar f24 = f22/f23
display "DC_mwh_home = " %20.6f f24
* f25 = DE_mwh; expected 5320069.01
quietly summarize value if role == "DE_mwh"
scalar f25 = r(sum)
display "DE_mwh = " %20.6f f25
* f26 = DE_cus; expected 481800.8333333333
quietly summarize value if role == "DE_cus"
scalar f26 = r(mean)
display "DE_cus = " %20.6f f26
* f27 = DE_mwh_home; expected 11.042050245519846
scalar f27 = f25/f26
display "DE_mwh_home = " %20.6f f27
* f28 = FL_mwh; expected 141435638.99
quietly summarize value if role == "FL_mwh"
scalar f28 = r(sum)
display "FL_mwh = " %20.6f f28
* f29 = FL_cus; expected 10682968.5
quietly summarize value if role == "FL_cus"
scalar f29 = r(mean)
display "FL_cus = " %20.6f f29
* f30 = FL_mwh_home; expected 13.239357486638664
scalar f30 = f28/f29
display "FL_mwh_home = " %20.6f f30
* f31 = GA_mwh; expected 62917702.99
quietly summarize value if role == "GA_mwh"
scalar f31 = r(sum)
display "GA_mwh = " %20.6f f31
* f32 = GA_cus; expected 4870225.583333333
quietly summarize value if role == "GA_cus"
scalar f32 = r(mean)
display "GA_cus = " %20.6f f32
* f33 = GA_mwh_home; expected 12.918847785062388
scalar f33 = f31/f32
display "GA_mwh_home = " %20.6f f33
* f34 = HI_mwh; expected 2772081.0
quietly summarize value if role == "HI_mwh"
scalar f34 = r(sum)
display "HI_mwh = " %20.6f f34
* f35 = HI_cus; expected 448868.9166666667
quietly summarize value if role == "HI_cus"
scalar f35 = r(mean)
display "HI_cus = " %20.6f f35
* f36 = HI_mwh_home; expected 6.175702743209923
scalar f36 = f34/f35
display "HI_mwh_home = " %20.6f f36
* f37 = IA_mwh; expected 15089329.0
quietly summarize value if role == "IA_mwh"
scalar f37 = r(sum)
display "IA_mwh = " %20.6f f37
* f38 = IA_cus; expected 1460587.1666666667
quietly summarize value if role == "IA_cus"
scalar f38 = r(mean)
display "IA_cus = " %20.6f f38
* f39 = IA_mwh_home; expected 10.33100204107412
scalar f39 = f37/f38
display "IA_mwh_home = " %20.6f f39
* f40 = ID_mwh; expected 9936216.01
quietly summarize value if role == "ID_mwh"
scalar f40 = r(sum)
display "ID_mwh = " %20.6f f40
* f41 = ID_cus; expected 887744.6666666666
quietly summarize value if role == "ID_cus"
scalar f41 = r(mean)
display "ID_cus = " %20.6f f41
* f42 = ID_mwh_home; expected 11.192650750929134
scalar f42 = f40/f41
display "ID_mwh_home = " %20.6f f42
* f43 = IL_mwh; expected 46625606.0
quietly summarize value if role == "IL_mwh"
scalar f43 = r(sum)
display "IL_mwh = " %20.6f f43
* f44 = IL_cus; expected 5423182.416666667
quietly summarize value if role == "IL_cus"
scalar f44 = r(mean)
display "IL_cus = " %20.6f f44
* f45 = IL_mwh_home; expected 8.597462231163194
scalar f45 = f43/f44
display "IL_mwh_home = " %20.6f f45
* f46 = IN_mwh; expected 34713250.0
quietly summarize value if role == "IN_mwh"
scalar f46 = r(sum)
display "IN_mwh = " %20.6f f46
* f47 = IN_cus; expected 3084068.5
quietly summarize value if role == "IN_cus"
scalar f47 = r(mean)
display "IN_cus = " %20.6f f47
* f48 = IN_mwh_home; expected 11.255667635138455
scalar f48 = f46/f47
display "IN_mwh_home = " %20.6f f48
* f49 = KS_mwh; expected 13943811.98
quietly summarize value if role == "KS_mwh"
scalar f49 = r(sum)
display "KS_mwh = " %20.6f f49
* f50 = KS_cus; expected 1326775.5
quietly summarize value if role == "KS_cus"
scalar f50 = r(mean)
display "KS_cus = " %20.6f f50
* f51 = KS_mwh_home; expected 10.509548887509606
scalar f51 = f49/f50
display "KS_mwh_home = " %20.6f f51
* f52 = KY_mwh; expected 27428973.0
quietly summarize value if role == "KY_mwh"
scalar f52 = r(sum)
display "KY_mwh = " %20.6f f52
* f53 = KY_cus; expected 2088932.3333333333
quietly summarize value if role == "KY_cus"
scalar f53 = r(mean)
display "KY_cus = " %20.6f f53
* f54 = KY_mwh_home; expected 13.13061824086531
scalar f54 = f52/f53
display "KY_mwh_home = " %20.6f f54
* f55 = LA_mwh; expected 31699833.03
quietly summarize value if role == "LA_mwh"
scalar f55 = r(sum)
display "LA_mwh = " %20.6f f55
* f56 = LA_cus; expected 2156710.75
quietly summarize value if role == "LA_cus"
scalar f56 = r(mean)
display "LA_cus = " %20.6f f56
* f57 = LA_mwh_home; expected 14.69823110493607
scalar f57 = f55/f56
display "LA_mwh_home = " %20.6f f57
* f58 = MA_mwh; expected 20861216.0
quietly summarize value if role == "MA_mwh"
scalar f58 = r(sum)
display "MA_mwh = " %20.6f f58
* f59 = MA_cus; expected 2919186.5833333335
quietly summarize value if role == "MA_cus"
scalar f59 = r(mean)
display "MA_cus = " %20.6f f59
* f60 = MA_mwh_home; expected 7.146242764715365
scalar f60 = f58/f59
display "MA_mwh_home = " %20.6f f60
* f61 = MD_mwh; expected 28008354.01
quietly summarize value if role == "MD_mwh"
scalar f61 = r(sum)
display "MD_mwh = " %20.6f f61
* f62 = MD_cus; expected 2471218.5
quietly summarize value if role == "MD_cus"
scalar f62 = r(mean)
display "MD_cus = " %20.6f f62
* f63 = MD_mwh_home; expected 11.333823379033461
scalar f63 = f61/f62
display "MD_mwh_home = " %20.6f f63
* f64 = ME_mwh; expected 4793977.02
quietly summarize value if role == "ME_mwh"
scalar f64 = r(sum)
display "ME_mwh = " %20.6f f64
* f65 = ME_cus; expected 749230.1666666666
quietly summarize value if role == "ME_cus"
scalar f65 = r(mean)
display "ME_cus = " %20.6f f65
* f66 = ME_mwh_home; expected 6.398537102861804
scalar f66 = f64/f65
display "ME_mwh_home = " %20.6f f66
* f67 = MI_mwh; expected 34574788.01
quietly summarize value if role == "MI_mwh"
scalar f67 = r(sum)
display "MI_mwh = " %20.6f f67
* f68 = MI_cus; expected 4538578.916666667
quietly summarize value if role == "MI_cus"
scalar f68 = r(mean)
display "MI_cus = " %20.6f f68
* f69 = MI_mwh_home; expected 7.6179766056361204
scalar f69 = f67/f68
display "MI_mwh_home = " %20.6f f69
* f70 = MN_mwh; expected 23246776.0
quietly summarize value if role == "MN_mwh"
scalar f70 = r(sum)
display "MN_mwh = " %20.6f f70
* f71 = MN_cus; expected 2605550.75
quietly summarize value if role == "MN_cus"
scalar f71 = r(mean)
display "MN_cus = " %20.6f f71
* f72 = MN_mwh_home; expected 8.922020037414354
scalar f72 = f70/f71
display "MN_mwh_home = " %20.6f f72
* f73 = MO_mwh; expected 36770042.02
quietly summarize value if role == "MO_mwh"
scalar f73 = r(sum)
display "MO_mwh = " %20.6f f73
* f74 = MO_cus; expected 2953505.1666666665
quietly summarize value if role == "MO_cus"
scalar f74 = r(mean)
display "MO_cus = " %20.6f f74
* f75 = MO_mwh_home; expected 12.449628473648064
scalar f75 = f73/f74
display "MO_mwh_home = " %20.6f f75
* f76 = MS_mwh; expected 19147827.009999998
quietly summarize value if role == "MS_mwh"
scalar f76 = r(sum)
display "MS_mwh = " %20.6f f76
* f77 = MS_cus; expected 1347949.25
quietly summarize value if role == "MS_cus"
scalar f77 = r(mean)
display "MS_cus = " %20.6f f77
* f78 = MS_mwh_home; expected 14.205154244493995
scalar f78 = f76/f77
display "MS_mwh_home = " %20.6f f78
* f79 = MT_mwh; expected 5790124.99
quietly summarize value if role == "MT_mwh"
scalar f79 = r(sum)
display "MT_mwh = " %20.6f f79
* f80 = MT_cus; expected 565902.6666666666
quietly summarize value if role == "MT_cus"
scalar f80 = r(mean)
display "MT_cus = " %20.6f f80
* f81 = MT_mwh_home; expected 10.231662317665936
scalar f81 = f79/f80
display "MT_mwh_home = " %20.6f f81
* f82 = NC_mwh; expected 64684660.03
quietly summarize value if role == "NC_mwh"
scalar f82 = r(sum)
display "NC_mwh = " %20.6f f82
* f83 = NC_cus; expected 5162891.416666667
quietly summarize value if role == "NC_cus"
scalar f83 = r(mean)
display "NC_cus = " %20.6f f83
* f84 = NC_mwh_home; expected 12.528766307419758
scalar f84 = f82/f83
display "NC_mwh_home = " %20.6f f84
* f85 = ND_mwh; expected 5137259.02
quietly summarize value if role == "ND_mwh"
scalar f85 = r(sum)
display "ND_mwh = " %20.6f f85
* f86 = ND_cus; expected 400160.3333333333
quietly summarize value if role == "ND_cus"
scalar f86 = r(mean)
display "ND_cus = " %20.6f f86
* f87 = ND_mwh_home; expected 12.838001651004888
scalar f87 = f85/f86
display "ND_mwh_home = " %20.6f f87
* f88 = NE_mwh; expected 10687424.02
quietly summarize value if role == "NE_mwh"
scalar f88 = r(sum)
display "NE_mwh = " %20.6f f88
* f89 = NE_cus; expected 915753.6666666666
quietly summarize value if role == "NE_cus"
scalar f89 = r(mean)
display "NE_cus = " %20.6f f89
* f90 = NE_mwh_home; expected 11.670631971261558
scalar f90 = f88/f89
display "NE_mwh_home = " %20.6f f90
* f91 = NH_mwh; expected 5053198.02
quietly summarize value if role == "NH_mwh"
scalar f91 = r(sum)
display "NH_mwh = " %20.6f f91
* f92 = NH_cus; expected 658104.0833333334
quietly summarize value if role == "NH_cus"
scalar f92 = r(mean)
display "NH_cus = " %20.6f f92
* f93 = NH_mwh_home; expected 7.678417666709001
scalar f93 = f91/f92
display "NH_mwh_home = " %20.6f f93
* f94 = NJ_mwh; expected 30403688.0
quietly summarize value if role == "NJ_mwh"
scalar f94 = r(sum)
display "NJ_mwh = " %20.6f f94
* f95 = NJ_cus; expected 3782912.25
quietly summarize value if role == "NJ_cus"
scalar f95 = r(mean)
display "NJ_cus = " %20.6f f95
* f96 = NJ_mwh_home; expected 8.037111619493684
scalar f96 = f94/f95
display "NJ_mwh_home = " %20.6f f96
* f97 = NM_mwh; expected 7239364.01
quietly summarize value if role == "NM_mwh"
scalar f97 = r(sum)
display "NM_mwh = " %20.6f f97
* f98 = NM_cus; expected 946306.25
quietly summarize value if role == "NM_cus"
scalar f98 = r(mean)
display "NM_cus = " %20.6f f98
* f99 = NM_mwh_home; expected 7.650128074288847
scalar f99 = f97/f98
display "NM_mwh_home = " %20.6f f99
* f100 = NV_mwh; expected 13905209.02
quietly summarize value if role == "NV_mwh"
scalar f100 = r(sum)
display "NV_mwh = " %20.6f f100
* f101 = NV_cus; expected 1335578.1666666667
quietly summarize value if role == "NV_cus"
scalar f101 = r(mean)
display "NV_cus = " %20.6f f101
* f102 = NV_mwh_home; expected 10.41137790886818
scalar f102 = f100/f101
display "NV_mwh_home = " %20.6f f102
* f103 = NY_mwh; expected 52505369.04
quietly summarize value if role == "NY_mwh"
scalar f103 = r(sum)
display "NY_mwh = " %20.6f f103
* f104 = NY_cus; expected 7462706.916666667
quietly summarize value if role == "NY_cus"
scalar f104 = r(mean)
display "NY_cus = " %20.6f f104
* f105 = NY_mwh_home; expected 7.03570026617799
scalar f105 = f103/f104
display "NY_mwh_home = " %20.6f f105
* f106 = OH_mwh; expected 54014836.019999996
quietly summarize value if role == "OH_mwh"
scalar f106 = r(sum)
display "OH_mwh = " %20.6f f106
* f107 = OH_cus; expected 5149875.583333333
quietly summarize value if role == "OH_cus"
scalar f107 = r(mean)
display "OH_cus = " %20.6f f107
* f108 = OH_mwh_home; expected 10.4885710627281
scalar f108 = f106/f107
display "OH_mwh_home = " %20.6f f108
* f109 = OK_mwh; expected 24229540.03
quietly summarize value if role == "OK_mwh"
scalar f109 = r(sum)
display "OK_mwh = " %20.6f f109
* f110 = OK_cus; expected 1897460.3333333333
quietly summarize value if role == "OK_cus"
scalar f110 = r(mean)
display "OK_cus = " %20.6f f110
* f111 = OK_mwh_home; expected 12.769457998331456
scalar f111 = f109/f110
display "OK_mwh_home = " %20.6f f111
* f112 = OR_mwh; expected 19630147.990000002
quietly summarize value if role == "OR_mwh"
scalar f112 = r(sum)
display "OR_mwh = " %20.6f f112
* f113 = OR_cus; expected 1889289.0833333333
quietly summarize value if role == "OR_cus"
scalar f113 = r(mean)
display "OR_cus = " %20.6f f113
* f114 = OR_mwh_home; expected 10.390229935254748
scalar f114 = f112/f113
display "OR_mwh_home = " %20.6f f114
* f115 = PA_mwh; expected 56056917.019999996
quietly summarize value if role == "PA_mwh"
scalar f115 = r(sum)
display "PA_mwh = " %20.6f f115
* f116 = PA_cus; expected 5565990.0
quietly summarize value if role == "PA_cus"
scalar f116 = r(mean)
display "PA_cus = " %20.6f f116
* f117 = PA_mwh_home; expected 10.071329093296969
scalar f117 = f115/f116
display "PA_mwh_home = " %20.6f f117
* f118 = RI_mwh; expected 3134178.0100000002
quietly summarize value if role == "RI_mwh"
scalar f118 = r(sum)
display "RI_mwh = " %20.6f f118
* f119 = RI_cus; expected 464880.0
quietly summarize value if role == "RI_cus"
scalar f119 = r(mean)
display "RI_cus = " %20.6f f119
* f120 = RI_mwh_home; expected 6.741907610566168
scalar f120 = f118/f119
display "RI_mwh_home = " %20.6f f120
* f121 = SC_mwh; expected 33649192.01
quietly summarize value if role == "SC_mwh"
scalar f121 = r(sum)
display "SC_mwh = " %20.6f f121
* f122 = SC_cus; expected 2629290.0
quietly summarize value if role == "SC_cus"
scalar f122 = r(mean)
display "SC_cus = " %20.6f f122
* f123 = SC_mwh_home; expected 12.797824511560155
scalar f123 = f121/f122
display "SC_mwh_home = " %20.6f f123
* f124 = SD_mwh; expected 5266829.01
quietly summarize value if role == "SD_mwh"
scalar f124 = r(sum)
display "SD_mwh = " %20.6f f124
* f125 = SD_cus; expected 446015.0
quietly summarize value if role == "SD_cus"
scalar f125 = r(mean)
display "SD_cus = " %20.6f f125
* f126 = SD_mwh_home; expected 11.808636503256617
scalar f126 = f124/f125
display "SD_mwh_home = " %20.6f f126
* f127 = TN_mwh; expected 45320108.0
quietly summarize value if role == "TN_mwh"
scalar f127 = r(sum)
display "TN_mwh = " %20.6f f127
* f128 = TN_cus; expected 3199487.6666666665
quietly summarize value if role == "TN_cus"
scalar f128 = r(mean)
display "TN_cus = " %20.6f f128
* f129 = TN_mwh_home; expected 14.164801593755168
scalar f129 = f127/f128
display "TN_mwh_home = " %20.6f f129
* f130 = TX_mwh; expected 170458129.01
quietly summarize value if role == "TX_mwh"
scalar f130 = r(sum)
display "TX_mwh = " %20.6f f130
* f131 = TX_cus; expected 12794150.333333334
quietly summarize value if role == "TX_cus"
scalar f131 = r(mean)
display "TX_cus = " %20.6f f131
* f132 = TX_mwh_home; expected 13.323130068738966
scalar f132 = f130/f131
display "TX_mwh_home = " %20.6f f132
* f133 = UT_mwh; expected 11922485.01
quietly summarize value if role == "UT_mwh"
scalar f133 = r(sum)
display "UT_mwh = " %20.6f f133
* f134 = UT_cus; expected 1305509.9166666667
quietly summarize value if role == "UT_cus"
scalar f134 = r(mean)
display "UT_cus = " %20.6f f134
* f135 = UT_mwh_home; expected 9.132435424497924
scalar f135 = f133/f134
display "UT_mwh_home = " %20.6f f135
* f136 = VA_mwh; expected 47172714.01
quietly summarize value if role == "VA_mwh"
scalar f136 = r(sum)
display "VA_mwh = " %20.6f f136
* f137 = VA_cus; expected 3684498.5
quietly summarize value if role == "VA_cus"
scalar f137 = r(mean)
display "VA_cus = " %20.6f f137
* f138 = VA_mwh_home; expected 12.803021635101764
scalar f138 = f136/f137
display "VA_mwh_home = " %20.6f f138
* f139 = VT_mwh; expected 2228407.0
quietly summarize value if role == "VT_mwh"
scalar f139 = r(sum)
display "VT_mwh = " %20.6f f139
* f140 = VT_cus; expected 313954.25
quietly summarize value if role == "VT_cus"
scalar f140 = r(mean)
display "VT_cus = " %20.6f f140
* f141 = VT_mwh_home; expected 7.09787174405188
scalar f141 = f139/f140
display "VT_mwh_home = " %20.6f f141
* f142 = WA_mwh; expected 38623803.99
quietly summarize value if role == "WA_mwh"
scalar f142 = r(sum)
display "WA_mwh = " %20.6f f142
* f143 = WA_cus; expected 3407720.5833333335
quietly summarize value if role == "WA_cus"
scalar f143 = r(mean)
display "WA_cus = " %20.6f f143
* f144 = WA_mwh_home; expected 11.33420509266617
scalar f144 = f142/f143
display "WA_mwh_home = " %20.6f f144
* f145 = WI_mwh; expected 22954686.0
quietly summarize value if role == "WI_mwh"
scalar f145 = r(sum)
display "WI_mwh = " %20.6f f145
* f146 = WI_cus; expected 2867569.25
quietly summarize value if role == "WI_cus"
scalar f146 = r(mean)
display "WI_cus = " %20.6f f146
* f147 = WI_mwh_home; expected 8.004928215770203
scalar f147 = f145/f146
display "WI_mwh_home = " %20.6f f147
* f148 = WV_mwh; expected 11161711.01
quietly summarize value if role == "WV_mwh"
scalar f148 = r(sum)
display "WV_mwh = " %20.6f f148
* f149 = WV_cus; expected 866816.6666666666
quietly summarize value if role == "WV_cus"
scalar f149 = r(mean)
display "WV_cus = " %20.6f f149
* f150 = WV_mwh_home; expected 12.876668665038743
scalar f150 = f148/f149
display "WV_mwh_home = " %20.6f f150
* f151 = WY_mwh; expected 2930750.99
quietly summarize value if role == "WY_mwh"
scalar f151 = r(sum)
display "WY_mwh = " %20.6f f151
* f152 = WY_cus; expected 292566.1666666667
quietly summarize value if role == "WY_cus"
scalar f152 = r(mean)
display "WY_cus = " %20.6f f152
* f153 = WY_mwh_home; expected 10.017395460969798
scalar f153 = f151/f152
display "WY_mwh_home = " %20.6f f153
* f154 = US_mwh; expected 1519150969.1
quietly summarize value if role == "US_mwh"
scalar f154 = r(sum)
display "US_mwh = " %20.6f f154
* f155 = US_cus; expected 144800862.0
quietly summarize value if role == "US_cus"
scalar f155 = r(mean)
display "US_cus = " %20.6f f155
* f156 = US_mwh_home; expected 10.491311640810535
scalar f156 = f154/f155
display "US_mwh_home = " %20.6f f156
* f157 = south_cus24_sum; expected 692481476.0
quietly summarize value if role == "south_cus24"
scalar f157 = r(sum)
display "south_cus24_sum = " %20.6f f157
* f158 = south_homes24; expected 57706789.666666664
scalar f158 = f157*0.08333333333333333
display "south_homes24 = " %20.6f f158
* f159 = south_all24_usd; expected 125369700000.0
quietly summarize value if role == "south_all24"
scalar f159 = r(sum)
display "south_all24_usd = " %20.6f f159
* f160 = south_all24_home; expected 2172.5294497263926
scalar f160 = f159/f158
display "south_all24_home = " %20.6f f160
* f161 = south_el24_usd; expected 105778600000.0
quietly summarize value if role == "south_el24"
scalar f161 = r(sum)
display "south_el24_usd = " %20.6f f161
* f162 = south_el24_home; expected 1833.0356031068766
scalar f162 = f161/f158
display "south_el24_home = " %20.6f f162
* f163 = south_gas24_usd; expected 14982100000.0
quietly summarize value if role == "south_gas24"
scalar f163 = r(sum)
display "south_gas24_usd = " %20.6f f163
* f164 = south_gas24_home; expected 259.6245621449663
scalar f164 = f163/f158
display "south_gas24_home = " %20.6f f164
* f165 = south_oil24_usd; expected 4303000000.0
quietly summarize value if role == "south_oil24"
scalar f165 = r(sum)
display "south_oil24_usd = " %20.6f f165
* f166 = south_oil24_home; expected 74.56661555521524
scalar f166 = f165/f158
display "south_oil24_home = " %20.6f f166
* f167 = neng_cus24_sum; expected 79845296.0
quietly summarize value if role == "neng_cus24"
scalar f167 = r(sum)
display "neng_cus24_sum = " %20.6f f167
* f168 = neng_homes24; expected 6653774.666666666
scalar f168 = f167*0.08333333333333333
display "neng_homes24 = " %20.6f f168
* f169 = neng_all24_usd; expected 23479300000.0
quietly summarize value if role == "neng_all24"
scalar f169 = r(sum)
display "neng_all24_usd = " %20.6f f169
* f170 = neng_all24_home; expected 3528.718836485997
scalar f170 = f169/f168
display "neng_all24_home = " %20.6f f170
* f171 = neng_el24_usd; expected 13292800000.0
quietly summarize value if role == "neng_el24"
scalar f171 = r(sum)
display "neng_el24_usd = " %20.6f f171
* f172 = neng_el24_home; expected 1997.7833133713978
scalar f172 = f171/f168
display "neng_el24_home = " %20.6f f172
* f173 = neng_gas24_usd; expected 3888500000.0
quietly summarize value if role == "neng_gas24"
scalar f173 = r(sum)
display "neng_gas24_usd = " %20.6f f173
* f174 = neng_gas24_home; expected 584.4051226261345
scalar f174 = f173/f168
display "neng_gas24_home = " %20.6f f174
* f175 = neng_oil24_usd; expected 6091900000.0
quietly summarize value if role == "neng_oil24"
scalar f175 = r(sum)
display "neng_oil24_usd = " %20.6f f175
* f176 = neng_oil24_home; expected 915.5555012282754
scalar f176 = f175/f168
display "neng_oil24_home = " %20.6f f176
* f177 = neng_over_south_all24; expected 1.6242444202219686
scalar f177 = f170/f160
display "neng_over_south_all24 = " %20.6f f177
* f178 = south_el_share24; expected 84.37333741725472
scalar f178 = f161/f159*100
display "south_el_share24 = " %20.6f f178
* f179 = neng_el_share24; expected 56.614975744592044
scalar f179 = f171/f169*100
display "neng_el_share24 = " %20.6f f179
