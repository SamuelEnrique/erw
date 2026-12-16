* Reprint the figures of question q330 of chain 920 from q330.csv (Stata; not run here).
* Which utility's homes use the most electricity each, and which the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q330.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s_10000_KS; expected 2900103.0
quietly summarize value if role == "s_10000_KS"
scalar f1 = r(sum)
display "s_10000_KS = " %20.6f f1
* f2 = c_10000_KS; expected 247426.0
quietly summarize value if role == "c_10000_KS"
scalar f2 = r(sum)
display "c_10000_KS = " %20.6f f2
* f3 = mwh_home_10000_KS; expected 11.721092367010742
scalar f3 = f1/f2
display "mwh_home_10000_KS = " %20.6f f3
* f4 = s_10000_MO; expected 2710138.0
quietly summarize value if role == "s_10000_MO"
scalar f4 = r(sum)
display "s_10000_MO = " %20.6f f4
* f5 = c_10000_MO; expected 276162.0
quietly summarize value if role == "c_10000_MO"
scalar f5 = r(sum)
display "c_10000_MO = " %20.6f f5
* f6 = mwh_home_10000_MO; expected 9.813580434672403
scalar f6 = f4/f5
display "mwh_home_10000_MO = " %20.6f f6
* f7 = s_10005_KS; expected 3148617.0
quietly summarize value if role == "s_10005_KS"
scalar f7 = r(sum)
display "s_10005_KS = " %20.6f f7
* f8 = c_10005_KS; expected 305665.0
quietly summarize value if role == "c_10005_KS"
scalar f8 = r(sum)
display "c_10005_KS = " %20.6f f8
* f9 = mwh_home_10005_KS; expected 10.300875141085829
scalar f9 = f7/f8
display "mwh_home_10005_KS = " %20.6f f9
* f10 = s_10009_TX; expected 243736.0
quietly summarize value if role == "s_10009_TX"
scalar f10 = r(sum)
display "s_10009_TX = " %20.6f f10
* f11 = c_10009_TX; expected 13599.0
quietly summarize value if role == "c_10009_TX"
scalar f11 = r(sum)
display "c_10009_TX = " %20.6f f11
* f12 = mwh_home_10009_TX; expected 17.92308257960144
scalar f12 = f10/f11
display "mwh_home_10009_TX = " %20.6f f12
* f13 = s_10019_KS; expected 230487.0
quietly summarize value if role == "s_10019_KS"
scalar f13 = r(sum)
display "s_10019_KS = " %20.6f f13
* f14 = c_10019_KS; expected 17654.0
quietly summarize value if role == "c_10019_KS"
scalar f14 = r(sum)
display "c_10019_KS = " %20.6f f14
* f15 = mwh_home_10019_KS; expected 13.055794720743174
scalar f15 = f13/f14
display "mwh_home_10019_KS = " %20.6f f15
* f16 = s_10056_WI; expected 128832.0
quietly summarize value if role == "s_10056_WI"
scalar f16 = r(sum)
display "s_10056_WI = " %20.6f f16
* f17 = c_10056_WI; expected 14872.0
quietly summarize value if role == "c_10056_WI"
scalar f17 = r(sum)
display "c_10056_WI = " %20.6f f17
* f18 = mwh_home_10056_WI; expected 8.662721893491124
scalar f18 = f16/f17
display "mwh_home_10056_WI = " %20.6f f18
* f19 = s_10071_HI; expected 201377.0
quietly summarize value if role == "s_10071_HI"
scalar f19 = r(sum)
display "s_10071_HI = " %20.6f f19
* f20 = c_10071_HI; expected 30335.0
quietly summarize value if role == "c_10071_HI"
scalar f20 = r(sum)
display "c_10071_HI = " %20.6f f20
* f21 = mwh_home_10071_HI; expected 6.638437448491841
scalar f21 = f19/f20
display "mwh_home_10071_HI = " %20.6f f21
* f22 = s_1009_MN; expected 81113.0
quietly summarize value if role == "s_1009_MN"
scalar f22 = r(sum)
display "s_1009_MN = " %20.6f f22
* f23 = c_1009_MN; expected 10820.0
quietly summarize value if role == "c_1009_MN"
scalar f23 = r(sum)
display "c_1009_MN = " %20.6f f23
* f24 = mwh_home_1009_MN; expected 7.496580406654344
scalar f24 = f22/f23
display "mwh_home_1009_MN = " %20.6f f24
* f25 = s_1015_TX; expected 5234369.0
quietly summarize value if role == "s_1015_TX"
scalar f25 = r(sum)
display "s_1015_TX = " %20.6f f25
* f26 = c_1015_TX; expected 522446.0
quietly summarize value if role == "c_1015_TX"
scalar f26 = r(sum)
display "c_1015_TX = " %20.6f f26
* f27 = mwh_home_1015_TX; expected 10.018966553481125
scalar f27 = f25/f26
display "mwh_home_1015_TX = " %20.6f f27
* f28 = s_10170_OK; expected 276423.0
quietly summarize value if role == "s_10170_OK"
scalar f28 = r(sum)
display "s_10170_OK = " %20.6f f28
* f29 = c_10170_OK; expected 20997.0
quietly summarize value if role == "c_10170_OK"
scalar f29 = r(sum)
display "c_10170_OK = " %20.6f f29
* f30 = mwh_home_10170_OK; expected 13.164880697242463
scalar f30 = f28/f29
display "mwh_home_10170_OK = " %20.6f f30
* f31 = s_10171_KY; expected 6341933.0
quietly summarize value if role == "s_10171_KY"
scalar f31 = r(sum)
display "s_10171_KY = " %20.6f f31
* f32 = c_10171_KY; expected 454021.0
quietly summarize value if role == "c_10171_KY"
scalar f32 = r(sum)
display "c_10171_KY = " %20.6f f32
* f33 = mwh_home_10171_KY; expected 13.968369304503536
scalar f33 = f31/f32
display "mwh_home_10171_KY = " %20.6f f33
* f34 = s_10171_VA; expected 338066.0
quietly summarize value if role == "s_10171_VA"
scalar f34 = r(sum)
display "s_10171_VA = " %20.6f f34
* f35 = c_10171_VA; expected 22759.0
quietly summarize value if role == "c_10171_VA"
scalar f35 = r(sum)
display "c_10171_VA = " %20.6f f35
* f36 = mwh_home_10171_VA; expected 14.854167582055451
scalar f36 = f34/f35
display "mwh_home_10171_VA = " %20.6f f36
* f37 = s_10226_FL; expected 389420.0
quietly summarize value if role == "s_10226_FL"
scalar f37 = r(sum)
display "s_10226_FL = " %20.6f f37
* f38 = c_10226_FL; expected 27460.0
quietly summarize value if role == "c_10226_FL"
scalar f38 = r(sum)
display "c_10226_FL = " %20.6f f38
* f39 = mwh_home_10226_FL; expected 14.18135469774217
scalar f39 = f37/f38
display "mwh_home_10226_FL = " %20.6f f39
* f40 = s_10331_TN; expected 671376.0
quietly summarize value if role == "s_10331_TN"
scalar f40 = r(sum)
display "s_10331_TN = " %20.6f f40
* f41 = c_10331_TN; expected 43364.0
quietly summarize value if role == "c_10331_TN"
scalar f41 = r(sum)
display "c_10331_TN = " %20.6f f41
* f42 = mwh_home_10331_TN; expected 15.482335577898718
scalar f42 = f40/f41
display "mwh_home_10331_TN = " %20.6f f42
* f43 = s_10345_NC; expected 132487.0
quietly summarize value if role == "s_10345_NC"
scalar f43 = r(sum)
display "s_10345_NC = " %20.6f f43
* f44 = c_10345_NC; expected 10040.0
quietly summarize value if role == "c_10345_NC"
scalar f44 = r(sum)
display "c_10345_NC = " %20.6f f44
* f45 = mwh_home_10345_NC; expected 13.195916334661355
scalar f45 = f43/f44
display "mwh_home_10345_NC = " %20.6f f45
* f46 = s_10376_FL; expected 1121843.0
quietly summarize value if role == "s_10376_FL"
scalar f46 = r(sum)
display "s_10376_FL = " %20.6f f46
* f47 = c_10376_FL; expected 82785.0
quietly summarize value if role == "c_10376_FL"
scalar f47 = r(sum)
display "c_10376_FL = " %20.6f f47
* f48 = mwh_home_10376_FL; expected 13.55128344506855
scalar f48 = f46/f47
display "mwh_home_10376_FL = " %20.6f f48
* f49 = s_10378_NM; expected 156017.0
quietly summarize value if role == "s_10378_NM"
scalar f49 = r(sum)
display "s_10378_NM = " %20.6f f49
* f50 = c_10378_NM; expected 26286.0
quietly summarize value if role == "c_10378_NM"
scalar f50 = r(sum)
display "c_10378_NM = " %20.6f f50
* f51 = mwh_home_10378_NM; expected 5.935364832990945
scalar f51 = f49/f50
display "mwh_home_10378_NM = " %20.6f f51
* f52 = s_10393_WA; expected 160266.0
quietly summarize value if role == "s_10393_WA"
scalar f52 = r(sum)
display "s_10393_WA = " %20.6f f52
* f53 = c_10393_WA; expected 11977.0
quietly summarize value if role == "c_10393_WA"
scalar f53 = r(sum)
display "c_10393_WA = " %20.6f f53
* f54 = mwh_home_10393_WA; expected 13.381147198797695
scalar f54 = f52/f53
display "mwh_home_10393_WA = " %20.6f f54
* f55 = s_10421_TN; expected 2617103.0
quietly summarize value if role == "s_10421_TN"
scalar f55 = r(sum)
display "s_10421_TN = " %20.6f f55
* f56 = c_10421_TN; expected 196674.0
quietly summarize value if role == "c_10421_TN"
scalar f56 = r(sum)
display "c_10421_TN = " %20.6f f56
* f57 = mwh_home_10421_TN; expected 13.306807203799181
scalar f57 = f55/f56
display "mwh_home_10421_TN = " %20.6f f57
* f58 = s_10448_IN; expected 194783.0
quietly summarize value if role == "s_10448_IN"
scalar f58 = r(sum)
display "s_10448_IN = " %20.6f f58
* f59 = c_10448_IN; expected 17473.0
quietly summarize value if role == "c_10448_IN"
scalar f59 = r(sum)
display "c_10448_IN = " %20.6f f59
* f60 = mwh_home_10448_IN; expected 11.147656384135523
scalar f60 = f58/f59
display "mwh_home_10448_IN = " %20.6f f60
* f61 = s_10454_ID; expected 416550.0
quietly summarize value if role == "s_10454_ID"
scalar f61 = r(sum)
display "s_10454_ID = " %20.6f f61
* f62 = c_10454_ID; expected 31004.0
quietly summarize value if role == "c_10454_ID"
scalar f62 = r(sum)
display "c_10454_ID = " %20.6f f62
* f63 = mwh_home_10454_ID; expected 13.435363178944652
scalar f63 = f61/f62
display "mwh_home_10454_ID = " %20.6f f63
* f64 = s_1050_CA; expected 94359.0
quietly summarize value if role == "s_1050_CA"
scalar f64 = r(sum)
display "s_1050_CA = " %20.6f f64
* f65 = c_1050_CA; expected 15646.0
quietly summarize value if role == "c_1050_CA"
scalar f65 = r(sum)
display "c_1050_CA = " %20.6f f65
* f66 = mwh_home_1050_CA; expected 6.0308705100345135
scalar f66 = f64/f65
display "mwh_home_1050_CA = " %20.6f f66
* f67 = s_10539_CO; expected 310978.0
quietly summarize value if role == "s_10539_CO"
scalar f67 = r(sum)
display "s_10539_CO = " %20.6f f67
* f68 = c_10539_CO; expected 40369.0
quietly summarize value if role == "c_10539_CO"
scalar f68 = r(sum)
display "c_10539_CO = " %20.6f f68
* f69 = mwh_home_10539_CO; expected 7.70338626173549
scalar f69 = f67/f68
display "mwh_home_10539_CO = " %20.6f f69
* f70 = s_10579_TN; expected 263913.0
quietly summarize value if role == "s_10579_TN"
scalar f70 = r(sum)
display "s_10579_TN = " %20.6f f70
* f71 = c_10579_TN; expected 20083.0
quietly summarize value if role == "c_10579_TN"
scalar f71 = r(sum)
display "c_10579_TN = " %20.6f f71
* f72 = mwh_home_10579_TN; expected 13.14111437534233
scalar f72 = f70/f71
display "mwh_home_10579_TN = " %20.6f f72
* f73 = s_10585_GA; expected 148321.0
quietly summarize value if role == "s_10585_GA"
scalar f73 = r(sum)
display "s_10585_GA = " %20.6f f73
* f74 = c_10585_GA; expected 13081.0
quietly summarize value if role == "c_10585_GA"
scalar f74 = r(sum)
display "c_10585_GA = " %20.6f f74
* f75 = mwh_home_10585_GA; expected 11.33865912392019
scalar f75 = f73/f74
display "mwh_home_10585_GA = " %20.6f f75
* f76 = s_10599_OK; expected 355581.0
quietly summarize value if role == "s_10599_OK"
scalar f76 = r(sum)
display "s_10599_OK = " %20.6f f76
* f77 = c_10599_OK; expected 25042.0
quietly summarize value if role == "c_10599_OK"
scalar f77 = r(sum)
display "c_10599_OK = " %20.6f f77
* f78 = mwh_home_10599_OK; expected 14.199385033144317
scalar f78 = f76/f77
display "mwh_home_10599_OK = " %20.6f f78
* f79 = s_10603_MO; expected 541378.0
quietly summarize value if role == "s_10603_MO"
scalar f79 = r(sum)
display "s_10603_MO = " %20.6f f79
* f80 = c_10603_MO; expected 35275.0
quietly summarize value if role == "c_10603_MO"
scalar f80 = r(sum)
display "c_10603_MO = " %20.6f f80
* f81 = mwh_home_10603_MO; expected 15.34735648476258
scalar f81 = f79/f80
display "mwh_home_10603_MO = " %20.6f f81
* f82 = s_10618_MN; expected 347034.0
quietly summarize value if role == "s_10618_MN"
scalar f82 = r(sum)
display "s_10618_MN = " %20.6f f82
* f83 = c_10618_MN; expected 27496.0
quietly summarize value if role == "c_10618_MN"
scalar f83 = r(sum)
display "c_10618_MN = " %20.6f f83
* f84 = mwh_home_10618_MN; expected 12.621254000581903
scalar f84 = f82/f83
display "mwh_home_10618_MN = " %20.6f f84
* f85 = s_10620_FL; expected 329771.0
quietly summarize value if role == "s_10620_FL"
scalar f85 = r(sum)
display "s_10620_FL = " %20.6f f85
* f86 = c_10620_FL; expected 24821.0
quietly summarize value if role == "c_10620_FL"
scalar f86 = r(sum)
display "c_10620_FL = " %20.6f f86
* f87 = mwh_home_10620_FL; expected 13.285967527496878
scalar f87 = f85/f86
display "mwh_home_10620_FL = " %20.6f f87
* f88 = s_10623_FL; expected 1705280.0
quietly summarize value if role == "s_10623_FL"
scalar f88 = r(sum)
display "s_10623_FL = " %20.6f f88
* f89 = c_10623_FL; expected 122506.0
quietly summarize value if role == "c_10623_FL"
scalar f89 = r(sum)
display "c_10623_FL = " %20.6f f89
* f90 = mwh_home_10623_FL; expected 13.919971266713468
scalar f90 = f88/f89
display "mwh_home_10623_FL = " %20.6f f90
* f91 = s_10624_GA; expected 316212.0
quietly summarize value if role == "s_10624_GA"
scalar f91 = r(sum)
display "s_10624_GA = " %20.6f f91
* f92 = c_10624_GA; expected 20770.0
quietly summarize value if role == "c_10624_GA"
scalar f92 = r(sum)
display "c_10624_GA = " %20.6f f92
* f93 = mwh_home_10624_GA; expected 15.224458353394319
scalar f93 = f91/f92
display "mwh_home_10624_GA = " %20.6f f93
* f94 = s_10649_TX; expected 170434.0
quietly summarize value if role == "s_10649_TX"
scalar f94 = r(sum)
display "s_10649_TX = " %20.6f f94
* f95 = c_10649_TX; expected 13121.0
quietly summarize value if role == "c_10649_TX"
scalar f95 = r(sum)
display "c_10649_TX = " %20.6f f95
* f96 = mwh_home_10649_TX; expected 12.989406295251886
scalar f96 = f94/f95
display "mwh_home_10649_TX = " %20.6f f96
* f97 = s_10668_OH; expected 339221.0
quietly summarize value if role == "s_10668_OH"
scalar f97 = r(sum)
display "s_10668_OH = " %20.6f f97
* f98 = c_10668_OH; expected 26038.0
quietly summarize value if role == "c_10668_OH"
scalar f98 = r(sum)
display "c_10668_OH = " %20.6f f98
* f99 = mwh_home_10668_OH; expected 13.027920731238959
scalar f99 = f97/f98
display "mwh_home_10668_OH = " %20.6f f99
* f100 = s_10681_OR; expected 188283.0
quietly summarize value if role == "s_10681_OR"
scalar f100 = r(sum)
display "s_10681_OR = " %20.6f f100
* f101 = c_10681_OR; expected 12463.0
quietly summarize value if role == "c_10681_OR"
scalar f101 = r(sum)
display "c_10681_OR = " %20.6f f101
* f102 = mwh_home_10681_OR; expected 15.107357779025916
scalar f102 = f100/f101
display "mwh_home_10681_OR = " %20.6f f102
* f103 = s_10697_MN; expected 496552.0
quietly summarize value if role == "s_10697_MN"
scalar f103 = r(sum)
display "s_10697_MN = " %20.6f f103
* f104 = c_10697_MN; expected 47386.0
quietly summarize value if role == "c_10697_MN"
scalar f104 = r(sum)
display "c_10697_MN = " %20.6f f104
* f105 = mwh_home_10697_MN; expected 10.478875617270925
scalar f105 = f103/f104
display "mwh_home_10697_MN = " %20.6f f105
* f106 = s_10704_MI; expected 561009.0
quietly summarize value if role == "s_10704_MI"
scalar f106 = r(sum)
display "s_10704_MI = " %20.6f f106
* f107 = c_10704_MI; expected 87026.0
quietly summarize value if role == "c_10704_MI"
scalar f107 = r(sum)
display "c_10704_MI = " %20.6f f107
* f108 = mwh_home_10704_MI; expected 6.446452784225404
scalar f108 = f106/f107
display "mwh_home_10704_MI = " %20.6f f108
* f109 = s_10768_SC; expected 768237.0
quietly summarize value if role == "s_10768_SC"
scalar f109 = r(sum)
display "s_10768_SC = " %20.6f f109
* f110 = c_10768_SC; expected 59786.0
quietly summarize value if role == "c_10768_SC"
scalar f110 = r(sum)
display "c_10768_SC = " %20.6f f110
* f111 = mwh_home_10768_SC; expected 12.84978088515706
scalar f111 = f109/f110
display "mwh_home_10768_SC = " %20.6f f111
* f112 = s_10799_TN; expected 268704.0
quietly summarize value if role == "s_10799_TN"
scalar f112 = r(sum)
display "s_10799_TN = " %20.6f f112
* f113 = c_10799_TN; expected 18239.0
quietly summarize value if role == "c_10799_TN"
scalar f113 = r(sum)
display "c_10799_TN = " %20.6f f113
* f114 = mwh_home_10799_TN; expected 14.732386644004606
scalar f114 = f112/f113
display "mwh_home_10799_TN = " %20.6f f114
* f115 = s_10800_GA; expected 112086.0
quietly summarize value if role == "s_10800_GA"
scalar f115 = r(sum)
display "s_10800_GA = " %20.6f f115
* f116 = c_10800_GA; expected 14747.0
quietly summarize value if role == "c_10800_GA"
scalar f116 = r(sum)
display "c_10800_GA = " %20.6f f116
* f117 = mwh_home_10800_GA; expected 7.600596731538618
scalar f117 = f115/f116
display "mwh_home_10800_GA = " %20.6f f117
* f118 = s_10857_FL; expected 3337642.0
quietly summarize value if role == "s_10857_FL"
scalar f118 = r(sum)
display "s_10857_FL = " %20.6f f118
* f119 = c_10857_FL; expected 236578.0
quietly summarize value if role == "c_10857_FL"
scalar f119 = r(sum)
display "c_10857_FL = " %20.6f f119
* f120 = mwh_home_10857_FL; expected 14.107998207779252
scalar f120 = f118/f119
display "mwh_home_10857_FL = " %20.6f f120
* f121 = s_10868_FL; expected 290316.0
quietly summarize value if role == "s_10868_FL"
scalar f121 = r(sum)
display "s_10868_FL = " %20.6f f121
* f122 = c_10868_FL; expected 24894.0
quietly summarize value if role == "c_10868_FL"
scalar f122 = r(sum)
display "c_10868_FL = " %20.6f f122
* f123 = mwh_home_10868_FL; expected 11.662087249939745
scalar f123 = f121/f122
display "mwh_home_10868_FL = " %20.6f f123
* f124 = s_10879_UT; expected 279838.0
quietly summarize value if role == "s_10879_UT"
scalar f124 = r(sum)
display "s_10879_UT = " %20.6f f124
* f125 = c_10879_UT; expected 28051.0
quietly summarize value if role == "c_10879_UT"
scalar f125 = r(sum)
display "c_10879_UT = " %20.6f f125
* f126 = mwh_home_10879_UT; expected 9.976043634808029
scalar f126 = f124/f125
display "mwh_home_10879_UT = " %20.6f f126
* f127 = s_108_WI; expected 278950.0
quietly summarize value if role == "s_108_WI"
scalar f127 = r(sum)
display "s_108_WI = " %20.6f f127
* f128 = c_108_WI; expected 36159.0
quietly summarize value if role == "c_108_WI"
scalar f128 = r(sum)
display "c_108_WI = " %20.6f f128
* f129 = mwh_home_108_WI; expected 7.714538565778921
scalar f129 = f127/f128
display "mwh_home_108_WI = " %20.6f f129
* f130 = s_10906_TN; expected 943154.0
quietly summarize value if role == "s_10906_TN"
scalar f130 = r(sum)
display "s_10906_TN = " %20.6f f130
* f131 = c_10906_TN; expected 63379.0
quietly summarize value if role == "c_10906_TN"
scalar f131 = r(sum)
display "c_10906_TN = " %20.6f f131
* f132 = mwh_home_10906_TN; expected 14.881175152653087
scalar f132 = f130/f131
display "mwh_home_10906_TN = " %20.6f f132
* f133 = s_10944_WA; expected 498648.0
quietly summarize value if role == "s_10944_WA"
scalar f133 = r(sum)
display "s_10944_WA = " %20.6f f133
* f134 = c_10944_WA; expected 29779.0
quietly summarize value if role == "c_10944_WA"
scalar f134 = r(sum)
display "c_10944_WA = " %20.6f f134
* f135 = mwh_home_10944_WA; expected 16.74495449813627
scalar f135 = f133/f134
display "mwh_home_10944_WA = " %20.6f f135
* f136 = s_10966_NC; expected 246814.0
quietly summarize value if role == "s_10966_NC"
scalar f136 = r(sum)
display "s_10966_NC = " %20.6f f136
* f137 = c_10966_NC; expected 18282.0
quietly summarize value if role == "c_10966_NC"
scalar f137 = r(sum)
display "c_10966_NC = " %20.6f f137
* f138 = mwh_home_10966_NC; expected 13.500382890274587
scalar f138 = f136/f137
display "mwh_home_10966_NC = " %20.6f f138
* f139 = s_10968_TN; expected 236823.0
quietly summarize value if role == "s_10968_TN"
scalar f139 = r(sum)
display "s_10968_TN = " %20.6f f139
* f140 = c_10968_TN; expected 17991.0
quietly summarize value if role == "c_10968_TN"
scalar f140 = r(sum)
display "c_10968_TN = " %20.6f f140
* f141 = mwh_home_10968_TN; expected 13.16341504085376
scalar f141 = f139/f140
display "mwh_home_10968_TN = " %20.6f f141
* f142 = s_11011_KY; expected 192862.0
quietly summarize value if role == "s_11011_KY"
scalar f142 = r(sum)
display "s_11011_KY = " %20.6f f142
* f143 = c_11011_KY; expected 16861.0
quietly summarize value if role == "c_11011_KY"
scalar f143 = r(sum)
display "c_11011_KY = " %20.6f f143
* f144 = mwh_home_11011_KY; expected 11.438348852381235
scalar f144 = f142/f143
display "mwh_home_11011_KY = " %20.6f f144
* f145 = s_11018_NE; expected 1378273.0
quietly summarize value if role == "s_11018_NE"
scalar f145 = r(sum)
display "s_11018_NE = " %20.6f f145
* f146 = c_11018_NE; expected 136859.0
quietly summarize value if role == "c_11018_NE"
scalar f146 = r(sum)
display "c_11018_NE = " %20.6f f146
* f147 = mwh_home_11018_NE; expected 10.070751649507887
scalar f147 = f145/f146
display "mwh_home_11018_NE = " %20.6f f147
* f148 = s_11053_IA; expected 329839.0
quietly summarize value if role == "s_11053_IA"
scalar f148 = r(sum)
display "s_11053_IA = " %20.6f f148
* f149 = c_11053_IA; expected 30992.0
quietly summarize value if role == "c_11053_IA"
scalar f149 = r(sum)
display "c_11053_IA = " %20.6f f149
* f150 = mwh_home_11053_IA; expected 10.64271424883841
scalar f150 = f148/f149
display "mwh_home_11053_IA = " %20.6f f150
* f151 = s_11124_CA; expected 163295.0
quietly summarize value if role == "s_11124_CA"
scalar f151 = r(sum)
display "s_11124_CA = " %20.6f f151
* f152 = c_11124_CA; expected 24215.0
quietly summarize value if role == "c_11124_CA"
scalar f152 = r(sum)
display "c_11124_CA = " %20.6f f152
* f153 = mwh_home_11124_CA; expected 6.743547387982655
scalar f153 = f151/f152
display "mwh_home_11124_CA = " %20.6f f153
* f154 = s_11135_UT; expected 120296.0
quietly summarize value if role == "s_11135_UT"
scalar f154 = r(sum)
display "s_11135_UT = " %20.6f f154
* f155 = c_11135_UT; expected 19879.0
quietly summarize value if role == "c_11135_UT"
scalar f155 = r(sum)
display "c_11135_UT = " %20.6f f155
* f156 = mwh_home_11135_UT; expected 6.051411036772474
scalar f156 = f154/f155
display "mwh_home_11135_UT = " %20.6f f156
* f157 = s_11142_IN; expected 108426.0
quietly summarize value if role == "s_11142_IN"
scalar f157 = r(sum)
display "s_11142_IN = " %20.6f f157
* f158 = c_11142_IN; expected 11507.0
quietly summarize value if role == "c_11142_IN"
scalar f158 = r(sum)
display "c_11142_IN = " %20.6f f158
* f159 = mwh_home_11142_IN; expected 9.422612322933867
scalar f159 = f157/f158
display "mwh_home_11142_IN = " %20.6f f159
* f160 = s_11171_NY; expected 9218734.0
quietly summarize value if role == "s_11171_NY"
scalar f160 = r(sum)
display "s_11171_NY = " %20.6f f160
* f161 = c_11171_NY; expected 1032471.0
quietly summarize value if role == "c_11171_NY"
scalar f161 = r(sum)
display "c_11171_NY = " %20.6f f161
* f162 = mwh_home_11171_NY; expected 8.92880671708939
scalar f162 = f160/f161
display "mwh_home_11171_NY = " %20.6f f162
* f163 = s_11187_CO; expected 335388.0
quietly summarize value if role == "s_11187_CO"
scalar f163 = r(sum)
display "s_11187_CO = " %20.6f f163
* f164 = c_11187_CO; expected 41483.0
quietly summarize value if role == "c_11187_CO"
scalar f164 = r(sum)
display "c_11187_CO = " %20.6f f164
* f165 = mwh_home_11187_CO; expected 8.084950461634886
scalar f165 = f163/f164
display "mwh_home_11187_CO = " %20.6f f165
* f166 = s_11200_OH; expected 222493.0
quietly summarize value if role == "s_11200_OH"
scalar f166 = r(sum)
display "s_11200_OH = " %20.6f f166
* f167 = c_11200_OH; expected 15298.0
quietly summarize value if role == "c_11200_OH"
scalar f167 = r(sum)
display "c_11200_OH = " %20.6f f167
* f168 = mwh_home_11200_OH; expected 14.543927310759576
scalar f168 = f166/f167
display "mwh_home_11200_OH = " %20.6f f168
* f169 = s_11208_CA; expected 7966454.0
quietly summarize value if role == "s_11208_CA"
scalar f169 = r(sum)
display "s_11208_CA = " %20.6f f169
* f170 = c_11208_CA; expected 1415602.0
quietly summarize value if role == "c_11208_CA"
scalar f170 = r(sum)
display "c_11208_CA = " %20.6f f170
* f171 = mwh_home_11208_CA; expected 5.6276086075040865
scalar f171 = f169/f170
display "mwh_home_11208_CA = " %20.6f f171
* f172 = s_11222_TN; expected 196593.0
quietly summarize value if role == "s_11222_TN"
scalar f172 = r(sum)
display "s_11222_TN = " %20.6f f172
* f173 = c_11222_TN; expected 12846.0
quietly summarize value if role == "c_11222_TN"
scalar f173 = r(sum)
display "c_11222_TN = " %20.6f f173
* f174 = mwh_home_11222_TN; expected 15.303829985987855
scalar f174 = f172/f173
display "mwh_home_11222_TN = " %20.6f f174
* f175 = s_11241_LA; expected 14235276.0
quietly summarize value if role == "s_11241_LA"
scalar f175 = r(sum)
display "s_11241_LA = " %20.6f f175
* f176 = c_11241_LA; expected 961871.0
quietly summarize value if role == "c_11241_LA"
scalar f176 = r(sum)
display "c_11241_LA = " %20.6f f176
* f177 = mwh_home_11241_LA; expected 14.79956875714103
scalar f177 = f175/f176
display "mwh_home_11241_LA = " %20.6f f177
* f178 = s_11249_KY; expected 4362948.0
quietly summarize value if role == "s_11249_KY"
scalar f178 = r(sum)
display "s_11249_KY = " %20.6f f178
* f179 = c_11249_KY; expected 388146.0
quietly summarize value if role == "c_11249_KY"
scalar f179 = r(sum)
display "c_11249_KY = " %20.6f f179
* f180 = mwh_home_11249_KY; expected 11.240481674421481
scalar f180 = f178/f179
display "mwh_home_11249_KY = " %20.6f f180
* f181 = s_11251_NE; expected 252453.0
quietly summarize value if role == "s_11251_NE"
scalar f181 = r(sum)
display "s_11251_NE = " %20.6f f181
* f182 = c_11251_NE; expected 16449.0
quietly summarize value if role == "c_11251_NE"
scalar f182 = r(sum)
display "c_11251_NE = " %20.6f f182
* f183 = mwh_home_11251_NE; expected 15.347619916104323
scalar f183 = f181/f182
display "mwh_home_11251_NE = " %20.6f f183
* f184 = s_11256_CO; expected 277380.0
quietly summarize value if role == "s_11256_CO"
scalar f184 = r(sum)
display "s_11256_CO = " %20.6f f184
* f185 = c_11256_CO; expected 37387.0
quietly summarize value if role == "c_11256_CO"
scalar f185 = r(sum)
display "c_11256_CO = " %20.6f f185
* f186 = mwh_home_11256_CO; expected 7.419156391258994
scalar f186 = f184/f185
display "mwh_home_11256_CO = " %20.6f f186
* f187 = s_11273_WY; expected 532177.0
quietly summarize value if role == "s_11273_WY"
scalar f187 = r(sum)
display "s_11273_WY = " %20.6f f187
* f188 = c_11273_WY; expected 23172.0
quietly summarize value if role == "c_11273_WY"
scalar f188 = r(sum)
display "c_11273_WY = " %20.6f f188
* f189 = mwh_home_11273_WY; expected 22.966381840151907
scalar f189 = f187/f188
display "mwh_home_11273_WY = " %20.6f f189
* f190 = s_11291_NC; expected 1061485.0
quietly summarize value if role == "s_11291_NC"
scalar f190 = r(sum)
display "s_11291_NC = " %20.6f f190
* f191 = c_11291_NC; expected 65422.0
quietly summarize value if role == "c_11291_NC"
scalar f191 = r(sum)
display "c_11291_NC = " %20.6f f191
* f192 = mwh_home_11291_NC; expected 16.225199474182997
scalar f192 = f190/f191
display "mwh_home_11291_NC = " %20.6f f192
* f193 = s_11355_SC; expected 277942.0
quietly summarize value if role == "s_11355_SC"
scalar f193 = r(sum)
display "s_11355_SC = " %20.6f f193
* f194 = c_11355_SC; expected 21730.0
quietly summarize value if role == "c_11355_SC"
scalar f194 = r(sum)
display "c_11355_SC = " %20.6f f194
* f195 = mwh_home_11355_SC; expected 12.790704095720203
scalar f195 = f193/f194
display "mwh_home_11355_SC = " %20.6f f195
* f196 = s_11463_MO; expected 127458.0
quietly summarize value if role == "s_11463_MO"
scalar f196 = r(sum)
display "s_11463_MO = " %20.6f f196
* f197 = c_11463_MO; expected 10059.0
quietly summarize value if role == "c_11463_MO"
scalar f197 = r(sum)
display "c_11463_MO = " %20.6f f197
* f198 = mwh_home_11463_MO; expected 12.6710408589323
scalar f198 = f196/f197
display "mwh_home_11463_MO = " %20.6f f198
* f199 = s_11479_WI; expected 899781.0
quietly summarize value if role == "s_11479_WI"
scalar f199 = r(sum)
display "s_11479_WI = " %20.6f f199
* f200 = c_11479_WI; expected 148482.0
quietly summarize value if role == "c_11479_WI"
scalar f200 = r(sum)
display "c_11479_WI = " %20.6f f200
* f201 = mwh_home_11479_WI; expected 6.059865842324323
scalar f201 = f199/f200
display "mwh_home_11479_WI = " %20.6f f201
* f202 = s_1149_AL; expected 1155139.0
quietly summarize value if role == "s_1149_AL"
scalar f202 = r(sum)
display "s_1149_AL = " %20.6f f202
* f203 = c_1149_AL; expected 85081.0
quietly summarize value if role == "c_1149_AL"
scalar f203 = r(sum)
display "c_1149_AL = " %20.6f f203
* f204 = mwh_home_1149_AL; expected 13.576932570139045
scalar f204 = f202/f203
display "mwh_home_1149_AL = " %20.6f f204
* f205 = s_11501_TX; expected 2078229.0
quietly summarize value if role == "s_11501_TX"
scalar f205 = r(sum)
display "s_11501_TX = " %20.6f f205
* f206 = c_11501_TX; expected 129596.0
quietly summarize value if role == "c_11501_TX"
scalar f206 = r(sum)
display "c_11501_TX = " %20.6f f206
* f207 = mwh_home_11501_TX; expected 16.036212537423996
scalar f207 = f205/f206
display "mwh_home_11501_TX = " %20.6f f207
* f208 = s_11519_MS; expected 408490.0
quietly summarize value if role == "s_11519_MS"
scalar f208 = r(sum)
display "s_11519_MS = " %20.6f f208
* f209 = c_11519_MS; expected 31161.0
quietly summarize value if role == "c_11519_MS"
scalar f209 = r(sum)
display "c_11519_MS = " %20.6f f209
* f210 = mwh_home_11519_MS; expected 13.10901447321973
scalar f210 = f208/f209
display "mwh_home_11519_MS = " %20.6f f210
* f211 = s_11560_VA; expected 185348.0
quietly summarize value if role == "s_11560_VA"
scalar f211 = r(sum)
display "s_11560_VA = " %20.6f f211
* f212 = c_11560_VA; expected 13945.0
quietly summarize value if role == "c_11560_VA"
scalar f212 = r(sum)
display "c_11560_VA = " %20.6f f212
* f213 = mwh_home_11560_VA; expected 13.291358910003586
scalar f213 = f211/f212
display "mwh_home_11560_VA = " %20.6f f213
* f214 = s_11571_WI; expected 110862.0
quietly summarize value if role == "s_11571_WI"
scalar f214 = r(sum)
display "s_11571_WI = " %20.6f f214
* f215 = c_11571_WI; expected 16169.0
quietly summarize value if role == "c_11571_WI"
scalar f215 = r(sum)
display "c_11571_WI = " %20.6f f215
* f216 = mwh_home_11571_WI; expected 6.856453707712289
scalar f216 = f214/f215
display "mwh_home_11571_WI = " %20.6f f216
* f217 = s_11646_GA; expected 361520.0
quietly summarize value if role == "s_11646_GA"
scalar f217 = r(sum)
display "s_11646_GA = " %20.6f f217
* f218 = c_11646_GA; expected 36288.0
quietly summarize value if role == "c_11646_GA"
scalar f218 = r(sum)
display "c_11646_GA = " %20.6f f218
* f219 = mwh_home_11646_GA; expected 9.96252204585538
scalar f219 = f217/f218
display "mwh_home_11646_GA = " %20.6f f219
* f220 = s_1167_MD; expected 12045943.0
quietly summarize value if role == "s_1167_MD"
scalar f220 = r(sum)
display "s_1167_MD = " %20.6f f220
* f221 = c_1167_MD; expected 1143710.0
quietly summarize value if role == "c_1167_MD"
scalar f221 = r(sum)
display "c_1167_MD = " %20.6f f221
* f222 = mwh_home_1167_MD; expected 10.532340366001872
scalar f222 = f220/f221
display "mwh_home_1167_MD = " %20.6f f222
* f223 = s_11701_MI; expected 96197.0
quietly summarize value if role == "s_11701_MI"
scalar f223 = r(sum)
display "s_11701_MI = " %20.6f f223
* f224 = c_11701_MI; expected 15202.0
quietly summarize value if role == "c_11701_MI"
scalar f224 = r(sum)
display "c_11701_MI = " %20.6f f224
* f225 = mwh_home_11701_MI; expected 6.327917379292199
scalar f225 = f223/f224
display "mwh_home_11701_MI = " %20.6f f225
* f226 = s_11714_AL; expected 264510.0
quietly summarize value if role == "s_11714_AL"
scalar f226 = r(sum)
display "s_11714_AL = " %20.6f f226
* f227 = c_11714_AL; expected 17449.0
quietly summarize value if role == "c_11714_AL"
scalar f227 = r(sum)
display "c_11714_AL = " %20.6f f227
* f228 = mwh_home_11714_AL; expected 15.159034901713564
scalar f228 = f226/f227
display "mwh_home_11714_AL = " %20.6f f228
* f229 = s_11740_WI; expected 101645.0
quietly summarize value if role == "s_11740_WI"
scalar f229 = r(sum)
display "s_11740_WI = " %20.6f f229
* f230 = c_11740_WI; expected 11974.0
quietly summarize value if role == "c_11740_WI"
scalar f230 = r(sum)
display "c_11740_WI = " %20.6f f230
* f231 = mwh_home_11740_WI; expected 8.488809086353767
scalar f231 = f229/f230
display "mwh_home_11740_WI = " %20.6f f231
* f232 = s_1175_TX; expected 513032.0
quietly summarize value if role == "s_1175_TX"
scalar f232 = r(sum)
display "s_1175_TX = " %20.6f f232
* f233 = c_1175_TX; expected 35906.0
quietly summarize value if role == "c_1175_TX"
scalar f233 = r(sum)
display "c_1175_TX = " %20.6f f233
* f234 = mwh_home_1175_TX; expected 14.28819695872556
scalar f234 = f232/f233
display "mwh_home_1175_TX = " %20.6f f234
* f235 = s_11789_TN; expected 274042.0
quietly summarize value if role == "s_11789_TN"
scalar f235 = r(sum)
display "s_11789_TN = " %20.6f f235
* f236 = c_11789_TN; expected 19485.0
quietly summarize value if role == "c_11789_TN"
scalar f236 = r(sum)
display "c_11789_TN = " %20.6f f236
* f237 = mwh_home_11789_TN; expected 14.064254554785732
scalar f237 = f235/f236
display "mwh_home_11789_TN = " %20.6f f237
* f238 = s_1179_ME; expected 782853.0
quietly summarize value if role == "s_1179_ME"
scalar f238 = r(sum)
display "s_1179_ME = " %20.6f f238
* f239 = c_1179_ME; expected 131540.0
quietly summarize value if role == "c_1179_ME"
scalar f239 = r(sum)
display "c_1179_ME = " %20.6f f239
* f240 = mwh_home_1179_ME; expected 5.951444427550555
scalar f240 = f238/f239
display "mwh_home_1179_ME = " %20.6f f240
* f241 = s_11804_MA; expected 2558041.0
quietly summarize value if role == "s_11804_MA"
scalar f241 = r(sum)
display "s_11804_MA = " %20.6f f241
* f242 = c_11804_MA; expected 438150.0
quietly summarize value if role == "c_11804_MA"
scalar f242 = r(sum)
display "c_11804_MA = " %20.6f f242
* f243 = mwh_home_11804_MA; expected 5.838276845829054
scalar f243 = f241/f242
display "mwh_home_11804_MA = " %20.6f f243
* f244 = s_11824_AK; expected 461660.0
quietly summarize value if role == "s_11824_AK"
scalar f244 = r(sum)
display "s_11824_AK = " %20.6f f244
* f245 = c_11824_AK; expected 65371.0
quietly summarize value if role == "c_11824_AK"
scalar f245 = r(sum)
display "c_11824_AK = " %20.6f f245
* f246 = mwh_home_11824_AK; expected 7.062152942436248
scalar f246 = f244/f245
display "mwh_home_11824_AK = " %20.6f f246
* f247 = s_11843_HI; expected 372982.0
quietly summarize value if role == "s_11843_HI"
scalar f247 = r(sum)
display "s_11843_HI = " %20.6f f247
* f248 = c_11843_HI; expected 61877.0
quietly summarize value if role == "c_11843_HI"
scalar f248 = r(sum)
display "c_11843_HI = " %20.6f f248
* f249 = mwh_home_11843_HI; expected 6.0277970813064625
scalar f249 = f247/f248
display "mwh_home_11843_HI = " %20.6f f249
* f250 = s_12187_OR; expected 205591.0
quietly summarize value if role == "s_12187_OR"
scalar f250 = r(sum)
display "s_12187_OR = " %20.6f f250
* f251 = c_12187_OR; expected 17666.0
quietly summarize value if role == "c_12187_OR"
scalar f251 = r(sum)
display "c_12187_OR = " %20.6f f251
* f252 = mwh_home_12187_OR; expected 11.637665572285746
scalar f252 = f250/f251
display "mwh_home_12187_OR = " %20.6f f252
* f253 = s_12199_MT; expected 182117.0
quietly summarize value if role == "s_12199_MT"
scalar f253 = r(sum)
display "s_12199_MT = " %20.6f f253
* f254 = c_12199_MT; expected 19626.0
quietly summarize value if role == "c_12199_MT"
scalar f254 = r(sum)
display "c_12199_MT = " %20.6f f254
* f255 = mwh_home_12199_MT; expected 9.279374299398757
scalar f255 = f253/f254
display "mwh_home_12199_MT = " %20.6f f255
* f256 = s_12199_ND; expected 792068.0
quietly summarize value if role == "s_12199_ND"
scalar f256 = r(sum)
display "s_12199_ND = " %20.6f f256
* f257 = c_12199_ND; expected 79711.0
quietly summarize value if role == "c_12199_ND"
scalar f257 = r(sum)
display "c_12199_ND = " %20.6f f257
* f258 = mwh_home_12199_ND; expected 9.9367464967194
scalar f258 = f256/f257
display "mwh_home_12199_ND = " %20.6f f258
* f259 = s_12199_WY; expected 151988.0
quietly summarize value if role == "s_12199_WY"
scalar f259 = r(sum)
display "s_12199_WY = " %20.6f f259
* f260 = c_12199_WY; expected 14993.0
quietly summarize value if role == "c_12199_WY"
scalar f260 = r(sum)
display "c_12199_WY = " %20.6f f260
* f261 = mwh_home_12199_WY; expected 10.137264056559728
scalar f261 = f259/f260
display "mwh_home_12199_WY = " %20.6f f261
* f262 = s_12243_KY; expected 366851.0
quietly summarize value if role == "s_12243_KY"
scalar f262 = r(sum)
display "s_12243_KY = " %20.6f f262
* f263 = c_12243_KY; expected 29572.0
quietly summarize value if role == "c_12243_KY"
scalar f263 = r(sum)
display "c_12243_KY = " %20.6f f263
* f264 = mwh_home_12243_KY; expected 12.40534965507913
scalar f264 = f262/f263
display "mwh_home_12243_KY = " %20.6f f264
* f265 = s_12260_VA; expected 378996.0
quietly summarize value if role == "s_12260_VA"
scalar f265 = r(sum)
display "s_12260_VA = " %20.6f f265
* f266 = c_12260_VA; expected 30077.0
quietly summarize value if role == "c_12260_VA"
scalar f266 = r(sum)
display "c_12260_VA = " %20.6f f266
* f267 = mwh_home_12260_VA; expected 12.600857798317652
scalar f267 = f265/f266
display "mwh_home_12260_VA = " %20.6f f267
* f268 = s_12268_TX; expected 424613.0
quietly summarize value if role == "s_12268_TX"
scalar f268 = r(sum)
display "s_12268_TX = " %20.6f f268
* f269 = c_12268_TX; expected 30778.0
quietly summarize value if role == "c_12268_TX"
scalar f269 = r(sum)
display "c_12268_TX = " %20.6f f269
* f270 = mwh_home_12268_TX; expected 13.79599064266684
scalar f270 = f268/f269
display "mwh_home_12268_TX = " %20.6f f270
* f271 = s_12293_TN; expected 5274304.0
quietly summarize value if role == "s_12293_TN"
scalar f271 = r(sum)
display "s_12293_TN = " %20.6f f271
* f272 = c_12293_TN; expected 385015.0
quietly summarize value if role == "c_12293_TN"
scalar f272 = r(sum)
display "c_12293_TN = " %20.6f f272
* f273 = mwh_home_12293_TN; expected 13.698957183486357
scalar f273 = f271/f272
display "mwh_home_12293_TN = " %20.6f f273
* f274 = s_12301_ND; expected 382334.0
quietly summarize value if role == "s_12301_ND"
scalar f274 = r(sum)
display "s_12301_ND = " %20.6f f274
* f275 = c_12301_ND; expected 20715.0
quietly summarize value if role == "c_12301_ND"
scalar f275 = r(sum)
display "c_12301_ND = " %20.6f f275
* f276 = mwh_home_12301_ND; expected 18.456867004586048
scalar f276 = f274/f275
display "mwh_home_12301_ND = " %20.6f f276
* f277 = s_12312_CA; expected 84843.0
quietly summarize value if role == "s_12312_CA"
scalar f277 = r(sum)
display "s_12312_CA = " %20.6f f277
* f278 = c_12312_CA; expected 11850.0
quietly summarize value if role == "c_12312_CA"
scalar f278 = r(sum)
display "c_12312_CA = " %20.6f f278
* f279 = mwh_home_12312_CA; expected 7.159746835443038
scalar f279 = f277/f278
display "mwh_home_12312_CA = " %20.6f f279
* f280 = s_12330_TN; expected 442879.0
quietly summarize value if role == "s_12330_TN"
scalar f280 = r(sum)
display "s_12330_TN = " %20.6f f280
* f281 = c_12330_TN; expected 30485.0
quietly summarize value if role == "c_12330_TN"
scalar f281 = r(sum)
display "c_12330_TN = " %20.6f f281
* f282 = mwh_home_12330_TN; expected 14.527767754633427
scalar f282 = f280/f281
display "mwh_home_12330_TN = " %20.6f f282
* f283 = s_12341_IA; expected 6354998.0
quietly summarize value if role == "s_12341_IA"
scalar f283 = r(sum)
display "s_12341_IA = " %20.6f f283
* f284 = c_12341_IA; expected 639558.0
quietly summarize value if role == "c_12341_IA"
scalar f284 = r(sum)
display "c_12341_IA = " %20.6f f284
* f285 = mwh_home_12341_IA; expected 9.93654680263557
scalar f285 = f283/f284
display "mwh_home_12341_IA = " %20.6f f285
* f286 = s_12341_IL; expected 655801.0
quietly summarize value if role == "s_12341_IL"
scalar f286 = r(sum)
display "s_12341_IL = " %20.6f f286
* f287 = c_12341_IL; expected 73481.0
quietly summarize value if role == "c_12341_IL"
scalar f287 = r(sum)
display "c_12341_IL = " %20.6f f287
* f288 = mwh_home_12341_IL; expected 8.924769668349642
scalar f288 = f286/f287
display "mwh_home_12341_IL = " %20.6f f288
* f289 = s_12351_AZ; expected 152961.0
quietly summarize value if role == "s_12351_AZ"
scalar f289 = r(sum)
display "s_12351_AZ = " %20.6f f289
* f290 = c_12351_AZ; expected 15507.0
quietly summarize value if role == "c_12351_AZ"
scalar f290 = r(sum)
display "c_12351_AZ = " %20.6f f290
* f291 = mwh_home_12351_AZ; expected 9.863996904623718
scalar f291 = f289/f290
display "mwh_home_12351_AZ = " %20.6f f291
* f292 = s_12377_MI; expected 341746.0
quietly summarize value if role == "s_12377_MI"
scalar f292 = r(sum)
display "s_12377_MI = " %20.6f f292
* f293 = c_12377_MI; expected 29359.0
quietly summarize value if role == "c_12377_MI"
scalar f293 = r(sum)
display "c_12377_MI = " %20.6f f293
* f294 = mwh_home_12377_MI; expected 11.640246602404714
scalar f294 = f292/f293
display "mwh_home_12377_MI = " %20.6f f294
* f295 = s_12439_OR; expected 284430.0
quietly summarize value if role == "s_12439_OR"
scalar f295 = r(sum)
display "s_12439_OR = " %20.6f f295
* f296 = c_12439_OR; expected 18875.0
quietly summarize value if role == "c_12439_OR"
scalar f296 = r(sum)
display "c_12439_OR = " %20.6f f296
* f297 = mwh_home_12439_OR; expected 15.069139072847682
scalar f297 = f295/f296
display "mwh_home_12439_OR = " %20.6f f297
* f298 = s_12450_IA; expected 214449.0
quietly summarize value if role == "s_12450_IA"
scalar f298 = r(sum)
display "s_12450_IA = " %20.6f f298
* f299 = c_12450_IA; expected 12083.0
quietly summarize value if role == "c_12450_IA"
scalar f299 = r(sum)
display "c_12450_IA = " %20.6f f299
* f300 = mwh_home_12450_IA; expected 17.747993048084084
scalar f300 = f298/f299
display "mwh_home_12450_IA = " %20.6f f300
* f301 = s_12452_TX; expected 568940.0
quietly summarize value if role == "s_12452_TX"
scalar f301 = r(sum)
display "s_12452_TX = " %20.6f f301
* f302 = c_12452_TX; expected 37251.0
quietly summarize value if role == "c_12452_TX"
scalar f302 = r(sum)
display "c_12452_TX = " %20.6f f302
* f303 = mwh_home_12452_TX; expected 15.273147029609943
scalar f303 = f301/f302
display "mwh_home_12452_TX = " %20.6f f303
* f304 = s_12462_SC; expected 792724.0
quietly summarize value if role == "s_12462_SC"
scalar f304 = r(sum)
display "s_12462_SC = " %20.6f f304
* f305 = c_12462_SC; expected 57067.0
quietly summarize value if role == "c_12462_SC"
scalar f305 = r(sum)
display "c_12462_SC = " %20.6f f305
* f306 = mwh_home_12462_SC; expected 13.891110449121209
scalar f306 = f304/f305
display "mwh_home_12462_SC = " %20.6f f306
* f307 = s_12470_TN; expected 4841728.0
quietly summarize value if role == "s_12470_TN"
scalar f307 = r(sum)
display "s_12470_TN = " %20.6f f307
* f308 = c_12470_TN; expected 311520.0
quietly summarize value if role == "c_12470_TN"
scalar f308 = r(sum)
display "c_12470_TN = " %20.6f f308
* f309 = mwh_home_12470_TN; expected 15.542270159219312
scalar f309 = f307/f308
display "mwh_home_12470_TN = " %20.6f f309
* f310 = s_12473_MA; expected 142919.0
quietly summarize value if role == "s_12473_MA"
scalar f310 = r(sum)
display "s_12473_MA = " %20.6f f310
* f311 = c_12473_MA; expected 14978.0
quietly summarize value if role == "c_12473_MA"
scalar f311 = r(sum)
display "c_12473_MA = " %20.6f f311
* f312 = mwh_home_12473_MA; expected 9.541928161303245
scalar f312 = f310/f311
display "mwh_home_12473_MA = " %20.6f f312
* f313 = s_12515_OH; expected 175573.0
quietly summarize value if role == "s_12515_OH"
scalar f313 = r(sum)
display "s_12515_OH = " %20.6f f313
* f314 = c_12515_OH; expected 10830.0
quietly summarize value if role == "c_12515_OH"
scalar f314 = r(sum)
display "c_12515_OH = " %20.6f f314
* f315 = mwh_home_12515_OH; expected 16.211726685133886
scalar f315 = f313/f314
display "mwh_home_12515_OH = " %20.6f f315
* f316 = s_1251_WI; expected 205523.0
quietly summarize value if role == "s_1251_WI"
scalar f316 = r(sum)
display "s_1251_WI = " %20.6f f316
* f317 = c_1251_WI; expected 19395.0
quietly summarize value if role == "c_1251_WI"
scalar f317 = r(sum)
display "c_1251_WI = " %20.6f f317
* f318 = mwh_home_1251_WI; expected 10.596700180458882
scalar f318 = f316/f317
display "mwh_home_1251_WI = " %20.6f f318
* f319 = s_12524_KS; expected 319560.0
quietly summarize value if role == "s_12524_KS"
scalar f319 = r(sum)
display "s_12524_KS = " %20.6f f319
* f320 = c_12524_KS; expected 29779.0
quietly summarize value if role == "c_12524_KS"
scalar f320 = r(sum)
display "c_12524_KS = " %20.6f f320
* f321 = mwh_home_12524_KS; expected 10.731052083683132
scalar f321 = f319/f320
display "mwh_home_12524_KS = " %20.6f f321
* f322 = s_12546_MN; expected 130123.0
quietly summarize value if role == "s_12546_MN"
scalar f322 = r(sum)
display "s_12546_MN = " %20.6f f322
* f323 = c_12546_MN; expected 14603.0
quietly summarize value if role == "c_12546_MN"
scalar f323 = r(sum)
display "c_12546_MN = " %20.6f f323
* f324 = mwh_home_12546_MN; expected 8.910703280147915
scalar f324 = f322/f323
display "mwh_home_12546_MN = " %20.6f f324
* f325 = s_12642_IA; expected 148965.0
quietly summarize value if role == "s_12642_IA"
scalar f325 = r(sum)
display "s_12642_IA = " %20.6f f325
* f326 = c_12642_IA; expected 11161.0
quietly summarize value if role == "c_12642_IA"
scalar f326 = r(sum)
display "c_12642_IA = " %20.6f f326
* f327 = mwh_home_12642_IA; expected 13.34692231878864
scalar f327 = f325/f326
display "mwh_home_12642_IA = " %20.6f f327
* f328 = s_12647_MN; expected 1022157.0
quietly summarize value if role == "s_12647_MN"
scalar f328 = r(sum)
display "s_12647_MN = " %20.6f f328
* f329 = c_12647_MN; expected 126520.0
quietly summarize value if role == "c_12647_MN"
scalar f329 = r(sum)
display "c_12647_MN = " %20.6f f329
* f330 = mwh_home_12647_MN; expected 8.07901517546633
scalar f330 = f328/f329
display "mwh_home_12647_MN = " %20.6f f330
* f331 = s_12651_MN; expected 530689.0
quietly summarize value if role == "s_12651_MN"
scalar f331 = r(sum)
display "s_12651_MN = " %20.6f f331
* f332 = c_12651_MN; expected 43682.0
quietly summarize value if role == "c_12651_MN"
scalar f332 = r(sum)
display "c_12651_MN = " %20.6f f332
* f333 = mwh_home_12651_MN; expected 12.148917174122063
scalar f333 = f331/f332
display "mwh_home_12651_MN = " %20.6f f333
* f334 = s_12674_IN; expected 185176.0
quietly summarize value if role == "s_12674_IN"
scalar f334 = r(sum)
display "s_12674_IN = " %20.6f f334
* f335 = c_12674_IN; expected 25180.0
quietly summarize value if role == "c_12674_IN"
scalar f335 = r(sum)
display "c_12674_IN = " %20.6f f335
* f336 = mwh_home_12674_IN; expected 7.354090548054011
scalar f336 = f334/f335
display "mwh_home_12674_IN = " %20.6f f336
* f337 = s_12685_MS; expected 5584207.0
quietly summarize value if role == "s_12685_MS"
scalar f337 = r(sum)
display "s_12685_MS = " %20.6f f337
* f338 = c_12685_MS; expected 384493.0
quietly summarize value if role == "c_12685_MS"
scalar f338 = r(sum)
display "c_12685_MS = " %20.6f f338
* f339 = mwh_home_12685_MS; expected 14.523559596663658
scalar f339 = f337/f338
display "mwh_home_12685_MS = " %20.6f f339
* f340 = s_12686_MS; expected 2161581.0
quietly summarize value if role == "s_12686_MS"
scalar f340 = r(sum)
display "s_12686_MS = " %20.6f f340
* f341 = c_12686_MS; expected 158206.0
quietly summarize value if role == "c_12686_MS"
scalar f341 = r(sum)
display "c_12686_MS = " %20.6f f341
* f342 = mwh_home_12686_MS; expected 13.663078517881749
scalar f342 = f340/f341
display "mwh_home_12686_MS = " %20.6f f342
* f343 = s_12692_MT; expected 190540.0
quietly summarize value if role == "s_12692_MT"
scalar f343 = r(sum)
display "s_12692_MT = " %20.6f f343
* f344 = c_12692_MT; expected 14867.0
quietly summarize value if role == "c_12692_MT"
scalar f344 = r(sum)
display "c_12692_MT = " %20.6f f344
* f345 = mwh_home_12692_MT; expected 12.816304567162172
scalar f345 = f343/f344
display "mwh_home_12692_MT = " %20.6f f345
* f346 = s_12698_MO; expected 3688333.0
quietly summarize value if role == "s_12698_MO"
scalar f346 = r(sum)
display "s_12698_MO = " %20.6f f346
* f347 = c_12698_MO; expected 308573.0
quietly summarize value if role == "c_12698_MO"
scalar f347 = r(sum)
display "c_12698_MO = " %20.6f f347
* f348 = mwh_home_12698_MO; expected 11.952870147420546
scalar f348 = f346/f347
display "mwh_home_12698_MO = " %20.6f f348
* f349 = s_12706_GA; expected 302111.0
quietly summarize value if role == "s_12706_GA"
scalar f349 = r(sum)
display "s_12706_GA = " %20.6f f349
* f350 = c_12706_GA; expected 21350.0
quietly summarize value if role == "c_12706_GA"
scalar f350 = r(sum)
display "c_12706_GA = " %20.6f f350
* f351 = mwh_home_12706_GA; expected 14.1503981264637
scalar f351 = f349/f350
display "mwh_home_12706_GA = " %20.6f f351
* f352 = s_1273_TX; expected 203999.0
quietly summarize value if role == "s_1273_TX"
scalar f352 = r(sum)
display "s_1273_TX = " %20.6f f352
* f353 = c_1273_TX; expected 12402.0
quietly summarize value if role == "c_1273_TX"
scalar f353 = r(sum)
display "c_1273_TX = " %20.6f f353
* f354 = mwh_home_1273_TX; expected 16.448879213030157
scalar f354 = f352/f353
display "mwh_home_1273_TX = " %20.6f f354
* f355 = s_12745_CA; expected 943780.0
quietly summarize value if role == "s_12745_CA"
scalar f355 = r(sum)
display "s_12745_CA = " %20.6f f355
* f356 = c_12745_CA; expected 104671.0
quietly summarize value if role == "c_12745_CA"
scalar f356 = r(sum)
display "c_12745_CA = " %20.6f f356
* f357 = mwh_home_12745_CA; expected 9.016633069331524
scalar f357 = f355/f356
display "mwh_home_12745_CA = " %20.6f f357
* f358 = s_12796_WV; expected 3738727.0
quietly summarize value if role == "s_12796_WV"
scalar f358 = r(sum)
display "s_12796_WV = " %20.6f f358
* f359 = c_12796_WV; expected 334336.0
quietly summarize value if role == "c_12796_WV"
scalar f359 = r(sum)
display "c_12796_WV = " %20.6f f359
* f360 = mwh_home_12796_WV; expected 11.182543907924961
scalar f360 = f358/f359
display "mwh_home_12796_WV = " %20.6f f360
* f361 = s_12801_NC; expected 131571.0
quietly summarize value if role == "s_12801_NC"
scalar f361 = r(sum)
display "s_12801_NC = " %20.6f f361
* f362 = c_12801_NC; expected 11313.0
quietly summarize value if role == "c_12801_NC"
scalar f362 = r(sum)
display "c_12801_NC = " %20.6f f362
* f363 = mwh_home_12801_NC; expected 11.630071599045346
scalar f363 = f361/f362
display "mwh_home_12801_NC = " %20.6f f363
* f364 = s_12825_MT; expected 2831009.0
quietly summarize value if role == "s_12825_MT"
scalar f364 = r(sum)
display "s_12825_MT = " %20.6f f364
* f365 = c_12825_MT; expected 333711.0
quietly summarize value if role == "c_12825_MT"
scalar f365 = r(sum)
display "c_12825_MT = " %20.6f f365
* f366 = mwh_home_12825_MT; expected 8.483415290475891
scalar f366 = f364/f365
display "mwh_home_12825_MT = " %20.6f f366
* f367 = s_1283_IN; expected 164444.0
quietly summarize value if role == "s_1283_IN"
scalar f367 = r(sum)
display "s_1283_IN = " %20.6f f367
* f368 = c_1283_IN; expected 11493.0
quietly summarize value if role == "c_1283_IN"
scalar f368 = r(sum)
display "c_1283_IN = " %20.6f f368
* f369 = mwh_home_1283_IN; expected 14.308187592447577
scalar f369 = f367/f368
display "mwh_home_1283_IN = " %20.6f f369
* f370 = s_12866_UT; expected 157919.0
quietly summarize value if role == "s_12866_UT"
scalar f370 = r(sum)
display "s_12866_UT = " %20.6f f370
* f371 = c_12866_UT; expected 13441.0
quietly summarize value if role == "c_12866_UT"
scalar f371 = r(sum)
display "c_12866_UT = " %20.6f f371
* f372 = mwh_home_12866_UT; expected 11.749051409865338
scalar f372 = f370/f371
display "mwh_home_12866_UT = " %20.6f f372
* f373 = s_12894_MN; expected 188018.0
quietly summarize value if role == "s_12894_MN"
scalar f373 = r(sum)
display "s_12894_MN = " %20.6f f373
* f374 = c_12894_MN; expected 18556.0
quietly summarize value if role == "c_12894_MN"
scalar f374 = r(sum)
display "c_12894_MN = " %20.6f f374
* f375 = mwh_home_12894_MN; expected 10.132463893080406
scalar f375 = f373/f374
display "mwh_home_12894_MN = " %20.6f f375
* f376 = s_12929_IN; expected 478709.0
quietly summarize value if role == "s_12929_IN"
scalar f376 = r(sum)
display "s_12929_IN = " %20.6f f376
* f377 = c_12929_IN; expected 35216.0
quietly summarize value if role == "c_12929_IN"
scalar f377 = r(sum)
display "c_12929_IN = " %20.6f f377
* f378 = mwh_home_12929_IN; expected 13.5935086324398
scalar f378 = f376/f377
display "mwh_home_12929_IN = " %20.6f f378
* f379 = s_12988_TN; expected 177997.0
quietly summarize value if role == "s_12988_TN"
scalar f379 = r(sum)
display "s_12988_TN = " %20.6f f379
* f380 = c_12988_TN; expected 13571.0
quietly summarize value if role == "c_12988_TN"
scalar f380 = r(sum)
display "c_12988_TN = " %20.6f f380
* f381 = mwh_home_12988_TN; expected 13.115982609977157
scalar f381 = f379/f380
display "mwh_home_12988_TN = " %20.6f f381
* f382 = s_12990_OH; expected 271444.0
quietly summarize value if role == "s_12990_OH"
scalar f382 = r(sum)
display "s_12990_OH = " %20.6f f382
* f383 = c_12990_OH; expected 17091.0
quietly summarize value if role == "c_12990_OH"
scalar f383 = r(sum)
display "c_12990_OH = " %20.6f f383
* f384 = mwh_home_12990_OH; expected 15.882277221929671
scalar f384 = f382/f383
display "mwh_home_12990_OH = " %20.6f f384
* f385 = s_1300_FL; expected 164172.0
quietly summarize value if role == "s_1300_FL"
scalar f385 = r(sum)
display "s_1300_FL = " %20.6f f385
* f386 = c_1300_FL; expected 11763.0
quietly summarize value if role == "c_1300_FL"
scalar f386 = r(sum)
display "c_1300_FL = " %20.6f f386
* f387 = mwh_home_1300_FL; expected 13.956643713338433
scalar f387 = f385/f386
display "mwh_home_1300_FL = " %20.6f f387
* f388 = s_13027_NC; expected 182292.0
quietly summarize value if role == "s_13027_NC"
scalar f388 = r(sum)
display "s_13027_NC = " %20.6f f388
* f389 = c_13027_NC; expected 15494.0
quietly summarize value if role == "c_13027_NC"
scalar f389 = r(sum)
display "c_13027_NC = " %20.6f f389
* f390 = mwh_home_13027_NC; expected 11.765328514263587
scalar f390 = f388/f389
display "mwh_home_13027_NC = " %20.6f f390
* f391 = s_13027_TN; expected 152966.0
quietly summarize value if role == "s_13027_TN"
scalar f391 = r(sum)
display "s_13027_TN = " %20.6f f391
* f392 = c_13027_TN; expected 12388.0
quietly summarize value if role == "c_13027_TN"
scalar f392 = r(sum)
display "c_13027_TN = " %20.6f f392
* f393 = mwh_home_13027_TN; expected 12.347917339360672
scalar f393 = f391/f392
display "mwh_home_13027_TN = " %20.6f f393
* f394 = s_13050_CO; expected 171412.0
quietly summarize value if role == "s_13050_CO"
scalar f394 = r(sum)
display "s_13050_CO = " %20.6f f394
* f395 = c_13050_CO; expected 19571.0
quietly summarize value if role == "c_13050_CO"
scalar f395 = r(sum)
display "c_13050_CO = " %20.6f f395
* f396 = mwh_home_13050_CO; expected 8.758469163558326
scalar f396 = f394/f395
display "mwh_home_13050_CO = " %20.6f f396
* f397 = s_13058_CO; expected 645410.0
quietly summarize value if role == "s_13058_CO"
scalar f397 = r(sum)
display "s_13058_CO = " %20.6f f397
* f398 = c_13058_CO; expected 61343.0
quietly summarize value if role == "c_13058_CO"
scalar f398 = r(sum)
display "c_13058_CO = " %20.6f f398
* f399 = mwh_home_13058_CO; expected 10.521330877198702
scalar f399 = f397/f398
display "mwh_home_13058_CO = " %20.6f f399
* f400 = s_13137_UT; expected 126877.0
quietly summarize value if role == "s_13137_UT"
scalar f400 = r(sum)
display "s_13137_UT = " %20.6f f400
* f401 = c_13137_UT; expected 17724.0
quietly summarize value if role == "c_13137_UT"
scalar f401 = r(sum)
display "c_13137_UT = " %20.6f f401
* f402 = mwh_home_13137_UT; expected 7.158485669149176
scalar f402 = f400/f401
display "mwh_home_13137_UT = " %20.6f f402
* f403 = s_13143_IA; expected 101039.0
quietly summarize value if role == "s_13143_IA"
scalar f403 = r(sum)
display "s_13143_IA = " %20.6f f403
* f404 = c_13143_IA; expected 10105.0
quietly summarize value if role == "c_13143_IA"
scalar f404 = r(sum)
display "c_13143_IA = " %20.6f f404
* f405 = mwh_home_13143_IA; expected 9.998911429985156
scalar f405 = f403/f404
display "mwh_home_13143_IA = " %20.6f f405
* f406 = s_13196_ND; expected 235652.0
quietly summarize value if role == "s_13196_ND"
scalar f406 = r(sum)
display "s_13196_ND = " %20.6f f406
* f407 = c_13196_ND; expected 10472.0
quietly summarize value if role == "c_13196_ND"
scalar f407 = r(sum)
display "c_13196_ND = " %20.6f f407
* f408 = mwh_home_13196_ND; expected 22.50305576776165
scalar f408 = f406/f407
display "mwh_home_13196_ND = " %20.6f f408
* f409 = s_13208_IL; expected 528099.0
quietly summarize value if role == "s_13208_IL"
scalar f409 = r(sum)
display "s_13208_IL = " %20.6f f409
* f410 = c_13208_IL; expected 57225.0
quietly summarize value if role == "c_13208_IL"
scalar f410 = r(sum)
display "c_13208_IL = " %20.6f f410
* f411 = mwh_home_13208_IL; expected 9.228466579292267
scalar f411 = f409/f410
display "mwh_home_13208_IL = " %20.6f f411
* f412 = s_13214_RI; expected 2288894.0
quietly summarize value if role == "s_13214_RI"
scalar f412 = r(sum)
display "s_13214_RI = " %20.6f f412
* f413 = c_13214_RI; expected 338735.0
quietly summarize value if role == "c_13214_RI"
scalar f413 = r(sum)
display "c_13214_RI = " %20.6f f413
* f414 = mwh_home_13214_RI; expected 6.757181867831786
scalar f414 = f412/f413
display "mwh_home_13214_RI = " %20.6f f414
* f415 = s_13216_TN; expected 5300875.0
quietly summarize value if role == "s_13216_TN"
scalar f415 = r(sum)
display "s_13216_TN = " %20.6f f415
* f416 = c_13216_TN; expected 424808.0
quietly summarize value if role == "c_13216_TN"
scalar f416 = r(sum)
display "c_13216_TN = " %20.6f f416
* f417 = mwh_home_13216_TN; expected 12.478284307263516
scalar f417 = f415/f416
display "mwh_home_13216_TN = " %20.6f f417
* f418 = s_13227_MS; expected 172376.0
quietly summarize value if role == "s_13227_MS"
scalar f418 = r(sum)
display "s_13227_MS = " %20.6f f418
* f419 = c_13227_MS; expected 12599.0
quietly summarize value if role == "c_13227_MS"
scalar f419 = r(sum)
display "c_13227_MS = " %20.6f f419
* f420 = mwh_home_13227_MS; expected 13.6817207714898
scalar f420 = f418/f419
display "mwh_home_13227_MS = " %20.6f f420
* f421 = s_1325_IL; expected 90321.0
quietly summarize value if role == "s_1325_IL"
scalar f421 = r(sum)
display "s_1325_IL = " %20.6f f421
* f422 = c_1325_IL; expected 10072.0
quietly summarize value if role == "c_1325_IL"
scalar f422 = r(sum)
display "c_1325_IL = " %20.6f f422
* f423 = mwh_home_1325_IL; expected 8.96753375694996
scalar f423 = f421/f422
display "mwh_home_1325_IL = " %20.6f f423
* f424 = s_13292_IL; expected 256695.0
quietly summarize value if role == "s_13292_IL"
scalar f424 = r(sum)
display "s_13292_IL = " %20.6f f424
* f425 = c_13292_IL; expected 18163.0
quietly summarize value if role == "c_13292_IL"
scalar f425 = r(sum)
display "c_13292_IL = " %20.6f f425
* f426 = mwh_home_13292_IL; expected 14.132852502339922
scalar f426 = f424/f425
display "mwh_home_13292_IL = " %20.6f f426
* f427 = s_13314_AZ; expected 158358.0
quietly summarize value if role == "s_13314_AZ"
scalar f427 = r(sum)
display "s_13314_AZ = " %20.6f f427
* f428 = c_13314_AZ; expected 26978.0
quietly summarize value if role == "c_13314_AZ"
scalar f428 = r(sum)
display "c_13314_AZ = " %20.6f f428
* f429 = mwh_home_13314_AZ; expected 5.869893987693676
scalar f429 = f427/f428
display "mwh_home_13314_AZ = " %20.6f f429
* f430 = s_13318_AZ; expected 293239.0
quietly summarize value if role == "s_13318_AZ"
scalar f430 = r(sum)
display "s_13318_AZ = " %20.6f f430
* f431 = c_13318_AZ; expected 40795.0
quietly summarize value if role == "c_13318_AZ"
scalar f431 = r(sum)
display "c_13318_AZ = " %20.6f f431
* f432 = mwh_home_13318_AZ; expected 7.1881112881480576
scalar f432 = f430/f431
display "mwh_home_13318_AZ = " %20.6f f432
* f433 = s_13332_TX; expected 289014.0
quietly summarize value if role == "s_13332_TX"
scalar f433 = r(sum)
display "s_13332_TX = " %20.6f f433
* f434 = c_13332_TX; expected 19029.0
quietly summarize value if role == "c_13332_TX"
scalar f434 = r(sum)
display "c_13332_TX = " %20.6f f434
* f435 = mwh_home_13332_TX; expected 15.188081349519155
scalar f435 = f433/f434
display "mwh_home_13332_TX = " %20.6f f435
* f436 = s_13337_NE; expected 850066.0
quietly summarize value if role == "s_13337_NE"
scalar f436 = r(sum)
display "s_13337_NE = " %20.6f f436
* f437 = c_13337_NE; expected 74220.0
quietly summarize value if role == "c_13337_NE"
scalar f437 = r(sum)
display "c_13337_NE = " %20.6f f437
* f438 = mwh_home_13337_NE; expected 11.453327943950418
scalar f438 = f436/f437
display "mwh_home_13337_NE = " %20.6f f438
* f439 = s_13407_NV; expected 9838651.0
quietly summarize value if role == "s_13407_NV"
scalar f439 = r(sum)
display "s_13407_NV = " %20.6f f439
* f440 = c_13407_NV; expected 933357.0
quietly summarize value if role == "c_13407_NV"
scalar f440 = r(sum)
display "c_13407_NV = " %20.6f f440
* f441 = mwh_home_13407_NV; expected 10.541144492407515
scalar f441 = f439/f440
display "mwh_home_13407_NV = " %20.6f f441
* f442 = s_13416_NC; expected 272533.0
quietly summarize value if role == "s_13416_NC"
scalar f442 = r(sum)
display "s_13416_NC = " %20.6f f442
* f443 = c_13416_NC; expected 21545.0
quietly summarize value if role == "c_13416_NC"
scalar f443 = r(sum)
display "c_13416_NC = " %20.6f f443
* f444 = mwh_home_13416_NC; expected 12.64947783708517
scalar f444 = f442/f443
display "mwh_home_13416_NC = " %20.6f f444
* f445 = s_13418_TX; expected 728543.0
quietly summarize value if role == "s_13418_TX"
scalar f445 = r(sum)
display "s_13418_TX = " %20.6f f445
* f446 = c_13418_TX; expected 57050.0
quietly summarize value if role == "c_13418_TX"
scalar f446 = r(sum)
display "c_13418_TX = " %20.6f f446
* f447 = mwh_home_13418_TX; expected 12.770254163014899
scalar f447 = f445/f446
display "mwh_home_13418_TX = " %20.6f f447
* f448 = s_13441_NH; expected 513437.0
quietly summarize value if role == "s_13441_NH"
scalar f448 = r(sum)
display "s_13441_NH = " %20.6f f448
* f449 = c_13441_NH; expected 70173.0
quietly summarize value if role == "c_13441_NH"
scalar f449 = r(sum)
display "c_13441_NH = " %20.6f f449
* f450 = mwh_home_13441_NH; expected 7.316731506419848
scalar f450 = f448/f449
display "mwh_home_13441_NH = " %20.6f f450
* f451 = s_13478_LA; expected 2367498.0
quietly summarize value if role == "s_13478_LA"
scalar f451 = r(sum)
display "s_13478_LA = " %20.6f f451
* f452 = c_13478_LA; expected 188385.0
quietly summarize value if role == "c_13478_LA"
scalar f452 = r(sum)
display "c_13478_LA = " %20.6f f452
* f453 = mwh_home_13478_LA; expected 12.56733816386655
scalar f453 = f451/f452
display "mwh_home_13478_LA = " %20.6f f453
* f454 = s_13485_FL; expected 313708.0
quietly summarize value if role == "s_13485_FL"
scalar f454 = r(sum)
display "s_13485_FL = " %20.6f f454
* f455 = c_13485_FL; expected 28355.0
quietly summarize value if role == "c_13485_FL"
scalar f455 = r(sum)
display "c_13485_FL = " %20.6f f455
* f456 = mwh_home_13485_FL; expected 11.063586669017809
scalar f456 = f454/f455
display "mwh_home_13485_FL = " %20.6f f456
* f457 = s_13511_NY; expected 6676128.0
quietly summarize value if role == "s_13511_NY"
scalar f457 = r(sum)
display "s_13511_NY = " %20.6f f457
* f458 = c_13511_NY; expected 747709.0
quietly summarize value if role == "c_13511_NY"
scalar f458 = r(sum)
display "c_13511_NY = " %20.6f f458
* f459 = mwh_home_13511_NY; expected 8.928778441880464
scalar f459 = f457/f458
display "mwh_home_13511_NY = " %20.6f f459
* f460 = s_13519_DE; expected 98113.0
quietly summarize value if role == "s_13519_DE"
scalar f460 = r(sum)
display "s_13519_DE = " %20.6f f460
* f461 = c_13519_DE; expected 11925.0
quietly summarize value if role == "c_13519_DE"
scalar f461 = r(sum)
display "c_13519_DE = " %20.6f f461
* f462 = mwh_home_13519_DE; expected 8.227505241090146
scalar f462 = f460/f461
display "mwh_home_13519_DE = " %20.6f f462
* f463 = s_13520_MO; expected 314488.0
quietly summarize value if role == "s_13520_MO"
scalar f463 = r(sum)
display "s_13520_MO = " %20.6f f463
* f464 = c_13520_MO; expected 19527.0
quietly summarize value if role == "c_13520_MO"
scalar f464 = r(sum)
display "c_13520_MO = " %20.6f f464
* f465 = mwh_home_13520_MO; expected 16.10529011112818
scalar f465 = f463/f464
display "mwh_home_13520_MO = " %20.6f f465
* f466 = s_13524_SC; expected 160092.0
quietly summarize value if role == "s_13524_SC"
scalar f466 = r(sum)
display "s_13524_SC = " %20.6f f466
* f467 = c_13524_SC; expected 13215.0
quietly summarize value if role == "c_13524_SC"
scalar f467 = r(sum)
display "c_13524_SC = " %20.6f f467
* f468 = mwh_home_13524_SC; expected 12.114415437003405
scalar f468 = f466/f467
display "mwh_home_13524_SC = " %20.6f f468
* f469 = s_13550_TN; expected 264490.0
quietly summarize value if role == "s_13550_TN"
scalar f469 = r(sum)
display "s_13550_TN = " %20.6f f469
* f470 = c_13550_TN; expected 20003.0
quietly summarize value if role == "c_13550_TN"
scalar f470 = r(sum)
display "c_13550_TN = " %20.6f f470
* f471 = mwh_home_13550_TN; expected 13.222516622506625
scalar f471 = f469/f470
display "mwh_home_13550_TN = " %20.6f f471
* f472 = s_13573_NY; expected 11345908.0
quietly summarize value if role == "s_13573_NY"
scalar f472 = r(sum)
display "s_13573_NY = " %20.6f f472
* f473 = c_13573_NY; expected 1449428.0
quietly summarize value if role == "c_13573_NY"
scalar f473 = r(sum)
display "c_13573_NY = " %20.6f f473
* f474 = mwh_home_13573_NY; expected 7.827852090617816
scalar f474 = f472/f473
display "mwh_home_13573_NY = " %20.6f f474
* f475 = s_13602_OH; expected 90838.0
quietly summarize value if role == "s_13602_OH"
scalar f475 = r(sum)
display "s_13602_OH = " %20.6f f475
* f476 = c_13602_OH; expected 11889.0
quietly summarize value if role == "c_13602_OH"
scalar f476 = r(sum)
display "c_13602_OH = " %20.6f f476
* f477 = mwh_home_13602_OH; expected 7.640508032635209
scalar f477 = f475/f476
display "mwh_home_13602_OH = " %20.6f f477
* f478 = s_13640_VA; expected 2315771.0
quietly summarize value if role == "s_13640_VA"
scalar f478 = r(sum)
display "s_13640_VA = " %20.6f f478
* f479 = c_13640_VA; expected 169027.0
quietly summarize value if role == "c_13640_VA"
scalar f479 = r(sum)
display "c_13640_VA = " %20.6f f479
* f480 = mwh_home_13640_VA; expected 13.700598129292953
scalar f480 = f478/f479
display "mwh_home_13640_VA = " %20.6f f480
* f481 = s_13647_IN; expected 141339.0
quietly summarize value if role == "s_13647_IN"
scalar f481 = r(sum)
display "s_13647_IN = " %20.6f f481
* f482 = c_13647_IN; expected 11036.0
quietly summarize value if role == "c_13647_IN"
scalar f482 = r(sum)
display "c_13647_IN = " %20.6f f482
* f483 = mwh_home_13647_IN; expected 12.807085900688655
scalar f483 = f481/f482
display "mwh_home_13647_IN = " %20.6f f483
* f484 = s_13651_KY; expected 506134.0
quietly summarize value if role == "s_13651_KY"
scalar f484 = r(sum)
display "s_13651_KY = " %20.6f f484
* f485 = c_13651_KY; expected 36631.0
quietly summarize value if role == "c_13651_KY"
scalar f485 = r(sum)
display "c_13651_KY = " %20.6f f485
* f486 = mwh_home_13651_KY; expected 13.817094810406486
scalar f486 = f484/f485
display "mwh_home_13651_KY = " %20.6f f486
* f487 = s_13664_NE; expected 360712.0
quietly summarize value if role == "s_13664_NE"
scalar f487 = r(sum)
display "s_13664_NE = " %20.6f f487
* f488 = c_13664_NE; expected 19395.0
quietly summarize value if role == "c_13664_NE"
scalar f488 = r(sum)
display "c_13664_NE = " %20.6f f488
* f489 = mwh_home_13664_NE; expected 18.59819541118845
scalar f489 = f487/f488
display "mwh_home_13664_NE = " %20.6f f489
* f490 = s_13669_AL; expected 200408.0
quietly summarize value if role == "s_13669_AL"
scalar f490 = r(sum)
display "s_13669_AL = " %20.6f f490
* f491 = c_13669_AL; expected 13121.0
quietly summarize value if role == "c_13669_AL"
scalar f491 = r(sum)
display "c_13669_AL = " %20.6f f491
* f492 = mwh_home_13669_AL; expected 15.273835835683256
scalar f492 = f490/f491
display "mwh_home_13669_AL = " %20.6f f492
* f493 = s_1366_MI; expected 129026.0
quietly summarize value if role == "s_1366_MI"
scalar f493 = r(sum)
display "s_1366_MI = " %20.6f f493
* f494 = c_1366_MI; expected 17994.0
quietly summarize value if role == "c_1366_MI"
scalar f494 = r(sum)
display "c_1366_MI = " %20.6f f494
* f495 = mwh_home_1366_MI; expected 7.1705012782038455
scalar f495 = f493/f494
display "mwh_home_1366_MI = " %20.6f f495
* f496 = s_13676_AR; expected 443839.0
quietly summarize value if role == "s_13676_AR"
scalar f496 = r(sum)
display "s_13676_AR = " %20.6f f496
* f497 = c_13676_AR; expected 36595.0
quietly summarize value if role == "c_13676_AR"
scalar f497 = r(sum)
display "c_13676_AR = " %20.6f f497
* f498 = mwh_home_13676_AR; expected 12.128405519879765
scalar f498 = f496/f497
display "mwh_home_13676_AR = " %20.6f f498
* f499 = s_13679_MA; expected 118579.0
quietly summarize value if role == "s_13679_MA"
scalar f499 = r(sum)
display "s_13679_MA = " %20.6f f499
* f500 = c_13679_MA; expected 12650.0
quietly summarize value if role == "c_13679_MA"
scalar f500 = r(sum)
display "c_13679_MA = " %20.6f f500
* f501 = mwh_home_13679_MA; expected 9.37383399209486
scalar f501 = f499/f500
display "mwh_home_13679_MA = " %20.6f f501
* f502 = s_13716_GA; expected 1488090.0
quietly summarize value if role == "s_13716_GA"
scalar f502 = r(sum)
display "s_13716_GA = " %20.6f f502
* f503 = c_13716_GA; expected 90932.0
quietly summarize value if role == "c_13716_GA"
scalar f503 = r(sum)
display "c_13716_GA = " %20.6f f503
* f504 = mwh_home_13716_GA; expected 16.364866053754454
scalar f504 = f502/f503
display "mwh_home_13716_GA = " %20.6f f504
* f505 = s_13718_AR; expected 384853.0
quietly summarize value if role == "s_13718_AR"
scalar f505 = r(sum)
display "s_13718_AR = " %20.6f f505
* f506 = c_13718_AR; expected 35721.0
quietly summarize value if role == "c_13718_AR"
scalar f506 = r(sum)
display "c_13718_AR = " %20.6f f506
* f507 = mwh_home_13718_AR; expected 10.773858514599254
scalar f507 = f505/f506
display "mwh_home_13718_AR = " %20.6f f507
* f508 = s_13725_NE; expected 119576.0
quietly summarize value if role == "s_13725_NE"
scalar f508 = r(sum)
display "s_13725_NE = " %20.6f f508
* f509 = c_13725_NE; expected 12062.0
quietly summarize value if role == "c_13725_NE"
scalar f509 = r(sum)
display "c_13725_NE = " %20.6f f509
* f510 = mwh_home_13725_NE; expected 9.91344718952081
scalar f510 = f508/f509
display "mwh_home_13725_NE = " %20.6f f510
* f511 = s_13734_OK; expected 518111.0
quietly summarize value if role == "s_13734_OK"
scalar f511 = r(sum)
display "s_13734_OK = " %20.6f f511
* f512 = c_13734_OK; expected 38163.0
quietly summarize value if role == "c_13734_OK"
scalar f512 = r(sum)
display "c_13734_OK = " %20.6f f512
* f513 = mwh_home_13734_OK; expected 13.576264968686948
scalar f513 = f511/f512
display "mwh_home_13734_OK = " %20.6f f513
* f514 = s_13735_MS; expected 502316.0
quietly summarize value if role == "s_13735_MS"
scalar f514 = r(sum)
display "s_13735_MS = " %20.6f f514
* f515 = c_13735_MS; expected 29392.0
quietly summarize value if role == "c_13735_MS"
scalar f515 = r(sum)
display "c_13735_MS = " %20.6f f515
* f516 = mwh_home_13735_MS; expected 17.090228633641807
scalar f516 = f514/f515
display "mwh_home_13735_MS = " %20.6f f516
* f517 = s_13756_IN; expected 3498927.0
quietly summarize value if role == "s_13756_IN"
scalar f517 = r(sum)
display "s_13756_IN = " %20.6f f517
* f518 = c_13756_IN; expected 433889.0
quietly summarize value if role == "c_13756_IN"
scalar f518 = r(sum)
display "c_13756_IN = " %20.6f f518
* f519 = mwh_home_13756_IN; expected 8.064106257591227
scalar f519 = f517/f518
display "mwh_home_13756_IN = " %20.6f f519
* f520 = s_13758_ID; expected 243348.0
quietly summarize value if role == "s_13758_ID"
scalar f520 = r(sum)
display "s_13758_ID = " %20.6f f520
* f521 = c_13758_ID; expected 18172.0
quietly summarize value if role == "c_13758_ID"
scalar f521 = r(sum)
display "c_13758_ID = " %20.6f f521
* f522 = mwh_home_13758_ID; expected 13.391371340523882
scalar f522 = f520/f521
display "mwh_home_13758_ID = " %20.6f f522
* f523 = s_13762_VA; expected 261472.0
quietly summarize value if role == "s_13762_VA"
scalar f523 = r(sum)
display "s_13762_VA = " %20.6f f523
* f524 = c_13762_VA; expected 18199.0
quietly summarize value if role == "c_13762_VA"
scalar f524 = r(sum)
display "c_13762_VA = " %20.6f f524
* f525 = mwh_home_13762_VA; expected 14.367382823232045
scalar f525 = f523/f524
display "mwh_home_13762_VA = " %20.6f f525
* f526 = s_13780_WI; expected 1939313.0
quietly summarize value if role == "s_13780_WI"
scalar f526 = r(sum)
display "s_13780_WI = " %20.6f f526
* f527 = c_13780_WI; expected 222746.0
quietly summarize value if role == "c_13780_WI"
scalar f527 = r(sum)
display "c_13780_WI = " %20.6f f527
* f528 = mwh_home_13780_WI; expected 8.706387544557478
scalar f528 = f526/f527
display "mwh_home_13780_WI = " %20.6f f528
* f529 = s_13781_MN; expected 9174510.0
quietly summarize value if role == "s_13781_MN"
scalar f529 = r(sum)
display "s_13781_MN = " %20.6f f529
* f530 = c_13781_MN; expected 1243236.0
quietly summarize value if role == "c_13781_MN"
scalar f530 = r(sum)
display "c_13781_MN = " %20.6f f530
* f531 = mwh_home_13781_MN; expected 7.37954016775576
scalar f531 = f529/f530
display "mwh_home_13781_MN = " %20.6f f531
* f532 = s_13781_ND; expected 768331.0
quietly summarize value if role == "s_13781_ND"
scalar f532 = r(sum)
display "s_13781_ND = " %20.6f f532
* f533 = c_13781_ND; expected 83434.0
quietly summarize value if role == "c_13781_ND"
scalar f533 = r(sum)
display "c_13781_ND = " %20.6f f533
* f534 = mwh_home_13781_ND; expected 9.208847711963948
scalar f534 = f532/f533
display "mwh_home_13781_ND = " %20.6f f534
* f535 = s_13781_SD; expected 870760.0
quietly summarize value if role == "s_13781_SD"
scalar f535 = r(sum)
display "s_13781_SD = " %20.6f f535
* f536 = c_13781_SD; expected 94137.0
quietly summarize value if role == "c_13781_SD"
scalar f536 = r(sum)
display "c_13781_SD = " %20.6f f536
* f537 = mwh_home_13781_SD; expected 9.249922984586295
scalar f537 = f535/f536
display "mwh_home_13781_SD = " %20.6f f537
* f538 = s_13783_LA; expected 197757.0
quietly summarize value if role == "s_13783_LA"
scalar f538 = r(sum)
display "s_13783_LA = " %20.6f f538
* f539 = c_13783_LA; expected 11593.0
quietly summarize value if role == "c_13783_LA"
scalar f539 = r(sum)
display "c_13783_LA = " %20.6f f539
* f540 = mwh_home_13783_LA; expected 17.058311049771415
scalar f540 = f538/f539
display "mwh_home_13783_LA = " %20.6f f540
* f541 = s_13799_KS; expected 133383.0
quietly summarize value if role == "s_13799_KS"
scalar f541 = r(sum)
display "s_13799_KS = " %20.6f f541
* f542 = c_13799_KS; expected 13245.0
quietly summarize value if role == "c_13799_KS"
scalar f542 = r(sum)
display "c_13799_KS = " %20.6f f542
* f543 = mwh_home_13799_KS; expected 10.07044167610419
scalar f543 = f541/f542
display "mwh_home_13799_KS = " %20.6f f543
* f544 = s_13809_SD; expected 583439.0
quietly summarize value if role == "s_13809_SD"
scalar f544 = r(sum)
display "s_13809_SD = " %20.6f f544
* f545 = c_13809_SD; expected 51787.0
quietly summarize value if role == "c_13809_SD"
scalar f545 = r(sum)
display "c_13809_SD = " %20.6f f545
* f546 = mwh_home_13809_SD; expected 11.266128565083902
scalar f546 = f544/f545
display "mwh_home_13809_SD = " %20.6f f546
* f547 = s_13815_WI; expected 89513.0
quietly summarize value if role == "s_13815_WI"
scalar f547 = r(sum)
display "s_13815_WI = " %20.6f f547
* f548 = c_13815_WI; expected 12999.0
quietly summarize value if role == "c_13815_WI"
scalar f548 = r(sum)
display "c_13815_WI = " %20.6f f548
* f549 = mwh_home_13815_WI; expected 6.8861450880836985
scalar f549 = f547/f548
display "mwh_home_13815_WI = " %20.6f f549
* f550 = s_13830_TX; expected 292898.0
quietly summarize value if role == "s_13830_TX"
scalar f550 = r(sum)
display "s_13830_TX = " %20.6f f550
* f551 = c_13830_TX; expected 18506.0
quietly summarize value if role == "c_13830_TX"
scalar f551 = r(sum)
display "c_13830_TX = " %20.6f f551
* f552 = mwh_home_13830_TX; expected 15.827191181238517
scalar f552 = f550/f551
display "mwh_home_13830_TX = " %20.6f f552
* f553 = s_13831_CT; expected 144016.0
quietly summarize value if role == "s_13831_CT"
scalar f553 = r(sum)
display "s_13831_CT = " %20.6f f553
* f554 = c_13831_CT; expected 18967.0
quietly summarize value if role == "c_13831_CT"
scalar f554 = r(sum)
display "c_13831_CT = " %20.6f f554
* f555 = mwh_home_13831_CT; expected 7.592977276322033
scalar f555 = f553/f554
display "mwh_home_13831_CT = " %20.6f f555
* f556 = s_13839_MA; expected 91259.0
quietly summarize value if role == "s_13839_MA"
scalar f556 = r(sum)
display "s_13839_MA = " %20.6f f556
* f557 = c_13839_MA; expected 13617.0
quietly summarize value if role == "c_13839_MA"
scalar f557 = r(sum)
display "c_13839_MA = " %20.6f f557
* f558 = mwh_home_13839_MA; expected 6.701843284130131
scalar f558 = f556/f557
display "mwh_home_13839_MA = " %20.6f f558
* f559 = s_13933_TN; expected 176108.0
quietly summarize value if role == "s_13933_TN"
scalar f559 = r(sum)
display "s_13933_TN = " %20.6f f559
* f560 = c_13933_TN; expected 15586.0
quietly summarize value if role == "c_13933_TN"
scalar f560 = r(sum)
display "c_13933_TN = " %20.6f f560
* f561 = mwh_home_13933_TN; expected 11.299114590016682
scalar f561 = f559/f560
display "mwh_home_13933_TN = " %20.6f f561
* f562 = s_13936_WI; expected 154418.0
quietly summarize value if role == "s_13936_WI"
scalar f562 = r(sum)
display "s_13936_WI = " %20.6f f562
* f563 = c_13936_WI; expected 17139.0
quietly summarize value if role == "c_13936_WI"
scalar f563 = r(sum)
display "c_13936_WI = " %20.6f f563
* f564 = mwh_home_13936_WI; expected 9.00974385903495
scalar f564 = f562/f563
display "mwh_home_13936_WI = " %20.6f f564
* f565 = s_13955_FL; expected 591115.0
quietly summarize value if role == "s_13955_FL"
scalar f565 = r(sum)
display "s_13955_FL = " %20.6f f565
* f566 = c_13955_FL; expected 48538.0
quietly summarize value if role == "c_13955_FL"
scalar f566 = r(sum)
display "c_13955_FL = " %20.6f f566
* f567 = mwh_home_13955_FL; expected 12.178396308047303
scalar f567 = f565/f566
display "mwh_home_13955_FL = " %20.6f f567
* f568 = s_13962_GA; expected 151072.0
quietly summarize value if role == "s_13962_GA"
scalar f568 = r(sum)
display "s_13962_GA = " %20.6f f568
* f569 = c_13962_GA; expected 10868.0
quietly summarize value if role == "c_13962_GA"
scalar f569 = r(sum)
display "c_13962_GA = " %20.6f f569
* f570 = mwh_home_13962_GA; expected 13.900625690099375
scalar f570 = f568/f569
display "mwh_home_13962_GA = " %20.6f f570
* f571 = s_13963_WI; expected 84904.0
quietly summarize value if role == "s_13963_WI"
scalar f571 = r(sum)
display "s_13963_WI = " %20.6f f571
* f572 = c_13963_WI; expected 10391.0
quietly summarize value if role == "c_13963_WI"
scalar f572 = r(sum)
display "c_13963_WI = " %20.6f f572
* f573 = mwh_home_13963_WI; expected 8.170917139832547
scalar f573 = f571/f572
display "mwh_home_13963_WI = " %20.6f f573
* f574 = s_13998_OH; expected 2615464.0
quietly summarize value if role == "s_13998_OH"
scalar f574 = r(sum)
display "s_13998_OH = " %20.6f f574
* f575 = c_13998_OH; expected 265391.0
quietly summarize value if role == "c_13998_OH"
scalar f575 = r(sum)
display "c_13998_OH = " %20.6f f575
* f576 = mwh_home_13998_OH; expected 9.855134499662762
scalar f576 = f574/f575
display "mwh_home_13998_OH = " %20.6f f576
* f577 = s_14006_OH; expected 6091278.0
quietly summarize value if role == "s_14006_OH"
scalar f577 = r(sum)
display "s_14006_OH = " %20.6f f577
* f578 = c_14006_OH; expected 537711.0
quietly summarize value if role == "c_14006_OH"
scalar f578 = r(sum)
display "c_14006_OH = " %20.6f f578
* f579 = mwh_home_14006_OH; expected 11.328163269860577
scalar f579 = f577/f578
display "mwh_home_14006_OH = " %20.6f f579
* f580 = s_14055_WA; expected 303077.0
quietly summarize value if role == "s_14055_WA"
scalar f580 = r(sum)
display "s_14055_WA = " %20.6f f580
* f581 = c_14055_WA; expected 18230.0
quietly summarize value if role == "c_14055_WA"
scalar f581 = r(sum)
display "c_14055_WA = " %20.6f f581
* f582 = mwh_home_14055_WA; expected 16.625178277564455
scalar f582 = f580/f581
display "mwh_home_14055_WA = " %20.6f f582
* f583 = s_14062_OK; expected 897521.0
quietly summarize value if role == "s_14062_OK"
scalar f583 = r(sum)
display "s_14062_OK = " %20.6f f583
* f584 = c_14062_OK; expected 59539.0
quietly summarize value if role == "c_14062_OK"
scalar f584 = r(sum)
display "c_14062_OK = " %20.6f f584
* f585 = mwh_home_14062_OK; expected 15.074505786123382
scalar f585 = f583/f584
display "mwh_home_14062_OK = " %20.6f f585
* f586 = s_14063_AR; expected 728931.0
quietly summarize value if role == "s_14063_AR"
scalar f586 = r(sum)
display "s_14063_AR = " %20.6f f586
* f587 = c_14063_AR; expected 58569.0
quietly summarize value if role == "c_14063_AR"
scalar f587 = r(sum)
display "c_14063_AR = " %20.6f f587
* f588 = mwh_home_14063_AR; expected 12.445679455001793
scalar f588 = f586/f587
display "mwh_home_14063_AR = " %20.6f f588
* f589 = s_14063_OK; expected 8993701.0
quietly summarize value if role == "s_14063_OK"
scalar f589 = r(sum)
display "s_14063_OK = " %20.6f f589
* f590 = c_14063_OK; expected 716295.0
quietly summarize value if role == "c_14063_OK"
scalar f590 = r(sum)
display "c_14063_OK = " %20.6f f590
* f591 = mwh_home_14063_OK; expected 12.555861760866682
scalar f591 = f589/f590
display "mwh_home_14063_OK = " %20.6f f591
* f592 = s_14109_OR; expected 312385.0
quietly summarize value if role == "s_14109_OR"
scalar f592 = r(sum)
display "s_14109_OR = " %20.6f f592
* f593 = c_14109_OR; expected 25995.0
quietly summarize value if role == "c_14109_OR"
scalar f593 = r(sum)
display "c_14109_OR = " %20.6f f593
* f594 = mwh_home_14109_OR; expected 12.01711867666859
scalar f594 = f592/f593
display "mwh_home_14109_OR = " %20.6f f594
* f595 = s_14127_NE; expected 4022579.0
quietly summarize value if role == "s_14127_NE"
scalar f595 = r(sum)
display "s_14127_NE = " %20.6f f595
* f596 = c_14127_NE; expected 368728.0
quietly summarize value if role == "c_14127_NE"
scalar f596 = r(sum)
display "c_14127_NE = " %20.6f f596
* f597 = mwh_home_14127_NE; expected 10.909339675858627
scalar f597 = f595/f596
display "mwh_home_14127_NE = " %20.6f f597
* f598 = s_14146_AL; expected 168193.0
quietly summarize value if role == "s_14146_AL"
scalar f598 = r(sum)
display "s_14146_AL = " %20.6f f598
* f599 = c_14146_AL; expected 13898.0
quietly summarize value if role == "c_14146_AL"
scalar f599 = r(sum)
display "c_14146_AL = " %20.6f f599
* f600 = mwh_home_14146_AL; expected 12.101957116131818
scalar f600 = f598/f599
display "mwh_home_14146_AL = " %20.6f f600
* f601 = s_14154_NY; expected 1612969.0
quietly summarize value if role == "s_14154_NY"
scalar f601 = r(sum)
display "s_14154_NY = " %20.6f f601
* f602 = c_14154_NY; expected 193698.0
quietly summarize value if role == "c_14154_NY"
scalar f602 = r(sum)
display "c_14154_NY = " %20.6f f602
* f603 = mwh_home_14154_NY; expected 8.327236213073961
scalar f603 = f601/f602
display "mwh_home_14154_NY = " %20.6f f603
* f604 = s_14164_SC; expected 267737.0
quietly summarize value if role == "s_14164_SC"
scalar f604 = r(sum)
display "s_14164_SC = " %20.6f f604
* f605 = c_14164_SC; expected 20682.0
quietly summarize value if role == "c_14164_SC"
scalar f605 = r(sum)
display "c_14164_SC = " %20.6f f605
* f606 = mwh_home_14164_SC; expected 12.945411468910164
scalar f606 = f604/f605
display "mwh_home_14164_SC = " %20.6f f606
* f607 = s_14170_WA; expected 158665.0
quietly summarize value if role == "s_14170_WA"
scalar f607 = r(sum)
display "s_14170_WA = " %20.6f f607
* f608 = c_14170_WA; expected 14034.0
quietly summarize value if role == "c_14170_WA"
scalar f608 = r(sum)
display "c_14170_WA = " %20.6f f608
* f609 = mwh_home_14170_WA; expected 11.305757446202081
scalar f609 = f607/f608
display "mwh_home_14170_WA = " %20.6f f609
* f610 = s_14175_SC; expected 239799.0
quietly summarize value if role == "s_14175_SC"
scalar f610 = r(sum)
display "s_14175_SC = " %20.6f f610
* f611 = c_14175_SC; expected 17670.0
quietly summarize value if role == "c_14175_SC"
scalar f611 = r(sum)
display "c_14175_SC = " %20.6f f611
* f612 = mwh_home_14175_SC; expected 13.570967741935483
scalar f612 = f610/f611
display "mwh_home_14175_SC = " %20.6f f612
* f613 = s_14192_MO; expected 259998.0
quietly summarize value if role == "s_14192_MO"
scalar f613 = r(sum)
display "s_14192_MO = " %20.6f f613
* f614 = c_14192_MO; expected 16710.0
quietly summarize value if role == "c_14192_MO"
scalar f614 = r(sum)
display "c_14192_MO = " %20.6f f614
* f615 = mwh_home_14192_MO; expected 15.559425493716338
scalar f615 = f613/f614
display "mwh_home_14192_MO = " %20.6f f615
* f616 = s_14224_NM; expected 111000.0
quietly summarize value if role == "s_14224_NM"
scalar f616 = r(sum)
display "s_14224_NM = " %20.6f f616
* f617 = c_14224_NM; expected 16517.0
quietly summarize value if role == "c_14224_NM"
scalar f617 = r(sum)
display "c_14224_NM = " %20.6f f617
* f618 = mwh_home_14224_NM; expected 6.720348731609857
scalar f618 = f616/f617
display "mwh_home_14224_NM = " %20.6f f618
* f619 = s_14232_MN; expected 544925.0
quietly summarize value if role == "s_14232_MN"
scalar f619 = r(sum)
display "s_14232_MN = " %20.6f f619
* f620 = c_14232_MN; expected 50219.0
quietly summarize value if role == "c_14232_MN"
scalar f620 = r(sum)
display "c_14232_MN = " %20.6f f620
* f621 = mwh_home_14232_MN; expected 10.850972739401422
scalar f621 = f619/f620
display "mwh_home_14232_MN = " %20.6f f621
* f622 = s_14232_ND; expected 591115.0
quietly summarize value if role == "s_14232_ND"
scalar f622 = r(sum)
display "s_14232_ND = " %20.6f f622
* f623 = c_14232_ND; expected 45437.0
quietly summarize value if role == "c_14232_ND"
scalar f623 = r(sum)
display "c_14232_ND = " %20.6f f623
* f624 = mwh_home_14232_ND; expected 13.009551686951163
scalar f624 = f622/f623
display "mwh_home_14232_ND = " %20.6f f624
* f625 = s_14245_NV; expected 217519.0
quietly summarize value if role == "s_14245_NV"
scalar f625 = r(sum)
display "s_14245_NV = " %20.6f f625
* f626 = c_14245_NV; expected 15852.0
quietly summarize value if role == "c_14245_NV"
scalar f626 = r(sum)
display "c_14245_NV = " %20.6f f626
* f627 = mwh_home_14245_NV; expected 13.72186474892758
scalar f627 = f625/f626
display "mwh_home_14245_NV = " %20.6f f627
* f628 = s_14246_MN; expected 90424.0
quietly summarize value if role == "s_14246_MN"
scalar f628 = r(sum)
display "s_14246_MN = " %20.6f f628
* f629 = c_14246_MN; expected 11597.0
quietly summarize value if role == "c_14246_MN"
scalar f629 = r(sum)
display "c_14246_MN = " %20.6f f629
* f630 = mwh_home_14246_MN; expected 7.797188928171079
scalar f630 = f628/f629
display "mwh_home_14246_MN = " %20.6f f630
* f631 = s_14251_KY; expected 897041.0
quietly summarize value if role == "s_14251_KY"
scalar f631 = r(sum)
display "s_14251_KY = " %20.6f f631
* f632 = c_14251_KY; expected 65069.0
quietly summarize value if role == "c_14251_KY"
scalar f632 = r(sum)
display "c_14251_KY = " %20.6f f632
* f633 = mwh_home_14251_KY; expected 13.785996403817487
scalar f633 = f631/f632
display "mwh_home_14251_KY = " %20.6f f633
* f634 = s_14268_KY; expected 223953.0
quietly summarize value if role == "s_14268_KY"
scalar f634 = r(sum)
display "s_14268_KY = " %20.6f f634
* f635 = c_14268_KY; expected 23316.0
quietly summarize value if role == "c_14268_KY"
scalar f635 = r(sum)
display "c_14268_KY = " %20.6f f635
* f636 = mwh_home_14268_KY; expected 9.605120946989192
scalar f636 = f634/f635
display "mwh_home_14268_KY = " %20.6f f636
* f637 = s_14285_MO; expected 542677.0
quietly summarize value if role == "s_14285_MO"
scalar f637 = r(sum)
display "s_14285_MO = " %20.6f f637
* f638 = c_14285_MO; expected 33262.0
quietly summarize value if role == "c_14285_MO"
scalar f638 = r(sum)
display "c_14285_MO = " %20.6f f638
* f639 = mwh_home_14285_MO; expected 16.31522458060249
scalar f639 = f637/f638
display "mwh_home_14285_MO = " %20.6f f639
* f640 = s_14288_MO; expected 441009.0
quietly summarize value if role == "s_14288_MO"
scalar f640 = r(sum)
display "s_14288_MO = " %20.6f f640
* f641 = c_14288_MO; expected 31915.0
quietly summarize value if role == "c_14288_MO"
scalar f641 = r(sum)
display "c_14288_MO = " %20.6f f641
* f642 = mwh_home_14288_MO; expected 13.818235939213537
scalar f642 = f640/f641
display "mwh_home_14288_MO = " %20.6f f642
* f643 = s_14289_AR; expected 908365.0
quietly summarize value if role == "s_14289_AR"
scalar f643 = r(sum)
display "s_14289_AR = " %20.6f f643
* f644 = c_14289_AR; expected 74247.0
quietly summarize value if role == "c_14289_AR"
scalar f644 = r(sum)
display "c_14289_AR = " %20.6f f644
* f645 = mwh_home_14289_AR; expected 12.234366371705255
scalar f645 = f643/f644
display "mwh_home_14289_AR = " %20.6f f645
* f646 = s_14289_OK; expected 142873.0
quietly summarize value if role == "s_14289_OK"
scalar f646 = r(sum)
display "s_14289_OK = " %20.6f f646
* f647 = c_14289_OK; expected 11873.0
quietly summarize value if role == "c_14289_OK"
scalar f647 = r(sum)
display "c_14289_OK = " %20.6f f647
* f648 = mwh_home_14289_OK; expected 12.033437210477555
scalar f648 = f646/f647
display "mwh_home_14289_OK = " %20.6f f648
* f649 = s_14324_WA; expected 193712.0
quietly summarize value if role == "s_14324_WA"
scalar f649 = r(sum)
display "s_14324_WA = " %20.6f f649
* f650 = c_14324_WA; expected 16586.0
quietly summarize value if role == "c_14324_WA"
scalar f650 = r(sum)
display "c_14324_WA = " %20.6f f650
* f651 = mwh_home_14324_WA; expected 11.679247558181599
scalar f651 = f649/f650
display "mwh_home_14324_WA = " %20.6f f651
* f652 = s_14328_CA; expected 9672473.0
quietly summarize value if role == "s_14328_CA"
scalar f652 = r(sum)
display "s_14328_CA = " %20.6f f652
* f653 = c_14328_CA; expected 1738444.0
quietly summarize value if role == "c_14328_CA"
scalar f653 = r(sum)
display "c_14328_CA = " %20.6f f653
* f654 = mwh_home_14328_CA; expected 5.5638680337129065
scalar f654 = f652/f653
display "mwh_home_14328_CA = " %20.6f f654
* f655 = s_14354_CA; expected 361483.0
quietly summarize value if role == "s_14354_CA"
scalar f655 = r(sum)
display "s_14354_CA = " %20.6f f655
* f656 = c_14354_CA; expected 36339.0
quietly summarize value if role == "c_14354_CA"
scalar f656 = r(sum)
display "c_14354_CA = " %20.6f f656
* f657 = mwh_home_14354_CA; expected 9.947521946118496
scalar f657 = f655/f656
display "mwh_home_14354_CA = " %20.6f f657
* f658 = s_14354_ID; expected 806900.0
quietly summarize value if role == "s_14354_ID"
scalar f658 = r(sum)
display "s_14354_ID = " %20.6f f658
* f659 = c_14354_ID; expected 75599.0
quietly summarize value if role == "c_14354_ID"
scalar f659 = r(sum)
display "c_14354_ID = " %20.6f f659
* f660 = mwh_home_14354_ID; expected 10.6734216061059
scalar f660 = f658/f659
display "mwh_home_14354_ID = " %20.6f f660
* f661 = s_14354_OR; expected 5814535.0
quietly summarize value if role == "s_14354_OR"
scalar f661 = r(sum)
display "s_14354_OR = " %20.6f f661
* f662 = c_14354_OR; expected 552756.0
quietly summarize value if role == "c_14354_OR"
scalar f662 = r(sum)
display "c_14354_OR = " %20.6f f662
* f663 = mwh_home_14354_OR; expected 10.519171207549082
scalar f663 = f661/f662
display "mwh_home_14354_OR = " %20.6f f663
* f664 = s_14354_UT; expected 8669972.0
quietly summarize value if role == "s_14354_UT"
scalar f664 = r(sum)
display "s_14354_UT = " %20.6f f664
* f665 = c_14354_UT; expected 969037.0
quietly summarize value if role == "c_14354_UT"
scalar f665 = r(sum)
display "c_14354_UT = " %20.6f f665
* f666 = mwh_home_14354_UT; expected 8.946997895849178
scalar f666 = f664/f665
display "mwh_home_14354_UT = " %20.6f f666
* f667 = s_14354_WA; expected 1606388.0
quietly summarize value if role == "s_14354_WA"
scalar f667 = r(sum)
display "s_14354_WA = " %20.6f f667
* f668 = c_14354_WA; expected 114998.0
quietly summarize value if role == "c_14354_WA"
scalar f668 = r(sum)
display "c_14354_WA = " %20.6f f668
* f669 = mwh_home_14354_WA; expected 13.96883424059549
scalar f669 = f667/f668
display "mwh_home_14354_WA = " %20.6f f669
* f670 = s_14354_WY; expected 1010338.0
quietly summarize value if role == "s_14354_WY"
scalar f670 = r(sum)
display "s_14354_WY = " %20.6f f670
* f671 = c_14354_WY; expected 118517.0
quietly summarize value if role == "c_14354_WY"
scalar f671 = r(sum)
display "c_14354_WY = " %20.6f f671
* f672 = mwh_home_14354_WY; expected 8.524836099462524
scalar f672 = f670/f671
display "mwh_home_14354_WY = " %20.6f f672
* f673 = s_14371_KY; expected 206238.0
quietly summarize value if role == "s_14371_KY"
scalar f673 = r(sum)
display "s_14371_KY = " %20.6f f673
* f674 = c_14371_KY; expected 18967.0
quietly summarize value if role == "c_14371_KY"
scalar f674 = r(sum)
display "c_14371_KY = " %20.6f f674
* f675 = mwh_home_14371_KY; expected 10.873517161385564
scalar f675 = f673/f674
display "mwh_home_14371_KY = " %20.6f f675
* f676 = s_14381_OH; expected 89179.0
quietly summarize value if role == "s_14381_OH"
scalar f676 = r(sum)
display "s_14381_OH = " %20.6f f676
* f677 = c_14381_OH; expected 10851.0
quietly summarize value if role == "c_14381_OH"
scalar f677 = r(sum)
display "c_14381_OH = " %20.6f f677
* f678 = mwh_home_14381_OH; expected 8.218505206893374
scalar f678 = f676/f677
display "mwh_home_14381_OH = " %20.6f f678
* f679 = s_14398_SC; expected 1014528.0
quietly summarize value if role == "s_14398_SC"
scalar f679 = r(sum)
display "s_14398_SC = " %20.6f f679
* f680 = c_14398_SC; expected 69848.0
quietly summarize value if role == "c_14398_SC"
scalar f680 = r(sum)
display "c_14398_SC = " %20.6f f680
* f681 = mwh_home_14398_SC; expected 14.524796701408773
scalar f681 = f679/f680
display "mwh_home_14398_SC = " %20.6f f681
* f682 = s_14401_CA; expected 158972.0
quietly summarize value if role == "s_14401_CA"
scalar f682 = r(sum)
display "s_14401_CA = " %20.6f f682
* f683 = c_14401_CA; expected 25672.0
quietly summarize value if role == "c_14401_CA"
scalar f683 = r(sum)
display "c_14401_CA = " %20.6f f683
* f684 = mwh_home_14401_CA; expected 6.192427547522593
scalar f684 = f682/f683
display "mwh_home_14401_CA = " %20.6f f684
* f685 = s_14446_AR; expected 209734.0
quietly summarize value if role == "s_14446_AR"
scalar f685 = r(sum)
display "s_14446_AR = " %20.6f f685
* f686 = c_14446_AR; expected 12647.0
quietly summarize value if role == "c_14446_AR"
scalar f686 = r(sum)
display "c_14446_AR = " %20.6f f686
* f687 = mwh_home_14446_AR; expected 16.58369573811971
scalar f687 = f685/f686
display "mwh_home_14446_AR = " %20.6f f687
* f688 = s_14455_TN; expected 223354.0
quietly summarize value if role == "s_14455_TN"
scalar f688 = r(sum)
display "s_14455_TN = " %20.6f f688
* f689 = c_14455_TN; expected 16316.0
quietly summarize value if role == "c_14455_TN"
scalar f689 = r(sum)
display "c_14455_TN = " %20.6f f689
* f690 = mwh_home_14455_TN; expected 13.689262074037755
scalar f690 = f688/f689
display "mwh_home_14455_TN = " %20.6f f690
* f691 = s_14468_MN; expected 239750.0
quietly summarize value if role == "s_14468_MN"
scalar f691 = r(sum)
display "s_14468_MN = " %20.6f f691
* f692 = c_14468_MN; expected 21741.0
quietly summarize value if role == "c_14468_MN"
scalar f692 = r(sum)
display "c_14468_MN = " %20.6f f692
* f693 = mwh_home_14468_MN; expected 11.027551630559772
scalar f693 = f691/f692
display "mwh_home_14468_MN = " %20.6f f693
* f694 = s_14534_CA; expected 323772.0
quietly summarize value if role == "s_14534_CA"
scalar f694 = r(sum)
display "s_14534_CA = " %20.6f f694
* f695 = c_14534_CA; expected 58602.0
quietly summarize value if role == "c_14534_CA"
scalar f695 = r(sum)
display "c_14534_CA = " %20.6f f695
* f696 = mwh_home_14534_CA; expected 5.524930889730726
scalar f696 = f694/f695
display "mwh_home_14534_CA = " %20.6f f696
* f697 = s_14563_MS; expected 756278.0
quietly summarize value if role == "s_14563_MS"
scalar f697 = r(sum)
display "s_14563_MS = " %20.6f f697
* f698 = c_14563_MS; expected 52557.0
quietly summarize value if role == "c_14563_MS"
scalar f698 = r(sum)
display "c_14563_MS = " %20.6f f698
* f699 = mwh_home_14563_MS; expected 14.389672165458455
scalar f699 = f697/f698
display "mwh_home_14563_MS = " %20.6f f699
* f700 = s_1458_LA; expected 621511.0
quietly summarize value if role == "s_1458_LA"
scalar f700 = r(sum)
display "s_1458_LA = " %20.6f f700
* f701 = c_1458_LA; expected 40452.0
quietly summarize value if role == "c_1458_LA"
scalar f701 = r(sum)
display "c_1458_LA = " %20.6f f701
* f702 = mwh_home_1458_LA; expected 15.36415999208939
scalar f702 = f700/f701
display "mwh_home_1458_LA = " %20.6f f702
* f703 = s_14602_AL; expected 206151.0
quietly summarize value if role == "s_14602_AL"
scalar f703 = r(sum)
display "s_14602_AL = " %20.6f f703
* f704 = c_14602_AL; expected 15013.0
quietly summarize value if role == "c_14602_AL"
scalar f704 = r(sum)
display "c_14602_AL = " %20.6f f704
* f705 = mwh_home_14602_AL; expected 13.731499367215081
scalar f705 = f703/f704
display "mwh_home_14602_AL = " %20.6f f705
* f706 = s_14605_MA; expected 195021.0
quietly summarize value if role == "s_14605_MA"
scalar f706 = r(sum)
display "s_14605_MA = " %20.6f f706
* f707 = c_14605_MA; expected 22697.0
quietly summarize value if role == "c_14605_MA"
scalar f707 = r(sum)
display "c_14605_MA = " %20.6f f707
* f708 = mwh_home_14605_MA; expected 8.59236903555536
scalar f708 = f706/f707
display "mwh_home_14605_MA = " %20.6f f708
* f709 = s_14606_FL; expected 876194.0
quietly summarize value if role == "s_14606_FL"
scalar f709 = r(sum)
display "s_14606_FL = " %20.6f f709
* f710 = c_14606_FL; expected 62018.0
quietly summarize value if role == "c_14606_FL"
scalar f710 = r(sum)
display "c_14606_FL = " %20.6f f710
* f711 = mwh_home_14606_FL; expected 14.128059595601277
scalar f711 = f709/f710
display "mwh_home_14606_FL = " %20.6f f711
* f712 = s_14610_FL; expected 2974559.0
quietly summarize value if role == "s_14610_FL"
scalar f712 = r(sum)
display "s_14610_FL = " %20.6f f712
* f713 = c_14610_FL; expected 254552.0
quietly summarize value if role == "c_14610_FL"
scalar f713 = r(sum)
display "c_14610_FL = " %20.6f f713
* f714 = mwh_home_14610_FL; expected 11.68546701656243
scalar f714 = f712/f713
display "mwh_home_14610_FL = " %20.6f f714
* f715 = s_14624_WA; expected 851337.0
quietly summarize value if role == "s_14624_WA"
scalar f715 = r(sum)
display "s_14624_WA = " %20.6f f715
* f716 = c_14624_WA; expected 43160.0
quietly summarize value if role == "c_14624_WA"
scalar f716 = r(sum)
display "c_14624_WA = " %20.6f f716
* f717 = mwh_home_14624_WA; expected 19.725139017608896
scalar f717 = f715/f716
display "mwh_home_14624_WA = " %20.6f f717
* f718 = s_14626_TX; expected 6067482.0
quietly summarize value if role == "s_14626_TX"
scalar f718 = r(sum)
display "s_14626_TX = " %20.6f f718
* f719 = c_14626_TX; expected 420753.0
quietly summarize value if role == "c_14626_TX"
scalar f719 = r(sum)
display "c_14626_TX = " %20.6f f719
* f720 = mwh_home_14626_TX; expected 14.420531760914361
scalar f720 = f718/f719
display "mwh_home_14626_TX = " %20.6f f720
* f721 = s_14649_GA; expected 230013.0
quietly summarize value if role == "s_14649_GA"
scalar f721 = r(sum)
display "s_14649_GA = " %20.6f f721
* f722 = c_14649_GA; expected 16417.0
quietly summarize value if role == "c_14649_GA"
scalar f722 = r(sum)
display "c_14649_GA = " %20.6f f722
* f723 = mwh_home_14649_GA; expected 14.010659682036913
scalar f723 = f721/f722
display "mwh_home_14649_GA = " %20.6f f723
* f724 = s_14668_WA; expected 522806.0
quietly summarize value if role == "s_14668_WA"
scalar f724 = r(sum)
display "s_14668_WA = " %20.6f f724
* f725 = c_14668_WA; expected 35595.0
quietly summarize value if role == "c_14668_WA"
scalar f725 = r(sum)
display "c_14668_WA = " %20.6f f725
* f726 = mwh_home_14668_WA; expected 14.687624666385728
scalar f726 = f724/f725
display "mwh_home_14668_WA = " %20.6f f726
* f727 = s_14715_PA; expected 8834260.0
quietly summarize value if role == "s_14715_PA"
scalar f727 = r(sum)
display "s_14715_PA = " %20.6f f727
* f728 = c_14715_PA; expected 836316.0
quietly summarize value if role == "c_14715_PA"
scalar f728 = r(sum)
display "c_14715_PA = " %20.6f f728
* f729 = mwh_home_14715_PA; expected 10.563303822956874
scalar f729 = f727/f728
display "mwh_home_14715_PA = " %20.6f f729
* f730 = s_14717_NC; expected 274398.0
quietly summarize value if role == "s_14717_NC"
scalar f730 = r(sum)
display "s_14717_NC = " %20.6f f730
* f731 = c_14717_NC; expected 19435.0
quietly summarize value if role == "c_14717_NC"
scalar f731 = r(sum)
display "c_14717_NC = " %20.6f f731
* f732 = mwh_home_14717_NC; expected 14.118754823771546
scalar f732 = f730/f731
display "mwh_home_14717_NC = " %20.6f f732
* f733 = s_14724_KY; expected 607317.0
quietly summarize value if role == "s_14724_KY"
scalar f733 = r(sum)
display "s_14724_KY = " %20.6f f733
* f734 = c_14724_KY; expected 40704.0
quietly summarize value if role == "c_14724_KY"
scalar f734 = r(sum)
display "c_14724_KY = " %20.6f f734
* f735 = mwh_home_14724_KY; expected 14.920327240566039
scalar f735 = f733/f734
display "mwh_home_14724_KY = " %20.6f f735
* f736 = s_14775_OK; expected 246100.0
quietly summarize value if role == "s_14775_OK"
scalar f736 = r(sum)
display "s_14775_OK = " %20.6f f736
* f737 = c_14775_OK; expected 14774.0
quietly summarize value if role == "c_14775_OK"
scalar f737 = r(sum)
display "c_14775_OK = " %20.6f f737
* f738 = mwh_home_14775_OK; expected 16.657641803167728
scalar f738 = f736/f737
display "mwh_home_14775_OK = " %20.6f f738
* f739 = s_14864_AR; expected 217442.0
quietly summarize value if role == "s_14864_AR"
scalar f739 = r(sum)
display "s_14864_AR = " %20.6f f739
* f740 = c_14864_AR; expected 18878.0
quietly summarize value if role == "c_14864_AR"
scalar f740 = r(sum)
display "c_14864_AR = " %20.6f f740
* f741 = mwh_home_14864_AR; expected 11.518275241021295
scalar f741 = f739/f740
display "mwh_home_14864_AR = " %20.6f f741
* f742 = s_14940_PA; expected 11105844.0
quietly summarize value if role == "s_14940_PA"
scalar f742 = r(sum)
display "s_14940_PA = " %20.6f f742
* f743 = c_14940_PA; expected 1225334.0
quietly summarize value if role == "c_14940_PA"
scalar f743 = r(sum)
display "c_14940_PA = " %20.6f f743
* f744 = mwh_home_14940_PA; expected 9.063523904502773
scalar f744 = f742/f743
display "mwh_home_14940_PA = " %20.6f f744
* f745 = s_15016_TN; expected 248847.0
quietly summarize value if role == "s_15016_TN"
scalar f745 = r(sum)
display "s_15016_TN = " %20.6f f745
* f746 = c_15016_TN; expected 16595.0
quietly summarize value if role == "c_15016_TN"
scalar f746 = r(sum)
display "c_15016_TN = " %20.6f f746
* f747 = mwh_home_15016_TN; expected 14.9952997890931
scalar f747 = f745/f746
display "mwh_home_15016_TN = " %20.6f f747
* f748 = s_15023_NC; expected 437233.0
quietly summarize value if role == "s_15023_NC"
scalar f748 = r(sum)
display "s_15023_NC = " %20.6f f748
* f749 = c_15023_NC; expected 30640.0
quietly summarize value if role == "c_15023_NC"
scalar f749 = r(sum)
display "c_15023_NC = " %20.6f f749
* f750 = mwh_home_15023_NC; expected 14.270006527415143
scalar f750 = f748/f749
display "mwh_home_15023_NC = " %20.6f f750
* f751 = s_15054_OH; expected 265184.0
quietly summarize value if role == "s_15054_OH"
scalar f751 = r(sum)
display "s_15054_OH = " %20.6f f751
* f752 = c_15054_OH; expected 16384.0
quietly summarize value if role == "c_15054_OH"
scalar f752 = r(sum)
display "c_15054_OH = " %20.6f f752
* f753 = mwh_home_15054_OH; expected 16.185546875
scalar f753 = f751/f752
display "mwh_home_15054_OH = " %20.6f f753
* f754 = s_15138_MO; expected 380905.0
quietly summarize value if role == "s_15138_MO"
scalar f754 = r(sum)
display "s_15138_MO = " %20.6f f754
* f755 = c_15138_MO; expected 23816.0
quietly summarize value if role == "c_15138_MO"
scalar f755 = r(sum)
display "c_15138_MO = " %20.6f f755
* f756 = mwh_home_15138_MO; expected 15.993659724554922
scalar f756 = f754/f755
display "mwh_home_15138_MO = " %20.6f f756
* f757 = s_15141_TN; expected 168715.0
quietly summarize value if role == "s_15141_TN"
scalar f757 = r(sum)
display "s_15141_TN = " %20.6f f757
* f758 = c_15141_TN; expected 14323.0
quietly summarize value if role == "c_15141_TN"
scalar f758 = r(sum)
display "c_15141_TN = " %20.6f f758
* f759 = mwh_home_15141_TN; expected 11.77930601131048
scalar f759 = f757/f758
display "mwh_home_15141_TN = " %20.6f f759
* f760 = s_15202_OK; expected 147765.0
quietly summarize value if role == "s_15202_OK"
scalar f760 = r(sum)
display "s_15202_OK = " %20.6f f760
* f761 = c_15202_OK; expected 13907.0
quietly summarize value if role == "c_15202_OK"
scalar f761 = r(sum)
display "c_15202_OK = " %20.6f f761
* f762 = mwh_home_15202_OK; expected 10.625224706982095
scalar f762 = f760/f761
display "mwh_home_15202_OK = " %20.6f f762
* f763 = s_15211_MS; expected 243980.0
quietly summarize value if role == "s_15211_MS"
scalar f763 = r(sum)
display "s_15211_MS = " %20.6f f763
* f764 = c_15211_MS; expected 16453.0
quietly summarize value if role == "c_15211_MS"
scalar f764 = r(sum)
display "c_15211_MS = " %20.6f f764
* f765 = mwh_home_15211_MS; expected 14.82890658238619
scalar f765 = f763/f764
display "mwh_home_15211_MS = " %20.6f f765
* f766 = s_15248_OR; expected 7596298.0
quietly summarize value if role == "s_15248_OR"
scalar f766 = r(sum)
display "s_15248_OR = " %20.6f f766
* f767 = c_15248_OR; expected 840457.0
quietly summarize value if role == "c_15248_OR"
scalar f767 = r(sum)
display "c_15248_OR = " %20.6f f767
* f768 = mwh_home_15248_OR; expected 9.03829464208163
scalar f768 = f766/f767
display "mwh_home_15248_OR = " %20.6f f768
* f769 = s_15257_CO; expected 534497.0
quietly summarize value if role == "s_15257_CO"
scalar f769 = r(sum)
display "s_15257_CO = " %20.6f f769
* f770 = c_15257_CO; expected 50933.0
quietly summarize value if role == "c_15257_CO"
scalar f770 = r(sum)
display "c_15257_CO = " %20.6f f770
* f771 = mwh_home_15257_CO; expected 10.494119725914437
scalar f771 = f769/f770
display "mwh_home_15257_CO = " %20.6f f771
* f772 = s_15263_MD; expected 3377875.0
quietly summarize value if role == "s_15263_MD"
scalar f772 = r(sum)
display "s_15263_MD = " %20.6f f772
* f773 = c_15263_MD; expected 252583.0
quietly summarize value if role == "c_15263_MD"
scalar f773 = r(sum)
display "c_15263_MD = " %20.6f f773
* f774 = mwh_home_15263_MD; expected 13.373326787630205
scalar f774 = f772/f773
display "mwh_home_15263_MD = " %20.6f f774
* f775 = s_15263_WV; expected 2081754.0
quietly summarize value if role == "s_15263_WV"
scalar f775 = r(sum)
display "s_15263_WV = " %20.6f f775
* f776 = c_15263_WV; expected 138070.0
quietly summarize value if role == "c_15263_WV"
scalar f776 = r(sum)
display "c_15263_WV = " %20.6f f776
* f777 = mwh_home_15263_WV; expected 15.077525892663141
scalar f777 = f775/f776
display "mwh_home_15263_WV = " %20.6f f777
* f778 = s_15270_DC; expected 2073701.0
quietly summarize value if role == "s_15270_DC"
scalar f778 = r(sum)
display "s_15270_DC = " %20.6f f778
* f779 = c_15270_DC; expected 291516.0
quietly summarize value if role == "c_15270_DC"
scalar f779 = r(sum)
display "c_15270_DC = " %20.6f f779
* f780 = mwh_home_15270_DC; expected 7.113506634284224
scalar f780 = f778/f779
display "mwh_home_15270_DC = " %20.6f f780
* f781 = s_15270_MD; expected 5322637.0
quietly summarize value if role == "s_15270_MD"
scalar f781 = r(sum)
display "s_15270_MD = " %20.6f f781
* f782 = c_15270_MD; expected 531090.0
quietly summarize value if role == "c_15270_MD"
scalar f782 = r(sum)
display "c_15270_MD = " %20.6f f782
* f783 = mwh_home_15270_MD; expected 10.022099832420118
scalar f783 = f781/f782
display "mwh_home_15270_MD = " %20.6f f783
* f784 = s_15293_TN; expected 274629.0
quietly summarize value if role == "s_15293_TN"
scalar f784 = r(sum)
display "s_15293_TN = " %20.6f f784
* f785 = c_15293_TN; expected 21217.0
quietly summarize value if role == "c_15293_TN"
scalar f785 = r(sum)
display "c_15293_TN = " %20.6f f785
* f786 = mwh_home_15293_TN; expected 12.943818635999435
scalar f786 = f784/f785
display "mwh_home_15293_TN = " %20.6f f786
* f787 = s_1529_MN; expected 290624.0
quietly summarize value if role == "s_1529_MN"
scalar f787 = r(sum)
display "s_1529_MN = " %20.6f f787
* f788 = c_1529_MN; expected 20929.0
quietly summarize value if role == "c_1529_MN"
scalar f788 = r(sum)
display "c_1529_MN = " %20.6f f788
* f789 = mwh_home_1529_MN; expected 13.886186630990492
scalar f789 = f787/f788
display "mwh_home_1529_MN = " %20.6f f789
* f790 = s_15334_MS; expected 157176.0
quietly summarize value if role == "s_15334_MS"
scalar f790 = r(sum)
display "s_15334_MS = " %20.6f f790
* f791 = c_15334_MS; expected 10994.0
quietly summarize value if role == "c_15334_MS"
scalar f791 = r(sum)
display "c_15334_MS = " %20.6f f791
* f792 = mwh_home_15334_MS; expected 14.296525377478625
scalar f792 = f790/f791
display "mwh_home_15334_MS = " %20.6f f792
* f793 = s_15340_MI; expected 174763.0
quietly summarize value if role == "s_15340_MI"
scalar f793 = r(sum)
display "s_15340_MI = " %20.6f f793
* f794 = c_15340_MI; expected 32519.0
quietly summarize value if role == "c_15340_MI"
scalar f794 = r(sum)
display "c_15340_MI = " %20.6f f794
* f795 = mwh_home_15340_MI; expected 5.3741812478858515
scalar f795 = f793/f794
display "mwh_home_15340_MI = " %20.6f f795
* f796 = s_15344_WI; expected 196923.0
quietly summarize value if role == "s_15344_WI"
scalar f796 = r(sum)
display "s_15344_WI = " %20.6f f796
* f797 = c_15344_WI; expected 20584.0
quietly summarize value if role == "c_15344_WI"
scalar f797 = r(sum)
display "c_15344_WI = " %20.6f f797
* f798 = mwh_home_15344_WI; expected 9.566799455888068
scalar f798 = f796/f797
display "mwh_home_15344_WI = " %20.6f f798
* f799 = s_15410_VA; expected 182564.0
quietly summarize value if role == "s_15410_VA"
scalar f799 = r(sum)
display "s_15410_VA = " %20.6f f799
* f800 = c_15410_VA; expected 10917.0
quietly summarize value if role == "c_15410_VA"
scalar f800 = r(sum)
display "c_15410_VA = " %20.6f f800
* f801 = mwh_home_15410_VA; expected 16.722909224145827
scalar f801 = f799/f800
display "mwh_home_15410_VA = " %20.6f f801
* f802 = s_15419_WA; expected 463909.0
quietly summarize value if role == "s_15419_WA"
scalar f802 = r(sum)
display "s_15419_WA = " %20.6f f802
* f803 = c_15419_WA; expected 34378.0
quietly summarize value if role == "c_15419_WA"
scalar f803 = r(sum)
display "c_15419_WA = " %20.6f f803
* f804 = mwh_home_15419_WA; expected 13.49435685612892
scalar f804 = f802/f803
display "mwh_home_15419_WA = " %20.6f f804
* f805 = s_15444_UT; expected 267492.0
quietly summarize value if role == "s_15444_UT"
scalar f805 = r(sum)
display "s_15444_UT = " %20.6f f805
* f806 = c_15444_UT; expected 36032.0
quietly summarize value if role == "c_15444_UT"
scalar f806 = r(sum)
display "c_15444_UT = " %20.6f f806
* f807 = mwh_home_15444_UT; expected 7.423734458259325
scalar f807 = f805/f806
display "mwh_home_15444_UT = " %20.6f f807
* f808 = s_15466_CO; expected 9674324.0
quietly summarize value if role == "s_15466_CO"
scalar f808 = r(sum)
display "s_15466_CO = " %20.6f f808
* f809 = c_15466_CO; expected 1379910.0
quietly summarize value if role == "c_15466_CO"
scalar f809 = r(sum)
display "c_15466_CO = " %20.6f f809
* f810 = mwh_home_15466_CO; expected 7.010836938640926
scalar f810 = f808/f809
display "mwh_home_15466_CO = " %20.6f f810
* f811 = s_15470_IN; expected 9625405.0
quietly summarize value if role == "s_15470_IN"
scalar f811 = r(sum)
display "s_15470_IN = " %20.6f f811
* f812 = c_15470_IN; expected 808572.0
quietly summarize value if role == "c_15470_IN"
scalar f812 = r(sum)
display "c_15470_IN = " %20.6f f812
* f813 = mwh_home_15470_IN; expected 11.904202717877938
scalar f813 = f811/f812
display "mwh_home_15470_IN = " %20.6f f813
* f814 = s_15472_NH; expected 1959775.0
quietly summarize value if role == "s_15472_NH"
scalar f814 = r(sum)
display "s_15472_NH = " %20.6f f814
* f815 = c_15472_NH; expected 263458.0
quietly summarize value if role == "c_15472_NH"
scalar f815 = r(sum)
display "c_15472_NH = " %20.6f f815
* f816 = mwh_home_15472_NH; expected 7.43866194991232
scalar f816 = f814/f815
display "mwh_home_15472_NH = " %20.6f f816
* f817 = s_15473_NM; expected 3311808.0
quietly summarize value if role == "s_15473_NM"
scalar f817 = r(sum)
display "s_15473_NM = " %20.6f f817
* f818 = c_15473_NM; expected 496914.0
quietly summarize value if role == "c_15473_NM"
scalar f818 = r(sum)
display "c_15473_NM = " %20.6f f818
* f819 = mwh_home_15473_NM; expected 6.664750842198046
scalar f819 = f817/f818
display "mwh_home_15473_NM = " %20.6f f819
* f820 = s_15474_OK; expected 6196971.0
quietly summarize value if role == "s_15474_OK"
scalar f820 = r(sum)
display "s_15474_OK = " %20.6f f820
* f821 = c_15474_OK; expected 506245.0
quietly summarize value if role == "c_15474_OK"
scalar f821 = r(sum)
display "c_15474_OK = " %20.6f f821
* f822 = mwh_home_15474_OK; expected 12.241051269642169
scalar f822 = f820/f821
display "mwh_home_15474_OK = " %20.6f f822
* f823 = s_15477_NJ; expected 13322601.0
quietly summarize value if role == "s_15477_NJ"
scalar f823 = r(sum)
display "s_15477_NJ = " %20.6f f823
* f824 = c_15477_NJ; expected 1978222.0
quietly summarize value if role == "c_15477_NJ"
scalar f824 = r(sum)
display "c_15477_NJ = " %20.6f f824
* f825 = mwh_home_15477_NJ; expected 6.734633928851261
scalar f825 = f823/f824
display "mwh_home_15477_NJ = " %20.6f f825
* f826 = s_15497_PR; expected 6871934.0
quietly summarize value if role == "s_15497_PR"
scalar f826 = r(sum)
display "s_15497_PR = " %20.6f f826
* f827 = c_15497_PR; expected 1387840.0
quietly summarize value if role == "c_15497_PR"
scalar f827 = r(sum)
display "c_15497_PR = " %20.6f f827
* f828 = mwh_home_15497_PR; expected 4.951531876873415
scalar f828 = f826/f827
display "mwh_home_15497_PR = " %20.6f f828
* f829 = s_15500_WA; expected 11434185.0
quietly summarize value if role == "s_15500_WA"
scalar f829 = r(sum)
display "s_15500_WA = " %20.6f f829
* f830 = c_15500_WA; expected 1104338.0
quietly summarize value if role == "c_15500_WA"
scalar f830 = r(sum)
display "c_15500_WA = " %20.6f f830
* f831 = mwh_home_15500_WA; expected 10.353881692018204
scalar f831 = f829/f830
display "mwh_home_15500_WA = " %20.6f f831
* f832 = s_15507_TN; expected 180244.0
quietly summarize value if role == "s_15507_TN"
scalar f832 = r(sum)
display "s_15507_TN = " %20.6f f832
* f833 = c_15507_TN; expected 12496.0
quietly summarize value if role == "c_15507_TN"
scalar f833 = r(sum)
display "c_15507_TN = " %20.6f f833
* f834 = mwh_home_15507_TN; expected 14.424135723431498
scalar f834 = f832/f833
display "mwh_home_15507_TN = " %20.6f f834
* f835 = s_15671_NC; expected 398716.0
quietly summarize value if role == "s_15671_NC"
scalar f835 = r(sum)
display "s_15671_NC = " %20.6f f835
* f836 = c_15671_NC; expected 31531.0
quietly summarize value if role == "c_15671_NC"
scalar f836 = r(sum)
display "c_15671_NC = " %20.6f f836
* f837 = mwh_home_15671_NC; expected 12.645206304906283
scalar f837 = f835/f836
display "mwh_home_15671_NC = " %20.6f f837
* f838 = s_15700_GA; expected 221658.0
quietly summarize value if role == "s_15700_GA"
scalar f838 = r(sum)
display "s_15700_GA = " %20.6f f838
* f839 = c_15700_GA; expected 16474.0
quietly summarize value if role == "c_15700_GA"
scalar f839 = r(sum)
display "c_15700_GA = " %20.6f f839
* f840 = mwh_home_15700_GA; expected 13.45502003156489
scalar f840 = f838/f839
display "mwh_home_15700_GA = " %20.6f f840
* f841 = s_15746_OK; expected 212929.0
quietly summarize value if role == "s_15746_OK"
scalar f841 = r(sum)
display "s_15746_OK = " %20.6f f841
* f842 = c_15746_OK; expected 16152.0
quietly summarize value if role == "c_15746_OK"
scalar f842 = r(sum)
display "c_15746_OK = " %20.6f f842
* f843 = mwh_home_15746_OK; expected 13.182825656265479
scalar f843 = f841/f842
display "mwh_home_15746_OK = " %20.6f f843
* f844 = s_15748_MA; expected 263240.0
quietly summarize value if role == "s_15748_MA"
scalar f844 = r(sum)
display "s_15748_MA = " %20.6f f844
* f845 = c_15748_MA; expected 26573.0
quietly summarize value if role == "c_15748_MA"
scalar f845 = r(sum)
display "c_15748_MA = " %20.6f f845
* f846 = mwh_home_15748_MA; expected 9.906295864223084
scalar f846 = f844/f845
display "mwh_home_15748_MA = " %20.6f f846
* f847 = s_15783_CA; expected 377089.0
quietly summarize value if role == "s_15783_CA"
scalar f847 = r(sum)
display "s_15783_CA = " %20.6f f847
* f848 = c_15783_CA; expected 39152.0
quietly summarize value if role == "c_15783_CA"
scalar f848 = r(sum)
display "c_15783_CA = " %20.6f f848
* f849 = mwh_home_15783_CA; expected 9.631410911319984
scalar f849 = f847/f848
display "mwh_home_15783_CA = " %20.6f f849
* f850 = s_1579_WA; expected 729197.0
quietly summarize value if role == "s_1579_WA"
scalar f850 = r(sum)
display "s_1579_WA = " %20.6f f850
* f851 = c_1579_WA; expected 50835.0
quietly summarize value if role == "c_1579_WA"
scalar f851 = r(sum)
display "c_1579_WA = " %20.6f f851
* f852 = mwh_home_1579_WA; expected 14.344388708566932
scalar f852 = f850/f851
display "mwh_home_1579_WA = " %20.6f f852
* f853 = s_1581_AR; expected 159887.0
quietly summarize value if role == "s_1581_AR"
scalar f853 = r(sum)
display "s_1581_AR = " %20.6f f853
* f854 = c_1581_AR; expected 13371.0
quietly summarize value if role == "c_1581_AR"
scalar f854 = r(sum)
display "c_1581_AR = " %20.6f f854
* f855 = mwh_home_1581_AR; expected 11.95774437214868
scalar f855 = f853/f854
display "mwh_home_1581_AR = " %20.6f f855
* f856 = s_1586_AR; expected 293562.0
quietly summarize value if role == "s_1586_AR"
scalar f856 = r(sum)
display "s_1586_AR = " %20.6f f856
* f857 = c_1586_AR; expected 22559.0
quietly summarize value if role == "c_1586_AR"
scalar f857 = r(sum)
display "c_1586_AR = " %20.6f f857
* f858 = mwh_home_1586_AR; expected 13.013076820781063
scalar f858 = f856/f857
display "mwh_home_1586_AR = " %20.6f f858
* f859 = s_15979_WA; expected 379147.0
quietly summarize value if role == "s_15979_WA"
scalar f859 = r(sum)
display "s_15979_WA = " %20.6f f859
* f860 = c_15979_WA; expected 26340.0
quietly summarize value if role == "c_15979_WA"
scalar f860 = r(sum)
display "c_15979_WA = " %20.6f f860
* f861 = mwh_home_15979_WA; expected 14.394343204252088
scalar f861 = f859/f860
display "mwh_home_15979_WA = " %20.6f f861
* f862 = s_15989_IN; expected 187465.0
quietly summarize value if role == "s_15989_IN"
scalar f862 = r(sum)
display "s_15989_IN = " %20.6f f862
* f863 = c_15989_IN; expected 16253.0
quietly summarize value if role == "c_15989_IN"
scalar f863 = r(sum)
display "c_15989_IN = " %20.6f f863
* f864 = mwh_home_15989_IN; expected 11.534178305543591
scalar f864 = f862/f863
display "mwh_home_15989_IN = " %20.6f f864
* f865 = s_16060_WI; expected 243543.0
quietly summarize value if role == "s_16060_WI"
scalar f865 = r(sum)
display "s_16060_WI = " %20.6f f865
* f866 = c_16060_WI; expected 19120.0
quietly summarize value if role == "c_16060_WI"
scalar f866 = r(sum)
display "c_16060_WI = " %20.6f f866
* f867 = mwh_home_16060_WI; expected 12.73760460251046
scalar f867 = f865/f866
display "mwh_home_16060_WI = " %20.6f f867
* f868 = s_16088_CA; expected 747335.0
quietly summarize value if role == "s_16088_CA"
scalar f868 = r(sum)
display "s_16088_CA = " %20.6f f868
* f869 = c_16088_CA; expected 101042.0
quietly summarize value if role == "c_16088_CA"
scalar f869 = r(sum)
display "c_16088_CA = " %20.6f f869
* f870 = mwh_home_16088_CA; expected 7.396280754537717
scalar f870 = f868/f869
display "mwh_home_16088_CA = " %20.6f f870
* f871 = s_16101_NC; expected 169978.0
quietly summarize value if role == "s_16101_NC"
scalar f871 = r(sum)
display "s_16101_NC = " %20.6f f871
* f872 = c_16101_NC; expected 12045.0
quietly summarize value if role == "c_16101_NC"
scalar f872 = r(sum)
display "c_16101_NC = " %20.6f f872
* f873 = mwh_home_16101_NC; expected 14.111913657119137
scalar f873 = f871/f872
display "mwh_home_16101_NC = " %20.6f f873
* f874 = s_1613_SC; expected 1647887.0
quietly summarize value if role == "s_1613_SC"
scalar f874 = r(sum)
display "s_1613_SC = " %20.6f f874
* f875 = c_1613_SC; expected 119545.0
quietly summarize value if role == "c_1613_SC"
scalar f875 = r(sum)
display "c_1613_SC = " %20.6f f875
* f876 = mwh_home_1613_SC; expected 13.784658496800368
scalar f876 = f874/f875
display "mwh_home_1613_SC = " %20.6f f876
* f877 = s_16146_TX; expected 232974.0
quietly summarize value if role == "s_16146_TX"
scalar f877 = r(sum)
display "s_16146_TX = " %20.6f f877
* f878 = c_16146_TX; expected 19861.0
quietly summarize value if role == "c_16146_TX"
scalar f878 = r(sum)
display "c_16146_TX = " %20.6f f878
* f879 = mwh_home_16146_TX; expected 11.730225064196164
scalar f879 = f877/f878
display "mwh_home_16146_TX = " %20.6f f879
* f880 = s_16181_MN; expected 388238.0
quietly summarize value if role == "s_16181_MN"
scalar f880 = r(sum)
display "s_16181_MN = " %20.6f f880
* f881 = c_16181_MN; expected 55728.0
quietly summarize value if role == "c_16181_MN"
scalar f881 = r(sum)
display "c_16181_MN = " %20.6f f881
* f882 = mwh_home_16181_MN; expected 6.966659488946311
scalar f882 = f880/f881
display "mwh_home_16181_MN = " %20.6f f882
* f883 = s_16183_NY; expected 2537866.0
quietly summarize value if role == "s_16183_NY"
scalar f883 = r(sum)
display "s_16183_NY = " %20.6f f883
* f884 = c_16183_NY; expected 302692.0
quietly summarize value if role == "c_16183_NY"
scalar f884 = r(sum)
display "c_16183_NY = " %20.6f f884
* f885 = mwh_home_16183_NY; expected 8.384318052674006
scalar f885 = f883/f884
display "mwh_home_16183_NY = " %20.6f f885
* f886 = s_16195_SC; expected 367790.0
quietly summarize value if role == "s_16195_SC"
scalar f886 = r(sum)
display "s_16195_SC = " %20.6f f886
* f887 = c_16195_SC; expected 36786.0
quietly summarize value if role == "c_16195_SC"
scalar f887 = r(sum)
display "c_16195_SC = " %20.6f f887
* f888 = mwh_home_16195_SC; expected 9.99809710215843
scalar f888 = f886/f887
display "mwh_home_16195_SC = " %20.6f f888
* f889 = s_16213_NJ; expected 692941.0
quietly summarize value if role == "s_16213_NJ"
scalar f889 = r(sum)
display "s_16213_NJ = " %20.6f f889
* f890 = c_16213_NJ; expected 64101.0
quietly summarize value if role == "c_16213_NJ"
scalar f890 = r(sum)
display "c_16213_NJ = " %20.6f f890
* f891 = mwh_home_16213_NJ; expected 10.810143367498167
scalar f891 = f889/f890
display "mwh_home_16213_NJ = " %20.6f f891
* f892 = s_16223_TN; expected 179780.0
quietly summarize value if role == "s_16223_TN"
scalar f892 = r(sum)
display "s_16223_TN = " %20.6f f892
* f893 = c_16223_TN; expected 12081.0
quietly summarize value if role == "c_16223_TN"
scalar f893 = r(sum)
display "c_16223_TN = " %20.6f f893
* f894 = mwh_home_16223_TN; expected 14.881218442181938
scalar f894 = f892/f893
display "mwh_home_16223_TN = " %20.6f f894
* f895 = s_16226_NC; expected 320569.0
quietly summarize value if role == "s_16226_NC"
scalar f895 = r(sum)
display "s_16226_NC = " %20.6f f895
* f896 = c_16226_NC; expected 24395.0
quietly summarize value if role == "c_16226_NC"
scalar f896 = r(sum)
display "c_16226_NC = " %20.6f f896
* f897 = mwh_home_16226_NC; expected 13.140766550522649
scalar f897 = f895/f896
display "mwh_home_16226_NC = " %20.6f f897
* f898 = s_1625_WA; expected 230020.0
quietly summarize value if role == "s_1625_WA"
scalar f898 = r(sum)
display "s_1625_WA = " %20.6f f898
* f899 = c_1625_WA; expected 13864.0
quietly summarize value if role == "c_1625_WA"
scalar f899 = r(sum)
display "c_1625_WA = " %20.6f f899
* f900 = mwh_home_1625_WA; expected 16.59117137911137
scalar f900 = f898/f899
display "mwh_home_1625_WA = " %20.6f f900
* f901 = s_16295_CA; expected 527936.0
quietly summarize value if role == "s_16295_CA"
scalar f901 = r(sum)
display "s_16295_CA = " %20.6f f901
* f902 = c_16295_CA; expected 64556.0
quietly summarize value if role == "c_16295_CA"
scalar f902 = r(sum)
display "c_16295_CA = " %20.6f f902
* f903 = mwh_home_16295_CA; expected 8.177954024412912
scalar f903 = f901/f902
display "mwh_home_16295_CA = " %20.6f f903
* f904 = s_162_SC; expected 670789.0
quietly summarize value if role == "s_162_SC"
scalar f904 = r(sum)
display "s_162_SC = " %20.6f f904
* f905 = c_162_SC; expected 50850.0
quietly summarize value if role == "c_162_SC"
scalar f905 = r(sum)
display "c_162_SC = " %20.6f f905
* f906 = mwh_home_162_SC; expected 13.191524090462144
scalar f906 = f904/f905
display "mwh_home_162_SC = " %20.6f f906
* f907 = s_16368_MN; expected 205245.0
quietly summarize value if role == "s_16368_MN"
scalar f907 = r(sum)
display "s_16368_MN = " %20.6f f907
* f908 = c_16368_MN; expected 14349.0
quietly summarize value if role == "c_16368_MN"
scalar f908 = r(sum)
display "c_16368_MN = " %20.6f f908
* f909 = mwh_home_16368_MN; expected 14.30378423583525
scalar f909 = f907/f908
display "mwh_home_16368_MN = " %20.6f f909
* f910 = s_16461_TX; expected 296165.0
quietly summarize value if role == "s_16461_TX"
scalar f910 = r(sum)
display "s_16461_TX = " %20.6f f910
* f911 = c_16461_TX; expected 18253.0
quietly summarize value if role == "c_16461_TX"
scalar f911 = r(sum)
display "c_16461_TX = " %20.6f f911
* f912 = mwh_home_16461_TX; expected 16.225551964060703
scalar f912 = f910/f911
display "mwh_home_16461_TX = " %20.6f f912
* f913 = s_16463_LA; expected 112504.0
quietly summarize value if role == "s_16463_LA"
scalar f913 = r(sum)
display "s_16463_LA = " %20.6f f913
* f914 = c_16463_LA; expected 10021.0
quietly summarize value if role == "c_16463_LA"
scalar f914 = r(sum)
display "c_16463_LA = " %20.6f f914
* f915 = mwh_home_16463_LA; expected 11.226823670292386
scalar f915 = f913/f914
display "mwh_home_16463_LA = " %20.6f f915
* f916 = s_16496_NC; expected 989277.0
quietly summarize value if role == "s_16496_NC"
scalar f916 = r(sum)
display "s_16496_NC = " %20.6f f916
* f917 = c_16496_NC; expected 72060.0
quietly summarize value if role == "c_16496_NC"
scalar f917 = r(sum)
display "c_16496_NC = " %20.6f f917
* f918 = mwh_home_16496_NC; expected 13.728517901748543
scalar f918 = f916/f917
display "mwh_home_16496_NC = " %20.6f f918
* f919 = s_16534_CA; expected 4781689.0
quietly summarize value if role == "s_16534_CA"
scalar f919 = r(sum)
display "s_16534_CA = " %20.6f f919
* f920 = c_16534_CA; expected 601275.0
quietly summarize value if role == "c_16534_CA"
scalar f920 = r(sum)
display "c_16534_CA = " %20.6f f920
* f921 = mwh_home_16534_CA; expected 7.952582429005031
scalar f921 = f919/f920
display "mwh_home_16534_CA = " %20.6f f921
* f922 = s_16555_OR; expected 193979.0
quietly summarize value if role == "s_16555_OR"
scalar f922 = r(sum)
display "s_16555_OR = " %20.6f f922
* f923 = c_16555_OR; expected 18499.0
quietly summarize value if role == "c_16555_OR"
scalar f923 = r(sum)
display "c_16555_OR = " %20.6f f923
* f924 = mwh_home_16555_OR; expected 10.485918157738256
scalar f924 = f922/f923
display "mwh_home_16555_OR = " %20.6f f924
* f925 = s_16558_VA; expected 129803.0
quietly summarize value if role == "s_16558_VA"
scalar f925 = r(sum)
display "s_16558_VA = " %20.6f f925
* f926 = c_16558_VA; expected 11426.0
quietly summarize value if role == "c_16558_VA"
scalar f926 = r(sum)
display "c_16558_VA = " %20.6f f926
* f927 = mwh_home_16558_VA; expected 11.360318571678627
scalar f927 = f925/f926
display "mwh_home_16558_VA = " %20.6f f927
* f928 = s_16572_AZ; expected 14729479.0
quietly summarize value if role == "s_16572_AZ"
scalar f928 = r(sum)
display "s_16572_AZ = " %20.6f f928
* f929 = c_16572_AZ; expected 1074095.0
quietly summarize value if role == "c_16572_AZ"
scalar f929 = r(sum)
display "c_16572_AZ = " %20.6f f929
* f930 = mwh_home_16572_AZ; expected 13.713385687485744
scalar f930 = f928/f929
display "mwh_home_16572_AZ = " %20.6f f930
* f931 = s_16587_KY; expected 815535.0
quietly summarize value if role == "s_16587_KY"
scalar f931 = r(sum)
display "s_16587_KY = " %20.6f f931
* f932 = c_16587_KY; expected 54002.0
quietly summarize value if role == "c_16587_KY"
scalar f932 = r(sum)
display "c_16587_KY = " %20.6f f932
* f933 = mwh_home_16587_KY; expected 15.101940668864117
scalar f933 = f931/f932
display "mwh_home_16587_KY = " %20.6f f933
* f934 = s_16604_TX; expected 11467604.0
quietly summarize value if role == "s_16604_TX"
scalar f934 = r(sum)
display "s_16604_TX = " %20.6f f934
* f935 = c_16604_TX; expected 888946.0
quietly summarize value if role == "c_16604_TX"
scalar f935 = r(sum)
display "c_16604_TX = " %20.6f f935
* f936 = mwh_home_16604_TX; expected 12.900225660501313
scalar f936 = f934/f935
display "mwh_home_16604_TX = " %20.6f f936
* f937 = s_16606_SC; expected 546934.0
quietly summarize value if role == "s_16606_SC"
scalar f937 = r(sum)
display "s_16606_SC = " %20.6f f937
* f938 = c_16606_SC; expected 35356.0
quietly summarize value if role == "c_16606_SC"
scalar f938 = r(sum)
display "c_16606_SC = " %20.6f f938
* f939 = mwh_home_16606_SC; expected 15.469340423124788
scalar f939 = f937/f938
display "mwh_home_16606_SC = " %20.6f f939
* f940 = s_16609_CA; expected 1251806.0
quietly summarize value if role == "s_16609_CA"
scalar f940 = r(sum)
display "s_16609_CA = " %20.6f f940
* f941 = c_16609_CA; expected 284416.0
quietly summarize value if role == "c_16609_CA"
scalar f941 = r(sum)
display "c_16609_CA = " %20.6f f941
* f942 = mwh_home_16609_CA; expected 4.401320600810081
scalar f942 = f940/f941
display "mwh_home_16609_CA = " %20.6f f942
* f943 = s_16613_TX; expected 1255871.0
quietly summarize value if role == "s_16613_TX"
scalar f943 = r(sum)
display "s_16613_TX = " %20.6f f943
* f944 = c_16613_TX; expected 88424.0
quietly summarize value if role == "c_16613_TX"
scalar f944 = r(sum)
display "c_16613_TX = " %20.6f f944
* f945 = mwh_home_16613_TX; expected 14.202829548538858
scalar f945 = f943/f944
display "mwh_home_16613_TX = " %20.6f f945
* f946 = s_16616_CO; expected 176435.0
quietly summarize value if role == "s_16616_CO"
scalar f946 = r(sum)
display "s_16616_CO = " %20.6f f946
* f947 = c_16616_CO; expected 23415.0
quietly summarize value if role == "c_16616_CO"
scalar f947 = r(sum)
display "c_16616_CO = " %20.6f f947
* f948 = mwh_home_16616_CO; expected 7.535127055306427
scalar f948 = f946/f947
display "mwh_home_16616_CO = " %20.6f f948
* f949 = s_16622_CO; expected 118634.0
quietly summarize value if role == "s_16622_CO"
scalar f949 = r(sum)
display "s_16622_CO = " %20.6f f949
* f950 = c_16622_CO; expected 12379.0
quietly summarize value if role == "c_16622_CO"
scalar f950 = r(sum)
display "c_16622_CO = " %20.6f f950
* f951 = mwh_home_16622_CO; expected 9.583488165441473
scalar f951 = f949/f950
display "mwh_home_16622_CO = " %20.6f f951
* f952 = s_16627_TX; expected 139764.0
quietly summarize value if role == "s_16627_TX"
scalar f952 = r(sum)
display "s_16627_TX = " %20.6f f952
* f953 = c_16627_TX; expected 10087.0
quietly summarize value if role == "c_16627_TX"
scalar f953 = r(sum)
display "c_16627_TX = " %20.6f f953
* f954 = mwh_home_16627_TX; expected 13.855854069594528
scalar f954 = f952/f953
display "mwh_home_16627_TX = " %20.6f f954
* f955 = s_16629_AL; expected 393330.0
quietly summarize value if role == "s_16629_AL"
scalar f955 = r(sum)
display "s_16629_AL = " %20.6f f955
* f956 = c_16629_AL; expected 27485.0
quietly summarize value if role == "c_16629_AL"
scalar f956 = r(sum)
display "c_16629_AL = " %20.6f f956
* f957 = mwh_home_16629_AL; expected 14.31071493541932
scalar f957 = f955/f956
display "mwh_home_16629_AL = " %20.6f f957
* f958 = s_16638_TX; expected 490274.0
quietly summarize value if role == "s_16638_TX"
scalar f958 = r(sum)
display "s_16638_TX = " %20.6f f958
* f959 = c_16638_TX; expected 32557.0
quietly summarize value if role == "c_16638_TX"
scalar f959 = r(sum)
display "c_16638_TX = " %20.6f f959
* f960 = mwh_home_16638_TX; expected 15.058942777282919
scalar f960 = f958/f959
display "mwh_home_16638_TX = " %20.6f f960
* f961 = s_16655_CA; expected 257898.0
quietly summarize value if role == "s_16655_CA"
scalar f961 = r(sum)
display "s_16655_CA = " %20.6f f961
* f962 = c_16655_CA; expected 54000.0
quietly summarize value if role == "c_16655_CA"
scalar f962 = r(sum)
display "c_16655_CA = " %20.6f f962
* f963 = mwh_home_16655_CA; expected 4.775888888888889
scalar f963 = f961/f962
display "mwh_home_16655_CA = " %20.6f f963
* f964 = s_16674_GA; expected 772369.0
quietly summarize value if role == "s_16674_GA"
scalar f964 = r(sum)
display "s_16674_GA = " %20.6f f964
* f965 = c_16674_GA; expected 54207.0
quietly summarize value if role == "c_16674_GA"
scalar f965 = r(sum)
display "c_16674_GA = " %20.6f f965
* f966 = mwh_home_16674_GA; expected 14.24851033999299
scalar f966 = f964/f965
display "mwh_home_16674_GA = " %20.6f f966
* f967 = s_16740_WI; expected 187285.0
quietly summarize value if role == "s_16740_WI"
scalar f967 = r(sum)
display "s_16740_WI = " %20.6f f967
* f968 = c_16740_WI; expected 13655.0
quietly summarize value if role == "c_16740_WI"
scalar f968 = r(sum)
display "c_16740_WI = " %20.6f f968
* f969 = mwh_home_16740_WI; expected 13.715488831929695
scalar f969 = f967/f968
display "mwh_home_16740_WI = " %20.6f f969
* f970 = s_16751_MO; expected 320820.0
quietly summarize value if role == "s_16751_MO"
scalar f970 = r(sum)
display "s_16751_MO = " %20.6f f970
* f971 = c_16751_MO; expected 22757.0
quietly summarize value if role == "c_16751_MO"
scalar f971 = r(sum)
display "c_16751_MO = " %20.6f f971
* f972 = mwh_home_16751_MO; expected 14.097640286505252
scalar f972 = f970/f971
display "mwh_home_16751_MO = " %20.6f f972
* f973 = s_16805_MO; expected 179990.0
quietly summarize value if role == "s_16805_MO"
scalar f973 = r(sum)
display "s_16805_MO = " %20.6f f973
* f974 = c_16805_MO; expected 10798.0
quietly summarize value if role == "c_16805_MO"
scalar f974 = r(sum)
display "c_16805_MO = " %20.6f f974
* f975 = mwh_home_16805_MO; expected 16.66882756065938
scalar f975 = f973/f974
display "mwh_home_16805_MO = " %20.6f f975
* f976 = s_16865_GA; expected 2613834.0
quietly summarize value if role == "s_16865_GA"
scalar f976 = r(sum)
display "s_16865_GA = " %20.6f f976
* f977 = c_16865_GA; expected 182849.0
quietly summarize value if role == "c_16865_GA"
scalar f977 = r(sum)
display "c_16865_GA = " %20.6f f977
* f978 = mwh_home_16865_GA; expected 14.295041263556268
scalar f978 = f976/f977
display "mwh_home_16865_GA = " %20.6f f978
* f979 = s_16868_WA; expected 3364383.0
quietly summarize value if role == "s_16868_WA"
scalar f979 = r(sum)
display "s_16868_WA = " %20.6f f979
* f980 = c_16868_WA; expected 472309.0
quietly summarize value if role == "c_16868_WA"
scalar f980 = r(sum)
display "c_16868_WA = " %20.6f f980
* f981 = mwh_home_16868_WA; expected 7.123266759684867
scalar f981 = f979/f980
display "mwh_home_16868_WA = " %20.6f f981
* f982 = s_16930_TN; expected 466010.0
quietly summarize value if role == "s_16930_TN"
scalar f982 = r(sum)
display "s_16930_TN = " %20.6f f982
* f983 = c_16930_TN; expected 33315.0
quietly summarize value if role == "c_16930_TN"
scalar f983 = r(sum)
display "c_16930_TN = " %20.6f f983
* f984 = mwh_home_16930_TN; expected 13.987993396368003
scalar f984 = f982/f983
display "mwh_home_16930_TN = " %20.6f f984
* f985 = s_16949_TN; expected 507216.0
quietly summarize value if role == "s_16949_TN"
scalar f985 = r(sum)
display "s_16949_TN = " %20.6f f985
* f986 = c_16949_TN; expected 36001.0
quietly summarize value if role == "c_16949_TN"
scalar f986 = r(sum)
display "c_16949_TN = " %20.6f f986
* f987 = mwh_home_16949_TN; expected 14.08894197383406
scalar f987 = f985/f986
display "mwh_home_16949_TN = " %20.6f f987
* f988 = s_16971_MN; expected 151044.0
quietly summarize value if role == "s_16971_MN"
scalar f988 = r(sum)
display "s_16971_MN = " %20.6f f988
* f989 = c_16971_MN; expected 18970.0
quietly summarize value if role == "c_16971_MN"
scalar f989 = r(sum)
display "c_16971_MN = " %20.6f f989
* f990 = mwh_home_16971_MN; expected 7.962256193990512
scalar f990 = f988/f989
display "mwh_home_16971_MN = " %20.6f f990
* f991 = s_17033_AL; expected 239958.0
quietly summarize value if role == "s_17033_AL"
scalar f991 = r(sum)
display "s_17033_AL = " %20.6f f991
* f992 = c_17033_AL; expected 15662.0
quietly summarize value if role == "c_17033_AL"
scalar f992 = r(sum)
display "c_17033_AL = " %20.6f f992
* f993 = mwh_home_17033_AL; expected 15.321031796705402
scalar f993 = f991/f992
display "mwh_home_17033_AL = " %20.6f f993
* f994 = s_17038_IN; expected 213348.0
quietly summarize value if role == "s_17038_IN"
scalar f994 = r(sum)
display "s_17038_IN = " %20.6f f994
* f995 = c_17038_IN; expected 14766.0
quietly summarize value if role == "c_17038_IN"
scalar f995 = r(sum)
display "c_17038_IN = " %20.6f f995
* f996 = mwh_home_17038_IN; expected 14.448598130841122
scalar f996 = f994/f995
display "mwh_home_17038_IN = " %20.6f f996
* f997 = s_17044_KY; expected 263772.0
quietly summarize value if role == "s_17044_KY"
scalar f997 = r(sum)
display "s_17044_KY = " %20.6f f997
* f998 = c_17044_KY; expected 17245.0
quietly summarize value if role == "c_17044_KY"
scalar f998 = r(sum)
display "c_17044_KY = " %20.6f f998
* f999 = mwh_home_17044_KY; expected 15.29556393157437
scalar f999 = f997/f998
display "mwh_home_17044_KY = " %20.6f f999
* f1000 = s_17066_VA; expected 1247679.0
quietly summarize value if role == "s_17066_VA"
scalar f1000 = r(sum)
display "s_17066_VA = " %20.6f f1000
* f1001 = c_17066_VA; expected 86656.0
quietly summarize value if role == "c_17066_VA"
scalar f1001 = r(sum)
display "c_17066_VA = " %20.6f f1001
* f1002 = mwh_home_17066_VA; expected 14.398068223781388
scalar f1002 = f1000/f1001
display "mwh_home_17066_VA = " %20.6f f1002
* f1003 = s_1708_KY; expected 159131.0
quietly summarize value if role == "s_1708_KY"
scalar f1003 = r(sum)
display "s_1708_KY = " %20.6f f1003
* f1004 = c_1708_KY; expected 11521.0
quietly summarize value if role == "c_1708_KY"
scalar f1004 = r(sum)
display "c_1708_KY = " %20.6f f1004
* f1005 = mwh_home_1708_KY; expected 13.812255880565923
scalar f1005 = f1003/f1004
display "mwh_home_1708_KY = " %20.6f f1005
* f1006 = s_17127_MA; expected 140578.0
quietly summarize value if role == "s_17127_MA"
scalar f1006 = r(sum)
display "s_17127_MA = " %20.6f f1006
* f1007 = c_17127_MA; expected 15206.0
quietly summarize value if role == "c_17127_MA"
scalar f1007 = r(sum)
display "c_17127_MA = " %20.6f f1007
* f1008 = mwh_home_17127_MA; expected 9.244903327633828
scalar f1008 = f1006/f1007
display "mwh_home_17127_MA = " %20.6f f1008
* f1009 = s_17166_NV; expected 2666452.0
quietly summarize value if role == "s_17166_NV"
scalar f1009 = r(sum)
display "s_17166_NV = " %20.6f f1009
* f1010 = c_17166_NV; expected 334961.0
quietly summarize value if role == "c_17166_NV"
scalar f1010 = r(sum)
display "c_17166_NV = " %20.6f f1010
* f1011 = mwh_home_17166_NV; expected 7.960484951979484
scalar f1011 = f1009/f1010
display "mwh_home_17166_NV = " %20.6f f1011
* f1012 = s_17252_MS; expected 1067388.0
quietly summarize value if role == "s_17252_MS"
scalar f1012 = r(sum)
display "s_17252_MS = " %20.6f f1012
* f1013 = c_17252_MS; expected 73398.0
quietly summarize value if role == "c_17252_MS"
scalar f1013 = r(sum)
display "c_17252_MS = " %20.6f f1013
* f1014 = mwh_home_17252_MS; expected 14.54246709719611
scalar f1014 = f1012/f1013
display "mwh_home_17252_MS = " %20.6f f1014
* f1015 = s_17267_SD; expected 349039.0
quietly summarize value if role == "s_17267_SD"
scalar f1015 = r(sum)
display "s_17267_SD = " %20.6f f1015
* f1016 = c_17267_SD; expected 22989.0
quietly summarize value if role == "c_17267_SD"
scalar f1016 = r(sum)
display "c_17267_SD = " %20.6f f1016
* f1017 = mwh_home_17267_SD; expected 15.182870068293532
scalar f1017 = f1015/f1016
display "mwh_home_17267_SD = " %20.6f f1017
* f1018 = s_17470_WA; expected 3936248.0
quietly summarize value if role == "s_17470_WA"
scalar f1018 = r(sum)
display "s_17470_WA = " %20.6f f1018
* f1019 = c_17470_WA; expected 349905.0
quietly summarize value if role == "c_17470_WA"
scalar f1019 = r(sum)
display "c_17470_WA = " %20.6f f1019
* f1020 = mwh_home_17470_WA; expected 11.2494762864206
scalar f1020 = f1018/f1019
display "mwh_home_17470_WA = " %20.6f f1020
* f1021 = s_17534_AL; expected 204573.0
quietly summarize value if role == "s_17534_AL"
scalar f1021 = r(sum)
display "s_17534_AL = " %20.6f f1021
* f1022 = c_17534_AL; expected 16940.0
quietly summarize value if role == "c_17534_AL"
scalar f1022 = r(sum)
display "c_17534_AL = " %20.6f f1022
* f1023 = mwh_home_17534_AL; expected 12.076328217237307
scalar f1023 = f1021/f1022
display "mwh_home_17534_AL = " %20.6f f1023
* f1024 = s_17539_SC; expected 8826931.0
quietly summarize value if role == "s_17539_SC"
scalar f1024 = r(sum)
display "s_17539_SC = " %20.6f f1024
* f1025 = c_17539_SC; expected 712679.0
quietly summarize value if role == "c_17539_SC"
scalar f1025 = r(sum)
display "c_17539_SC = " %20.6f f1025
* f1026 = mwh_home_17539_SC; expected 12.385563486506548
scalar f1026 = f1024/f1025
display "mwh_home_17539_SC = " %20.6f f1026
* f1027 = s_17543_SC; expected 2174887.0
quietly summarize value if role == "s_17543_SC"
scalar f1027 = r(sum)
display "s_17543_SC = " %20.6f f1027
* f1028 = c_17543_SC; expected 188962.0
quietly summarize value if role == "c_17543_SC"
scalar f1028 = r(sum)
display "c_17543_SC = " %20.6f f1028
* f1029 = mwh_home_17543_SC; expected 11.50965273441221
scalar f1029 = f1027/f1028
display "mwh_home_17543_SC = " %20.6f f1029
* f1030 = s_17561_TX; expected 733283.0
quietly summarize value if role == "s_17561_TX"
scalar f1030 = r(sum)
display "s_17561_TX = " %20.6f f1030
* f1031 = c_17561_TX; expected 58726.0
quietly summarize value if role == "c_17561_TX"
scalar f1031 = r(sum)
display "c_17561_TX = " %20.6f f1031
* f1032 = mwh_home_17561_TX; expected 12.486513639614481
scalar f1032 = f1030/f1031
display "mwh_home_17561_TX = " %20.6f f1032
* f1033 = s_17564_KY; expected 829798.0
quietly summarize value if role == "s_17564_KY"
scalar f1033 = r(sum)
display "s_17564_KY = " %20.6f f1033
* f1034 = c_17564_KY; expected 65346.0
quietly summarize value if role == "c_17564_KY"
scalar f1034 = r(sum)
display "c_17564_KY = " %20.6f f1034
* f1035 = mwh_home_17564_KY; expected 12.698527836439874
scalar f1035 = f1033/f1034
display "mwh_home_17564_KY = " %20.6f f1035
* f1036 = s_17565_LA; expected 262701.0
quietly summarize value if role == "s_17565_LA"
scalar f1036 = r(sum)
display "s_17565_LA = " %20.6f f1036
* f1037 = c_17565_LA; expected 17335.0
quietly summarize value if role == "c_17565_LA"
scalar f1037 = r(sum)
display "c_17565_LA = " %20.6f f1037
* f1038 = mwh_home_17565_LA; expected 15.154369772137294
scalar f1038 = f1036/f1037
display "mwh_home_17565_LA = " %20.6f f1038
* f1039 = s_17572_NC; expected 726829.0
quietly summarize value if role == "s_17572_NC"
scalar f1039 = r(sum)
display "s_17572_NC = " %20.6f f1039
* f1040 = c_17572_NC; expected 46422.0
quietly summarize value if role == "c_17572_NC"
scalar f1040 = r(sum)
display "c_17572_NC = " %20.6f f1040
* f1041 = mwh_home_17572_NC; expected 15.656994528456336
scalar f1041 = f1039/f1040
display "mwh_home_17572_NC = " %20.6f f1041
* f1042 = s_17585_IL; expected 331466.0
quietly summarize value if role == "s_17585_IL"
scalar f1042 = r(sum)
display "s_17585_IL = " %20.6f f1042
* f1043 = c_17585_IL; expected 22607.0
quietly summarize value if role == "c_17585_IL"
scalar f1043 = r(sum)
display "c_17585_IL = " %20.6f f1043
* f1044 = mwh_home_17585_IL; expected 14.662095811031982
scalar f1044 = f1042/f1043
display "mwh_home_17585_IL = " %20.6f f1044
* f1045 = s_17599_IN; expected 380157.0
quietly summarize value if role == "s_17599_IN"
scalar f1045 = r(sum)
display "s_17599_IN = " %20.6f f1045
* f1046 = c_17599_IN; expected 26271.0
quietly summarize value if role == "c_17599_IN"
scalar f1046 = r(sum)
display "c_17599_IN = " %20.6f f1046
* f1047 = mwh_home_17599_IN; expected 14.470594952609341
scalar f1047 = f1045/f1046
display "mwh_home_17599_IN = " %20.6f f1047
* f1048 = s_17603_OK; expected 227997.0
quietly summarize value if role == "s_17603_OK"
scalar f1048 = r(sum)
display "s_17603_OK = " %20.6f f1048
* f1049 = c_17603_OK; expected 15575.0
quietly summarize value if role == "c_17603_OK"
scalar f1049 = r(sum)
display "c_17603_OK = " %20.6f f1049
* f1050 = mwh_home_17603_OK; expected 14.638651685393258
scalar f1050 = f1048/f1049
display "mwh_home_17603_OK = " %20.6f f1050
* f1051 = s_17609_CA; expected 18538826.0
quietly summarize value if role == "s_17609_CA"
scalar f1051 = r(sum)
display "s_17609_CA = " %20.6f f1051
* f1052 = c_17609_CA; expected 3262177.0
quietly summarize value if role == "c_17609_CA"
scalar f1052 = r(sum)
display "c_17609_CA = " %20.6f f1052
* f1053 = mwh_home_17609_CA; expected 5.68296140889964
scalar f1053 = f1051/f1052
display "mwh_home_17609_CA = " %20.6f f1053
* f1054 = s_17612_CA; expected 83550.0
quietly summarize value if role == "s_17612_CA"
scalar f1054 = r(sum)
display "s_17612_CA = " %20.6f f1054
* f1055 = c_17612_CA; expected 23395.0
quietly summarize value if role == "c_17612_CA"
scalar f1055 = r(sum)
display "c_17612_CA = " %20.6f f1055
* f1056 = mwh_home_17612_CA; expected 3.5712759136567644
scalar f1056 = f1054/f1055
display "mwh_home_17612_CA = " %20.6f f1056
* f1057 = s_17633_IN; expected 1446133.0
quietly summarize value if role == "s_17633_IN"
scalar f1057 = r(sum)
display "s_17633_IN = " %20.6f f1057
* f1058 = c_17633_IN; expected 134700.0
quietly summarize value if role == "c_17633_IN"
scalar f1058 = r(sum)
display "c_17633_IN = " %20.6f f1058
* f1059 = mwh_home_17633_IN; expected 10.735953971789161
scalar f1059 = f1057/f1058
display "mwh_home_17633_IN = " %20.6f f1059
* f1060 = s_17637_MD; expected 2288425.0
quietly summarize value if role == "s_17637_MD"
scalar f1060 = r(sum)
display "s_17637_MD = " %20.6f f1060
* f1061 = c_17637_MD; expected 162860.0
quietly summarize value if role == "c_17637_MD"
scalar f1061 = r(sum)
display "c_17637_MD = " %20.6f f1061
* f1062 = mwh_home_17637_MD; expected 14.051485938843179
scalar f1062 = f1060/f1061
display "mwh_home_17637_MD = " %20.6f f1062
* f1063 = s_1763_SC; expected 477608.0
quietly summarize value if role == "s_1763_SC"
scalar f1063 = r(sum)
display "s_1763_SC = " %20.6f f1063
* f1064 = c_1763_SC; expected 30874.0
quietly summarize value if role == "c_1763_SC"
scalar f1064 = r(sum)
display "c_1763_SC = " %20.6f f1064
* f1065 = mwh_home_1763_SC; expected 15.469586059467513
scalar f1065 = f1063/f1064
display "mwh_home_1763_SC = " %20.6f f1065
* f1066 = s_17642_NE; expected 248081.0
quietly summarize value if role == "s_17642_NE"
scalar f1066 = r(sum)
display "s_17642_NE = " %20.6f f1066
* f1067 = c_17642_NE; expected 15389.0
quietly summarize value if role == "c_17642_NE"
scalar f1067 = r(sum)
display "c_17642_NE = " %20.6f f1067
* f1068 = mwh_home_17642_NE; expected 16.12067060887647
scalar f1068 = f1066/f1067
display "mwh_home_17642_NE = " %20.6f f1068
* f1069 = s_17646_AL; expected 261877.0
quietly summarize value if role == "s_17646_AL"
scalar f1069 = r(sum)
display "s_17646_AL = " %20.6f f1069
* f1070 = c_17646_AL; expected 20846.0
quietly summarize value if role == "c_17646_AL"
scalar f1070 = r(sum)
display "c_17646_AL = " %20.6f f1070
* f1071 = mwh_home_17646_AL; expected 12.562458025520483
scalar f1071 = f1069/f1070
display "mwh_home_17646_AL = " %20.6f f1071
* f1072 = s_17647_MS; expected 917141.0
quietly summarize value if role == "s_17647_MS"
scalar f1072 = r(sum)
display "s_17647_MS = " %20.6f f1072
* f1073 = c_17647_MS; expected 65580.0
quietly summarize value if role == "c_17647_MS"
scalar f1073 = r(sum)
display "c_17647_MS = " %20.6f f1073
* f1074 = mwh_home_17647_MS; expected 13.985071668191521
scalar f1074 = f1072/f1073
display "mwh_home_17647_MS = " %20.6f f1074
* f1075 = s_17671_AR; expected 377483.0
quietly summarize value if role == "s_17671_AR"
scalar f1075 = r(sum)
display "s_17671_AR = " %20.6f f1075
* f1076 = c_17671_AR; expected 24974.0
quietly summarize value if role == "c_17671_AR"
scalar f1076 = r(sum)
display "c_17671_AR = " %20.6f f1076
* f1077 = mwh_home_17671_AR; expected 15.115039641226875
scalar f1077 = f1075/f1076
display "mwh_home_17671_AR = " %20.6f f1077
* f1078 = s_17683_MS; expected 275127.0
quietly summarize value if role == "s_17683_MS"
scalar f1078 = r(sum)
display "s_17683_MS = " %20.6f f1078
* f1079 = c_17683_MS; expected 23095.0
quietly summarize value if role == "c_17683_MS"
scalar f1079 = r(sum)
display "c_17683_MS = " %20.6f f1079
* f1080 = mwh_home_17683_MS; expected 11.912838276683265
scalar f1080 = f1078/f1079
display "mwh_home_17683_MS = " %20.6f f1080
* f1081 = s_17684_LA; expected 1846420.0
quietly summarize value if role == "s_17684_LA"
scalar f1081 = r(sum)
display "s_17684_LA = " %20.6f f1081
* f1082 = c_17684_LA; expected 109628.0
quietly summarize value if role == "c_17684_LA"
scalar f1082 = r(sum)
display "c_17684_LA = " %20.6f f1082
* f1083 = mwh_home_17684_LA; expected 16.84259495749261
scalar f1083 = f1081/f1082
display "mwh_home_17684_LA = " %20.6f f1083
* f1084 = s_17694_TN; expected 695708.0
quietly summarize value if role == "s_17694_TN"
scalar f1084 = r(sum)
display "s_17694_TN = " %20.6f f1084
* f1085 = c_17694_TN; expected 43847.0
quietly summarize value if role == "c_17694_TN"
scalar f1085 = r(sum)
display "c_17694_TN = " %20.6f f1085
* f1086 = mwh_home_17694_TN; expected 15.866718361575478
scalar f1086 = f1084/f1085
display "mwh_home_17694_TN = " %20.6f f1086
* f1087 = s_17697_IL; expected 339804.0
quietly summarize value if role == "s_17697_IL"
scalar f1087 = r(sum)
display "s_17697_IL = " %20.6f f1087
* f1088 = c_17697_IL; expected 24414.0
quietly summarize value if role == "c_17697_IL"
scalar f1088 = r(sum)
display "c_17697_IL = " %20.6f f1088
* f1089 = mwh_home_17697_IL; expected 13.918407471123126
scalar f1089 = f1087/f1088
display "mwh_home_17697_IL = " %20.6f f1089
* f1090 = s_17698_AR; expected 1172646.0
quietly summarize value if role == "s_17698_AR"
scalar f1090 = r(sum)
display "s_17698_AR = " %20.6f f1090
* f1091 = c_17698_AR; expected 109777.0
quietly summarize value if role == "c_17698_AR"
scalar f1091 = r(sum)
display "c_17698_AR = " %20.6f f1091
* f1092 = mwh_home_17698_AR; expected 10.682073658416607
scalar f1092 = f1090/f1091
display "mwh_home_17698_AR = " %20.6f f1092
* f1093 = s_17698_LA; expected 2918228.0
quietly summarize value if role == "s_17698_LA"
scalar f1093 = r(sum)
display "s_17698_LA = " %20.6f f1093
* f1094 = c_17698_LA; expected 206984.0
quietly summarize value if role == "c_17698_LA"
scalar f1094 = r(sum)
display "c_17698_LA = " %20.6f f1094
* f1095 = mwh_home_17698_LA; expected 14.098809569821823
scalar f1095 = f1093/f1094
display "mwh_home_17698_LA = " %20.6f f1095
* f1096 = s_17698_TX; expected 2185374.0
quietly summarize value if role == "s_17698_TX"
scalar f1096 = r(sum)
display "s_17698_TX = " %20.6f f1096
* f1097 = c_17698_TX; expected 157119.0
quietly summarize value if role == "c_17698_TX"
scalar f1097 = r(sum)
display "c_17698_TX = " %20.6f f1097
* f1098 = mwh_home_17698_TX; expected 13.909037099268707
scalar f1098 = f1096/f1097
display "mwh_home_17698_TX = " %20.6f f1098
* f1099 = s_17718_NM; expected 1181900.0
quietly summarize value if role == "s_17718_NM"
scalar f1099 = r(sum)
display "s_17718_NM = " %20.6f f1099
* f1100 = c_17718_NM; expected 101203.0
quietly summarize value if role == "c_17718_NM"
scalar f1100 = r(sum)
display "c_17718_NM = " %20.6f f1100
* f1101 = mwh_home_17718_NM; expected 11.67850755412389
scalar f1101 = f1099/f1100
display "mwh_home_17718_NM = " %20.6f f1101
* f1102 = s_17718_TX; expected 2514014.0
quietly summarize value if role == "s_17718_TX"
scalar f1102 = r(sum)
display "s_17718_TX = " %20.6f f1102
* f1103 = c_17718_TX; expected 223685.0
quietly summarize value if role == "c_17718_TX"
scalar f1103 = r(sum)
display "c_17718_TX = " %20.6f f1103
* f1104 = mwh_home_17718_TX; expected 11.239081744417373
scalar f1104 = f1102/f1103
display "mwh_home_17718_TX = " %20.6f f1104
* f1105 = s_17732_UT; expected 138127.0
quietly summarize value if role == "s_17732_UT"
scalar f1105 = r(sum)
display "s_17732_UT = " %20.6f f1105
* f1106 = c_17732_UT; expected 16588.0
quietly summarize value if role == "c_17732_UT"
scalar f1106 = r(sum)
display "c_17732_UT = " %20.6f f1106
* f1107 = mwh_home_17732_UT; expected 8.326923076923077
scalar f1107 = f1105/f1106
display "mwh_home_17732_UT = " %20.6f f1107
* f1108 = s_1775_MO; expected 298477.0
quietly summarize value if role == "s_1775_MO"
scalar f1108 = r(sum)
display "s_1775_MO = " %20.6f f1108
* f1109 = c_1775_MO; expected 21606.0
quietly summarize value if role == "c_1775_MO"
scalar f1109 = r(sum)
display "c_1775_MO = " %20.6f f1109
* f1110 = mwh_home_1775_MO; expected 13.814542256780523
scalar f1110 = f1108/f1109
display "mwh_home_1775_MO = " %20.6f f1110
* f1111 = s_1780_AL; expected 271178.0
quietly summarize value if role == "s_1780_AL"
scalar f1111 = r(sum)
display "s_1780_AL = " %20.6f f1111
* f1112 = c_1780_AL; expected 19934.0
quietly summarize value if role == "c_1780_AL"
scalar f1112 = r(sum)
display "c_1780_AL = " %20.6f f1112
* f1113 = mwh_home_1780_AL; expected 13.603792515300492
scalar f1113 = f1111/f1112
display "mwh_home_1780_AL = " %20.6f f1113
* f1114 = s_17828_IL; expected 615672.0
quietly summarize value if role == "s_17828_IL"
scalar f1114 = r(sum)
display "s_17828_IL = " %20.6f f1114
* f1115 = c_17828_IL; expected 59366.0
quietly summarize value if role == "c_17828_IL"
scalar f1115 = r(sum)
display "c_17828_IL = " %20.6f f1115
* f1116 = mwh_home_17828_IL; expected 10.370784624195668
scalar f1116 = f1114/f1115
display "mwh_home_17828_IL = " %20.6f f1116
* f1117 = s_17832_GA; expected 1642222.0
quietly summarize value if role == "s_17832_GA"
scalar f1117 = r(sum)
display "s_17832_GA = " %20.6f f1117
* f1118 = c_17832_GA; expected 106304.0
quietly summarize value if role == "c_17832_GA"
scalar f1118 = r(sum)
display "c_17832_GA = " %20.6f f1118
* f1119 = mwh_home_17832_GA; expected 15.44835565924142
scalar f1119 = f1117/f1118
display "mwh_home_17832_GA = " %20.6f f1119
* f1120 = s_17833_MO; expected 1099452.0
quietly summarize value if role == "s_17833_MO"
scalar f1120 = r(sum)
display "s_17833_MO = " %20.6f f1120
* f1121 = c_17833_MO; expected 105859.0
quietly summarize value if role == "c_17833_MO"
scalar f1121 = r(sum)
display "c_17833_MO = " %20.6f f1121
* f1122 = mwh_home_17833_MO; expected 10.386004024220897
scalar f1122 = f1120/f1121
display "mwh_home_17833_MO = " %20.6f f1122
* f1123 = s_17839_OR; expected 369353.0
quietly summarize value if role == "s_17839_OR"
scalar f1123 = r(sum)
display "s_17839_OR = " %20.6f f1123
* f1124 = c_17839_OR; expected 30212.0
quietly summarize value if role == "c_17839_OR"
scalar f1124 = r(sum)
display "c_17839_OR = " %20.6f f1124
* f1125 = mwh_home_17839_OR; expected 12.225374023566795
scalar f1125 = f1123/f1124
display "mwh_home_17839_OR = " %20.6f f1125
* f1126 = s_17845_UT; expected 103227.0
quietly summarize value if role == "s_17845_UT"
scalar f1126 = r(sum)
display "s_17845_UT = " %20.6f f1126
* f1127 = c_17845_UT; expected 10918.0
quietly summarize value if role == "c_17845_UT"
scalar f1127 = r(sum)
display "c_17845_UT = " %20.6f f1127
* f1128 = mwh_home_17845_UT; expected 9.454753617878733
scalar f1128 = f1126/f1127
display "mwh_home_17845_UT = " %20.6f f1128
* f1129 = s_17860_IL; expected 127091.0
quietly summarize value if role == "s_17860_IL"
scalar f1129 = r(sum)
display "s_17860_IL = " %20.6f f1129
* f1130 = c_17860_IL; expected 14901.0
quietly summarize value if role == "c_17860_IL"
scalar f1130 = r(sum)
display "c_17860_IL = " %20.6f f1130
* f1131 = mwh_home_17860_IL; expected 8.529024897657875
scalar f1131 = f1129/f1130
display "mwh_home_17860_IL = " %20.6f f1131
* f1132 = s_17874_UT; expected 319147.0
quietly summarize value if role == "s_17874_UT"
scalar f1132 = r(sum)
display "s_17874_UT = " %20.6f f1132
* f1133 = c_17874_UT; expected 28681.0
quietly summarize value if role == "c_17874_UT"
scalar f1133 = r(sum)
display "c_17874_UT = " %20.6f f1133
* f1134 = mwh_home_17874_UT; expected 11.127471148146856
scalar f1134 = f1132/f1133
display "mwh_home_17874_UT = " %20.6f f1134
* f1135 = s_18006_MS; expected 129115.0
quietly summarize value if role == "s_18006_MS"
scalar f1135 = r(sum)
display "s_18006_MS = " %20.6f f1135
* f1136 = c_18006_MS; expected 12799.0
quietly summarize value if role == "c_18006_MS"
scalar f1136 = r(sum)
display "c_18006_MS = " %20.6f f1136
* f1137 = mwh_home_18006_MS; expected 10.087897491991562
scalar f1137 = f1135/f1136
display "mwh_home_18006_MS = " %20.6f f1137
* f1138 = s_18019_MN; expected 397544.0
quietly summarize value if role == "s_18019_MN"
scalar f1138 = r(sum)
display "s_18019_MN = " %20.6f f1138
* f1139 = c_18019_MN; expected 26275.0
quietly summarize value if role == "c_18019_MN"
scalar f1139 = r(sum)
display "c_18019_MN = " %20.6f f1139
* f1140 = mwh_home_18019_MN; expected 15.130123691722169
scalar f1140 = f1138/f1139
display "mwh_home_18019_MN = " %20.6f f1140
* f1141 = s_18022_NC; expected 136159.0
quietly summarize value if role == "s_18022_NC"
scalar f1141 = r(sum)
display "s_18022_NC = " %20.6f f1141
* f1142 = c_18022_NC; expected 12442.0
quietly summarize value if role == "c_18022_NC"
scalar f1142 = r(sum)
display "c_18022_NC = " %20.6f f1142
* f1143 = mwh_home_18022_NC; expected 10.943497829930878
scalar f1143 = f1141/f1142
display "mwh_home_18022_NC = " %20.6f f1143
* f1144 = s_18047_MN; expected 126805.0
quietly summarize value if role == "s_18047_MN"
scalar f1144 = r(sum)
display "s_18047_MN = " %20.6f f1144
* f1145 = c_18047_MN; expected 10788.0
quietly summarize value if role == "c_18047_MN"
scalar f1145 = r(sum)
display "c_18047_MN = " %20.6f f1145
* f1146 = mwh_home_18047_MN; expected 11.75426399703374
scalar f1146 = f1144/f1145
display "mwh_home_18047_MN = " %20.6f f1146
* f1147 = s_18085_OH; expected 1596009.0
quietly summarize value if role == "s_18085_OH"
scalar f1147 = r(sum)
display "s_18085_OH = " %20.6f f1147
* f1148 = c_18085_OH; expected 118458.0
quietly summarize value if role == "c_18085_OH"
scalar f1148 = r(sum)
display "c_18085_OH = " %20.6f f1148
* f1149 = mwh_home_18085_OH; expected 13.473205693157068
scalar f1149 = f1147/f1148
display "mwh_home_18085_OH = " %20.6f f1149
* f1150 = s_18125_OK; expected 207058.0
quietly summarize value if role == "s_18125_OK"
scalar f1150 = r(sum)
display "s_18125_OK = " %20.6f f1150
* f1151 = c_18125_OK; expected 19604.0
quietly summarize value if role == "c_18125_OK"
scalar f1151 = r(sum)
display "c_18125_OK = " %20.6f f1151
* f1152 = mwh_home_18125_OK; expected 10.562028157518874
scalar f1152 = f1150/f1151
display "mwh_home_18125_OK = " %20.6f f1152
* f1153 = s_18203_AL; expected 419853.0
quietly summarize value if role == "s_18203_AL"
scalar f1153 = r(sum)
display "s_18203_AL = " %20.6f f1153
* f1154 = c_18203_AL; expected 30157.0
quietly summarize value if role == "c_18203_AL"
scalar f1154 = r(sum)
display "c_18203_AL = " %20.6f f1154
* f1155 = mwh_home_18203_AL; expected 13.92224027588951
scalar f1155 = f1153/f1154
display "mwh_home_18203_AL = " %20.6f f1155
* f1156 = s_18280_AZ; expected 407882.0
quietly summarize value if role == "s_18280_AZ"
scalar f1156 = r(sum)
display "s_18280_AZ = " %20.6f f1156
* f1157 = c_18280_AZ; expected 46398.0
quietly summarize value if role == "c_18280_AZ"
scalar f1157 = r(sum)
display "c_18280_AZ = " %20.6f f1157
* f1158 = mwh_home_18280_AZ; expected 8.790939264623475
scalar f1158 = f1156/f1157
display "mwh_home_18280_AZ = " %20.6f f1158
* f1159 = s_18304_FL; expected 2912374.0
quietly summarize value if role == "s_18304_FL"
scalar f1159 = r(sum)
display "s_18304_FL = " %20.6f f1159
* f1160 = c_18304_FL; expected 240241.0
quietly summarize value if role == "c_18304_FL"
scalar f1160 = r(sum)
display "c_18304_FL = " %20.6f f1160
* f1161 = mwh_home_18304_FL; expected 12.122718436902943
scalar f1161 = f1159/f1160
display "mwh_home_18304_FL = " %20.6f f1161
* f1162 = s_18305_GA; expected 236883.0
quietly summarize value if role == "s_18305_GA"
scalar f1162 = r(sum)
display "s_18305_GA = " %20.6f f1162
* f1163 = c_18305_GA; expected 15145.0
quietly summarize value if role == "c_18305_GA"
scalar f1163 = r(sum)
display "c_18305_GA = " %20.6f f1163
* f1164 = mwh_home_18305_GA; expected 15.641003631561572
scalar f1164 = f1162/f1163
display "mwh_home_18305_GA = " %20.6f f1164
* f1165 = s_18312_WI; expected 125279.0
quietly summarize value if role == "s_18312_WI"
scalar f1165 = r(sum)
display "s_18312_WI = " %20.6f f1165
* f1166 = c_18312_WI; expected 17082.0
quietly summarize value if role == "c_18312_WI"
scalar f1166 = r(sum)
display "c_18312_WI = " %20.6f f1166
* f1167 = mwh_home_18312_WI; expected 7.333977286032081
scalar f1167 = f1165/f1166
display "mwh_home_18312_WI = " %20.6f f1167
* f1168 = s_18336_WI; expected 88466.0
quietly summarize value if role == "s_18336_WI"
scalar f1168 = r(sum)
display "s_18336_WI = " %20.6f f1168
* f1169 = c_18336_WI; expected 13290.0
quietly summarize value if role == "c_18336_WI"
scalar f1169 = r(sum)
display "c_18336_WI = " %20.6f f1169
* f1170 = mwh_home_18336_WI; expected 6.656583897667419
scalar f1170 = f1168/f1169
display "mwh_home_18336_WI = " %20.6f f1170
* f1171 = s_18339_NC; expected 359685.0
quietly summarize value if role == "s_18339_NC"
scalar f1171 = r(sum)
display "s_18339_NC = " %20.6f f1171
* f1172 = c_18339_NC; expected 28296.0
quietly summarize value if role == "c_18339_NC"
scalar f1172 = r(sum)
display "c_18339_NC = " %20.6f f1172
* f1173 = mwh_home_18339_NC; expected 12.711513994910941
scalar f1173 = f1171/f1172
display "mwh_home_18339_NC = " %20.6f f1173
* f1174 = s_18360_FL; expected 349516.0
quietly summarize value if role == "s_18360_FL"
scalar f1174 = r(sum)
display "s_18360_FL = " %20.6f f1174
* f1175 = c_18360_FL; expected 26174.0
quietly summarize value if role == "c_18360_FL"
scalar f1175 = r(sum)
display "c_18360_FL = " %20.6f f1175
* f1176 = mwh_home_18360_FL; expected 13.353556964927026
scalar f1176 = f1174/f1175
display "mwh_home_18360_FL = " %20.6f f1176
* f1177 = s_18429_WA; expected 1957075.0
quietly summarize value if role == "s_18429_WA"
scalar f1177 = r(sum)
display "s_18429_WA = " %20.6f f1177
* f1178 = c_18429_WA; expected 177554.0
quietly summarize value if role == "c_18429_WA"
scalar f1178 = r(sum)
display "c_18429_WA = " %20.6f f1178
* f1179 = mwh_home_18429_WA; expected 11.022421347871633
scalar f1179 = f1177/f1178
display "mwh_home_18429_WA = " %20.6f f1179
* f1180 = s_18445_FL; expected 1187891.0
quietly summarize value if role == "s_18445_FL"
scalar f1180 = r(sum)
display "s_18445_FL = " %20.6f f1180
* f1181 = c_18445_FL; expected 105945.0
quietly summarize value if role == "c_18445_FL"
scalar f1181 = r(sum)
display "c_18445_FL = " %20.6f f1181
* f1182 = mwh_home_18445_FL; expected 11.212336589739959
scalar f1182 = f1180/f1181
display "mwh_home_18445_FL = " %20.6f f1182
* f1183 = s_18447_MS; expected 343853.0
quietly summarize value if role == "s_18447_MS"
scalar f1183 = r(sum)
display "s_18447_MS = " %20.6f f1183
* f1184 = c_18447_MS; expected 21509.0
quietly summarize value if role == "c_18447_MS"
scalar f1184 = r(sum)
display "c_18447_MS = " %20.6f f1184
* f1185 = mwh_home_18447_MS; expected 15.986470779673626
scalar f1185 = f1183/f1184
display "mwh_home_18447_MS = " %20.6f f1185
* f1186 = s_18449_FL; expected 743970.0
quietly summarize value if role == "s_18449_FL"
scalar f1186 = r(sum)
display "s_18449_FL = " %20.6f f1186
* f1187 = c_18449_FL; expected 54454.0
quietly summarize value if role == "c_18449_FL"
scalar f1187 = r(sum)
display "c_18449_FL = " %20.6f f1187
* f1188 = mwh_home_18449_FL; expected 13.662357218937084
scalar f1188 = f1186/f1187
display "mwh_home_18449_FL = " %20.6f f1188
* f1189 = s_18454_FL; expected 10308608.0
quietly summarize value if role == "s_18454_FL"
scalar f1189 = r(sum)
display "s_18454_FL = " %20.6f f1189
* f1190 = c_18454_FL; expected 768806.0
quietly summarize value if role == "c_18454_FL"
scalar f1190 = r(sum)
display "c_18454_FL = " %20.6f f1190
* f1191 = mwh_home_18454_FL; expected 13.408594625952452
scalar f1191 = f1189/f1190
display "mwh_home_18454_FL = " %20.6f f1191
* f1192 = s_18488_MA; expected 290785.0
quietly summarize value if role == "s_18488_MA"
scalar f1192 = r(sum)
display "s_18488_MA = " %20.6f f1192
* f1193 = c_18488_MA; expected 34952.0
quietly summarize value if role == "c_18488_MA"
scalar f1193 = r(sum)
display "c_18488_MA = " %20.6f f1193
* f1194 = mwh_home_18488_MA; expected 8.319552529182879
scalar f1194 = f1192/f1193
display "mwh_home_18488_MA = " %20.6f f1194
* f1195 = s_18498_KY; expected 320646.0
quietly summarize value if role == "s_18498_KY"
scalar f1195 = r(sum)
display "s_18498_KY = " %20.6f f1195
* f1196 = c_18498_KY; expected 24888.0
quietly summarize value if role == "c_18498_KY"
scalar f1196 = r(sum)
display "c_18498_KY = " %20.6f f1196
* f1197 = mwh_home_18498_KY; expected 12.883558341369335
scalar f1197 = f1195/f1196
display "mwh_home_18498_KY = " %20.6f f1197
* f1198 = s_18499_GA; expected 150397.0
quietly summarize value if role == "s_18499_GA"
scalar f1198 = r(sum)
display "s_18499_GA = " %20.6f f1198
* f1199 = c_18499_GA; expected 13680.0
quietly summarize value if role == "c_18499_GA"
scalar f1199 = r(sum)
display "c_18499_GA = " %20.6f f1199
* f1200 = mwh_home_18499_GA; expected 10.993932748538011
scalar f1200 = f1198/f1199
display "mwh_home_18499_GA = " %20.6f f1200
* f1201 = s_18643_TN; expected 226077.0
quietly summarize value if role == "s_18643_TN"
scalar f1201 = r(sum)
display "s_18643_TN = " %20.6f f1201
* f1202 = c_18643_TN; expected 16919.0
quietly summarize value if role == "c_18643_TN"
scalar f1202 = r(sum)
display "c_18643_TN = " %20.6f f1202
* f1203 = mwh_home_18643_TN; expected 13.362314557597967
scalar f1203 = f1201/f1202
display "mwh_home_18643_TN = " %20.6f f1203
* f1204 = s_18848_GA; expected 197747.0
quietly summarize value if role == "s_18848_GA"
scalar f1204 = r(sum)
display "s_18848_GA = " %20.6f f1204
* f1205 = c_18848_GA; expected 14275.0
quietly summarize value if role == "c_18848_GA"
scalar f1205 = r(sum)
display "c_18848_GA = " %20.6f f1205
* f1206 = mwh_home_18848_GA; expected 13.852679509632225
scalar f1206 = f1204/f1205
display "mwh_home_18848_GA = " %20.6f f1206
* f1207 = s_1884_MN; expected 217093.0
quietly summarize value if role == "s_1884_MN"
scalar f1207 = r(sum)
display "s_1884_MN = " %20.6f f1207
* f1208 = c_1884_MN; expected 18500.0
quietly summarize value if role == "c_1884_MN"
scalar f1208 = r(sum)
display "c_1884_MN = " %20.6f f1208
* f1209 = mwh_home_1884_MN; expected 11.734756756756756
scalar f1209 = f1207/f1208
display "mwh_home_1884_MN = " %20.6f f1209
* f1210 = s_1886_KY; expected 923610.0
quietly summarize value if role == "s_1886_KY"
scalar f1210 = r(sum)
display "s_1886_KY = " %20.6f f1210
* f1211 = c_1886_KY; expected 61870.0
quietly summarize value if role == "c_1886_KY"
scalar f1211 = r(sum)
display "c_1886_KY = " %20.6f f1211
* f1212 = mwh_home_1886_KY; expected 14.928236625181833
scalar f1212 = f1210/f1211
display "mwh_home_1886_KY = " %20.6f f1212
* f1213 = s_1889_NC; expected 784121.0
quietly summarize value if role == "s_1889_NC"
scalar f1213 = r(sum)
display "s_1889_NC = " %20.6f f1213
* f1214 = c_1889_NC; expected 72320.0
quietly summarize value if role == "c_1889_NC"
scalar f1214 = r(sum)
display "c_1889_NC = " %20.6f f1214
* f1215 = mwh_home_1889_NC; expected 10.842381084070796
scalar f1215 = f1213/f1214
display "mwh_home_1889_NC = " %20.6f f1215
* f1216 = s_1890_SC; expected 822910.0
quietly summarize value if role == "s_1890_SC"
scalar f1216 = r(sum)
display "s_1890_SC = " %20.6f f1216
* f1217 = c_1890_SC; expected 68647.0
quietly summarize value if role == "c_1890_SC"
scalar f1217 = r(sum)
display "c_1890_SC = " %20.6f f1217
* f1218 = mwh_home_1890_SC; expected 11.987559543752823
scalar f1218 = f1216/f1217
display "mwh_home_1890_SC = " %20.6f f1218
* f1219 = s_18917_OR; expected 244979.0
quietly summarize value if role == "s_18917_OR"
scalar f1219 = r(sum)
display "s_18917_OR = " %20.6f f1219
* f1220 = c_18917_OR; expected 20263.0
quietly summarize value if role == "c_18917_OR"
scalar f1220 = r(sum)
display "c_18917_OR = " %20.6f f1220
* f1221 = mwh_home_18917_OR; expected 12.089966934807284
scalar f1221 = f1219/f1220
display "mwh_home_18917_OR = " %20.6f f1221
* f1222 = s_1891_GA; expected 353452.0
quietly summarize value if role == "s_1891_GA"
scalar f1222 = r(sum)
display "s_1891_GA = " %20.6f f1222
* f1223 = c_1891_GA; expected 30863.0
quietly summarize value if role == "c_1891_GA"
scalar f1223 = r(sum)
display "c_1891_GA = " %20.6f f1223
* f1224 = mwh_home_1891_GA; expected 11.452289148818974
scalar f1224 = f1222/f1223
display "mwh_home_1891_GA = " %20.6f f1224
* f1225 = s_1891_NC; expected 184370.0
quietly summarize value if role == "s_1891_NC"
scalar f1225 = r(sum)
display "s_1891_NC = " %20.6f f1225
* f1226 = c_1891_NC; expected 16040.0
quietly summarize value if role == "c_1891_NC"
scalar f1226 = r(sum)
display "c_1891_NC = " %20.6f f1226
* f1227 = mwh_home_1891_NC; expected 11.49438902743142
scalar f1227 = f1225/f1226
display "mwh_home_1891_NC = " %20.6f f1227
* f1228 = s_1892_TX; expected 1777035.0
quietly summarize value if role == "s_1892_TX"
scalar f1228 = r(sum)
display "s_1892_TX = " %20.6f f1228
* f1229 = c_1892_TX; expected 119030.0
quietly summarize value if role == "c_1892_TX"
scalar f1229 = r(sum)
display "c_1892_TX = " %20.6f f1229
* f1230 = mwh_home_1892_TX; expected 14.929303536923465
scalar f1230 = f1228/f1229
display "mwh_home_1892_TX = " %20.6f f1230
* f1231 = s_18940_IN; expected 352997.0
quietly summarize value if role == "s_18940_IN"
scalar f1231 = r(sum)
display "s_18940_IN = " %20.6f f1231
* f1232 = c_18940_IN; expected 29540.0
quietly summarize value if role == "c_18940_IN"
scalar f1232 = r(sum)
display "c_18940_IN = " %20.6f f1232
* f1233 = mwh_home_18940_IN; expected 11.949796885578877
scalar f1233 = f1231/f1232
display "mwh_home_18940_IN = " %20.6f f1233
* f1234 = s_18943_MS; expected 144690.0
quietly summarize value if role == "s_18943_MS"
scalar f1234 = r(sum)
display "s_18943_MS = " %20.6f f1234
* f1235 = c_18943_MS; expected 10534.0
quietly summarize value if role == "c_18943_MS"
scalar f1235 = r(sum)
display "c_18943_MS = " %20.6f f1235
* f1236 = mwh_home_18943_MS; expected 13.735523068160242
scalar f1236 = f1234/f1235
display "mwh_home_18943_MS = " %20.6f f1236
* f1237 = s_18951_MS; expected 148569.0
quietly summarize value if role == "s_18951_MS"
scalar f1237 = r(sum)
display "s_18951_MS = " %20.6f f1237
* f1238 = c_18951_MS; expected 10997.0
quietly summarize value if role == "c_18951_MS"
scalar f1238 = r(sum)
display "c_18951_MS = " %20.6f f1238
* f1239 = mwh_home_18951_MS; expected 13.509957261071202
scalar f1239 = f1237/f1238
display "mwh_home_18951_MS = " %20.6f f1239
* f1240 = s_18955_IL; expected 241343.0
quietly summarize value if role == "s_18955_IL"
scalar f1240 = r(sum)
display "s_18955_IL = " %20.6f f1240
* f1241 = c_18955_IL; expected 16203.0
quietly summarize value if role == "c_18955_IL"
scalar f1241 = r(sum)
display "c_18955_IL = " %20.6f f1241
* f1242 = mwh_home_18955_IL; expected 14.894957723878294
scalar f1242 = f1240/f1241
display "mwh_home_18955_IL = " %20.6f f1242
* f1243 = s_18956_GA; expected 301753.0
quietly summarize value if role == "s_18956_GA"
scalar f1243 = r(sum)
display "s_18956_GA = " %20.6f f1243
* f1244 = c_18956_GA; expected 21329.0
quietly summarize value if role == "c_18956_GA"
scalar f1244 = r(sum)
display "c_18956_GA = " %20.6f f1244
* f1245 = mwh_home_18956_GA; expected 14.147545595199025
scalar f1245 = f1243/f1244
display "mwh_home_18956_GA = " %20.6f f1245
* f1246 = s_18957_NC; expected 356152.0
quietly summarize value if role == "s_18957_NC"
scalar f1246 = r(sum)
display "s_18957_NC = " %20.6f f1246
* f1247 = c_18957_NC; expected 22887.0
quietly summarize value if role == "c_18957_NC"
scalar f1247 = r(sum)
display "c_18957_NC = " %20.6f f1247
* f1248 = mwh_home_18957_NC; expected 15.561323021802771
scalar f1248 = f1246/f1247
display "mwh_home_18957_NC = " %20.6f f1248
* f1249 = s_18976_TX; expected 1272952.0
quietly summarize value if role == "s_18976_TX"
scalar f1249 = r(sum)
display "s_18976_TX = " %20.6f f1249
* f1250 = c_18976_TX; expected 82224.0
quietly summarize value if role == "c_18976_TX"
scalar f1250 = r(sum)
display "c_18976_TX = " %20.6f f1250
* f1251 = mwh_home_18976_TX; expected 15.481513913212687
scalar f1251 = f1249/f1250
display "mwh_home_18976_TX = " %20.6f f1251
* f1252 = s_18997_OH; expected 795536.0
quietly summarize value if role == "s_18997_OH"
scalar f1252 = r(sum)
display "s_18997_OH = " %20.6f f1252
* f1253 = c_18997_OH; expected 85959.0
quietly summarize value if role == "c_18997_OH"
scalar f1253 = r(sum)
display "c_18997_OH = " %20.6f f1253
* f1254 = mwh_home_18997_OH; expected 9.254830791423819
scalar f1254 = f1252/f1253
display "mwh_home_18997_OH = " %20.6f f1254
* f1255 = s_19007_MS; expected 574277.0
quietly summarize value if role == "s_19007_MS"
scalar f1255 = r(sum)
display "s_19007_MS = " %20.6f f1255
* f1256 = c_19007_MS; expected 37347.0
quietly summarize value if role == "c_19007_MS"
scalar f1256 = r(sum)
display "c_19007_MS = " %20.6f f1256
* f1257 = mwh_home_19007_MS; expected 15.37679063914103
scalar f1257 = f1255/f1256
display "mwh_home_19007_MS = " %20.6f f1257
* f1258 = s_19108_NC; expected 257267.0
quietly summarize value if role == "s_19108_NC"
scalar f1258 = r(sum)
display "s_19108_NC = " %20.6f f1258
* f1259 = c_19108_NC; expected 21906.0
quietly summarize value if role == "c_19108_NC"
scalar f1259 = r(sum)
display "c_19108_NC = " %20.6f f1259
* f1260 = mwh_home_19108_NC; expected 11.744134027207158
scalar f1260 = f1258/f1259
display "mwh_home_19108_NC = " %20.6f f1260
* f1261 = s_19125_MI; expected 63655.0
quietly summarize value if role == "s_19125_MI"
scalar f1261 = r(sum)
display "s_19125_MI = " %20.6f f1261
* f1262 = c_19125_MI; expected 10097.0
quietly summarize value if role == "c_19125_MI"
scalar f1262 = r(sum)
display "c_19125_MI = " %20.6f f1262
* f1263 = mwh_home_19125_MI; expected 6.304347826086956
scalar f1263 = f1261/f1262
display "mwh_home_19125_MI = " %20.6f f1263
* f1264 = s_19154_GA; expected 165105.0
quietly summarize value if role == "s_19154_GA"
scalar f1264 = r(sum)
display "s_19154_GA = " %20.6f f1264
* f1265 = c_19154_GA; expected 13218.0
quietly summarize value if role == "c_19154_GA"
scalar f1265 = r(sum)
display "c_19154_GA = " %20.6f f1265
* f1266 = mwh_home_19154_GA; expected 12.490921470721743
scalar f1266 = f1264/f1265
display "mwh_home_19154_GA = " %20.6f f1266
* f1267 = s_19156_WY; expected 215748.0
quietly summarize value if role == "s_19156_WY"
scalar f1267 = r(sum)
display "s_19156_WY = " %20.6f f1267
* f1268 = c_19156_WY; expected 15548.0
quietly summarize value if role == "c_19156_WY"
scalar f1268 = r(sum)
display "c_19156_WY = " %20.6f f1268
* f1269 = mwh_home_19156_WY; expected 13.876254180602007
scalar f1269 = f1267/f1268
display "mwh_home_19156_WY = " %20.6f f1269
* f1270 = s_19157_MN; expected 180276.0
quietly summarize value if role == "s_19157_MN"
scalar f1270 = r(sum)
display "s_19157_MN = " %20.6f f1270
* f1271 = c_19157_MN; expected 15320.0
quietly summarize value if role == "c_19157_MN"
scalar f1271 = r(sum)
display "c_19157_MN = " %20.6f f1271
* f1272 = mwh_home_19157_MN; expected 11.767362924281985
scalar f1272 = f1270/f1271
display "mwh_home_19157_MN = " %20.6f f1272
* f1273 = s_19159_TX; expected 2137727.0
quietly summarize value if role == "s_19159_TX"
scalar f1273 = r(sum)
display "s_19159_TX = " %20.6f f1273
* f1274 = c_19159_TX; expected 117857.0
quietly summarize value if role == "c_19159_TX"
scalar f1274 = r(sum)
display "c_19159_TX = " %20.6f f1274
* f1275 = mwh_home_19159_TX; expected 18.13831168280204
scalar f1275 = f1273/f1274
display "mwh_home_19159_TX = " %20.6f f1275
* f1276 = s_19160_OK; expected 127426.0
quietly summarize value if role == "s_19160_OK"
scalar f1276 = r(sum)
display "s_19160_OK = " %20.6f f1276
* f1277 = c_19160_OK; expected 15072.0
quietly summarize value if role == "c_19160_OK"
scalar f1277 = r(sum)
display "c_19160_OK = " %20.6f f1277
* f1278 = mwh_home_19160_OK; expected 8.454485138004246
scalar f1278 = f1276/f1277
display "mwh_home_19160_OK = " %20.6f f1278
* f1279 = s_19161_FL; expected 188501.0
quietly summarize value if role == "s_19161_FL"
scalar f1279 = r(sum)
display "s_19161_FL = " %20.6f f1279
* f1280 = c_19161_FL; expected 18085.0
quietly summarize value if role == "c_19161_FL"
scalar f1280 = r(sum)
display "c_19161_FL = " %20.6f f1280
* f1281 = mwh_home_19161_FL; expected 10.423057782692839
scalar f1281 = f1279/f1280
display "mwh_home_19161_FL = " %20.6f f1281
* f1282 = s_19162_KY; expected 296634.0
quietly summarize value if role == "s_19162_KY"
scalar f1282 = r(sum)
display "s_19162_KY = " %20.6f f1282
* f1283 = c_19162_KY; expected 20632.0
quietly summarize value if role == "c_19162_KY"
scalar f1283 = r(sum)
display "c_19162_KY = " %20.6f f1283
* f1284 = mwh_home_19162_KY; expected 14.377374951531602
scalar f1284 = f1282/f1283
display "mwh_home_19162_KY = " %20.6f f1284
* f1285 = s_19162_TN; expected 391398.0
quietly summarize value if role == "s_19162_TN"
scalar f1285 = r(sum)
display "s_19162_TN = " %20.6f f1285
* f1286 = c_19162_TN; expected 25085.0
quietly summarize value if role == "c_19162_TN"
scalar f1286 = r(sum)
display "c_19162_TN = " %20.6f f1286
* f1287 = mwh_home_19162_TN; expected 15.602870241179987
scalar f1287 = f1285/f1286
display "mwh_home_19162_TN = " %20.6f f1287
* f1288 = s_19189_AZ; expected 594182.0
quietly summarize value if role == "s_19189_AZ"
scalar f1288 = r(sum)
display "s_19189_AZ = " %20.6f f1288
* f1289 = c_19189_AZ; expected 53721.0
quietly summarize value if role == "c_19189_AZ"
scalar f1289 = r(sum)
display "c_19189_AZ = " %20.6f f1289
* f1290 = mwh_home_19189_AZ; expected 11.06051637162376
scalar f1290 = f1288/f1289
display "mwh_home_19189_AZ = " %20.6f f1290
* f1291 = s_19219_GA; expected 482339.0
quietly summarize value if role == "s_19219_GA"
scalar f1291 = r(sum)
display "s_19219_GA = " %20.6f f1291
* f1292 = c_19219_GA; expected 32557.0
quietly summarize value if role == "c_19219_GA"
scalar f1292 = r(sum)
display "c_19219_GA = " %20.6f f1292
* f1293 = mwh_home_19219_GA; expected 14.815216389716497
scalar f1293 = f1291/f1292
display "mwh_home_19219_GA = " %20.6f f1293
* f1294 = s_19273_MS; expected 139893.0
quietly summarize value if role == "s_19273_MS"
scalar f1294 = r(sum)
display "s_19273_MS = " %20.6f f1294
* f1295 = c_19273_MS; expected 10646.0
quietly summarize value if role == "c_19273_MS"
scalar f1295 = r(sum)
display "c_19273_MS = " %20.6f f1295
* f1296 = mwh_home_19273_MS; expected 13.14042832988916
scalar f1296 = f1294/f1295
display "mwh_home_19273_MS = " %20.6f f1296
* f1297 = s_19281_CA; expected 790927.0
quietly summarize value if role == "s_19281_CA"
scalar f1297 = r(sum)
display "s_19281_CA = " %20.6f f1297
* f1298 = c_19281_CA; expected 80976.0
quietly summarize value if role == "c_19281_CA"
scalar f1298 = r(sum)
display "c_19281_CA = " %20.6f f1298
* f1299 = mwh_home_19281_CA; expected 9.7674249160245
scalar f1299 = f1297/f1298
display "mwh_home_19281_CA = " %20.6f f1299
* f1300 = s_19293_SD; expected 293387.0
quietly summarize value if role == "s_19293_SD"
scalar f1300 = r(sum)
display "s_19293_SD = " %20.6f f1300
* f1301 = c_19293_SD; expected 20959.0
quietly summarize value if role == "c_19293_SD"
scalar f1301 = r(sum)
display "c_19293_SD = " %20.6f f1301
* f1302 = mwh_home_19293_SD; expected 13.998139224199628
scalar f1302 = f1300/f1301
display "mwh_home_19293_SD = " %20.6f f1302
* f1303 = s_19325_OR; expected 182705.0
quietly summarize value if role == "s_19325_OR"
scalar f1303 = r(sum)
display "s_19325_OR = " %20.6f f1303
* f1304 = c_19325_OR; expected 12784.0
quietly summarize value if role == "c_19325_OR"
scalar f1304 = r(sum)
display "c_19325_OR = " %20.6f f1304
* f1305 = mwh_home_19325_OR; expected 14.291692740926157
scalar f1305 = f1303/f1304
display "mwh_home_19325_OR = " %20.6f f1305
* f1306 = s_19390_PA; expected 561450.0
quietly summarize value if role == "s_19390_PA"
scalar f1306 = r(sum)
display "s_19390_PA = " %20.6f f1306
* f1307 = c_19390_PA; expected 54721.0
quietly summarize value if role == "c_19390_PA"
scalar f1307 = r(sum)
display "c_19390_PA = " %20.6f f1307
* f1308 = mwh_home_19390_PA; expected 10.260229162478756
scalar f1308 = f1306/f1307
display "mwh_home_19390_PA = " %20.6f f1308
* f1309 = s_19396_MI; expected 230378.0
quietly summarize value if role == "s_19396_MI"
scalar f1309 = r(sum)
display "s_19396_MI = " %20.6f f1309
* f1310 = c_19396_MI; expected 23136.0
quietly summarize value if role == "c_19396_MI"
scalar f1310 = r(sum)
display "c_19396_MI = " %20.6f f1310
* f1311 = mwh_home_19396_MI; expected 9.957555325034578
scalar f1311 = f1309/f1310
display "mwh_home_19396_MI = " %20.6f f1311
* f1312 = s_19435_NC; expected 1271921.0
quietly summarize value if role == "s_19435_NC"
scalar f1312 = r(sum)
display "s_19435_NC = " %20.6f f1312
* f1313 = c_19435_NC; expected 86852.0
quietly summarize value if role == "c_19435_NC"
scalar f1313 = r(sum)
display "c_19435_NC = " %20.6f f1313
* f1314 = mwh_home_19435_NC; expected 14.64469442269608
scalar f1314 = f1312/f1313
display "mwh_home_19435_NC = " %20.6f f1314
* f1315 = s_19436_MO; expected 13633524.0
quietly summarize value if role == "s_19436_MO"
scalar f1315 = r(sum)
display "s_19436_MO = " %20.6f f1315
* f1316 = c_19436_MO; expected 1100654.0
quietly summarize value if role == "c_19436_MO"
scalar f1316 = r(sum)
display "c_19436_MO = " %20.6f f1316
* f1317 = mwh_home_19436_MO; expected 12.386748242408604
scalar f1317 = f1315/f1316
display "mwh_home_19436_MO = " %20.6f f1317
* f1318 = s_19446_KY; expected 1566371.0
quietly summarize value if role == "s_19446_KY"
scalar f1318 = r(sum)
display "s_19446_KY = " %20.6f f1318
* f1319 = c_19446_KY; expected 140950.0
quietly summarize value if role == "c_19446_KY"
scalar f1319 = r(sum)
display "c_19446_KY = " %20.6f f1319
* f1320 = mwh_home_19446_KY; expected 11.11295494856332
scalar f1320 = f1318/f1319
display "mwh_home_19446_KY = " %20.6f f1320
* f1321 = s_19490_TX; expected 1420811.0
quietly summarize value if role == "s_19490_TX"
scalar f1321 = r(sum)
display "s_19490_TX = " %20.6f f1321
* f1322 = c_19490_TX; expected 91268.0
quietly summarize value if role == "c_19490_TX"
scalar f1322 = r(sum)
display "c_19490_TX = " %20.6f f1322
* f1323 = mwh_home_19490_TX; expected 15.56746066529342
scalar f1323 = f1321/f1322
display "mwh_home_19490_TX = " %20.6f f1323
* f1324 = s_19497_CT; expected 1617881.0
quietly summarize value if role == "s_19497_CT"
scalar f1324 = r(sum)
display "s_19497_CT = " %20.6f f1324
* f1325 = c_19497_CT; expected 261151.0
quietly summarize value if role == "c_19497_CT"
scalar f1325 = r(sum)
display "c_19497_CT = " %20.6f f1325
* f1326 = mwh_home_19497_CT; expected 6.195193585320371
scalar f1326 = f1324/f1325
display "mwh_home_19497_CT = " %20.6f f1326
* f1327 = s_19499_CO; expected 985819.0
quietly summarize value if role == "s_19499_CO"
scalar f1327 = r(sum)
display "s_19499_CO = " %20.6f f1327
* f1328 = c_19499_CO; expected 103104.0
quietly summarize value if role == "c_19499_CO"
scalar f1328 = r(sum)
display "c_19499_CO = " %20.6f f1328
* f1329 = mwh_home_19499_CO; expected 9.561404019242707
scalar f1329 = f1327/f1328
display "mwh_home_19499_CO = " %20.6f f1329
* f1330 = s_19501_OH; expected 175865.0
quietly summarize value if role == "s_19501_OH"
scalar f1330 = r(sum)
display "s_19501_OH = " %20.6f f1330
* f1331 = c_19501_OH; expected 12392.0
quietly summarize value if role == "c_19501_OH"
scalar f1331 = r(sum)
display "c_19501_OH = " %20.6f f1331
* f1332 = mwh_home_19501_OH; expected 14.191817301484829
scalar f1332 = f1330/f1331
display "mwh_home_19501_OH = " %20.6f f1332
* f1333 = s_19545_SD; expected 568047.0
quietly summarize value if role == "s_19545_SD"
scalar f1333 = r(sum)
display "s_19545_SD = " %20.6f f1333
* f1334 = c_19545_SD; expected 67608.0
quietly summarize value if role == "c_19545_SD"
scalar f1334 = r(sum)
display "c_19545_SD = " %20.6f f1334
* f1335 = mwh_home_19545_SD; expected 8.402067802626908
scalar f1335 = f1333/f1334
display "mwh_home_19545_SD = " %20.6f f1335
* f1336 = s_19547_HI; expected 1556303.0
quietly summarize value if role == "s_19547_HI"
scalar f1336 = r(sum)
display "s_19547_HI = " %20.6f f1336
* f1337 = c_19547_HI; expected 276853.0
quietly summarize value if role == "c_19547_HI"
scalar f1337 = r(sum)
display "c_19547_HI = " %20.6f f1337
* f1338 = mwh_home_19547_HI; expected 5.6214055834684835
scalar f1338 = f1336/f1337
display "mwh_home_19547_HI = " %20.6f f1338
* f1339 = s_19558_AK; expected 171561.0
quietly summarize value if role == "s_19558_AK"
scalar f1339 = r(sum)
display "s_19558_AK = " %20.6f f1339
* f1340 = c_19558_AK; expected 30143.0
quietly summarize value if role == "c_19558_AK"
scalar f1340 = r(sum)
display "c_19558_AK = " %20.6f f1340
* f1341 = mwh_home_19558_AK; expected 5.691570182131838
scalar f1341 = f1339/f1340
display "mwh_home_19558_AK = " %20.6f f1341
* f1342 = s_19574_TN; expected 674267.0
quietly summarize value if role == "s_19574_TN"
scalar f1342 = r(sum)
display "s_19574_TN = " %20.6f f1342
* f1343 = c_19574_TN; expected 45862.0
quietly summarize value if role == "c_19574_TN"
scalar f1343 = r(sum)
display "c_19574_TN = " %20.6f f1343
* f1344 = mwh_home_19574_TN; expected 14.702084514412803
scalar f1344 = f1342/f1343
display "mwh_home_19574_TN = " %20.6f f1344
* f1345 = s_19578_MI; expected 256185.0
quietly summarize value if role == "s_19578_MI"
scalar f1345 = r(sum)
display "s_19578_MI = " %20.6f f1345
* f1346 = c_19578_MI; expected 47805.0
quietly summarize value if role == "c_19578_MI"
scalar f1346 = r(sum)
display "c_19578_MI = " %20.6f f1346
* f1347 = mwh_home_19578_MI; expected 5.358958267963602
scalar f1347 = f1345/f1346
display "mwh_home_19578_MI = " %20.6f f1347
* f1348 = s_19579_TX; expected 651878.0
quietly summarize value if role == "s_19579_TX"
scalar f1348 = r(sum)
display "s_19579_TX = " %20.6f f1348
* f1349 = c_19579_TX; expected 44971.0
quietly summarize value if role == "c_19579_TX"
scalar f1349 = r(sum)
display "c_19579_TX = " %20.6f f1349
* f1350 = mwh_home_19579_TX; expected 14.495519334682351
scalar f1350 = f1348/f1349
display "mwh_home_19579_TX = " %20.6f f1350
* f1351 = s_195_AL; expected 18189758.0
quietly summarize value if role == "s_195_AL"
scalar f1351 = r(sum)
display "s_195_AL = " %20.6f f1351
* f1352 = c_195_AL; expected 1342827.0
quietly summarize value if role == "c_195_AL"
scalar f1352 = r(sum)
display "c_195_AL = " %20.6f f1352
* f1353 = mwh_home_195_AL; expected 13.545868529602101
scalar f1353 = f1351/f1352
display "mwh_home_195_AL = " %20.6f f1353
* f1354 = s_19603_MT; expected 250039.0
quietly summarize value if role == "s_19603_MT"
scalar f1354 = r(sum)
display "s_19603_MT = " %20.6f f1354
* f1355 = c_19603_MT; expected 16353.0
quietly summarize value if role == "c_19603_MT"
scalar f1355 = r(sum)
display "c_19603_MT = " %20.6f f1355
* f1356 = mwh_home_19603_MT; expected 15.290099675900446
scalar f1356 = f1354/f1355
display "mwh_home_19603_MT = " %20.6f f1356
* f1357 = s_19604_AZ; expected 124701.0
quietly summarize value if role == "s_19604_AZ"
scalar f1357 = r(sum)
display "s_19604_AZ = " %20.6f f1357
* f1358 = c_19604_AZ; expected 12018.0
quietly summarize value if role == "c_19604_AZ"
scalar f1358 = r(sum)
display "c_19604_AZ = " %20.6f f1358
* f1359 = mwh_home_19604_AZ; expected 10.376185721417873
scalar f1359 = f1357/f1358
display "mwh_home_19604_AZ = " %20.6f f1359
* f1360 = s_19667_IN; expected 257222.0
quietly summarize value if role == "s_19667_IN"
scalar f1360 = r(sum)
display "s_19667_IN = " %20.6f f1360
* f1361 = c_19667_IN; expected 19049.0
quietly summarize value if role == "c_19667_IN"
scalar f1361 = r(sum)
display "c_19667_IN = " %20.6f f1361
* f1362 = mwh_home_19667_IN; expected 13.50317601973857
scalar f1362 = f1360/f1361
display "mwh_home_19667_IN = " %20.6f f1362
* f1363 = s_19728_AZ; expected 970541.0
quietly summarize value if role == "s_19728_AZ"
scalar f1363 = r(sum)
display "s_19728_AZ = " %20.6f f1363
* f1364 = c_19728_AZ; expected 95288.0
quietly summarize value if role == "c_19728_AZ"
scalar f1364 = r(sum)
display "c_19728_AZ = " %20.6f f1364
* f1365 = mwh_home_19728_AZ; expected 10.185343380068844
scalar f1365 = f1363/f1364
display "mwh_home_19728_AZ = " %20.6f f1365
* f1366 = s_19784_WA; expected 161351.0
quietly summarize value if role == "s_19784_WA"
scalar f1366 = r(sum)
display "s_19784_WA = " %20.6f f1366
* f1367 = c_19784_WA; expected 12299.0
quietly summarize value if role == "c_19784_WA"
scalar f1367 = r(sum)
display "c_19784_WA = " %20.6f f1367
* f1368 = mwh_home_19784_WA; expected 13.119034067810391
scalar f1368 = f1366/f1367
display "mwh_home_19784_WA = " %20.6f f1368
* f1369 = s_19785_OK; expected 589611.0
quietly summarize value if role == "s_19785_OK"
scalar f1369 = r(sum)
display "s_19785_OK = " %20.6f f1369
* f1370 = c_19785_OK; expected 35514.0
quietly summarize value if role == "c_19785_OK"
scalar f1370 = r(sum)
display "c_19785_OK = " %20.6f f1370
* f1371 = mwh_home_19785_OK; expected 16.602213211691165
scalar f1371 = f1369/f1370
display "mwh_home_19785_OK = " %20.6f f1371
* f1372 = s_19790_ND; expected 230287.0
quietly summarize value if role == "s_19790_ND"
scalar f1372 = r(sum)
display "s_19790_ND = " %20.6f f1372
* f1373 = c_19790_ND; expected 14357.0
quietly summarize value if role == "c_19790_ND"
scalar f1373 = r(sum)
display "c_19790_ND = " %20.6f f1373
* f1374 = mwh_home_19790_ND; expected 16.040050149752734
scalar f1374 = f1372/f1373
display "mwh_home_19790_ND = " %20.6f f1374
* f1375 = s_19791_VT; expected 245185.0
quietly summarize value if role == "s_19791_VT"
scalar f1375 = r(sum)
display "s_19791_VT = " %20.6f f1375
* f1376 = c_19791_VT; expected 36019.0
quietly summarize value if role == "c_19791_VT"
scalar f1376 = r(sum)
display "c_19791_VT = " %20.6f f1376
* f1377 = mwh_home_19791_VT; expected 6.807101807379438
scalar f1377 = f1375/f1376
display "mwh_home_19791_VT = " %20.6f f1377
* f1378 = s_19806_TX; expected 336262.0
quietly summarize value if role == "s_19806_TX"
scalar f1378 = r(sum)
display "s_19806_TX = " %20.6f f1378
* f1379 = c_19806_TX; expected 21716.0
quietly summarize value if role == "c_19806_TX"
scalar f1379 = r(sum)
display "c_19806_TX = " %20.6f f1379
* f1380 = mwh_home_19806_TX; expected 15.484527537299687
scalar f1380 = f1378/f1379
display "mwh_home_19806_TX = " %20.6f f1380
* f1381 = s_19820_KS; expected 144577.0
quietly summarize value if role == "s_19820_KS"
scalar f1381 = r(sum)
display "s_19820_KS = " %20.6f f1381
* f1382 = c_19820_KS; expected 14374.0
quietly summarize value if role == "c_19820_KS"
scalar f1382 = r(sum)
display "c_19820_KS = " %20.6f f1382
* f1383 = mwh_home_19820_KS; expected 10.058230137748714
scalar f1383 = f1381/f1382
display "mwh_home_19820_KS = " %20.6f f1383
* f1384 = s_19840_NV; expected 308061.0
quietly summarize value if role == "s_19840_NV"
scalar f1384 = r(sum)
display "s_19840_NV = " %20.6f f1384
* f1385 = c_19840_NV; expected 22728.0
quietly summarize value if role == "c_19840_NV"
scalar f1385 = r(sum)
display "c_19840_NV = " %20.6f f1385
* f1386 = mwh_home_19840_NV; expected 13.554250263991552
scalar f1386 = f1384/f1385
display "mwh_home_19840_NV = " %20.6f f1386
* f1387 = s_19856_NJ; expected 204689.0
quietly summarize value if role == "s_19856_NJ"
scalar f1387 = r(sum)
display "s_19856_NJ = " %20.6f f1387
* f1388 = c_19856_NJ; expected 22866.0
quietly summarize value if role == "c_19856_NJ"
scalar f1388 = r(sum)
display "c_19856_NJ = " %20.6f f1388
* f1389 = mwh_home_19856_NJ; expected 8.95167497594682
scalar f1389 = f1387/f1388
display "mwh_home_19856_NJ = " %20.6f f1389
* f1390 = s_19876_NC; expected 1681169.0
quietly summarize value if role == "s_19876_NC"
scalar f1390 = r(sum)
display "s_19876_NC = " %20.6f f1390
* f1391 = c_19876_NC; expected 109057.0
quietly summarize value if role == "c_19876_NC"
scalar f1391 = r(sum)
display "c_19876_NC = " %20.6f f1391
* f1392 = mwh_home_19876_NC; expected 15.415507486910515
scalar f1392 = f1390/f1391
display "mwh_home_19876_NC = " %20.6f f1392
* f1393 = s_19876_VA; expected 30005834.0
quietly summarize value if role == "s_19876_VA"
scalar f1393 = r(sum)
display "s_19876_VA = " %20.6f f1393
* f1394 = c_19876_VA; expected 2408901.0
quietly summarize value if role == "c_19876_VA"
scalar f1394 = r(sum)
display "c_19876_VA = " %20.6f f1394
* f1395 = mwh_home_19876_VA; expected 12.456233776315424
scalar f1395 = f1393/f1394
display "mwh_home_19876_VA = " %20.6f f1395
* f1396 = s_19879_VI; expected 245437.0
quietly summarize value if role == "s_19879_VI"
scalar f1396 = r(sum)
display "s_19879_VI = " %20.6f f1396
* f1397 = c_19879_VI; expected 44125.0
quietly summarize value if role == "c_19879_VI"
scalar f1397 = r(sum)
display "c_19879_VI = " %20.6f f1397
* f1398 = mwh_home_19879_VI; expected 5.562311614730878
scalar f1398 = f1396/f1397
display "mwh_home_19879_VI = " %20.6f f1398
* f1399 = s_19898_TN; expected 1528437.0
quietly summarize value if role == "s_19898_TN"
scalar f1399 = r(sum)
display "s_19898_TN = " %20.6f f1399
* f1400 = c_19898_TN; expected 105248.0
quietly summarize value if role == "c_19898_TN"
scalar f1400 = r(sum)
display "c_19898_TN = " %20.6f f1400
* f1401 = mwh_home_19898_TN; expected 14.522242702949224
scalar f1401 = f1399/f1400
display "mwh_home_19898_TN = " %20.6f f1401
* f1402 = s_19951_OH; expected 116305.0
quietly summarize value if role == "s_19951_OH"
scalar f1402 = r(sum)
display "s_19951_OH = " %20.6f f1402
* f1403 = c_19951_OH; expected 12296.0
quietly summarize value if role == "c_19951_OH"
scalar f1403 = r(sum)
display "c_19951_OH = " %20.6f f1403
* f1404 = mwh_home_19951_OH; expected 9.458767078724788
scalar f1404 = f1402/f1403
display "mwh_home_19951_OH = " %20.6f f1404
* f1405 = s_19981_NC; expected 755003.0
quietly summarize value if role == "s_19981_NC"
scalar f1405 = r(sum)
display "s_19981_NC = " %20.6f f1405
* f1406 = c_19981_NC; expected 56069.0
quietly summarize value if role == "c_19981_NC"
scalar f1406 = r(sum)
display "c_19981_NC = " %20.6f f1406
* f1407 = mwh_home_19981_NC; expected 13.465604879701797
scalar f1407 = f1405/f1406
display "mwh_home_19981_NC = " %20.6f f1407
* f1408 = s_2001_MO; expected 446601.0
quietly summarize value if role == "s_2001_MO"
scalar f1408 = r(sum)
display "s_2001_MO = " %20.6f f1408
* f1409 = c_2001_MO; expected 34098.0
quietly summarize value if role == "c_2001_MO"
scalar f1409 = r(sum)
display "c_2001_MO = " %20.6f f1409
* f1410 = mwh_home_2001_MO; expected 13.097571705085342
scalar f1410 = f1408/f1409
display "mwh_home_2001_MO = " %20.6f f1410
* f1411 = s_20038_CT; expected 219135.0
quietly summarize value if role == "s_20038_CT"
scalar f1411 = r(sum)
display "s_20038_CT = " %20.6f f1411
* f1412 = c_20038_CT; expected 21426.0
quietly summarize value if role == "c_20038_CT"
scalar f1412 = r(sum)
display "c_20038_CT = " %20.6f f1412
* f1413 = mwh_home_20038_CT; expected 10.227527303276393
scalar f1413 = f1411/f1412
display "mwh_home_20038_CT = " %20.6f f1413
* f1414 = s_20065_GA; expected 1986922.0
quietly summarize value if role == "s_20065_GA"
scalar f1414 = r(sum)
display "s_20065_GA = " %20.6f f1414
* f1415 = c_20065_GA; expected 133581.0
quietly summarize value if role == "c_20065_GA"
scalar f1415 = r(sum)
display "c_20065_GA = " %20.6f f1415
* f1416 = mwh_home_20065_GA; expected 14.874286013729497
scalar f1416 = f1414/f1415
display "mwh_home_20065_GA = " %20.6f f1416
* f1417 = s_2010_UT; expected 160709.0
quietly summarize value if role == "s_2010_UT"
scalar f1417 = r(sum)
display "s_2010_UT = " %20.6f f1417
* f1418 = c_2010_UT; expected 15762.0
quietly summarize value if role == "c_2010_UT"
scalar f1418 = r(sum)
display "c_2010_UT = " %20.6f f1418
* f1419 = mwh_home_2010_UT; expected 10.195977667808654
scalar f1419 = f1417/f1418
display "mwh_home_2010_UT = " %20.6f f1419
* f1420 = s_20130_KY; expected 973682.0
quietly summarize value if role == "s_20130_KY"
scalar f1420 = r(sum)
display "s_20130_KY = " %20.6f f1420
* f1421 = c_20130_KY; expected 61500.0
quietly summarize value if role == "c_20130_KY"
scalar f1421 = r(sum)
display "c_20130_KY = " %20.6f f1421
* f1422 = mwh_home_20130_KY; expected 15.832227642276424
scalar f1422 = f1420/f1421
display "mwh_home_20130_KY = " %20.6f f1422
* f1423 = s_20142_NC; expected 144063.0
quietly summarize value if role == "s_20142_NC"
scalar f1423 = r(sum)
display "s_20142_NC = " %20.6f f1423
* f1424 = c_20142_NC; expected 11572.0
quietly summarize value if role == "c_20142_NC"
scalar f1424 = r(sum)
display "c_20142_NC = " %20.6f f1424
* f1425 = mwh_home_20142_NC; expected 12.449274109920498
scalar f1425 = f1423/f1424
display "mwh_home_20142_NC = " %20.6f f1425
* f1426 = s_20146_GA; expected 185774.0
quietly summarize value if role == "s_20146_GA"
scalar f1426 = r(sum)
display "s_20146_GA = " %20.6f f1426
* f1427 = c_20146_GA; expected 15170.0
quietly summarize value if role == "c_20146_GA"
scalar f1427 = r(sum)
display "c_20146_GA = " %20.6f f1427
* f1428 = mwh_home_20146_GA; expected 12.24614370468029
scalar f1428 = f1426/f1427
display "mwh_home_20146_GA = " %20.6f f1428
* f1429 = s_20169_ID; expected 1395545.0
quietly summarize value if role == "s_20169_ID"
scalar f1429 = r(sum)
display "s_20169_ID = " %20.6f f1429
* f1430 = c_20169_ID; expected 129181.0
quietly summarize value if role == "c_20169_ID"
scalar f1430 = r(sum)
display "c_20169_ID = " %20.6f f1430
* f1431 = mwh_home_20169_ID; expected 10.803020568040191
scalar f1431 = f1429/f1430
display "mwh_home_20169_ID = " %20.6f f1431
* f1432 = s_20169_WA; expected 2718096.0
quietly summarize value if role == "s_20169_WA"
scalar f1432 = r(sum)
display "s_20169_WA = " %20.6f f1432
* f1433 = c_20169_WA; expected 247159.0
quietly summarize value if role == "c_20169_WA"
scalar f1433 = r(sum)
display "c_20169_WA = " %20.6f f1433
* f1434 = mwh_home_20169_WA; expected 10.997357976039716
scalar f1434 = f1432/f1433
display "mwh_home_20169_WA = " %20.6f f1434
* f1435 = s_20187_SD; expected 125137.0
quietly summarize value if role == "s_20187_SD"
scalar f1435 = r(sum)
display "s_20187_SD = " %20.6f f1435
* f1436 = c_20187_SD; expected 11775.0
quietly summarize value if role == "c_20187_SD"
scalar f1436 = r(sum)
display "c_20187_SD = " %20.6f f1436
* f1437 = mwh_home_20187_SD; expected 10.627346072186837
scalar f1437 = f1435/f1436
display "mwh_home_20187_SD = " %20.6f f1437
* f1438 = s_20216_IN; expected 171628.0
quietly summarize value if role == "s_20216_IN"
scalar f1438 = r(sum)
display "s_20216_IN = " %20.6f f1438
* f1439 = c_20216_IN; expected 12035.0
quietly summarize value if role == "c_20216_IN"
scalar f1439 = r(sum)
display "c_20216_IN = " %20.6f f1439
* f1440 = mwh_home_20216_IN; expected 14.26073950976319
scalar f1440 = f1438/f1439
display "mwh_home_20216_IN = " %20.6f f1440
* f1441 = s_20222_IL; expected 151926.0
quietly summarize value if role == "s_20222_IL"
scalar f1441 = r(sum)
display "s_20222_IL = " %20.6f f1441
* f1442 = c_20222_IL; expected 11792.0
quietly summarize value if role == "c_20222_IL"
scalar f1442 = r(sum)
display "c_20222_IL = " %20.6f f1442
* f1443 = mwh_home_20222_IL; expected 12.883819538670284
scalar f1443 = f1441/f1442
display "mwh_home_20222_IL = " %20.6f f1443
* f1444 = s_20228_TN; expected 246165.0
quietly summarize value if role == "s_20228_TN"
scalar f1444 = r(sum)
display "s_20228_TN = " %20.6f f1444
* f1445 = c_20228_TN; expected 15323.0
quietly summarize value if role == "c_20228_TN"
scalar f1445 = r(sum)
display "c_20228_TN = " %20.6f f1445
* f1446 = mwh_home_20228_TN; expected 16.065065587678653
scalar f1446 = f1444/f1445
display "mwh_home_20228_TN = " %20.6f f1446
* f1447 = s_20230_TX; expected 202767.0
quietly summarize value if role == "s_20230_TX"
scalar f1447 = r(sum)
display "s_20230_TX = " %20.6f f1447
* f1448 = c_20230_TX; expected 14661.0
quietly summarize value if role == "c_20230_TX"
scalar f1448 = r(sum)
display "c_20230_TX = " %20.6f f1448
* f1449 = mwh_home_20230_TX; expected 13.83036627788009
scalar f1449 = f1447/f1448
display "mwh_home_20230_TX = " %20.6f f1449
* f1450 = s_20318_MO; expected 321402.0
quietly summarize value if role == "s_20318_MO"
scalar f1450 = r(sum)
display "s_20318_MO = " %20.6f f1450
* f1451 = c_20318_MO; expected 19050.0
quietly summarize value if role == "c_20318_MO"
scalar f1451 = r(sum)
display "c_20318_MO = " %20.6f f1451
* f1452 = mwh_home_20318_MO; expected 16.871496062992126
scalar f1452 = f1450/f1451
display "mwh_home_20318_MO = " %20.6f f1452
* f1453 = s_20363_MO; expected 274908.0
quietly summarize value if role == "s_20363_MO"
scalar f1453 = r(sum)
display "s_20363_MO = " %20.6f f1453
* f1454 = c_20363_MO; expected 15556.0
quietly summarize value if role == "c_20363_MO"
scalar f1454 = r(sum)
display "c_20363_MO = " %20.6f f1454
* f1455 = mwh_home_20363_MO; expected 17.672152224222167
scalar f1455 = f1453/f1454
display "mwh_home_20363_MO = " %20.6f f1455
* f1456 = s_20371_FL; expected 349470.0
quietly summarize value if role == "s_20371_FL"
scalar f1456 = r(sum)
display "s_20371_FL = " %20.6f f1456
* f1457 = c_20371_FL; expected 26632.0
quietly summarize value if role == "c_20371_FL"
scalar f1457 = r(sum)
display "c_20371_FL = " %20.6f f1457
* f1458 = mwh_home_20371_FL; expected 13.122183838990688
scalar f1458 = f1456/f1457
display "mwh_home_20371_FL = " %20.6f f1458
* f1459 = s_20377_KY; expected 468343.0
quietly summarize value if role == "s_20377_KY"
scalar f1459 = r(sum)
display "s_20377_KY = " %20.6f f1459
* f1460 = c_20377_KY; expected 32248.0
quietly summarize value if role == "c_20377_KY"
scalar f1460 = r(sum)
display "c_20377_KY = " %20.6f f1460
* f1461 = mwh_home_20377_KY; expected 14.5231642272389
scalar f1461 = f1459/f1460
display "mwh_home_20377_KY = " %20.6f f1461
* f1462 = s_20382_AR; expected 140576.0
quietly summarize value if role == "s_20382_AR"
scalar f1462 = r(sum)
display "s_20382_AR = " %20.6f f1462
* f1463 = c_20382_AR; expected 10187.0
quietly summarize value if role == "c_20382_AR"
scalar f1463 = r(sum)
display "c_20382_AR = " %20.6f f1463
* f1464 = mwh_home_20382_AR; expected 13.799548444095416
scalar f1464 = f1462/f1463
display "mwh_home_20382_AR = " %20.6f f1464
* f1465 = s_20401_SD; expected 203984.0
quietly summarize value if role == "s_20401_SD"
scalar f1465 = r(sum)
display "s_20401_SD = " %20.6f f1465
* f1466 = c_20401_SD; expected 18975.0
quietly summarize value if role == "c_20401_SD"
scalar f1466 = r(sum)
display "c_20401_SD = " %20.6f f1466
* f1467 = mwh_home_20401_SD; expected 10.750144927536232
scalar f1467 = f1465/f1466
display "mwh_home_20401_SD = " %20.6f f1467
* f1468 = s_20413_ND; expected 205773.0
quietly summarize value if role == "s_20413_ND"
scalar f1468 = r(sum)
display "s_20413_ND = " %20.6f f1468
* f1469 = c_20413_ND; expected 11485.0
quietly summarize value if role == "c_20413_ND"
scalar f1469 = r(sum)
display "c_20413_ND = " %20.6f f1469
* f1470 = mwh_home_20413_ND; expected 17.91667392250762
scalar f1470 = f1468/f1469
display "mwh_home_20413_ND = " %20.6f f1470
* f1471 = s_20477_OH; expected 177245.0
quietly summarize value if role == "s_20477_OH"
scalar f1471 = r(sum)
display "s_20477_OH = " %20.6f f1471
* f1472 = c_20477_OH; expected 15791.0
quietly summarize value if role == "c_20477_OH"
scalar f1472 = r(sum)
display "c_20477_OH = " %20.6f f1472
* f1473 = mwh_home_20477_OH; expected 11.224431638274966
scalar f1473 = f1471/f1472
display "mwh_home_20477_OH = " %20.6f f1473
* f1474 = s_20481_MA; expected 133306.0
quietly summarize value if role == "s_20481_MA"
scalar f1474 = r(sum)
display "s_20481_MA = " %20.6f f1474
* f1475 = c_20481_MA; expected 16386.0
quietly summarize value if role == "c_20481_MA"
scalar f1475 = r(sum)
display "c_20481_MA = " %20.6f f1475
* f1476 = mwh_home_20481_MA; expected 8.135359453191748
scalar f1476 = f1474/f1475
display "mwh_home_20481_MA = " %20.6f f1476
* f1477 = s_2049_TX; expected 480876.0
quietly summarize value if role == "s_2049_TX"
scalar f1477 = r(sum)
display "s_2049_TX = " %20.6f f1477
* f1478 = c_2049_TX; expected 34727.0
quietly summarize value if role == "c_2049_TX"
scalar f1478 = r(sum)
display "c_2049_TX = " %20.6f f1478
* f1479 = mwh_home_2049_TX; expected 13.847323408299019
scalar f1479 = f1477/f1478
display "mwh_home_2049_TX = " %20.6f f1479
* f1480 = s_20510_KS; expected 209822.0
quietly summarize value if role == "s_20510_KS"
scalar f1480 = r(sum)
display "s_20510_KS = " %20.6f f1480
* f1481 = c_20510_KS; expected 20109.0
quietly summarize value if role == "c_20510_KS"
scalar f1481 = r(sum)
display "c_20510_KS = " %20.6f f1481
* f1482 = mwh_home_20510_KS; expected 10.43423342781839
scalar f1482 = f1480/f1481
display "mwh_home_20510_KS = " %20.6f f1482
* f1483 = s_20521_WV; expected 385796.0
quietly summarize value if role == "s_20521_WV"
scalar f1483 = r(sum)
display "s_20521_WV = " %20.6f f1483
* f1484 = c_20521_WV; expected 34202.0
quietly summarize value if role == "c_20521_WV"
scalar f1484 = r(sum)
display "c_20521_WV = " %20.6f f1484
* f1485 = mwh_home_20521_WV; expected 11.27992515057599
scalar f1485 = f1483/f1484
display "mwh_home_20521_WV = " %20.6f f1485
* f1486 = s_2054_OH; expected 103143.0
quietly summarize value if role == "s_2054_OH"
scalar f1486 = r(sum)
display "s_2054_OH = " %20.6f f1486
* f1487 = c_2054_OH; expected 13114.0
quietly summarize value if role == "c_2054_OH"
scalar f1487 = r(sum)
display "c_2054_OH = " %20.6f f1487
* f1488 = mwh_home_2054_OH; expected 7.865105993594631
scalar f1488 = f1486/f1487
display "mwh_home_2054_OH = " %20.6f f1488
* f1489 = s_2056_KY; expected 298026.0
quietly summarize value if role == "s_2056_KY"
scalar f1489 = r(sum)
display "s_2056_KY = " %20.6f f1489
* f1490 = c_2056_KY; expected 27433.0
quietly summarize value if role == "c_2056_KY"
scalar f1490 = r(sum)
display "c_2056_KY = " %20.6f f1490
* f1491 = mwh_home_2056_KY; expected 10.863777202639158
scalar f1491 = f1489/f1490
display "mwh_home_2056_KY = " %20.6f f1491
* f1492 = s_20574_MO; expected 501552.0
quietly summarize value if role == "s_20574_MO"
scalar f1492 = r(sum)
display "s_20574_MO = " %20.6f f1492
* f1493 = c_20574_MO; expected 39401.0
quietly summarize value if role == "c_20574_MO"
scalar f1493 = r(sum)
display "c_20574_MO = " %20.6f f1493
* f1494 = mwh_home_20574_MO; expected 12.72942311108855
scalar f1494 = f1492/f1493
display "mwh_home_20574_MO = " %20.6f f1494
* f1495 = s_20603_IN; expected 381966.0
quietly summarize value if role == "s_20603_IN"
scalar f1495 = r(sum)
display "s_20603_IN = " %20.6f f1495
* f1496 = c_20603_IN; expected 31034.0
quietly summarize value if role == "c_20603_IN"
scalar f1496 = r(sum)
display "c_20603_IN = " %20.6f f1496
* f1497 = mwh_home_20603_IN; expected 12.307984790874524
scalar f1497 = f1495/f1496
display "mwh_home_20603_IN = " %20.6f f1497
* f1498 = s_20639_MN; expected 207807.0
quietly summarize value if role == "s_20639_MN"
scalar f1498 = r(sum)
display "s_20639_MN = " %20.6f f1498
* f1499 = c_20639_MN; expected 14001.0
quietly summarize value if role == "c_20639_MN"
scalar f1499 = r(sum)
display "c_20639_MN = " %20.6f f1499
* f1500 = mwh_home_20639_MN; expected 14.84229697878723
scalar f1500 = f1498/f1499
display "mwh_home_20639_MN = " %20.6f f1500
* f1501 = s_20785_NC; expected 434518.0
quietly summarize value if role == "s_20785_NC"
scalar f1501 = r(sum)
display "s_20785_NC = " %20.6f f1501
* f1502 = c_20785_NC; expected 32472.0
quietly summarize value if role == "c_20785_NC"
scalar f1502 = r(sum)
display "c_20785_NC = " %20.6f f1502
* f1503 = mwh_home_20785_NC; expected 13.381313131313131
scalar f1503 = f1501/f1502
display "mwh_home_20785_NC = " %20.6f f1503
* f1504 = s_207_CA; expected 140352.0
quietly summarize value if role == "s_207_CA"
scalar f1504 = r(sum)
display "s_207_CA = " %20.6f f1504
* f1505 = c_207_CA; expected 32364.0
quietly summarize value if role == "c_207_CA"
scalar f1505 = r(sum)
display "c_207_CA = " %20.6f f1505
* f1506 = mwh_home_207_CA; expected 4.336670374490175
scalar f1506 = f1504/f1505
display "mwh_home_207_CA = " %20.6f f1506
* f1507 = s_20841_AL; expected 333370.0
quietly summarize value if role == "s_20841_AL"
scalar f1507 = r(sum)
display "s_20841_AL = " %20.6f f1507
* f1508 = c_20841_AL; expected 22857.0
quietly summarize value if role == "c_20841_AL"
scalar f1508 = r(sum)
display "c_20841_AL = " %20.6f f1508
* f1509 = mwh_home_20841_AL; expected 14.585028656429103
scalar f1509 = f1507/f1508
display "mwh_home_20841_AL = " %20.6f f1509
* f1510 = s_20847_WI; expected 8107839.0
quietly summarize value if role == "s_20847_WI"
scalar f1510 = r(sum)
display "s_20847_WI = " %20.6f f1510
* f1511 = c_20847_WI; expected 1056086.0
quietly summarize value if role == "c_20847_WI"
scalar f1511 = r(sum)
display "c_20847_WI = " %20.6f f1511
* f1512 = mwh_home_20847_WI; expected 7.677252610109404
scalar f1512 = f1510/f1511
display "mwh_home_20847_WI = " %20.6f f1512
* f1513 = s_20856_WI; expected 3671311.0
quietly summarize value if role == "s_20856_WI"
scalar f1513 = r(sum)
display "s_20856_WI = " %20.6f f1513
* f1514 = c_20856_WI; expected 440746.0
quietly summarize value if role == "c_20856_WI"
scalar f1514 = r(sum)
display "c_20856_WI = " %20.6f f1514
* f1515 = mwh_home_20856_WI; expected 8.329765896911146
scalar f1515 = f1513/f1514
display "mwh_home_20856_WI = " %20.6f f1515
* f1516 = s_20860_WI; expected 3071747.0
quietly summarize value if role == "s_20860_WI"
scalar f1516 = r(sum)
display "s_20860_WI = " %20.6f f1516
* f1517 = c_20860_WI; expected 415643.0
quietly summarize value if role == "c_20860_WI"
scalar f1517 = r(sum)
display "c_20860_WI = " %20.6f f1517
* f1518 = mwh_home_20860_WI; expected 7.390349410431548
scalar f1518 = f1516/f1517
display "mwh_home_20860_WI = " %20.6f f1518
* f1519 = s_20862_WI; expected 97240.0
quietly summarize value if role == "s_20862_WI"
scalar f1519 = r(sum)
display "s_20862_WI = " %20.6f f1519
* f1520 = c_20862_WI; expected 12347.0
quietly summarize value if role == "c_20862_WI"
scalar f1520 = r(sum)
display "c_20862_WI = " %20.6f f1520
* f1521 = mwh_home_20862_WI; expected 7.875597311087714
scalar f1521 = f1519/f1520
display "mwh_home_20862_WI = " %20.6f f1521
* f1522 = s_20885_FL; expected 3469086.0
quietly summarize value if role == "s_20885_FL"
scalar f1522 = r(sum)
display "s_20885_FL = " %20.6f f1522
* f1523 = c_20885_FL; expected 231677.0
quietly summarize value if role == "c_20885_FL"
scalar f1523 = r(sum)
display "c_20885_FL = " %20.6f f1523
* f1524 = mwh_home_20885_FL; expected 14.973804046150459
scalar f1524 = f1522/f1523
display "mwh_home_20885_FL = " %20.6f f1524
* f1525 = s_20927_TX; expected 482887.0
quietly summarize value if role == "s_20927_TX"
scalar f1525 = r(sum)
display "s_20927_TX = " %20.6f f1525
* f1526 = c_20927_TX; expected 36173.0
quietly summarize value if role == "c_20927_TX"
scalar f1526 = r(sum)
display "c_20927_TX = " %20.6f f1526
* f1527 = mwh_home_20927_TX; expected 13.34937660686147
scalar f1527 = f1525/f1526
display "mwh_home_20927_TX = " %20.6f f1527
* f1528 = s_20948_TX; expected 357645.0
quietly summarize value if role == "s_20948_TX"
scalar f1528 = r(sum)
display "s_20948_TX = " %20.6f f1528
* f1529 = c_20948_TX; expected 20682.0
quietly summarize value if role == "c_20948_TX"
scalar f1529 = r(sum)
display "c_20948_TX = " %20.6f f1529
* f1530 = mwh_home_20948_TX; expected 17.292573252103278
scalar f1530 = f1528/f1529
display "mwh_home_20948_TX = " %20.6f f1530
* f1531 = s_20963_AR; expected 174457.0
quietly summarize value if role == "s_20963_AR"
scalar f1531 = r(sum)
display "s_20963_AR = " %20.6f f1531
* f1532 = c_20963_AR; expected 12100.0
quietly summarize value if role == "c_20963_AR"
scalar f1532 = r(sum)
display "c_20963_AR = " %20.6f f1532
* f1533 = mwh_home_20963_AR; expected 14.41793388429752
scalar f1533 = f1531/f1532
display "mwh_home_20963_AR = " %20.6f f1533
* f1534 = s_20996_MN; expected 613338.0
quietly summarize value if role == "s_20996_MN"
scalar f1534 = r(sum)
display "s_20996_MN = " %20.6f f1534
* f1535 = c_20996_MN; expected 54582.0
quietly summarize value if role == "c_20996_MN"
scalar f1535 = r(sum)
display "c_20996_MN = " %20.6f f1535
* f1536 = mwh_home_20996_MN; expected 11.237001209189843
scalar f1536 = f1534/f1535
display "mwh_home_20996_MN = " %20.6f f1536
* f1537 = s_20997_MT; expected 230001.0
quietly summarize value if role == "s_20997_MT"
scalar f1537 = r(sum)
display "s_20997_MT = " %20.6f f1537
* f1538 = c_20997_MT; expected 21471.0
quietly summarize value if role == "c_20997_MT"
scalar f1538 = r(sum)
display "c_20997_MT = " %20.6f f1538
* f1539 = mwh_home_20997_MT; expected 10.71216990359089
scalar f1539 = f1537/f1538
display "mwh_home_20997_MT = " %20.6f f1539
* f1540 = s_21002_SC; expected 863186.0
quietly summarize value if role == "s_21002_SC"
scalar f1540 = r(sum)
display "s_21002_SC = " %20.6f f1540
* f1541 = c_21002_SC; expected 66369.0
quietly summarize value if role == "c_21002_SC"
scalar f1541 = r(sum)
display "c_21002_SC = " %20.6f f1541
* f1542 = mwh_home_21002_SC; expected 13.005861170124607
scalar f1542 = f1540/f1541
display "mwh_home_21002_SC = " %20.6f f1542
* f1543 = s_21048_MI; expected 78373.0
quietly summarize value if role == "s_21048_MI"
scalar f1543 = r(sum)
display "s_21048_MI = " %20.6f f1543
* f1544 = c_21048_MI; expected 11746.0
quietly summarize value if role == "c_21048_MI"
scalar f1544 = r(sum)
display "c_21048_MI = " %20.6f f1544
* f1545 = mwh_home_21048_MI; expected 6.672313979226971
scalar f1545 = f1543/f1544
display "mwh_home_21048_MI = " %20.6f f1545
* f1546 = s_21081_CO; expected 243209.0
quietly summarize value if role == "s_21081_CO"
scalar f1546 = r(sum)
display "s_21081_CO = " %20.6f f1546
* f1547 = c_21081_CO; expected 23604.0
quietly summarize value if role == "c_21081_CO"
scalar f1547 = r(sum)
display "c_21081_CO = " %20.6f f1547
* f1548 = mwh_home_21081_CO; expected 10.303719708523978
scalar f1548 = f1546/f1547
display "mwh_home_21081_CO = " %20.6f f1548
* f1549 = s_21244_VA; expected 798966.0
quietly summarize value if role == "s_21244_VA"
scalar f1549 = r(sum)
display "s_21244_VA = " %20.6f f1549
* f1550 = c_21244_VA; expected 57305.0
quietly summarize value if role == "c_21244_VA"
scalar f1550 = r(sum)
display "c_21244_VA = " %20.6f f1550
* f1551 = mwh_home_21244_VA; expected 13.942343600034901
scalar f1551 = f1549/f1550
display "mwh_home_21244_VA = " %20.6f f1551
* f1552 = s_213_AK; expected 168933.0
quietly summarize value if role == "s_213_AK"
scalar f1552 = r(sum)
display "s_213_AK = " %20.6f f1552
* f1553 = c_213_AK; expected 15516.0
quietly summarize value if role == "c_213_AK"
scalar f1553 = r(sum)
display "c_213_AK = " %20.6f f1553
* f1554 = mwh_home_213_AK; expected 10.887664346481051
scalar f1554 = f1552/f1553
display "mwh_home_213_AK = " %20.6f f1554
* f1555 = s_2144_MA; expected 121934.0
quietly summarize value if role == "s_2144_MA"
scalar f1555 = r(sum)
display "s_2144_MA = " %20.6f f1555
* f1556 = c_2144_MA; expected 14090.0
quietly summarize value if role == "c_2144_MA"
scalar f1556 = r(sum)
display "c_2144_MA = " %20.6f f1556
* f1557 = mwh_home_2144_MA; expected 8.653938963804116
scalar f1557 = f1555/f1556
display "mwh_home_2144_MA = " %20.6f f1557
* f1558 = s_21538_AZ; expected 457130.0
quietly summarize value if role == "s_21538_AZ"
scalar f1558 = r(sum)
display "s_21538_AZ = " %20.6f f1558
* f1559 = c_21538_AZ; expected 41741.0
quietly summarize value if role == "c_21538_AZ"
scalar f1559 = r(sum)
display "c_21538_AZ = " %20.6f f1559
* f1560 = mwh_home_21538_AZ; expected 10.951582377039362
scalar f1560 = f1558/f1559
display "mwh_home_21538_AZ = " %20.6f f1560
* f1561 = s_21567_LA; expected 812621.0
quietly summarize value if role == "s_21567_LA"
scalar f1561 = r(sum)
display "s_21567_LA = " %20.6f f1561
* f1562 = c_21567_LA; expected 51187.0
quietly summarize value if role == "c_21567_LA"
scalar f1562 = r(sum)
display "c_21567_LA = " %20.6f f1562
* f1563 = mwh_home_21567_LA; expected 15.875534803758766
scalar f1563 = f1561/f1562
display "mwh_home_21567_LA = " %20.6f f1563
* f1564 = s_21632_NC; expected 1815081.0
quietly summarize value if role == "s_21632_NC"
scalar f1564 = r(sum)
display "s_21632_NC = " %20.6f f1564
* f1565 = c_21632_NC; expected 124446.0
quietly summarize value if role == "c_21632_NC"
scalar f1565 = r(sum)
display "c_21632_NC = " %20.6f f1565
* f1566 = mwh_home_21632_NC; expected 14.585290005303506
scalar f1566 = f1564/f1565
display "mwh_home_21632_NC = " %20.6f f1566
* f1567 = s_22053_KY; expected 1931253.0
quietly summarize value if role == "s_22053_KY"
scalar f1567 = r(sum)
display "s_22053_KY = " %20.6f f1567
* f1568 = c_22053_KY; expected 130322.0
quietly summarize value if role == "c_22053_KY"
scalar f1568 = r(sum)
display "c_22053_KY = " %20.6f f1568
* f1569 = mwh_home_22053_KY; expected 14.81908657018769
scalar f1569 = f1567/f1568
display "mwh_home_22053_KY = " %20.6f f1569
* f1570 = s_2212_SC; expected 305822.0
quietly summarize value if role == "s_2212_SC"
scalar f1570 = r(sum)
display "s_2212_SC = " %20.6f f1570
* f1571 = c_2212_SC; expected 23660.0
quietly summarize value if role == "c_2212_SC"
scalar f1571 = r(sum)
display "c_2212_SC = " %20.6f f1571
* f1572 = mwh_home_2212_SC; expected 12.925697379543534
scalar f1572 = f1570/f1571
display "mwh_home_2212_SC = " %20.6f f1572
* f1573 = s_2247_TN; expected 467809.0
quietly summarize value if role == "s_2247_TN"
scalar f1573 = r(sum)
display "s_2247_TN = " %20.6f f1573
* f1574 = c_2247_TN; expected 30081.0
quietly summarize value if role == "c_2247_TN"
scalar f1574 = r(sum)
display "c_2247_TN = " %20.6f f1574
* f1575 = mwh_home_2247_TN; expected 15.551643894817326
scalar f1575 = f1573/f1574
display "mwh_home_2247_TN = " %20.6f f1575
* f1576 = s_2248_VA; expected 202877.0
quietly summarize value if role == "s_2248_VA"
scalar f1576 = r(sum)
display "s_2248_VA = " %20.6f f1576
* f1577 = c_2248_VA; expected 13648.0
quietly summarize value if role == "c_2248_VA"
scalar f1577 = r(sum)
display "c_2248_VA = " %20.6f f1577
* f1578 = mwh_home_2248_VA; expected 14.864961899179367
scalar f1578 = f1576/f1577
display "mwh_home_2248_VA = " %20.6f f1578
* f1579 = s_22500_KS; expected 3507622.0
quietly summarize value if role == "s_22500_KS"
scalar f1579 = r(sum)
display "s_22500_KS = " %20.6f f1579
* f1580 = c_22500_KS; expected 343712.0
quietly summarize value if role == "c_22500_KS"
scalar f1580 = r(sum)
display "c_22500_KS = " %20.6f f1580
* f1581 = mwh_home_22500_KS; expected 10.20511940229029
scalar f1581 = f1579/f1580
display "mwh_home_22500_KS = " %20.6f f1581
* f1582 = s_22815_MS; expected 258167.0
quietly summarize value if role == "s_22815_MS"
scalar f1582 = r(sum)
display "s_22815_MS = " %20.6f f1582
* f1583 = c_22815_MS; expected 21089.0
quietly summarize value if role == "c_22815_MS"
scalar f1583 = r(sum)
display "c_22815_MS = " %20.6f f1583
* f1584 = mwh_home_22815_MS; expected 12.241784816729101
scalar f1584 = f1582/f1583
display "mwh_home_22815_MS = " %20.6f f1584
* f1585 = s_22822_IN; expected 414529.0
quietly summarize value if role == "s_22822_IN"
scalar f1585 = r(sum)
display "s_22822_IN = " %20.6f f1585
* f1586 = c_22822_IN; expected 27707.0
quietly summarize value if role == "c_22822_IN"
scalar f1586 = r(sum)
display "c_22822_IN = " %20.6f f1586
* f1587 = mwh_home_22822_IN; expected 14.96116504854369
scalar f1587 = f1585/f1586
display "mwh_home_22822_IN = " %20.6f f1587
* f1588 = s_2285_SD; expected 113741.0
quietly summarize value if role == "s_2285_SD"
scalar f1588 = r(sum)
display "s_2285_SD = " %20.6f f1588
* f1589 = c_2285_SD; expected 10769.0
quietly summarize value if role == "c_2285_SD"
scalar f1589 = r(sum)
display "c_2285_SD = " %20.6f f1589
* f1590 = mwh_home_2285_SD; expected 10.561890611941685
scalar f1590 = f1588/f1589
display "mwh_home_2285_SD = " %20.6f f1590
* f1591 = s_230_GA; expected 348577.0
quietly summarize value if role == "s_230_GA"
scalar f1591 = r(sum)
display "s_230_GA = " %20.6f f1591
* f1592 = c_230_GA; expected 31706.0
quietly summarize value if role == "c_230_GA"
scalar f1592 = r(sum)
display "c_230_GA = " %20.6f f1592
* f1593 = mwh_home_230_GA; expected 10.994038983157761
scalar f1593 = f1591/f1592
display "mwh_home_230_GA = " %20.6f f1593
* f1594 = s_232_NC; expected 149254.0
quietly summarize value if role == "s_232_NC"
scalar f1594 = r(sum)
display "s_232_NC = " %20.6f f1594
* f1595 = c_232_NC; expected 11302.0
quietly summarize value if role == "c_232_NC"
scalar f1595 = r(sum)
display "c_232_NC = " %20.6f f1595
* f1596 = mwh_home_232_NC; expected 13.205981242258007
scalar f1596 = f1594/f1595
display "mwh_home_232_NC = " %20.6f f1596
* f1597 = s_2409_TX; expected 645004.0
quietly summarize value if role == "s_2409_TX"
scalar f1597 = r(sum)
display "s_2409_TX = " %20.6f f1597
* f1598 = c_2409_TX; expected 48500.0
quietly summarize value if role == "c_2409_TX"
scalar f1598 = r(sum)
display "c_2409_TX = " %20.6f f1598
* f1599 = mwh_home_2409_TX; expected 13.299051546391752
scalar f1599 = f1597/f1598
display "mwh_home_2409_TX = " %20.6f f1599
* f1600 = s_240_NC; expected 200883.0
quietly summarize value if role == "s_240_NC"
scalar f1600 = r(sum)
display "s_240_NC = " %20.6f f1600
* f1601 = c_240_NC; expected 12810.0
quietly summarize value if role == "c_240_NC"
scalar f1601 = r(sum)
display "c_240_NC = " %20.6f f1601
* f1602 = mwh_home_240_NC; expected 15.681733021077283
scalar f1602 = f1600/f1601
display "mwh_home_240_NC = " %20.6f f1602
* f1603 = s_24211_AZ; expected 3915228.0
quietly summarize value if role == "s_24211_AZ"
scalar f1603 = r(sum)
display "s_24211_AZ = " %20.6f f1603
* f1604 = c_24211_AZ; expected 416268.0
quietly summarize value if role == "c_24211_AZ"
scalar f1604 = r(sum)
display "c_24211_AZ = " %20.6f f1604
* f1605 = mwh_home_24211_AZ; expected 9.405546426821182
scalar f1605 = f1603/f1604
display "mwh_home_24211_AZ = " %20.6f f1605
* f1606 = s_2442_TX; expected 841890.0
quietly summarize value if role == "s_2442_TX"
scalar f1606 = r(sum)
display "s_2442_TX = " %20.6f f1606
* f1607 = c_2442_TX; expected 62535.0
quietly summarize value if role == "c_2442_TX"
scalar f1607 = r(sum)
display "c_2442_TX = " %20.6f f1607
* f1608 = mwh_home_2442_TX; expected 13.462700887502999
scalar f1608 = f1606/f1607
display "mwh_home_2442_TX = " %20.6f f1608
* f1609 = s_24590_NH; expected 176352.0
quietly summarize value if role == "s_24590_NH"
scalar f1609 = r(sum)
display "s_24590_NH = " %20.6f f1609
* f1610 = c_24590_NH; expected 24452.0
quietly summarize value if role == "c_24590_NH"
scalar f1610 = r(sum)
display "c_24590_NH = " %20.6f f1610
* f1611 = mwh_home_24590_NH; expected 7.212170783575986
scalar f1611 = f1609/f1610
display "mwh_home_24590_NH = " %20.6f f1611
* f1612 = s_24753_IN; expected 289614.0
quietly summarize value if role == "s_24753_IN"
scalar f1612 = r(sum)
display "s_24753_IN = " %20.6f f1612
* f1613 = c_24753_IN; expected 19224.0
quietly summarize value if role == "c_24753_IN"
scalar f1613 = r(sum)
display "c_24753_IN = " %20.6f f1613
* f1614 = mwh_home_24753_IN; expected 15.065230961298377
scalar f1614 = f1612/f1613
display "mwh_home_24753_IN = " %20.6f f1614
* f1615 = s_24889_NC; expected 1401714.0
quietly summarize value if role == "s_24889_NC"
scalar f1615 = r(sum)
display "s_24889_NC = " %20.6f f1615
* f1616 = c_24889_NC; expected 108087.0
quietly summarize value if role == "c_24889_NC"
scalar f1616 = r(sum)
display "c_24889_NC = " %20.6f f1616
* f1617 = mwh_home_24889_NC; expected 12.968386577479253
scalar f1617 = f1615/f1616
display "mwh_home_24889_NC = " %20.6f f1617
* f1618 = s_24949_ND; expected 654878.0
quietly summarize value if role == "s_24949_ND"
scalar f1618 = r(sum)
display "s_24949_ND = " %20.6f f1618
* f1619 = c_24949_ND; expected 52785.0
quietly summarize value if role == "c_24949_ND"
scalar f1619 = r(sum)
display "c_24949_ND = " %20.6f f1619
* f1620 = mwh_home_24949_ND; expected 12.40651700293644
scalar f1620 = f1618/f1619
display "mwh_home_24949_ND = " %20.6f f1620
* f1621 = s_2502_OH; expected 210395.0
quietly summarize value if role == "s_2502_OH"
scalar f1621 = r(sum)
display "s_2502_OH = " %20.6f f1621
* f1622 = c_2502_OH; expected 16056.0
quietly summarize value if role == "c_2502_OH"
scalar f1622 = r(sum)
display "c_2502_OH = " %20.6f f1622
* f1623 = mwh_home_2502_OH; expected 13.103824115595415
scalar f1623 = f1621/f1622
display "mwh_home_2502_OH = " %20.6f f1623
* f1624 = s_2507_CA; expected 275446.0
quietly summarize value if role == "s_2507_CA"
scalar f1624 = r(sum)
display "s_2507_CA = " %20.6f f1624
* f1625 = c_2507_CA; expected 46719.0
quietly summarize value if role == "c_2507_CA"
scalar f1625 = r(sum)
display "c_2507_CA = " %20.6f f1625
* f1626 = mwh_home_2507_CA; expected 5.895802564267215
scalar f1626 = f1624/f1625
display "mwh_home_2507_CA = " %20.6f f1626
* f1627 = s_25177_MN; expected 975589.0
quietly summarize value if role == "s_25177_MN"
scalar f1627 = r(sum)
display "s_25177_MN = " %20.6f f1627
* f1628 = c_25177_MN; expected 109148.0
quietly summarize value if role == "c_25177_MN"
scalar f1628 = r(sum)
display "c_25177_MN = " %20.6f f1628
* f1629 = mwh_home_25177_MN; expected 8.938221497416352
scalar f1629 = f1627/f1628
display "mwh_home_25177_MN = " %20.6f f1629
* f1630 = s_25295_IN; expected 221706.0
quietly summarize value if role == "s_25295_IN"
scalar f1630 = r(sum)
display "s_25295_IN = " %20.6f f1630
* f1631 = c_25295_IN; expected 15012.0
quietly summarize value if role == "c_25295_IN"
scalar f1631 = r(sum)
display "c_25295_IN = " %20.6f f1631
* f1632 = mwh_home_25295_IN; expected 14.768585131894485
scalar f1632 = f1630/f1631
display "mwh_home_25295_IN = " %20.6f f1632
* f1633 = s_2548_VT; expected 92404.0
quietly summarize value if role == "s_2548_VT"
scalar f1633 = r(sum)
display "s_2548_VT = " %20.6f f1633
* f1634 = c_2548_VT; expected 17974.0
quietly summarize value if role == "c_2548_VT"
scalar f1634 = r(sum)
display "c_2548_VT = " %20.6f f1634
* f1635 = mwh_home_2548_VT; expected 5.1409814176032045
scalar f1635 = f1633/f1634
display "mwh_home_2548_VT = " %20.6f f1635
* f1636 = s_26510_NH; expected 199254.0
quietly summarize value if role == "s_26510_NH"
scalar f1636 = r(sum)
display "s_26510_NH = " %20.6f f1636
* f1637 = c_26510_NH; expected 23432.0
quietly summarize value if role == "c_26510_NH"
scalar f1637 = r(sum)
display "c_26510_NH = " %20.6f f1637
* f1638 = mwh_home_26510_NH; expected 8.503499487879823
scalar f1638 = f1636/f1637
display "mwh_home_26510_NH = " %20.6f f1638
* f1639 = s_2651_OH; expected 192242.0
quietly summarize value if role == "s_2651_OH"
scalar f1639 = r(sum)
display "s_2651_OH = " %20.6f f1639
* f1640 = c_2651_OH; expected 11531.0
quietly summarize value if role == "c_2651_OH"
scalar f1640 = r(sum)
display "c_2651_OH = " %20.6f f1640
* f1641 = mwh_home_2651_OH; expected 16.67175440117943
scalar f1641 = f1639/f1640
display "mwh_home_2651_OH = " %20.6f f1641
* f1642 = s_2678_AR; expected 263647.0
quietly summarize value if role == "s_2678_AR"
scalar f1642 = r(sum)
display "s_2678_AR = " %20.6f f1642
* f1643 = c_2678_AR; expected 20020.0
quietly summarize value if role == "c_2678_AR"
scalar f1643 = r(sum)
display "c_2678_AR = " %20.6f f1643
* f1644 = mwh_home_2678_AR; expected 13.16918081918082
scalar f1644 = f1642/f1643
display "mwh_home_2678_AR = " %20.6f f1644
* f1645 = s_27238_MO; expected 554546.0
quietly summarize value if role == "s_27238_MO"
scalar f1645 = r(sum)
display "s_27238_MO = " %20.6f f1645
* f1646 = c_27238_MO; expected 41670.0
quietly summarize value if role == "c_27238_MO"
scalar f1646 = r(sum)
display "c_27238_MO = " %20.6f f1646
* f1647 = mwh_home_27238_MO; expected 13.308039356851452
scalar f1647 = f1645/f1646
display "mwh_home_27238_MO = " %20.6f f1647
* f1648 = s_27369_TX; expected 249244.0
quietly summarize value if role == "s_27369_TX"
scalar f1648 = r(sum)
display "s_27369_TX = " %20.6f f1648
* f1649 = c_27369_TX; expected 19215.0
quietly summarize value if role == "c_27369_TX"
scalar f1649 = r(sum)
display "c_27369_TX = " %20.6f f1649
* f1650 = mwh_home_27369_TX; expected 12.971324486078585
scalar f1650 = f1648/f1649
display "mwh_home_27369_TX = " %20.6f f1650
* f1651 = s_27599_IN; expected 197159.0
quietly summarize value if role == "s_27599_IN"
scalar f1651 = r(sum)
display "s_27599_IN = " %20.6f f1651
* f1652 = c_27599_IN; expected 14853.0
quietly summarize value if role == "c_27599_IN"
scalar f1652 = r(sum)
display "c_27599_IN = " %20.6f f1652
* f1653 = mwh_home_27599_IN; expected 13.274018716757558
scalar f1653 = f1651/f1652
display "mwh_home_27599_IN = " %20.6f f1653
* f1654 = s_276_MS; expected 217888.0
quietly summarize value if role == "s_276_MS"
scalar f1654 = r(sum)
display "s_276_MS = " %20.6f f1654
* f1655 = c_276_MS; expected 14987.0
quietly summarize value if role == "c_276_MS"
scalar f1655 = r(sum)
display "c_276_MS = " %20.6f f1655
* f1656 = mwh_home_276_MS; expected 14.538466671114966
scalar f1656 = f1654/f1655
display "mwh_home_276_MS = " %20.6f f1656
* f1657 = s_2849_MS; expected 473974.0
quietly summarize value if role == "s_2849_MS"
scalar f1657 = r(sum)
display "s_2849_MS = " %20.6f f1657
* f1658 = c_2849_MS; expected 31032.0
quietly summarize value if role == "c_2849_MS"
scalar f1658 = r(sum)
display "c_2849_MS = " %20.6f f1658
* f1659 = mwh_home_2849_MS; expected 15.273717452951791
scalar f1659 = f1657/f1658
display "mwh_home_2849_MS = " %20.6f f1659
* f1660 = s_28604_TX; expected 279439.0
quietly summarize value if role == "s_28604_TX"
scalar f1660 = r(sum)
display "s_28604_TX = " %20.6f f1660
* f1661 = c_28604_TX; expected 20283.0
quietly summarize value if role == "c_28604_TX"
scalar f1661 = r(sum)
display "c_28604_TX = " %20.6f f1661
* f1662 = mwh_home_28604_TX; expected 13.777005373958488
scalar f1662 = f1660/f1661
display "mwh_home_28604_TX = " %20.6f f1662
* f1663 = s_28978_TX; expected 245552.0
quietly summarize value if role == "s_28978_TX"
scalar f1663 = r(sum)
display "s_28978_TX = " %20.6f f1663
* f1664 = c_28978_TX; expected 22362.0
quietly summarize value if role == "c_28978_TX"
scalar f1664 = r(sum)
display "c_28978_TX = " %20.6f f1664
* f1665 = mwh_home_28978_TX; expected 10.980770950719972
scalar f1665 = f1663/f1664
display "mwh_home_28978_TX = " %20.6f f1665
* f1666 = s_2903_GA; expected 345196.0
quietly summarize value if role == "s_2903_GA"
scalar f1666 = r(sum)
display "s_2903_GA = " %20.6f f1666
* f1667 = c_2903_GA; expected 24733.0
quietly summarize value if role == "c_2903_GA"
scalar f1667 = r(sum)
display "c_2903_GA = " %20.6f f1667
* f1668 = mwh_home_2903_GA; expected 13.95689968867505
scalar f1668 = f1666/f1667
display "mwh_home_2903_GA = " %20.6f f1668
* f1669 = s_2911_OK; expected 383986.0
quietly summarize value if role == "s_2911_OK"
scalar f1669 = r(sum)
display "s_2911_OK = " %20.6f f1669
* f1670 = c_2911_OK; expected 24981.0
quietly summarize value if role == "c_2911_OK"
scalar f1670 = r(sum)
display "c_2911_OK = " %20.6f f1670
* f1671 = mwh_home_2911_OK; expected 15.371122052760098
scalar f1671 = f1669/f1670
display "mwh_home_2911_OK = " %20.6f f1671
* f1672 = s_2960_TN; expected 427996.0
quietly summarize value if role == "s_2960_TN"
scalar f1672 = r(sum)
display "s_2960_TN = " %20.6f f1672
* f1673 = c_2960_TN; expected 29863.0
quietly summarize value if role == "c_2960_TN"
scalar f1673 = r(sum)
display "c_2960_TN = " %20.6f f1673
* f1674 = mwh_home_2960_TN; expected 14.331982721092992
scalar f1674 = f1672/f1673
display "mwh_home_2960_TN = " %20.6f f1674
* f1675 = s_2985_ND; expected 243312.0
quietly summarize value if role == "s_2985_ND"
scalar f1675 = r(sum)
display "s_2985_ND = " %20.6f f1675
* f1676 = c_2985_ND; expected 19650.0
quietly summarize value if role == "c_2985_ND"
scalar f1676 = r(sum)
display "c_2985_ND = " %20.6f f1676
* f1677 = mwh_home_2985_ND; expected 12.382290076335877
scalar f1677 = f1675/f1676
display "mwh_home_2985_ND = " %20.6f f1677
* f1678 = s_298_LA; expected 277983.0
quietly summarize value if role == "s_298_LA"
scalar f1678 = r(sum)
display "s_298_LA = " %20.6f f1678
* f1679 = c_298_LA; expected 19425.0
quietly summarize value if role == "c_298_LA"
scalar f1679 = r(sum)
display "c_298_LA = " %20.6f f1679
* f1680 = mwh_home_298_LA; expected 14.31057915057915
scalar f1680 = f1678/f1679
display "mwh_home_298_LA = " %20.6f f1680
* f1681 = s_3046_NC; expected 17372516.0
quietly summarize value if role == "s_3046_NC"
scalar f1681 = r(sum)
display "s_3046_NC = " %20.6f f1681
* f1682 = c_3046_NC; expected 1383941.0
quietly summarize value if role == "c_3046_NC"
scalar f1682 = r(sum)
display "c_3046_NC = " %20.6f f1682
* f1683 = mwh_home_3046_NC; expected 12.552931085935022
scalar f1683 = f1681/f1682
display "mwh_home_3046_NC = " %20.6f f1683
* f1684 = s_3046_SC; expected 2081753.0
quietly summarize value if role == "s_3046_SC"
scalar f1684 = r(sum)
display "s_3046_SC = " %20.6f f1684
* f1685 = c_3046_SC; expected 143884.0
quietly summarize value if role == "c_3046_SC"
scalar f1685 = r(sum)
display "c_3046_SC = " %20.6f f1685
* f1686 = mwh_home_3046_SC; expected 14.468273053292931
scalar f1686 = f1684/f1685
display "mwh_home_3046_SC = " %20.6f f1686
* f1687 = s_30518_AZ; expected 457870.0
quietly summarize value if role == "s_30518_AZ"
scalar f1687 = r(sum)
display "s_30518_AZ = " %20.6f f1687
* f1688 = c_30518_AZ; expected 32951.0
quietly summarize value if role == "c_30518_AZ"
scalar f1688 = r(sum)
display "c_30518_AZ = " %20.6f f1688
* f1689 = mwh_home_30518_AZ; expected 13.895481169008528
scalar f1689 = f1687/f1688
display "mwh_home_30518_AZ = " %20.6f f1689
* f1690 = s_3075_TN; expected 183344.0
quietly summarize value if role == "s_3075_TN"
scalar f1690 = r(sum)
display "s_3075_TN = " %20.6f f1690
* f1691 = c_3075_TN; expected 12348.0
quietly summarize value if role == "c_3075_TN"
scalar f1691 = r(sum)
display "c_3075_TN = " %20.6f f1691
* f1692 = mwh_home_3075_TN; expected 14.848072562358277
scalar f1692 = f1690/f1691
display "mwh_home_3075_TN = " %20.6f f1692
* f1693 = s_3081_GA; expected 781312.0
quietly summarize value if role == "s_3081_GA"
scalar f1693 = r(sum)
display "s_3081_GA = " %20.6f f1693
* f1694 = c_3081_GA; expected 53707.0
quietly summarize value if role == "c_3081_GA"
scalar f1694 = r(sum)
display "c_3081_GA = " %20.6f f1694
* f1695 = mwh_home_3081_GA; expected 14.547675349581992
scalar f1695 = f1693/f1694
display "mwh_home_3081_GA = " %20.6f f1695
* f1696 = s_3093_AR; expected 1361461.0
quietly summarize value if role == "s_3093_AR"
scalar f1696 = r(sum)
display "s_3093_AR = " %20.6f f1696
* f1697 = c_3093_AR; expected 104579.0
quietly summarize value if role == "c_3093_AR"
scalar f1697 = r(sum)
display "c_3093_AR = " %20.6f f1697
* f1698 = mwh_home_3093_AR; expected 13.018493196530851
scalar f1698 = f1696/f1697
display "mwh_home_3093_AR = " %20.6f f1698
* f1699 = s_3093_MO; expected 134352.0
quietly summarize value if role == "s_3093_MO"
scalar f1699 = r(sum)
display "s_3093_MO = " %20.6f f1699
* f1700 = c_3093_MO; expected 12212.0
quietly summarize value if role == "c_3093_MO"
scalar f1700 = r(sum)
display "c_3093_MO = " %20.6f f1700
* f1701 = mwh_home_3093_MO; expected 11.001637733377006
scalar f1701 = f1699/f1700
display "mwh_home_3093_MO = " %20.6f f1701
* f1702 = s_3107_NC; expected 499000.0
quietly summarize value if role == "s_3107_NC"
scalar f1702 = r(sum)
display "s_3107_NC = " %20.6f f1702
* f1703 = c_3107_NC; expected 39424.0
quietly summarize value if role == "c_3107_NC"
scalar f1703 = r(sum)
display "c_3107_NC = " %20.6f f1703
* f1704 = mwh_home_3107_NC; expected 12.65726461038961
scalar f1704 = f1702/f1703
display "mwh_home_3107_NC = " %20.6f f1704
* f1705 = s_31833_FL; expected 176907.0
quietly summarize value if role == "s_31833_FL"
scalar f1705 = r(sum)
display "s_31833_FL = " %20.6f f1705
* f1706 = c_31833_FL; expected 11266.0
quietly summarize value if role == "c_31833_FL"
scalar f1706 = r(sum)
display "c_31833_FL = " %20.6f f1706
* f1707 = mwh_home_31833_FL; expected 15.702733889579266
scalar f1707 = f1705/f1706
display "mwh_home_31833_FL = " %20.6f f1707
* f1708 = s_31833_GA; expected 401816.0
quietly summarize value if role == "s_31833_GA"
scalar f1708 = r(sum)
display "s_31833_GA = " %20.6f f1708
* f1709 = c_31833_GA; expected 28463.0
quietly summarize value if role == "c_31833_GA"
scalar f1709 = r(sum)
display "c_31833_GA = " %20.6f f1709
* f1710 = mwh_home_31833_GA; expected 14.117134525524365
scalar f1710 = f1708/f1709
display "mwh_home_31833_GA = " %20.6f f1710
* f1711 = s_3203_IA; expected 177963.0
quietly summarize value if role == "s_3203_IA"
scalar f1711 = r(sum)
display "s_3203_IA = " %20.6f f1711
* f1712 = c_3203_IA; expected 17746.0
quietly summarize value if role == "c_3203_IA"
scalar f1712 = r(sum)
display "c_3203_IA = " %20.6f f1712
* f1713 = mwh_home_3203_IA; expected 10.028344415642962
scalar f1713 = f1711/f1712
display "mwh_home_3203_IA = " %20.6f f1713
* f1714 = s_3222_AL; expected 632860.0
quietly summarize value if role == "s_3222_AL"
scalar f1714 = r(sum)
display "s_3222_AL = " %20.6f f1714
* f1715 = c_3222_AL; expected 45580.0
quietly summarize value if role == "c_3222_AL"
scalar f1715 = r(sum)
display "c_3222_AL = " %20.6f f1715
* f1716 = mwh_home_3222_AL; expected 13.884598508117595
scalar f1716 = f1714/f1715
display "mwh_home_3222_AL = " %20.6f f1716
* f1717 = s_3226_OK; expected 360643.0
quietly summarize value if role == "s_3226_OK"
scalar f1717 = r(sum)
display "s_3226_OK = " %20.6f f1717
* f1718 = c_3226_OK; expected 20052.0
quietly summarize value if role == "c_3226_OK"
scalar f1718 = r(sum)
display "c_3226_OK = " %20.6f f1718
* f1719 = mwh_home_3226_OK; expected 17.985387991222822
scalar f1719 = f1717/f1718
display "mwh_home_3226_OK = " %20.6f f1719
* f1720 = s_3240_OR; expected 550170.0
quietly summarize value if role == "s_3240_OR"
scalar f1720 = r(sum)
display "s_3240_OR = " %20.6f f1720
* f1721 = c_3240_OR; expected 35385.0
quietly summarize value if role == "c_3240_OR"
scalar f1721 = r(sum)
display "c_3240_OR = " %20.6f f1721
* f1722 = mwh_home_3240_OR; expected 15.548113607460788
scalar f1722 = f1720/f1721
display "mwh_home_3240_OR = " %20.6f f1722
* f1723 = s_3245_FL; expected 414540.0
quietly summarize value if role == "s_3245_FL"
scalar f1723 = r(sum)
display "s_3245_FL = " %20.6f f1723
* f1724 = c_3245_FL; expected 32972.0
quietly summarize value if role == "c_3245_FL"
scalar f1724 = r(sum)
display "c_3245_FL = " %20.6f f1724
* f1725 = mwh_home_3245_FL; expected 12.572485745481014
scalar f1725 = f1723/f1724
display "mwh_home_3245_FL = " %20.6f f1725
* f1726 = s_3248_GA; expected 963205.0
quietly summarize value if role == "s_3248_GA"
scalar f1726 = r(sum)
display "s_3248_GA = " %20.6f f1726
* f1727 = c_3248_GA; expected 62546.0
quietly summarize value if role == "c_3248_GA"
scalar f1727 = r(sum)
display "c_3248_GA = " %20.6f f1727
* f1728 = mwh_home_3248_GA; expected 15.399945640008953
scalar f1728 = f1726/f1727
display "mwh_home_3248_GA = " %20.6f f1728
* f1729 = s_3249_NY; expected 2056458.0
quietly summarize value if role == "s_3249_NY"
scalar f1729 = r(sum)
display "s_3249_NY = " %20.6f f1729
* f1730 = c_3249_NY; expected 246232.0
quietly summarize value if role == "c_3249_NY"
scalar f1730 = r(sum)
display "c_3249_NY = " %20.6f f1730
* f1731 = mwh_home_3249_NY; expected 8.351708957406023
scalar f1731 = f1729/f1730
display "mwh_home_3249_NY = " %20.6f f1731
* f1732 = s_3250_NC; expected 355692.0
quietly summarize value if role == "s_3250_NC"
scalar f1732 = r(sum)
display "s_3250_NC = " %20.6f f1732
* f1733 = c_3250_NC; expected 20677.0
quietly summarize value if role == "c_3250_NC"
scalar f1733 = r(sum)
display "c_3250_NC = " %20.6f f1733
* f1734 = mwh_home_3250_NC; expected 17.20230207476907
scalar f1734 = f1732/f1733
display "mwh_home_3250_NC = " %20.6f f1734
* f1735 = s_3264_OR; expected 422722.0
quietly summarize value if role == "s_3264_OR"
scalar f1735 = r(sum)
display "s_3264_OR = " %20.6f f1735
* f1736 = c_3264_OR; expected 36113.0
quietly summarize value if role == "c_3264_OR"
scalar f1736 = r(sum)
display "c_3264_OR = " %20.6f f1736
* f1737 = mwh_home_3264_OR; expected 11.705535402763548
scalar f1737 = f1735/f1736
display "mwh_home_3264_OR = " %20.6f f1737
* f1738 = s_3265_LA; expected 3776569.0
quietly summarize value if role == "s_3265_LA"
scalar f1738 = r(sum)
display "s_3265_LA = " %20.6f f1738
* f1739 = c_3265_LA; expected 252816.0
quietly summarize value if role == "c_3265_LA"
scalar f1739 = r(sum)
display "c_3265_LA = " %20.6f f1739
* f1740 = mwh_home_3265_LA; expected 14.93801420796152
scalar f1740 = f1738/f1739
display "mwh_home_3265_LA = " %20.6f f1740
* f1741 = s_3266_ME; expected 3468170.0
quietly summarize value if role == "s_3266_ME"
scalar f1741 = r(sum)
display "s_3266_ME = " %20.6f f1741
* f1742 = c_3266_ME; expected 537632.0
quietly summarize value if role == "c_3266_ME"
scalar f1742 = r(sum)
display "c_3266_ME = " %20.6f f1742
* f1743 = mwh_home_3266_ME; expected 6.450825099696447
scalar f1743 = f1741/f1742
display "mwh_home_3266_ME = " %20.6f f1743
* f1744 = s_3268_MO; expected 193763.0
quietly summarize value if role == "s_3268_MO"
scalar f1744 = r(sum)
display "s_3268_MO = " %20.6f f1744
* f1745 = c_3268_MO; expected 11259.0
quietly summarize value if role == "c_3268_MO"
scalar f1745 = r(sum)
display "c_3268_MO = " %20.6f f1745
* f1746 = mwh_home_3268_MO; expected 17.209610089706015
scalar f1746 = f1744/f1745
display "mwh_home_3268_MO = " %20.6f f1746
* f1747 = s_3273_NM; expected 134455.0
quietly summarize value if role == "s_3273_NM"
scalar f1747 = r(sum)
display "s_3273_NM = " %20.6f f1747
* f1748 = c_3273_NM; expected 19323.0
quietly summarize value if role == "c_3273_NM"
scalar f1748 = r(sum)
display "c_3273_NM = " %20.6f f1748
* f1749 = mwh_home_3273_NM; expected 6.958288050509755
scalar f1749 = f1747/f1748
display "mwh_home_3273_NM = " %20.6f f1749
* f1750 = s_3282_TX; expected 519510.0
quietly summarize value if role == "s_3282_TX"
scalar f1750 = r(sum)
display "s_3282_TX = " %20.6f f1750
* f1751 = c_3282_TX; expected 40305.0
quietly summarize value if role == "c_3282_TX"
scalar f1751 = r(sum)
display "c_3282_TX = " %20.6f f1751
* f1752 = mwh_home_3282_TX; expected 12.889467807964273
scalar f1752 = f1750/f1751
display "mwh_home_3282_TX = " %20.6f f1752
* f1753 = s_3291_VA; expected 525297.0
quietly summarize value if role == "s_3291_VA"
scalar f1753 = r(sum)
display "s_3291_VA = " %20.6f f1753
* f1754 = c_3291_VA; expected 35353.0
quietly summarize value if role == "c_3291_VA"
scalar f1754 = r(sum)
display "c_3291_VA = " %20.6f f1754
* f1755 = mwh_home_3291_VA; expected 14.858625859191582
scalar f1755 = f1753/f1754
display "mwh_home_3291_VA = " %20.6f f1755
* f1756 = s_3400_MN; expected 90052.0
quietly summarize value if role == "s_3400_MN"
scalar f1756 = r(sum)
display "s_3400_MN = " %20.6f f1756
* f1757 = c_3400_MN; expected 11194.0
quietly summarize value if role == "c_3400_MN"
scalar f1757 = r(sum)
display "c_3400_MN = " %20.6f f1757
* f1758 = mwh_home_3400_MN; expected 8.044666785778096
scalar f1758 = f1756/f1757
display "mwh_home_3400_MN = " %20.6f f1758
* f1759 = s_3408_GA; expected 156747.0
quietly summarize value if role == "s_3408_GA"
scalar f1759 = r(sum)
display "s_3408_GA = " %20.6f f1759
* f1760 = c_3408_GA; expected 11305.0
quietly summarize value if role == "c_3408_GA"
scalar f1760 = r(sum)
display "c_3408_GA = " %20.6f f1760
* f1761 = mwh_home_3408_GA; expected 13.865280849181778
scalar f1761 = f1759/f1760
display "mwh_home_3408_GA = " %20.6f f1761
* f1762 = s_3408_TN; expected 2218814.0
quietly summarize value if role == "s_3408_TN"
scalar f1762 = r(sum)
display "s_3408_TN = " %20.6f f1762
* f1763 = c_3408_TN; expected 164914.0
quietly summarize value if role == "c_3408_TN"
scalar f1763 = r(sum)
display "c_3408_TN = " %20.6f f1763
* f1764 = mwh_home_3408_TN; expected 13.454370156566453
scalar f1764 = f1762/f1763
display "mwh_home_3408_TN = " %20.6f f1764
* f1765 = s_3413_WA; expected 896094.0
quietly summarize value if role == "s_3413_WA"
scalar f1765 = r(sum)
display "s_3413_WA = " %20.6f f1765
* f1766 = c_3413_WA; expected 42571.0
quietly summarize value if role == "c_3413_WA"
scalar f1766 = r(sum)
display "c_3413_WA = " %20.6f f1766
* f1767 = mwh_home_3413_WA; expected 21.049399826172746
scalar f1767 = f1765/f1766
display "mwh_home_3413_WA = " %20.6f f1767
* f1768 = s_3426_AL; expected 260347.0
quietly summarize value if role == "s_3426_AL"
scalar f1768 = r(sum)
display "s_3426_AL = " %20.6f f1768
* f1769 = c_3426_AL; expected 19006.0
quietly summarize value if role == "c_3426_AL"
scalar f1769 = r(sum)
display "c_3426_AL = " %20.6f f1769
* f1770 = mwh_home_3426_AL; expected 13.698147953277912
scalar f1770 = f1768/f1769
display "mwh_home_3426_AL = " %20.6f f1770
* f1771 = s_3436_MI; expected 301365.0
quietly summarize value if role == "s_3436_MI"
scalar f1771 = r(sum)
display "s_3436_MI = " %20.6f f1771
* f1772 = c_3436_MI; expected 35548.0
quietly summarize value if role == "c_3436_MI"
scalar f1772 = r(sum)
display "c_3436_MI = " %20.6f f1772
* f1773 = mwh_home_3436_MI; expected 8.477692134578598
scalar f1773 = f1771/f1772
display "mwh_home_3436_MI = " %20.6f f1773
* f1774 = s_3461_WY; expected 278404.0
quietly summarize value if role == "s_3461_WY"
scalar f1774 = r(sum)
display "s_3461_WY = " %20.6f f1774
* f1775 = c_3461_WY; expected 44072.0
quietly summarize value if role == "c_3461_WY"
scalar f1775 = r(sum)
display "c_3461_WY = " %20.6f f1775
* f1776 = mwh_home_3461_WY; expected 6.31702668360864
scalar f1776 = f1774/f1775
display "mwh_home_3461_WY = " %20.6f f1776
* f1777 = s_3470_TX; expected 314559.0
quietly summarize value if role == "s_3470_TX"
scalar f1777 = r(sum)
display "s_3470_TX = " %20.6f f1777
* f1778 = c_3470_TX; expected 22613.0
quietly summarize value if role == "c_3470_TX"
scalar f1778 = r(sum)
display "c_3470_TX = " %20.6f f1778
* f1779 = mwh_home_3470_TX; expected 13.910538185999204
scalar f1779 = f1777/f1778
display "mwh_home_3470_TX = " %20.6f f1779
* f1780 = s_3477_MA; expected 202331.0
quietly summarize value if role == "s_3477_MA"
scalar f1780 = r(sum)
display "s_3477_MA = " %20.6f f1780
* f1781 = c_3477_MA; expected 23231.0
quietly summarize value if role == "c_3477_MA"
scalar f1781 = r(sum)
display "c_3477_MA = " %20.6f f1781
* f1782 = mwh_home_3477_MA; expected 8.70952606431062
scalar f1782 = f1780/f1781
display "mwh_home_3477_MA = " %20.6f f1782
* f1783 = s_3478_OK; expected 182954.0
quietly summarize value if role == "s_3478_OK"
scalar f1783 = r(sum)
display "s_3478_OK = " %20.6f f1783
* f1784 = c_3478_OK; expected 15541.0
quietly summarize value if role == "c_3478_OK"
scalar f1784 = r(sum)
display "c_3478_OK = " %20.6f f1784
* f1785 = mwh_home_3478_OK; expected 11.772344121999872
scalar f1785 = f1783/f1784
display "mwh_home_3478_OK = " %20.6f f1785
* f1786 = s_3502_FL; expected 857010.0
quietly summarize value if role == "s_3502_FL"
scalar f1786 = r(sum)
display "s_3502_FL = " %20.6f f1786
* f1787 = c_3502_FL; expected 59407.0
quietly summarize value if role == "c_3502_FL"
scalar f1787 = r(sum)
display "c_3502_FL = " %20.6f f1787
* f1788 = mwh_home_3502_FL; expected 14.42607773494706
scalar f1788 = f1786/f1787
display "mwh_home_3502_FL = " %20.6f f1788
* f1789 = s_3503_MD; expected 715047.0
quietly summarize value if role == "s_3503_MD"
scalar f1789 = r(sum)
display "s_3503_MD = " %20.6f f1789
* f1790 = c_3503_MD; expected 50981.0
quietly summarize value if role == "c_3503_MD"
scalar f1790 = r(sum)
display "c_3503_MD = " %20.6f f1790
* f1791 = mwh_home_3503_MD; expected 14.025754692924815
scalar f1791 = f1789/f1790
display "mwh_home_3503_MD = " %20.6f f1791
* f1792 = s_3522_AK; expected 575950.0
quietly summarize value if role == "s_3522_AK"
scalar f1792 = r(sum)
display "s_3522_AK = " %20.6f f1792
* f1793 = c_3522_AK; expected 97742.0
quietly summarize value if role == "c_3522_AK"
scalar f1793 = r(sum)
display "c_3522_AK = " %20.6f f1793
* f1794 = mwh_home_3522_AK; expected 5.892553866301078
scalar f1794 = f1792/f1793
display "mwh_home_3522_AK = " %20.6f f1794
* f1795 = s_3527_OK; expected 313465.0
quietly summarize value if role == "s_3527_OK"
scalar f1795 = r(sum)
display "s_3527_OK = " %20.6f f1795
* f1796 = c_3527_OK; expected 21697.0
quietly summarize value if role == "c_3527_OK"
scalar f1796 = r(sum)
display "c_3527_OK = " %20.6f f1796
* f1797 = mwh_home_3527_OK; expected 14.447389039959441
scalar f1797 = f1795/f1796
display "mwh_home_3527_OK = " %20.6f f1797
* f1798 = s_3542_OH; expected 3052928.0
quietly summarize value if role == "s_3542_OH"
scalar f1798 = r(sum)
display "s_3542_OH = " %20.6f f1798
* f1799 = c_3542_OH; expected 277897.0
quietly summarize value if role == "c_3542_OH"
scalar f1799 = r(sum)
display "c_3542_OH = " %20.6f f1799
* f1800 = mwh_home_3542_OH; expected 10.985825683616591
scalar f1800 = f1798/f1799
display "mwh_home_3542_OH = " %20.6f f1800
* f1801 = s_3600_MO; expected 311288.0
quietly summarize value if role == "s_3600_MO"
scalar f1801 = r(sum)
display "s_3600_MO = " %20.6f f1801
* f1802 = c_3600_MO; expected 24997.0
quietly summarize value if role == "c_3600_MO"
scalar f1802 = r(sum)
display "c_3600_MO = " %20.6f f1802
* f1803 = mwh_home_3600_MO; expected 12.453014361723406
scalar f1803 = f1801/f1802
display "mwh_home_3600_MO = " %20.6f f1803
* f1804 = s_3641_LA; expected 294713.0
quietly summarize value if role == "s_3641_LA"
scalar f1804 = r(sum)
display "s_3641_LA = " %20.6f f1804
* f1805 = c_3641_LA; expected 21354.0
quietly summarize value if role == "c_3641_LA"
scalar f1805 = r(sum)
display "c_3641_LA = " %20.6f f1805
* f1806 = mwh_home_3641_LA; expected 13.801301863819425
scalar f1806 = f1804/f1805
display "mwh_home_3641_LA = " %20.6f f1806
* f1807 = s_3644_WA; expected 460897.0
quietly summarize value if role == "s_3644_WA"
scalar f1807 = r(sum)
display "s_3644_WA = " %20.6f f1807
* f1808 = c_3644_WA; expected 30934.0
quietly summarize value if role == "c_3644_WA"
scalar f1808 = r(sum)
display "c_3644_WA = " %20.6f f1808
* f1809 = mwh_home_3644_WA; expected 14.89936639296567
scalar f1809 = f1807/f1808
display "mwh_home_3644_WA = " %20.6f f1809
* f1810 = s_3647_OK; expected 133967.0
quietly summarize value if role == "s_3647_OK"
scalar f1810 = r(sum)
display "s_3647_OK = " %20.6f f1810
* f1811 = c_3647_OK; expected 12012.0
quietly summarize value if role == "c_3647_OK"
scalar f1811 = r(sum)
display "c_3647_OK = " %20.6f f1811
* f1812 = mwh_home_3647_OK; expected 11.152763902763903
scalar f1812 = f1810/f1811
display "mwh_home_3647_OK = " %20.6f f1812
* f1813 = s_3660_WA; expected 2632483.0
quietly summarize value if role == "s_3660_WA"
scalar f1813 = r(sum)
display "s_3660_WA = " %20.6f f1813
* f1814 = c_3660_WA; expected 223119.0
quietly summarize value if role == "c_3660_WA"
scalar f1814 = r(sum)
display "c_3660_WA = " %20.6f f1814
* f1815 = mwh_home_3660_WA; expected 11.798560409467594
scalar f1815 = f1813/f1814
display "mwh_home_3660_WA = " %20.6f f1815
* f1816 = s_3687_KY; expected 353743.0
quietly summarize value if role == "s_3687_KY"
scalar f1816 = r(sum)
display "s_3687_KY = " %20.6f f1816
* f1817 = c_3687_KY; expected 26315.0
quietly summarize value if role == "c_3687_KY"
scalar f1817 = r(sum)
display "c_3687_KY = " %20.6f f1817
* f1818 = mwh_home_3687_KY; expected 13.442637279118374
scalar f1818 = f1816/f1817
display "mwh_home_3687_KY = " %20.6f f1818
* f1819 = s_3704_TN; expected 1084563.0
quietly summarize value if role == "s_3704_TN"
scalar f1819 = r(sum)
display "s_3704_TN = " %20.6f f1819
* f1820 = c_3704_TN; expected 77509.0
quietly summarize value if role == "c_3704_TN"
scalar f1820 = r(sum)
display "c_3704_TN = " %20.6f f1820
* f1821 = mwh_home_3704_TN; expected 13.992736327394239
scalar f1821 = f1819/f1820
display "mwh_home_3704_TN = " %20.6f f1821
* f1822 = s_3712_AR; expected 117177.0
quietly summarize value if role == "s_3712_AR"
scalar f1822 = r(sum)
display "s_3712_AR = " %20.6f f1822
* f1823 = c_3712_AR; expected 10503.0
quietly summarize value if role == "c_3712_AR"
scalar f1823 = r(sum)
display "c_3712_AR = " %20.6f f1823
* f1824 = mwh_home_3712_AR; expected 11.15652670665524
scalar f1824 = f1822/f1823
display "mwh_home_3712_AR = " %20.6f f1824
* f1825 = s_3755_OH; expected 1048189.0
quietly summarize value if role == "s_3755_OH"
scalar f1825 = r(sum)
display "s_3755_OH = " %20.6f f1825
* f1826 = c_3755_OH; expected 137419.0
quietly summarize value if role == "c_3755_OH"
scalar f1826 = r(sum)
display "c_3755_OH = " %20.6f f1826
* f1827 = mwh_home_3755_OH; expected 7.62768612782803
scalar f1827 = f1825/f1826
display "mwh_home_3755_OH = " %20.6f f1827
* f1828 = s_3757_FL; expected 2546832.0
quietly summarize value if role == "s_3757_FL"
scalar f1828 = r(sum)
display "s_3757_FL = " %20.6f f1828
* f1829 = c_3757_FL; expected 173966.0
quietly summarize value if role == "c_3757_FL"
scalar f1829 = r(sum)
display "c_3757_FL = " %20.6f f1829
* f1830 = mwh_home_3757_FL; expected 14.639826172930343
scalar f1830 = f1828/f1829
display "mwh_home_3757_FL = " %20.6f f1830
* f1831 = s_3758_TN; expected 399019.0
quietly summarize value if role == "s_3758_TN"
scalar f1831 = r(sum)
display "s_3758_TN = " %20.6f f1831
* f1832 = c_3758_TN; expected 29740.0
quietly summarize value if role == "c_3758_TN"
scalar f1832 = r(sum)
display "c_3758_TN = " %20.6f f1832
* f1833 = mwh_home_3758_TN; expected 13.416913248150639
scalar f1833 = f1831/f1832
display "mwh_home_3758_TN = " %20.6f f1833
* f1834 = s_3762_OH; expected 397863.0
quietly summarize value if role == "s_3762_OH"
scalar f1834 = r(sum)
display "s_3762_OH = " %20.6f f1834
* f1835 = c_3762_OH; expected 64905.0
quietly summarize value if role == "c_3762_OH"
scalar f1835 = r(sum)
display "c_3762_OH = " %20.6f f1835
* f1836 = mwh_home_3762_OH; expected 6.129928356829212
scalar f1836 = f1834/f1835
display "mwh_home_3762_OH = " %20.6f f1836
* f1837 = s_38084_MI; expected 934502.0
quietly summarize value if role == "s_38084_MI"
scalar f1837 = r(sum)
display "s_38084_MI = " %20.6f f1837
* f1838 = c_38084_MI; expected 123277.0
quietly summarize value if role == "c_38084_MI"
scalar f1838 = r(sum)
display "c_38084_MI = " %20.6f f1838
* f1839 = mwh_home_38084_MI; expected 7.580505690436984
scalar f1839 = f1837/f1838
display "mwh_home_38084_MI = " %20.6f f1839
* f1840 = s_3812_TN; expected 385122.0
quietly summarize value if role == "s_3812_TN"
scalar f1840 = r(sum)
display "s_3812_TN = " %20.6f f1840
* f1841 = c_3812_TN; expected 26320.0
quietly summarize value if role == "c_3812_TN"
scalar f1841 = r(sum)
display "c_3812_TN = " %20.6f f1841
* f1842 = mwh_home_3812_TN; expected 14.632294832826748
scalar f1842 = f1840/f1841
display "mwh_home_3812_TN = " %20.6f f1842
* f1843 = s_3828_MI; expected 305682.0
quietly summarize value if role == "s_3828_MI"
scalar f1843 = r(sum)
display "s_3828_MI = " %20.6f f1843
* f1844 = c_3828_MI; expected 36144.0
quietly summarize value if role == "c_3828_MI"
scalar f1844 = r(sum)
display "c_3828_MI = " %20.6f f1844
* f1845 = mwh_home_3828_MI; expected 8.457337317397078
scalar f1845 = f1843/f1844
display "mwh_home_3828_MI = " %20.6f f1845
* f1846 = s_3841_MS; expected 1245066.0
quietly summarize value if role == "s_3841_MS"
scalar f1846 = r(sum)
display "s_3841_MS = " %20.6f f1846
* f1847 = c_3841_MS; expected 84194.0
quietly summarize value if role == "c_3841_MS"
scalar f1847 = r(sum)
display "c_3841_MS = " %20.6f f1847
* f1848 = mwh_home_3841_MS; expected 14.788060906952989
scalar f1848 = f1846/f1847
display "mwh_home_3841_MS = " %20.6f f1848
* f1849 = s_3843_GA; expected 323311.0
quietly summarize value if role == "s_3843_GA"
scalar f1849 = r(sum)
display "s_3843_GA = " %20.6f f1849
* f1850 = c_3843_GA; expected 21397.0
quietly summarize value if role == "c_3843_GA"
scalar f1850 = r(sum)
display "c_3843_GA = " %20.6f f1850
* f1851 = mwh_home_3843_GA; expected 15.110108893770155
scalar f1851 = f1849/f1850
display "mwh_home_3843_GA = " %20.6f f1851
* f1852 = s_3855_TN; expected 426515.0
quietly summarize value if role == "s_3855_TN"
scalar f1852 = r(sum)
display "s_3855_TN = " %20.6f f1852
* f1853 = c_3855_TN; expected 32032.0
quietly summarize value if role == "c_3855_TN"
scalar f1853 = r(sum)
display "c_3855_TN = " %20.6f f1853
* f1854 = mwh_home_3855_TN; expected 13.31527847152847
scalar f1854 = f1852/f1853
display "mwh_home_3855_TN = " %20.6f f1854
* f1855 = s_3916_GA; expected 2719053.0
quietly summarize value if role == "s_3916_GA"
scalar f1855 = r(sum)
display "s_3916_GA = " %20.6f f1855
* f1856 = c_3916_GA; expected 203131.0
quietly summarize value if role == "c_3916_GA"
scalar f1856 = r(sum)
display "c_3916_GA = " %20.6f f1856
* f1857 = mwh_home_3916_GA; expected 13.385711683593346
scalar f1857 = f1855/f1856
display "mwh_home_3916_GA = " %20.6f f1857
* f1858 = s_392_MI; expected 88045.0
quietly summarize value if role == "s_392_MI"
scalar f1858 = r(sum)
display "s_392_MI = " %20.6f f1858
* f1859 = c_392_MI; expected 13754.0
quietly summarize value if role == "c_392_MI"
scalar f1859 = r(sum)
display "c_392_MI = " %20.6f f1859
* f1860 = mwh_home_392_MI; expected 6.401410498763996
scalar f1860 = f1858/f1859
display "mwh_home_392_MI = " %20.6f f1860
* f1861 = s_3940_TX; expected 479610.0
quietly summarize value if role == "s_3940_TX"
scalar f1861 = r(sum)
display "s_3940_TX = " %20.6f f1861
* f1862 = c_3940_TX; expected 42531.0
quietly summarize value if role == "c_3940_TX"
scalar f1862 = r(sum)
display "c_3940_TX = " %20.6f f1862
* f1863 = mwh_home_3940_TX; expected 11.276715807293504
scalar f1863 = f1861/f1862
display "mwh_home_3940_TX = " %20.6f f1863
* f1864 = s_3989_CO; expected 1589679.0
quietly summarize value if role == "s_3989_CO"
scalar f1864 = r(sum)
display "s_3989_CO = " %20.6f f1864
* f1865 = c_3989_CO; expected 220059.0
quietly summarize value if role == "c_3989_CO"
scalar f1865 = r(sum)
display "c_3989_CO = " %20.6f f1865
* f1866 = mwh_home_3989_CO; expected 7.223876324076725
scalar f1866 = f1864/f1865
display "mwh_home_3989_CO = " %20.6f f1866
* f1867 = s_4003_CA; expected 107714.0
quietly summarize value if role == "s_4003_CA"
scalar f1867 = r(sum)
display "s_4003_CA = " %20.6f f1867
* f1868 = c_4003_CA; expected 17367.0
quietly summarize value if role == "c_4003_CA"
scalar f1868 = r(sum)
display "c_4003_CA = " %20.6f f1868
* f1869 = mwh_home_4003_CA; expected 6.202222606092014
scalar f1869 = f1867/f1868
display "mwh_home_4003_CA = " %20.6f f1869
* f1870 = s_40127_AL; expected 222927.0
quietly summarize value if role == "s_40127_AL"
scalar f1870 = r(sum)
display "s_40127_AL = " %20.6f f1870
* f1871 = c_40127_AL; expected 18723.0
quietly summarize value if role == "c_40127_AL"
scalar f1871 = r(sum)
display "c_40127_AL = " %20.6f f1871
* f1872 = mwh_home_40127_AL; expected 11.906585483095657
scalar f1872 = f1870/f1871
display "mwh_home_40127_AL = " %20.6f f1872
* f1873 = s_40165_UT; expected 455714.0
quietly summarize value if role == "s_40165_UT"
scalar f1873 = r(sum)
display "s_40165_UT = " %20.6f f1873
* f1874 = c_40165_UT; expected 28410.0
quietly summarize value if role == "c_40165_UT"
scalar f1874 = r(sum)
display "c_40165_UT = " %20.6f f1874
* f1875 = mwh_home_40165_UT; expected 16.040619500175996
scalar f1875 = f1873/f1874
display "mwh_home_40165_UT = " %20.6f f1875
* f1876 = s_40166_TN; expected 338288.0
quietly summarize value if role == "s_40166_TN"
scalar f1876 = r(sum)
display "s_40166_TN = " %20.6f f1876
* f1877 = c_40166_TN; expected 19723.0
quietly summarize value if role == "c_40166_TN"
scalar f1877 = r(sum)
display "c_40166_TN = " %20.6f f1877
* f1878 = mwh_home_40166_TN; expected 17.151954570805657
scalar f1878 = f1876/f1877
display "mwh_home_40166_TN = " %20.6f f1878
* f1879 = s_40167_PA; expected 132305.0
quietly summarize value if role == "s_40167_PA"
scalar f1879 = r(sum)
display "s_40167_PA = " %20.6f f1879
* f1880 = c_40167_PA; expected 12354.0
quietly summarize value if role == "c_40167_PA"
scalar f1880 = r(sum)
display "c_40167_PA = " %20.6f f1880
* f1881 = mwh_home_40167_PA; expected 10.709486805892828
scalar f1881 = f1879/f1880
display "mwh_home_40167_PA = " %20.6f f1881
* f1882 = s_40212_GA; expected 946146.0
quietly summarize value if role == "s_40212_GA"
scalar f1882 = r(sum)
display "s_40212_GA = " %20.6f f1882
* f1883 = c_40212_GA; expected 66177.0
quietly summarize value if role == "c_40212_GA"
scalar f1883 = r(sum)
display "c_40212_GA = " %20.6f f1883
* f1884 = mwh_home_40212_GA; expected 14.297202955709688
scalar f1884 = f1882/f1883
display "mwh_home_40212_GA = " %20.6f f1884
* f1885 = s_40220_PA; expected 462539.0
quietly summarize value if role == "s_40220_PA"
scalar f1885 = r(sum)
display "s_40220_PA = " %20.6f f1885
* f1886 = c_40220_PA; expected 32580.0
quietly summarize value if role == "c_40220_PA"
scalar f1886 = r(sum)
display "c_40220_PA = " %20.6f f1886
* f1887 = mwh_home_40220_PA; expected 14.197022713321056
scalar f1887 = f1885/f1886
display "mwh_home_40220_PA = " %20.6f f1887
* f1888 = s_40222_PA; expected 211803.0
quietly summarize value if role == "s_40222_PA"
scalar f1888 = r(sum)
display "s_40222_PA = " %20.6f f1888
* f1889 = c_40222_PA; expected 18057.0
quietly summarize value if role == "c_40222_PA"
scalar f1889 = r(sum)
display "c_40222_PA = " %20.6f f1889
* f1890 = mwh_home_40222_PA; expected 11.72968931716232
scalar f1890 = f1888/f1889
display "mwh_home_40222_PA = " %20.6f f1890
* f1891 = s_40224_PA; expected 224850.0
quietly summarize value if role == "s_40224_PA"
scalar f1891 = r(sum)
display "s_40224_PA = " %20.6f f1891
* f1892 = c_40224_PA; expected 23675.0
quietly summarize value if role == "c_40224_PA"
scalar f1892 = r(sum)
display "c_40224_PA = " %20.6f f1892
* f1893 = mwh_home_40224_PA; expected 9.497360084477297
scalar f1893 = f1891/f1892
display "mwh_home_40224_PA = " %20.6f f1893
* f1894 = s_40228_VA; expected 2479560.0
quietly summarize value if role == "s_40228_VA"
scalar f1894 = r(sum)
display "s_40228_VA = " %20.6f f1894
* f1895 = c_40228_VA; expected 172883.0
quietly summarize value if role == "c_40228_VA"
scalar f1895 = r(sum)
display "c_40228_VA = " %20.6f f1895
* f1896 = mwh_home_40228_VA; expected 14.34241654760734
scalar f1896 = f1894/f1895
display "mwh_home_40228_VA = " %20.6f f1896
* f1897 = s_40289_PA; expected 173309.0
quietly summarize value if role == "s_40289_PA"
scalar f1897 = r(sum)
display "s_40289_PA = " %20.6f f1897
* f1898 = c_40289_PA; expected 16765.0
quietly summarize value if role == "c_40289_PA"
scalar f1898 = r(sum)
display "c_40289_PA = " %20.6f f1898
* f1899 = mwh_home_40289_PA; expected 10.337548464062033
scalar f1899 = f1897/f1898
display "mwh_home_40289_PA = " %20.6f f1899
* f1900 = s_40290_PA; expected 124564.0
quietly summarize value if role == "s_40290_PA"
scalar f1900 = r(sum)
display "s_40290_PA = " %20.6f f1900
* f1901 = c_40290_PA; expected 18214.0
quietly summarize value if role == "c_40290_PA"
scalar f1901 = r(sum)
display "c_40290_PA = " %20.6f f1901
* f1902 = mwh_home_40290_PA; expected 6.83891512023718
scalar f1902 = f1900/f1901
display "mwh_home_40290_PA = " %20.6f f1902
* f1903 = s_40292_PA; expected 242965.0
quietly summarize value if role == "s_40292_PA"
scalar f1903 = r(sum)
display "s_40292_PA = " %20.6f f1903
* f1904 = c_40292_PA; expected 20951.0
quietly summarize value if role == "c_40292_PA"
scalar f1904 = r(sum)
display "c_40292_PA = " %20.6f f1904
* f1905 = mwh_home_40292_PA; expected 11.596821154121521
scalar f1905 = f1903/f1904
display "mwh_home_40292_PA = " %20.6f f1905
* f1906 = s_40293_PA; expected 205280.0
quietly summarize value if role == "s_40293_PA"
scalar f1906 = r(sum)
display "s_40293_PA = " %20.6f f1906
* f1907 = c_40293_PA; expected 18200.0
quietly summarize value if role == "c_40293_PA"
scalar f1907 = r(sum)
display "c_40293_PA = " %20.6f f1907
* f1908 = mwh_home_40293_PA; expected 11.27912087912088
scalar f1908 = f1906/f1907
display "mwh_home_40293_PA = " %20.6f f1908
* f1909 = s_40302_MS; expected 373829.0
quietly summarize value if role == "s_40302_MS"
scalar f1909 = r(sum)
display "s_40302_MS = " %20.6f f1909
* f1910 = c_40302_MS; expected 26836.0
quietly summarize value if role == "c_40302_MS"
scalar f1910 = r(sum)
display "c_40302_MS = " %20.6f f1910
* f1911 = mwh_home_40302_MS; expected 13.930131167088986
scalar f1911 = f1909/f1910
display "mwh_home_40302_MS = " %20.6f f1911
* f1912 = s_40303_MS; expected 167816.0
quietly summarize value if role == "s_40303_MS"
scalar f1912 = r(sum)
display "s_40303_MS = " %20.6f f1912
* f1913 = c_40303_MS; expected 10247.0
quietly summarize value if role == "c_40303_MS"
scalar f1913 = r(sum)
display "c_40303_MS = " %20.6f f1913
* f1914 = mwh_home_40303_MS; expected 16.37708597638333
scalar f1914 = f1912/f1913
display "mwh_home_40303_MS = " %20.6f f1914
* f1915 = s_40428_GU; expected 543146.0
quietly summarize value if role == "s_40428_GU"
scalar f1915 = r(sum)
display "s_40428_GU = " %20.6f f1915
* f1916 = c_40428_GU; expected 45885.0
quietly summarize value if role == "c_40428_GU"
scalar f1916 = r(sum)
display "c_40428_GU = " %20.6f f1916
* f1917 = mwh_home_40428_GU; expected 11.837114525444045
scalar f1917 = f1915/f1916
display "mwh_home_40428_GU = " %20.6f f1917
* f1918 = s_40429_AS; expected 63273.0
quietly summarize value if role == "s_40429_AS"
scalar f1918 = r(sum)
display "s_40429_AS = " %20.6f f1918
* f1919 = c_40429_AS; expected 10913.0
quietly summarize value if role == "c_40429_AS"
scalar f1919 = r(sum)
display "c_40429_AS = " %20.6f f1919
* f1920 = mwh_home_40429_AS; expected 5.797947402180885
scalar f1920 = f1918/f1919
display "mwh_home_40429_AS = " %20.6f f1920
* f1921 = s_40437_OR; expected 296510.0
quietly summarize value if role == "s_40437_OR"
scalar f1921 = r(sum)
display "s_40437_OR = " %20.6f f1921
* f1922 = c_40437_OR; expected 19946.0
quietly summarize value if role == "c_40437_OR"
scalar f1922 = r(sum)
display "c_40437_OR = " %20.6f f1922
* f1923 = mwh_home_40437_OR; expected 14.865637220495337
scalar f1923 = f1921/f1922
display "mwh_home_40437_OR = " %20.6f f1923
* f1924 = s_40438_OR; expected 228686.0
quietly summarize value if role == "s_40438_OR"
scalar f1924 = r(sum)
display "s_40438_OR = " %20.6f f1924
* f1925 = c_40438_OR; expected 16430.0
quietly summarize value if role == "c_40438_OR"
scalar f1925 = r(sum)
display "c_40438_OR = " %20.6f f1925
* f1926 = mwh_home_40438_OR; expected 13.918807060255629
scalar f1926 = f1924/f1925
display "mwh_home_40438_OR = " %20.6f f1926
* f1927 = s_4045_MO; expected 440521.0
quietly summarize value if role == "s_4045_MO"
scalar f1927 = r(sum)
display "s_4045_MO = " %20.6f f1927
* f1928 = c_4045_MO; expected 45899.0
quietly summarize value if role == "c_4045_MO"
scalar f1928 = r(sum)
display "c_4045_MO = " %20.6f f1928
* f1929 = mwh_home_4045_MO; expected 9.597616505806227
scalar f1929 = f1927/f1928
display "mwh_home_4045_MO = " %20.6f f1929
* f1930 = s_40606_NE; expected 231595.0
quietly summarize value if role == "s_40606_NE"
scalar f1930 = r(sum)
display "s_40606_NE = " %20.6f f1930
* f1931 = c_40606_NE; expected 22563.0
quietly summarize value if role == "c_40606_NE"
scalar f1931 = r(sum)
display "c_40606_NE = " %20.6f f1931
* f1932 = mwh_home_40606_NE; expected 10.264370872667643
scalar f1932 = f1930/f1931
display "mwh_home_40606_NE = " %20.6f f1932
* f1933 = s_4063_MO; expected 421358.0
quietly summarize value if role == "s_4063_MO"
scalar f1933 = r(sum)
display "s_4063_MO = " %20.6f f1933
* f1934 = c_4063_MO; expected 31352.0
quietly summarize value if role == "c_4063_MO"
scalar f1934 = r(sum)
display "c_4063_MO = " %20.6f f1934
* f1935 = mwh_home_4063_MO; expected 13.439589180913499
scalar f1935 = f1933/f1934
display "mwh_home_4063_MO = " %20.6f f1935
* f1936 = s_4065_OH; expected 109331.0
quietly summarize value if role == "s_4065_OH"
scalar f1936 = r(sum)
display "s_4065_OH = " %20.6f f1936
* f1937 = c_4065_OH; expected 15346.0
quietly summarize value if role == "c_4065_OH"
scalar f1937 = r(sum)
display "c_4065_OH = " %20.6f f1937
* f1938 = mwh_home_4065_OH; expected 7.1243972370650335
scalar f1938 = f1936/f1937
display "mwh_home_4065_OH = " %20.6f f1938
* f1939 = s_407_GA; expected 251118.0
quietly summarize value if role == "s_407_GA"
scalar f1939 = r(sum)
display "s_407_GA = " %20.6f f1939
* f1940 = c_407_GA; expected 19623.0
quietly summarize value if role == "c_407_GA"
scalar f1940 = r(sum)
display "c_407_GA = " %20.6f f1940
* f1941 = mwh_home_407_GA; expected 12.797125821739796
scalar f1941 = f1939/f1940
display "mwh_home_407_GA = " %20.6f f1941
* f1942 = s_4110_IL; expected 21959442.0
quietly summarize value if role == "s_4110_IL"
scalar f1942 = r(sum)
display "s_4110_IL = " %20.6f f1942
* f1943 = c_4110_IL; expected 3020130.0
quietly summarize value if role == "c_4110_IL"
scalar f1943 = r(sum)
display "c_4110_IL = " %20.6f f1943
* f1944 = mwh_home_4110_IL; expected 7.2710254194355874
scalar f1944 = f1942/f1943
display "mwh_home_4110_IL = " %20.6f f1944
* f1945 = s_4146_TX; expected 138422.0
quietly summarize value if role == "s_4146_TX"
scalar f1945 = r(sum)
display "s_4146_TX = " %20.6f f1945
* f1946 = c_4146_TX; expected 12230.0
quietly summarize value if role == "c_4146_TX"
scalar f1946 = r(sum)
display "c_4146_TX = " %20.6f f1946
* f1947 = mwh_home_4146_TX; expected 11.318233851185608
scalar f1947 = f1945/f1946
display "mwh_home_4146_TX = " %20.6f f1947
* f1948 = s_4150_NC; expected 372767.0
quietly summarize value if role == "s_4150_NC"
scalar f1948 = r(sum)
display "s_4150_NC = " %20.6f f1948
* f1949 = c_4150_NC; expected 30029.0
quietly summarize value if role == "c_4150_NC"
scalar f1949 = r(sum)
display "c_4150_NC = " %20.6f f1949
* f1950 = mwh_home_4150_NC; expected 12.413566885344167
scalar f1950 = f1948/f1949
display "mwh_home_4150_NC = " %20.6f f1950
* f1951 = s_4153_LA; expected 138692.0
quietly summarize value if role == "s_4153_LA"
scalar f1951 = r(sum)
display "s_4153_LA = " %20.6f f1951
* f1952 = c_4153_LA; expected 11832.0
quietly summarize value if role == "c_4153_LA"
scalar f1952 = r(sum)
display "c_4153_LA = " %20.6f f1952
* f1953 = mwh_home_4153_LA; expected 11.721771467207573
scalar f1953 = f1951/f1952
display "mwh_home_4153_LA = " %20.6f f1953
* f1954 = s_4160_MO; expected 185274.0
quietly summarize value if role == "s_4160_MO"
scalar f1954 = r(sum)
display "s_4160_MO = " %20.6f f1954
* f1955 = c_4160_MO; expected 12767.0
quietly summarize value if role == "c_4160_MO"
scalar f1955 = r(sum)
display "c_4160_MO = " %20.6f f1955
* f1956 = mwh_home_4160_MO; expected 14.51194485783661
scalar f1956 = f1954/f1955
display "mwh_home_4160_MO = " %20.6f f1956
* f1957 = s_4176_CT; expected 8078623.0
quietly summarize value if role == "s_4176_CT"
scalar f1957 = r(sum)
display "s_4176_CT = " %20.6f f1957
* f1958 = c_4176_CT; expected 995130.0
quietly summarize value if role == "c_4176_CT"
scalar f1958 = r(sum)
display "c_4176_CT = " %20.6f f1958
* f1959 = mwh_home_4176_CT; expected 8.118158431561705
scalar f1959 = f1957/f1958
display "mwh_home_4176_CT = " %20.6f f1959
* f1960 = s_4226_NY; expected 12436871.0
quietly summarize value if role == "s_4226_NY"
scalar f1960 = r(sum)
display "s_4226_NY = " %20.6f f1960
* f1961 = c_4226_NY; expected 2777072.0
quietly summarize value if role == "c_4226_NY"
scalar f1961 = r(sum)
display "c_4226_NY = " %20.6f f1961
* f1962 = mwh_home_4226_NY; expected 4.478411434777348
scalar f1962 = f1960/f1961
display "mwh_home_4226_NY = " %20.6f f1962
* f1963 = s_4254_MI; expected 12941281.0
quietly summarize value if role == "s_4254_MI"
scalar f1963 = r(sum)
display "s_4254_MI = " %20.6f f1963
* f1964 = c_4254_MI; expected 1662741.0
quietly summarize value if role == "c_4254_MI"
scalar f1964 = r(sum)
display "c_4254_MI = " %20.6f f1964
* f1965 = mwh_home_4254_MI; expected 7.783100915897305
scalar f1965 = f1963/f1964
display "mwh_home_4254_MI = " %20.6f f1965
* f1966 = s_4262_TX; expected 228049.0
quietly summarize value if role == "s_4262_TX"
scalar f1966 = r(sum)
display "s_4262_TX = " %20.6f f1966
* f1967 = c_4262_TX; expected 16192.0
quietly summarize value if role == "c_4262_TX"
scalar f1967 = r(sum)
display "c_4262_TX = " %20.6f f1967
* f1968 = mwh_home_4262_TX; expected 14.084053853754941
scalar f1968 = f1966/f1967
display "mwh_home_4262_TX = " %20.6f f1968
* f1969 = s_4265_NM; expected 145513.0
quietly summarize value if role == "s_4265_NM"
scalar f1969 = r(sum)
display "s_4265_NM = " %20.6f f1969
* f1970 = c_4265_NM; expected 20474.0
quietly summarize value if role == "c_4265_NM"
scalar f1970 = r(sum)
display "c_4265_NM = " %20.6f f1970
* f1971 = mwh_home_4265_NM; expected 7.107209143303702
scalar f1971 = f1969/f1970
display "mwh_home_4265_NM = " %20.6f f1971
* f1972 = s_4280_AR; expected 378950.0
quietly summarize value if role == "s_4280_AR"
scalar f1972 = r(sum)
display "s_4280_AR = " %20.6f f1972
* f1973 = c_4280_AR; expected 31376.0
quietly summarize value if role == "c_4280_AR"
scalar f1973 = r(sum)
display "c_4280_AR = " %20.6f f1973
* f1974 = mwh_home_4280_AR; expected 12.077702702702704
scalar f1974 = f1972/f1973
display "mwh_home_4280_AR = " %20.6f f1974
* f1975 = s_4294_TN; expected 190895.0
quietly summarize value if role == "s_4294_TN"
scalar f1975 = r(sum)
display "s_4294_TN = " %20.6f f1975
* f1976 = c_4294_TN; expected 16182.0
quietly summarize value if role == "c_4294_TN"
scalar f1976 = r(sum)
display "c_4294_TN = " %20.6f f1976
* f1977 = mwh_home_4294_TN; expected 11.796749474725003
scalar f1977 = f1975/f1976
display "mwh_home_4294_TN = " %20.6f f1977
* f1978 = s_4296_OK; expected 246849.0
quietly summarize value if role == "s_4296_OK"
scalar f1978 = r(sum)
display "s_4296_OK = " %20.6f f1978
* f1979 = c_4296_OK; expected 17740.0
quietly summarize value if role == "c_4296_OK"
scalar f1979 = r(sum)
display "c_4296_OK = " %20.6f f1979
* f1980 = mwh_home_4296_OK; expected 13.914825253664036
scalar f1980 = f1978/f1979
display "mwh_home_4296_OK = " %20.6f f1980
* f1981 = s_4317_OR; expected 180796.0
quietly summarize value if role == "s_4317_OR"
scalar f1981 = r(sum)
display "s_4317_OR = " %20.6f f1981
* f1982 = c_4317_OR; expected 15854.0
quietly summarize value if role == "c_4317_OR"
scalar f1982 = r(sum)
display "c_4317_OR = " %20.6f f1982
* f1983 = mwh_home_4317_OR; expected 11.403809764097389
scalar f1983 = f1981/f1982
display "mwh_home_4317_OR = " %20.6f f1983
* f1984 = s_4327_AL; expected 228579.0
quietly summarize value if role == "s_4327_AL"
scalar f1984 = r(sum)
display "s_4327_AL = " %20.6f f1984
* f1985 = c_4327_AL; expected 15806.0
quietly summarize value if role == "c_4327_AL"
scalar f1985 = r(sum)
display "c_4327_AL = " %20.6f f1985
* f1986 = mwh_home_4327_AL; expected 14.461533594837404
scalar f1986 = f1984/f1985
display "mwh_home_4327_AL = " %20.6f f1986
* f1987 = s_4362_IL; expected 398040.0
quietly summarize value if role == "s_4362_IL"
scalar f1987 = r(sum)
display "s_4362_IL = " %20.6f f1987
* f1988 = c_4362_IL; expected 34952.0
quietly summarize value if role == "c_4362_IL"
scalar f1988 = r(sum)
display "c_4362_IL = " %20.6f f1988
* f1989 = mwh_home_4362_IL; expected 11.388189517051957
scalar f1989 = f1987/f1988
display "mwh_home_4362_IL = " %20.6f f1989
* f1990 = s_4401_OK; expected 306995.0
quietly summarize value if role == "s_4401_OK"
scalar f1990 = r(sum)
display "s_4401_OK = " %20.6f f1990
* f1991 = c_4401_OK; expected 19906.0
quietly summarize value if role == "c_4401_OK"
scalar f1991 = r(sum)
display "c_4401_OK = " %20.6f f1991
* f1992 = mwh_home_4401_OK; expected 15.422234502160153
scalar f1992 = f1990/f1991
display "mwh_home_4401_OK = " %20.6f f1992
* f1993 = s_4430_AL; expected 321703.0
quietly summarize value if role == "s_4430_AL"
scalar f1993 = r(sum)
display "s_4430_AL = " %20.6f f1993
* f1994 = c_4430_AL; expected 23625.0
quietly summarize value if role == "c_4430_AL"
scalar f1994 = r(sum)
display "c_4430_AL = " %20.6f f1994
* f1995 = mwh_home_4430_AL; expected 13.617058201058201
scalar f1995 = f1993/f1994
display "mwh_home_4430_AL = " %20.6f f1995
* f1996 = s_4432_GA; expected 1242714.0
quietly summarize value if role == "s_4432_GA"
scalar f1996 = r(sum)
display "s_4432_GA = " %20.6f f1996
* f1997 = c_4432_GA; expected 83660.0
quietly summarize value if role == "c_4432_GA"
scalar f1997 = r(sum)
display "c_4432_GA = " %20.6f f1997
* f1998 = mwh_home_4432_GA; expected 14.854338991154673
scalar f1998 = f1996/f1997
display "mwh_home_4432_GA = " %20.6f f1998
* f1999 = s_4433_GA; expected 166302.0
quietly summarize value if role == "s_4433_GA"
scalar f1999 = r(sum)
display "s_4433_GA = " %20.6f f1999
* f2000 = c_4433_GA; expected 13302.0
quietly summarize value if role == "c_4433_GA"
scalar f2000 = r(sum)
display "c_4433_GA = " %20.6f f2000
* f2001 = mwh_home_4433_GA; expected 12.502029769959405
scalar f2001 = f1999/f2000
display "mwh_home_4433_GA = " %20.6f f2001
* f2002 = s_4442_WA; expected 759942.0
quietly summarize value if role == "s_4442_WA"
scalar f2002 = r(sum)
display "s_4442_WA = " %20.6f f2002
* f2003 = c_4442_WA; expected 48849.0
quietly summarize value if role == "c_4442_WA"
scalar f2003 = r(sum)
display "c_4442_WA = " %20.6f f2003
* f2004 = mwh_home_4442_WA; expected 15.556961247927287
scalar f2004 = f2002/f2003
display "mwh_home_4442_WA = " %20.6f f2004
* f2005 = s_4509_AR; expected 406166.0
quietly summarize value if role == "s_4509_AR"
scalar f2005 = r(sum)
display "s_4509_AR = " %20.6f f2005
* f2006 = c_4509_AR; expected 25180.0
quietly summarize value if role == "c_4509_AR"
scalar f2006 = r(sum)
display "c_4509_AR = " %20.6f f2006
* f2007 = mwh_home_4509_AR; expected 16.130500397140587
scalar f2007 = f2005/f2006
display "mwh_home_4509_AR = " %20.6f f2007
* f2008 = s_4524_MO; expected 274391.0
quietly summarize value if role == "s_4524_MO"
scalar f2008 = r(sum)
display "s_4524_MO = " %20.6f f2008
* f2009 = c_4524_MO; expected 19861.0
quietly summarize value if role == "c_4524_MO"
scalar f2009 = r(sum)
display "c_4524_MO = " %20.6f f2009
* f2010 = mwh_home_4524_MO; expected 13.815568198982932
scalar f2010 = f2008/f2009
display "mwh_home_4524_MO = " %20.6f f2010
* f2011 = s_4577_MN; expected 467113.0
quietly summarize value if role == "s_4577_MN"
scalar f2011 = r(sum)
display "s_4577_MN = " %20.6f f2011
* f2012 = c_4577_MN; expected 45155.0
quietly summarize value if role == "c_4577_MN"
scalar f2012 = r(sum)
display "c_4577_MN = " %20.6f f2012
* f2013 = mwh_home_4577_MN; expected 10.344657291551323
scalar f2013 = f2011/f2012
display "mwh_home_4577_MN = " %20.6f f2013
* f2014 = s_4618_AL; expected 604392.0
quietly summarize value if role == "s_4618_AL"
scalar f2014 = r(sum)
display "s_4618_AL = " %20.6f f2014
* f2015 = c_4618_AL; expected 40027.0
quietly summarize value if role == "c_4618_AL"
scalar f2015 = r(sum)
display "c_4618_AL = " %20.6f f2015
* f2016 = mwh_home_4618_AL; expected 15.099607764758789
scalar f2016 = f2014/f2015
display "mwh_home_4618_AL = " %20.6f f2016
* f2017 = s_4622_KY; expected 304932.0
quietly summarize value if role == "s_4622_KY"
scalar f2017 = r(sum)
display "s_4622_KY = " %20.6f f2017
* f2018 = c_4622_KY; expected 22506.0
quietly summarize value if role == "c_4622_KY"
scalar f2018 = r(sum)
display "c_4622_KY = " %20.6f f2018
* f2019 = mwh_home_4622_KY; expected 13.54892028792322
scalar f2019 = f2017/f2018
display "mwh_home_4622_KY = " %20.6f f2019
* f2020 = s_4624_TN; expected 1754466.0
quietly summarize value if role == "s_4624_TN"
scalar f2020 = r(sum)
display "s_4624_TN = " %20.6f f2020
* f2021 = c_4624_TN; expected 101734.0
quietly summarize value if role == "c_4624_TN"
scalar f2021 = r(sum)
display "c_4624_TN = " %20.6f f2021
* f2022 = mwh_home_4624_TN; expected 17.24562093302141
scalar f2022 = f2020/f2021
display "mwh_home_4624_TN = " %20.6f f2022
* f2023 = s_4675_MO; expected 1174799.0
quietly summarize value if role == "s_4675_MO"
scalar f2023 = r(sum)
display "s_4675_MO = " %20.6f f2023
* f2024 = c_4675_MO; expected 74261.0
quietly summarize value if role == "c_4675_MO"
scalar f2024 = r(sum)
display "c_4675_MO = " %20.6f f2024
* f2025 = mwh_home_4675_MO; expected 15.819865070494608
scalar f2025 = f2023/f2024
display "mwh_home_4675_MO = " %20.6f f2025
* f2026 = s_4683_OH; expected 183267.0
quietly summarize value if role == "s_4683_OH"
scalar f2026 = r(sum)
display "s_4683_OH = " %20.6f f2026
* f2027 = c_4683_OH; expected 24256.0
quietly summarize value if role == "c_4683_OH"
scalar f2027 = r(sum)
display "c_4683_OH = " %20.6f f2027
* f2028 = mwh_home_4683_OH; expected 7.55553265171504
scalar f2028 = f2026/f2027
display "mwh_home_4683_OH = " %20.6f f2028
* f2029 = s_4715_WI; expected 77354.0
quietly summarize value if role == "s_4715_WI"
scalar f2029 = r(sum)
display "s_4715_WI = " %20.6f f2029
* f2030 = c_4715_WI; expected 11001.0
quietly summarize value if role == "c_4715_WI"
scalar f2030 = r(sum)
display "c_4715_WI = " %20.6f f2030
* f2031 = mwh_home_4715_WI; expected 7.031542587037542
scalar f2031 = f2029/f2030
display "mwh_home_4715_WI = " %20.6f f2031
* f2032 = s_4743_OR; expected 263543.0
quietly summarize value if role == "s_4743_OR"
scalar f2032 = r(sum)
display "s_4743_OR = " %20.6f f2032
* f2033 = c_4743_OR; expected 18921.0
quietly summarize value if role == "c_4743_OR"
scalar f2033 = r(sum)
display "c_4743_OR = " %20.6f f2033
* f2034 = mwh_home_4743_OR; expected 13.928597854236035
scalar f2034 = f2032/f2033
display "mwh_home_4743_OR = " %20.6f f2034
* f2035 = s_4744_GA; expected 160946.0
quietly summarize value if role == "s_4744_GA"
scalar f2035 = r(sum)
display "s_4744_GA = " %20.6f f2035
* f2036 = c_4744_GA; expected 13473.0
quietly summarize value if role == "c_4744_GA"
scalar f2036 = r(sum)
display "c_4744_GA = " %20.6f f2036
* f2037 = mwh_home_4744_GA; expected 11.945817561048022
scalar f2037 = f2035/f2036
display "mwh_home_4744_GA = " %20.6f f2037
* f2038 = s_4794_VA; expected 470018.0
quietly summarize value if role == "s_4794_VA"
scalar f2038 = r(sum)
display "s_4794_VA = " %20.6f f2038
* f2039 = c_4794_VA; expected 38226.0
quietly summarize value if role == "c_4794_VA"
scalar f2039 = r(sum)
display "c_4794_VA = " %20.6f f2039
* f2040 = mwh_home_4794_VA; expected 12.295767278815466
scalar f2040 = f2038/f2039
display "mwh_home_4794_VA = " %20.6f f2040
* f2041 = s_4911_NE; expected 253003.0
quietly summarize value if role == "s_4911_NE"
scalar f2041 = r(sum)
display "s_4911_NE = " %20.6f f2041
* f2042 = c_4911_NE; expected 16116.0
quietly summarize value if role == "c_4911_NE"
scalar f2042 = r(sum)
display "c_4911_NE = " %20.6f f2042
* f2043 = mwh_home_4911_NE; expected 15.698870687515512
scalar f2043 = f2041/f2042
display "mwh_home_4911_NE = " %20.6f f2043
* f2044 = s_4922_OH; expected 1678373.0
quietly summarize value if role == "s_4922_OH"
scalar f2044 = r(sum)
display "s_4922_OH = " %20.6f f2044
* f2045 = c_4922_OH; expected 142651.0
quietly summarize value if role == "c_4922_OH"
scalar f2045 = r(sum)
display "c_4922_OH = " %20.6f f2045
* f2046 = mwh_home_4922_OH; expected 11.765588744558398
scalar f2046 = f2044/f2045
display "mwh_home_4922_OH = " %20.6f f2046
* f2047 = s_4958_AL; expected 322328.0
quietly summarize value if role == "s_4958_AL"
scalar f2047 = r(sum)
display "s_4958_AL = " %20.6f f2047
* f2048 = c_4958_AL; expected 22830.0
quietly summarize value if role == "c_4958_AL"
scalar f2048 = r(sum)
display "c_4958_AL = " %20.6f f2048
* f2049 = mwh_home_4958_AL; expected 14.118615856329392
scalar f2049 = f2047/f2048
display "mwh_home_4958_AL = " %20.6f f2049
* f2050 = s_4975_TX; expected 504339.0
quietly summarize value if role == "s_4975_TX"
scalar f2050 = r(sum)
display "s_4975_TX = " %20.6f f2050
* f2051 = c_4975_TX; expected 40593.0
quietly summarize value if role == "c_4975_TX"
scalar f2051 = r(sum)
display "c_4975_TX = " %20.6f f2051
* f2052 = mwh_home_4975_TX; expected 12.424284975242037
scalar f2052 = f2050/f2051
display "mwh_home_4975_TX = " %20.6f f2052
* f2053 = s_5027_DE; expected 2979085.0
quietly summarize value if role == "s_5027_DE"
scalar f2053 = r(sum)
display "s_5027_DE = " %20.6f f2053
* f2054 = c_5027_DE; expected 278793.0
quietly summarize value if role == "c_5027_DE"
scalar f2054 = r(sum)
display "c_5027_DE = " %20.6f f2054
* f2055 = mwh_home_5027_DE; expected 10.685652078782466
scalar f2055 = f2053/f2054
display "mwh_home_5027_DE = " %20.6f f2055
* f2056 = s_5027_MD; expected 2141688.0
quietly summarize value if role == "s_5027_MD"
scalar f2056 = r(sum)
display "s_5027_MD = " %20.6f f2056
* f2057 = c_5027_MD; expected 181839.0
quietly summarize value if role == "c_5027_MD"
scalar f2057 = r(sum)
display "c_5027_MD = " %20.6f f2057
* f2058 = mwh_home_5027_MD; expected 11.777935426393677
scalar f2058 = f2056/f2057
display "mwh_home_5027_MD = " %20.6f f2058
* f2059 = s_5063_TX; expected 719241.0
quietly summarize value if role == "s_5063_TX"
scalar f2059 = r(sum)
display "s_5063_TX = " %20.6f f2059
* f2060 = c_5063_TX; expected 63757.0
quietly summarize value if role == "c_5063_TX"
scalar f2060 = r(sum)
display "c_5063_TX = " %20.6f f2060
* f2061 = mwh_home_5063_TX; expected 11.280973069623728
scalar f2061 = f2059/f2060
display "mwh_home_5063_TX = " %20.6f f2061
* f2062 = s_5070_DE; expected 1376315.0
quietly summarize value if role == "s_5070_DE"
scalar f2062 = r(sum)
display "s_5070_DE = " %20.6f f2062
* f2063 = c_5070_DE; expected 108801.0
quietly summarize value if role == "c_5070_DE"
scalar f2063 = r(sum)
display "c_5070_DE = " %20.6f f2063
* f2064 = mwh_home_5070_DE; expected 12.649837777226312
scalar f2064 = f2062/f2063
display "mwh_home_5070_DE = " %20.6f f2064
* f2065 = s_5078_TX; expected 4445321.0
quietly summarize value if role == "s_5078_TX"
scalar f2065 = r(sum)
display "s_5078_TX = " %20.6f f2065
* f2066 = c_5078_TX; expected 310805.0
quietly summarize value if role == "c_5078_TX"
scalar f2066 = r(sum)
display "c_5078_TX = " %20.6f f2066
* f2067 = mwh_home_5078_TX; expected 14.3026045269542
scalar f2067 = f2065/f2066
display "mwh_home_5078_TX = " %20.6f f2067
* f2068 = s_5086_CO; expected 284048.0
quietly summarize value if role == "s_5086_CO"
scalar f2068 = r(sum)
display "s_5086_CO = " %20.6f f2068
* f2069 = c_5086_CO; expected 32985.0
quietly summarize value if role == "c_5086_CO"
scalar f2069 = r(sum)
display "c_5086_CO = " %20.6f f2069
* f2070 = mwh_home_5086_CO; expected 8.611429437623162
scalar f2070 = f2068/f2069
display "mwh_home_5086_CO = " %20.6f f2070
* f2071 = s_5109_MI; expected 15527443.0
quietly summarize value if role == "s_5109_MI"
scalar f2071 = r(sum)
display "s_5109_MI = " %20.6f f2071
* f2072 = c_5109_MI; expected 2078315.0
quietly summarize value if role == "c_5109_MI"
scalar f2072 = r(sum)
display "c_5109_MI = " %20.6f f2072
* f2073 = mwh_home_5109_MI; expected 7.471169192350534
scalar f2073 = f2071/f2072
display "mwh_home_5109_MI = " %20.6f f2073
* f2074 = s_5148_TN; expected 471845.0
quietly summarize value if role == "s_5148_TN"
scalar f2074 = r(sum)
display "s_5148_TN = " %20.6f f2074
* f2075 = c_5148_TN; expected 31000.0
quietly summarize value if role == "c_5148_TN"
scalar f2075 = r(sum)
display "c_5148_TN = " %20.6f f2075
* f2076 = mwh_home_5148_TN; expected 15.220806451612903
scalar f2076 = f2074/f2075
display "mwh_home_5148_TN = " %20.6f f2076
* f2077 = s_5175_MS; expected 551580.0
quietly summarize value if role == "s_5175_MS"
scalar f2077 = r(sum)
display "s_5175_MS = " %20.6f f2077
* f2078 = c_5175_MS; expected 37963.0
quietly summarize value if role == "c_5175_MS"
scalar f2078 = r(sum)
display "c_5175_MS = " %20.6f f2078
* f2079 = mwh_home_5175_MS; expected 14.529410215209547
scalar f2079 = f2077/f2078
display "mwh_home_5175_MS = " %20.6f f2079
* f2080 = s_5202_LA; expected 1777919.0
quietly summarize value if role == "s_5202_LA"
scalar f2080 = r(sum)
display "s_5202_LA = " %20.6f f2080
* f2081 = c_5202_LA; expected 111329.0
quietly summarize value if role == "c_5202_LA"
scalar f2081 = r(sum)
display "c_5202_LA = " %20.6f f2081
* f2082 = mwh_home_5202_LA; expected 15.969953920362169
scalar f2082 = f2080/f2081
display "mwh_home_5202_LA = " %20.6f f2082
* f2083 = s_5204_AL; expected 313617.0
quietly summarize value if role == "s_5204_AL"
scalar f2083 = r(sum)
display "s_5204_AL = " %20.6f f2083
* f2084 = c_5204_AL; expected 22315.0
quietly summarize value if role == "c_5204_AL"
scalar f2084 = r(sum)
display "c_5204_AL = " %20.6f f2084
* f2085 = mwh_home_5204_AL; expected 14.054089177683172
scalar f2085 = f2083/f2084
display "mwh_home_5204_AL = " %20.6f f2085
* f2086 = s_5309_AL; expected 378698.0
quietly summarize value if role == "s_5309_AL"
scalar f2086 = r(sum)
display "s_5309_AL = " %20.6f f2086
* f2087 = c_5309_AL; expected 26932.0
quietly summarize value if role == "c_5309_AL"
scalar f2087 = r(sum)
display "c_5309_AL = " %20.6f f2087
* f2088 = mwh_home_5309_AL; expected 14.061265409178672
scalar f2088 = f2086/f2087
display "mwh_home_5309_AL = " %20.6f f2088
* f2089 = s_5326_WA; expected 466591.0
quietly summarize value if role == "s_5326_WA"
scalar f2089 = r(sum)
display "s_5326_WA = " %20.6f f2089
* f2090 = c_5326_WA; expected 16909.0
quietly summarize value if role == "c_5326_WA"
scalar f2090 = r(sum)
display "c_5326_WA = " %20.6f f2090
* f2091 = mwh_home_5326_WA; expected 27.59423975397717
scalar f2091 = f2089/f2090
display "mwh_home_5326_WA = " %20.6f f2091
* f2092 = s_5335_DE; expected 212680.0
quietly summarize value if role == "s_5335_DE"
scalar f2092 = r(sum)
display "s_5335_DE = " %20.6f f2092
* f2093 = c_5335_DE; expected 21793.0
quietly summarize value if role == "c_5335_DE"
scalar f2093 = r(sum)
display "c_5335_DE = " %20.6f f2093
* f2094 = mwh_home_5335_DE; expected 9.759096957738723
scalar f2094 = f2092/f2093
display "mwh_home_5335_DE = " %20.6f f2094
* f2095 = s_5394_IN; expected 174981.0
quietly summarize value if role == "s_5394_IN"
scalar f2095 = r(sum)
display "s_5394_IN = " %20.6f f2095
* f2096 = c_5394_IN; expected 13484.0
quietly summarize value if role == "c_5394_IN"
scalar f2096 = r(sum)
display "c_5394_IN = " %20.6f f2096
* f2097 = mwh_home_5394_IN; expected 12.976935627410263
scalar f2097 = f2095/f2096
display "mwh_home_5394_IN = " %20.6f f2097
* f2098 = s_5399_TN; expected 1192721.0
quietly summarize value if role == "s_5399_TN"
scalar f2098 = r(sum)
display "s_5399_TN = " %20.6f f2098
* f2099 = c_5399_TN; expected 71969.0
quietly summarize value if role == "c_5399_TN"
scalar f2099 = r(sum)
display "c_5399_TN = " %20.6f f2099
* f2100 = mwh_home_5399_TN; expected 16.572704914616015
scalar f2100 = f2098/f2099
display "mwh_home_5399_TN = " %20.6f f2100
* f2101 = s_5416_NC; expected 23445019.0
quietly summarize value if role == "s_5416_NC"
scalar f2101 = r(sum)
display "s_5416_NC = " %20.6f f2101
* f2102 = c_5416_NC; expected 1961108.0
quietly summarize value if role == "c_5416_NC"
scalar f2102 = r(sum)
display "c_5416_NC = " %20.6f f2102
* f2103 = mwh_home_5416_NC; expected 11.95498616088456
scalar f2103 = f2101/f2102
display "mwh_home_5416_NC = " %20.6f f2103
* f2104 = s_5416_SC; expected 7340837.0
quietly summarize value if role == "s_5416_SC"
scalar f2104 = r(sum)
display "s_5416_SC = " %20.6f f2104
* f2105 = c_5416_SC; expected 582062.0
quietly summarize value if role == "c_5416_SC"
scalar f2105 = r(sum)
display "c_5416_SC = " %20.6f f2105
* f2106 = mwh_home_5416_SC; expected 12.611778470334775
scalar f2106 = f2104/f2105
display "mwh_home_5416_SC = " %20.6f f2106
* f2107 = s_5480_MA; expected 98192.0
quietly summarize value if role == "s_5480_MA"
scalar f2107 = r(sum)
display "s_5480_MA = " %20.6f f2107
* f2108 = c_5480_MA; expected 11677.0
quietly summarize value if role == "c_5480_MA"
scalar f2108 = r(sum)
display "c_5480_MA = " %20.6f f2108
* f2109 = mwh_home_5480_MA; expected 8.409009163312495
scalar f2109 = f2107/f2108
display "mwh_home_5480_MA = " %20.6f f2109
* f2110 = s_5487_PA; expected 3206431.0
quietly summarize value if role == "s_5487_PA"
scalar f2110 = r(sum)
display "s_5487_PA = " %20.6f f2110
* f2111 = c_5487_PA; expected 437551.0
quietly summarize value if role == "c_5487_PA"
scalar f2111 = r(sum)
display "c_5487_PA = " %20.6f f2111
* f2112 = mwh_home_5487_PA; expected 7.328130892170284
scalar f2112 = f2110/f2111
display "mwh_home_5487_PA = " %20.6f f2112
* f2113 = s_54913_MA; expected 1744885.0
quietly summarize value if role == "s_54913_MA"
scalar f2113 = r(sum)
display "s_54913_MA = " %20.6f f2113
* f2114 = c_54913_MA; expected 306795.0
quietly summarize value if role == "c_54913_MA"
scalar f2114 = r(sum)
display "c_54913_MA = " %20.6f f2114
* f2115 = mwh_home_54913_MA; expected 5.687462311967274
scalar f2115 = f2113/f2114
display "mwh_home_54913_MA = " %20.6f f2115
* f2116 = s_5535_IL; expected 198555.0
quietly summarize value if role == "s_5535_IL"
scalar f2116 = r(sum)
display "s_5535_IL = " %20.6f f2116
* f2117 = c_5535_IL; expected 13695.0
quietly summarize value if role == "c_5535_IL"
scalar f2117 = r(sum)
display "c_5535_IL = " %20.6f f2117
* f2118 = mwh_home_5535_IL; expected 14.498357064622125
scalar f2118 = f2116/f2117
display "mwh_home_5535_IL = " %20.6f f2118
* f2119 = s_554_IA; expected 179939.0
quietly summarize value if role == "s_554_IA"
scalar f2119 = r(sum)
display "s_554_IA = " %20.6f f2119
* f2120 = c_554_IA; expected 25123.0
quietly summarize value if role == "c_554_IA"
scalar f2120 = r(sum)
display "c_554_IA = " %20.6f f2120
* f2121 = mwh_home_554_IA; expected 7.162321378816224
scalar f2121 = f2119/f2120
display "mwh_home_554_IA = " %20.6f f2121
* f2122 = s_5574_MN; expected 574390.0
quietly summarize value if role == "s_5574_MN"
scalar f2122 = r(sum)
display "s_5574_MN = " %20.6f f2122
* f2123 = c_5574_MN; expected 55839.0
quietly summarize value if role == "c_5574_MN"
scalar f2123 = r(sum)
display "c_5574_MN = " %20.6f f2123
* f2124 = mwh_home_5574_MN; expected 10.286538082702053
scalar f2124 = f2122/f2123
display "mwh_home_5574_MN = " %20.6f f2124
* f2125 = s_5582_GA; expected 162866.0
quietly summarize value if role == "s_5582_GA"
scalar f2125 = r(sum)
display "s_5582_GA = " %20.6f f2125
* f2126 = c_5582_GA; expected 16204.0
quietly summarize value if role == "c_5582_GA"
scalar f2126 = r(sum)
display "c_5582_GA = " %20.6f f2126
* f2127 = mwh_home_5582_GA; expected 10.050975067884472
scalar f2127 = f2125/f2126
display "mwh_home_5582_GA = " %20.6f f2127
* f2128 = s_5585_IL; expected 170431.0
quietly summarize value if role == "s_5585_IL"
scalar f2128 = r(sum)
display "s_5585_IL = " %20.6f f2128
* f2129 = c_5585_IL; expected 11001.0
quietly summarize value if role == "c_5585_IL"
scalar f2129 = r(sum)
display "c_5585_IL = " %20.6f f2129
* f2130 = mwh_home_5585_IL; expected 15.49231888010181
scalar f2130 = f2128/f2129
display "mwh_home_5585_IL = " %20.6f f2130
* f2131 = s_55937_TX; expected 6961576.0
quietly summarize value if role == "s_55937_TX"
scalar f2131 = r(sum)
display "s_55937_TX = " %20.6f f2131
* f2132 = c_55937_TX; expected 469094.0
quietly summarize value if role == "c_55937_TX"
scalar f2132 = r(sum)
display "c_55937_TX = " %20.6f f2132
* f2133 = mwh_home_55937_TX; expected 14.840471206197478
scalar f2133 = f2131/f2132
display "mwh_home_55937_TX = " %20.6f f2133
* f2134 = s_55959_ND; expected 169793.0
quietly summarize value if role == "s_55959_ND"
scalar f2134 = r(sum)
display "s_55959_ND = " %20.6f f2134
* f2135 = c_55959_ND; expected 11246.0
quietly summarize value if role == "c_55959_ND"
scalar f2135 = r(sum)
display "c_55959_ND = " %20.6f f2135
* f2136 = mwh_home_55959_ND; expected 15.098079317090521
scalar f2136 = f2134/f2135
display "mwh_home_55959_ND = " %20.6f f2136
* f2137 = s_55982_TX; expected 348690.0
quietly summarize value if role == "s_55982_TX"
scalar f2137 = r(sum)
display "s_55982_TX = " %20.6f f2137
* f2138 = c_55982_TX; expected 18476.0
quietly summarize value if role == "c_55982_TX"
scalar f2138 = r(sum)
display "c_55982_TX = " %20.6f f2138
* f2139 = mwh_home_55982_TX; expected 18.872591470015156
scalar f2139 = f2137/f2138
display "mwh_home_55982_TX = " %20.6f f2139
* f2140 = s_5598_OK; expected 462483.0
quietly summarize value if role == "s_5598_OK"
scalar f2140 = r(sum)
display "s_5598_OK = " %20.6f f2140
* f2141 = c_5598_OK; expected 33788.0
quietly summarize value if role == "c_5598_OK"
scalar f2141 = r(sum)
display "c_5598_OK = " %20.6f f2141
* f2142 = mwh_home_5598_OK; expected 13.687788563987214
scalar f2142 = f2140/f2141
display "mwh_home_5598_OK = " %20.6f f2142
* f2143 = s_5605_IA; expected 294030.0
quietly summarize value if role == "s_5605_IA"
scalar f2143 = r(sum)
display "s_5605_IA = " %20.6f f2143
* f2144 = c_5605_IA; expected 20472.0
quietly summarize value if role == "c_5605_IA"
scalar f2144 = r(sum)
display "c_5605_IA = " %20.6f f2144
* f2145 = mwh_home_5605_IA; expected 14.362543962485345
scalar f2145 = f2143/f2144
display "mwh_home_5605_IA = " %20.6f f2145
* f2146 = s_5609_ME; expected 67495.0
quietly summarize value if role == "s_5609_ME"
scalar f2146 = r(sum)
display "s_5609_ME = " %20.6f f2146
* f2147 = c_5609_ME; expected 10808.0
quietly summarize value if role == "c_5609_ME"
scalar f2147 = r(sum)
display "c_5609_ME = " %20.6f f2147
* f2148 = mwh_home_5609_ME; expected 6.244911176905996
scalar f2148 = f2146/f2147
display "mwh_home_5609_ME = " %20.6f f2148
* f2149 = s_56146_CO; expected 594925.0
quietly summarize value if role == "s_56146_CO"
scalar f2149 = r(sum)
display "s_56146_CO = " %20.6f f2149
* f2150 = c_56146_CO; expected 97888.0
quietly summarize value if role == "c_56146_CO"
scalar f2150 = r(sum)
display "c_56146_CO = " %20.6f f2150
* f2151 = mwh_home_56146_CO; expected 6.077609104282446
scalar f2151 = f2149/f2150
display "mwh_home_56146_CO = " %20.6f f2151
* f2152 = s_562_GA; expected 777795.0
quietly summarize value if role == "s_562_GA"
scalar f2152 = r(sum)
display "s_562_GA = " %20.6f f2152
* f2153 = c_562_GA; expected 51657.0
quietly summarize value if role == "c_562_GA"
scalar f2153 = r(sum)
display "c_562_GA = " %20.6f f2153
* f2154 = mwh_home_562_GA; expected 15.056913874208723
scalar f2154 = f2152/f2153
display "mwh_home_562_GA = " %20.6f f2154
* f2155 = s_5644_SC; expected 223784.0
quietly summarize value if role == "s_5644_SC"
scalar f2155 = r(sum)
display "s_5644_SC = " %20.6f f2155
* f2156 = c_5644_SC; expected 15540.0
quietly summarize value if role == "c_5644_SC"
scalar f2156 = r(sum)
display "c_5644_SC = " %20.6f f2156
* f2157 = mwh_home_5644_SC; expected 14.4005148005148
scalar f2157 = f2155/f2156
display "mwh_home_5644_SC = " %20.6f f2157
* f2158 = s_5656_NC; expected 153357.0
quietly summarize value if role == "s_5656_NC"
scalar f2158 = r(sum)
display "s_5656_NC = " %20.6f f2158
* f2159 = c_5656_NC; expected 10810.0
quietly summarize value if role == "c_5656_NC"
scalar f2159 = r(sum)
display "c_5656_NC = " %20.6f f2159
* f2160 = mwh_home_5656_NC; expected 14.186586493987049
scalar f2160 = f2158/f2159
display "mwh_home_5656_NC = " %20.6f f2160
* f2161 = s_5661_OK; expected 541861.0
quietly summarize value if role == "s_5661_OK"
scalar f2161 = r(sum)
display "s_5661_OK = " %20.6f f2161
* f2162 = c_5661_OK; expected 39944.0
quietly summarize value if role == "c_5661_OK"
scalar f2162 = r(sum)
display "c_5661_OK = " %20.6f f2162
* f2163 = mwh_home_5661_OK; expected 13.565516723412777
scalar f2163 = f2161/f2162
display "mwh_home_5661_OK = " %20.6f f2163
* f2164 = s_56697_IL; expected 6261586.0
quietly summarize value if role == "s_56697_IL"
scalar f2164 = r(sum)
display "s_56697_IL = " %20.6f f2164
* f2165 = c_56697_IL; expected 587659.0
quietly summarize value if role == "c_56697_IL"
scalar f2165 = r(sum)
display "c_56697_IL = " %20.6f f2165
* f2166 = mwh_home_56697_IL; expected 10.655135035794569
scalar f2166 = f2164/f2165
display "mwh_home_56697_IL = " %20.6f f2166
* f2167 = s_5701_NM; expected 838284.0
quietly summarize value if role == "s_5701_NM"
scalar f2167 = r(sum)
display "s_5701_NM = " %20.6f f2167
* f2168 = c_5701_NM; expected 97258.0
quietly summarize value if role == "c_5701_NM"
scalar f2168 = r(sum)
display "c_5701_NM = " %20.6f f2168
* f2169 = mwh_home_5701_NM; expected 8.6191778568344
scalar f2169 = f2167/f2168
display "mwh_home_5701_NM = " %20.6f f2169
* f2170 = s_5701_TX; expected 2634070.0
quietly summarize value if role == "s_5701_TX"
scalar f2170 = r(sum)
display "s_5701_TX = " %20.6f f2170
* f2171 = c_5701_TX; expected 320320.0
quietly summarize value if role == "c_5701_TX"
scalar f2171 = r(sum)
display "c_5701_TX = " %20.6f f2171
* f2172 = mwh_home_5701_TX; expected 8.223245504495505
scalar f2172 = f2170/f2171
display "mwh_home_5701_TX = " %20.6f f2172
* f2173 = s_57105_MP; expected 72634.0
quietly summarize value if role == "s_57105_MP"
scalar f2173 = r(sum)
display "s_57105_MP = " %20.6f f2173
* f2174 = c_57105_MP; expected 13023.0
quietly summarize value if role == "c_57105_MP"
scalar f2174 = r(sum)
display "c_57105_MP = " %20.6f f2174
* f2175 = mwh_home_57105_MP; expected 5.577363126775705
scalar f2175 = f2173/f2174
display "mwh_home_57105_MP = " %20.6f f2175
* f2176 = s_57313_AZ; expected 438966.0
quietly summarize value if role == "s_57313_AZ"
scalar f2176 = r(sum)
display "s_57313_AZ = " %20.6f f2176
* f2177 = c_57313_AZ; expected 39812.0
quietly summarize value if role == "c_57313_AZ"
scalar f2177 = r(sum)
display "c_57313_AZ = " %20.6f f2177
* f2178 = mwh_home_57313_AZ; expected 11.025972068722998
scalar f2178 = f2176/f2177
display "mwh_home_57313_AZ = " %20.6f f2178
* f2179 = s_57313_CA; expected 972606.0
quietly summarize value if role == "s_57313_CA"
scalar f2179 = r(sum)
display "s_57313_CA = " %20.6f f2179
* f2180 = c_57313_CA; expected 146091.0
quietly summarize value if role == "c_57313_CA"
scalar f2180 = r(sum)
display "c_57313_CA = " %20.6f f2180
* f2181 = mwh_home_57313_CA; expected 6.657535371788817
scalar f2181 = f2179/f2180
display "mwh_home_57313_CA = " %20.6f f2181
* f2182 = s_57313_CO; expected 83547.0
quietly summarize value if role == "s_57313_CO"
scalar f2182 = r(sum)
display "s_57313_CO = " %20.6f f2182
* f2183 = c_57313_CO; expected 12824.0
quietly summarize value if role == "c_57313_CO"
scalar f2183 = r(sum)
display "c_57313_CO = " %20.6f f2183
* f2184 = mwh_home_57313_CO; expected 6.514893948845914
scalar f2184 = f2182/f2183
display "mwh_home_57313_CO = " %20.6f f2184
* f2185 = s_57313_MA; expected 123895.0
quietly summarize value if role == "s_57313_MA"
scalar f2185 = r(sum)
display "s_57313_MA = " %20.6f f2185
* f2186 = c_57313_MA; expected 19076.0
quietly summarize value if role == "c_57313_MA"
scalar f2186 = r(sum)
display "c_57313_MA = " %20.6f f2186
* f2187 = mwh_home_57313_MA; expected 6.494810232753197
scalar f2187 = f2185/f2186
display "mwh_home_57313_MA = " %20.6f f2187
* f2188 = s_57313_MD; expected 200253.0
quietly summarize value if role == "s_57313_MD"
scalar f2188 = r(sum)
display "s_57313_MD = " %20.6f f2188
* f2189 = c_57313_MD; expected 26777.0
quietly summarize value if role == "c_57313_MD"
scalar f2189 = r(sum)
display "c_57313_MD = " %20.6f f2189
* f2190 = mwh_home_57313_MD; expected 7.478545019979833
scalar f2190 = f2188/f2189
display "mwh_home_57313_MD = " %20.6f f2190
* f2191 = s_57313_NV; expected 112663.0
quietly summarize value if role == "s_57313_NV"
scalar f2191 = r(sum)
display "s_57313_NV = " %20.6f f2191
* f2192 = c_57313_NV; expected 12391.0
quietly summarize value if role == "c_57313_NV"
scalar f2192 = r(sum)
display "c_57313_NV = " %20.6f f2192
* f2193 = mwh_home_57313_NV; expected 9.092325074650956
scalar f2193 = f2191/f2192
display "mwh_home_57313_NV = " %20.6f f2193
* f2194 = s_57313_NY; expected 109476.0
quietly summarize value if role == "s_57313_NY"
scalar f2194 = r(sum)
display "s_57313_NY = " %20.6f f2194
* f2195 = c_57313_NY; expected 16876.0
quietly summarize value if role == "c_57313_NY"
scalar f2195 = r(sum)
display "c_57313_NY = " %20.6f f2195
* f2196 = mwh_home_57313_NY; expected 6.487082246977957
scalar f2196 = f2194/f2195
display "mwh_home_57313_NY = " %20.6f f2196
* f2197 = s_57483_CA; expected 272588.0
quietly summarize value if role == "s_57483_CA"
scalar f2197 = r(sum)
display "s_57483_CA = " %20.6f f2197
* f2198 = c_57483_CA; expected 44507.0
quietly summarize value if role == "c_57483_CA"
scalar f2198 = r(sum)
display "c_57483_CA = " %20.6f f2198
* f2199 = mwh_home_57483_CA; expected 6.124609611971151
scalar f2199 = f2197/f2198
display "mwh_home_57483_CA = " %20.6f f2199
* f2200 = s_5760_NC; expected 158656.0
quietly summarize value if role == "s_5760_NC"
scalar f2200 = r(sum)
display "s_5760_NC = " %20.6f f2200
* f2201 = c_5760_NC; expected 11554.0
quietly summarize value if role == "c_5760_NC"
scalar f2201 = r(sum)
display "c_5760_NC = " %20.6f f2201
* f2202 = mwh_home_5760_NC; expected 13.731694651203046
scalar f2202 = f2200/f2201
display "mwh_home_5760_NC = " %20.6f f2202
* f2203 = s_5763_TN; expected 326202.0
quietly summarize value if role == "s_5763_TN"
scalar f2203 = r(sum)
display "s_5763_TN = " %20.6f f2203
* f2204 = c_5763_TN; expected 23381.0
quietly summarize value if role == "c_5763_TN"
scalar f2204 = r(sum)
display "c_5763_TN = " %20.6f f2204
* f2205 = mwh_home_5763_TN; expected 13.95158461999059
scalar f2205 = f2203/f2204
display "mwh_home_5763_TN = " %20.6f f2205
* f2206 = s_5773_MN; expected 108929.0
quietly summarize value if role == "s_5773_MN"
scalar f2206 = r(sum)
display "s_5773_MN = " %20.6f f2206
* f2207 = c_5773_MN; expected 11935.0
quietly summarize value if role == "c_5773_MN"
scalar f2207 = r(sum)
display "c_5773_MN = " %20.6f f2207
* f2208 = mwh_home_5773_MN; expected 9.126853791369921
scalar f2208 = f2206/f2207
display "mwh_home_5773_MN = " %20.6f f2208
* f2209 = s_577_TN; expected 421119.0
quietly summarize value if role == "s_577_TN"
scalar f2209 = r(sum)
display "s_577_TN = " %20.6f f2209
* f2210 = c_577_TN; expected 28498.0
quietly summarize value if role == "c_577_TN"
scalar f2210 = r(sum)
display "c_577_TN = " %20.6f f2210
* f2211 = mwh_home_577_TN; expected 14.777142255596884
scalar f2211 = f2209/f2210
display "mwh_home_577_TN = " %20.6f f2211
* f2212 = s_58124_FL; expected 190323.0
quietly summarize value if role == "s_58124_FL"
scalar f2212 = r(sum)
display "s_58124_FL = " %20.6f f2212
* f2213 = c_58124_FL; expected 12874.0
quietly summarize value if role == "c_58124_FL"
scalar f2213 = r(sum)
display "c_58124_FL = " %20.6f f2213
* f2214 = mwh_home_58124_FL; expected 14.783517166381856
scalar f2214 = f2212/f2213
display "mwh_home_58124_FL = " %20.6f f2214
* f2215 = s_5832_WA; expected 234207.0
quietly summarize value if role == "s_5832_WA"
scalar f2215 = r(sum)
display "s_5832_WA = " %20.6f f2215
* f2216 = c_5832_WA; expected 15538.0
quietly summarize value if role == "c_5832_WA"
scalar f2216 = r(sum)
display "c_5832_WA = " %20.6f f2216
* f2217 = mwh_home_5832_WA; expected 15.073175440854678
scalar f2217 = f2215/f2216
display "mwh_home_5832_WA = " %20.6f f2217
* f2218 = s_5860_MO; expected 1804922.0
quietly summarize value if role == "s_5860_MO"
scalar f2218 = r(sum)
display "s_5860_MO = " %20.6f f2218
* f2219 = c_5860_MO; expected 144059.0
quietly summarize value if role == "c_5860_MO"
scalar f2219 = r(sum)
display "c_5860_MO = " %20.6f f2219
* f2220 = mwh_home_5860_MO; expected 12.52904712652455
scalar f2220 = f2218/f2219
display "mwh_home_5860_MO = " %20.6f f2220
* f2221 = s_5862_CO; expected 109872.0
quietly summarize value if role == "s_5862_CO"
scalar f2221 = r(sum)
display "s_5862_CO = " %20.6f f2221
* f2222 = c_5862_CO; expected 13016.0
quietly summarize value if role == "c_5862_CO"
scalar f2222 = r(sum)
display "c_5862_CO = " %20.6f f2222
* f2223 = mwh_home_5862_CO; expected 8.441303011677935
scalar f2223 = f2221/f2222
display "mwh_home_5862_CO = " %20.6f f2223
* f2224 = s_59013_WA; expected 222243.0
quietly summarize value if role == "s_59013_WA"
scalar f2224 = r(sum)
display "s_59013_WA = " %20.6f f2224
* f2225 = c_59013_WA; expected 18750.0
quietly summarize value if role == "c_59013_WA"
scalar f2225 = r(sum)
display "c_59013_WA = " %20.6f f2225
* f2226 = mwh_home_59013_WA; expected 11.85296
scalar f2226 = f2224/f2225
display "mwh_home_59013_WA = " %20.6f f2226
* f2227 = s_5905_GA; expected 341518.0
quietly summarize value if role == "s_5905_GA"
scalar f2227 = r(sum)
display "s_5905_GA = " %20.6f f2227
* f2228 = c_5905_GA; expected 23762.0
quietly summarize value if role == "c_5905_GA"
scalar f2228 = r(sum)
display "c_5905_GA = " %20.6f f2228
* f2229 = mwh_home_5905_GA; expected 14.372443397020453
scalar f2229 = f2227/f2228
display "mwh_home_5905_GA = " %20.6f f2229
* f2230 = s_590_CA; expected 611413.0
quietly summarize value if role == "s_590_CA"
scalar f2230 = r(sum)
display "s_590_CA = " %20.6f f2230
* f2231 = c_590_CA; expected 107148.0
quietly summarize value if role == "c_590_CA"
scalar f2231 = r(sum)
display "c_590_CA = " %20.6f f2231
* f2232 = mwh_home_590_CA; expected 5.706247433456528
scalar f2232 = f2230/f2231
display "mwh_home_590_CA = " %20.6f f2232
* f2233 = s_5929_SC; expected 459539.0
quietly summarize value if role == "s_5929_SC"
scalar f2233 = r(sum)
display "s_5929_SC = " %20.6f f2233
* f2234 = c_5929_SC; expected 33071.0
quietly summarize value if role == "c_5929_SC"
scalar f2234 = r(sum)
display "c_5929_SC = " %20.6f f2234
* f2235 = mwh_home_5929_SC; expected 13.895527803816032
scalar f2235 = f2233/f2234
display "mwh_home_5929_SC = " %20.6f f2235
* f2236 = s_5930_NY; expected 245717.0
quietly summarize value if role == "s_5930_NY"
scalar f2236 = r(sum)
display "s_5930_NY = " %20.6f f2236
* f2237 = c_5930_NY; expected 16414.0
quietly summarize value if role == "c_5930_NY"
scalar f2237 = r(sum)
display "c_5930_NY = " %20.6f f2237
* f2238 = mwh_home_5930_NY; expected 14.969964664310954
scalar f2238 = f2236/f2237
display "mwh_home_5930_NY = " %20.6f f2238
* f2239 = s_59505_IN; expected 269234.0
quietly summarize value if role == "s_59505_IN"
scalar f2239 = r(sum)
display "s_59505_IN = " %20.6f f2239
* f2240 = c_59505_IN; expected 18144.0
quietly summarize value if role == "c_59505_IN"
scalar f2240 = r(sum)
display "c_59505_IN = " %20.6f f2240
* f2241 = mwh_home_59505_IN; expected 14.838734567901234
scalar f2241 = f2239/f2240
display "mwh_home_59505_IN = " %20.6f f2241
* f2242 = s_59580_AZ; expected 108562.0
quietly summarize value if role == "s_59580_AZ"
scalar f2242 = r(sum)
display "s_59580_AZ = " %20.6f f2242
* f2243 = c_59580_AZ; expected 11357.0
quietly summarize value if role == "c_59580_AZ"
scalar f2243 = r(sum)
display "c_59580_AZ = " %20.6f f2243
* f2244 = mwh_home_59580_AZ; expected 9.559038478471427
scalar f2244 = f2242/f2243
display "mwh_home_59580_AZ = " %20.6f f2244
* f2245 = s_59580_CA; expected 483817.0
quietly summarize value if role == "s_59580_CA"
scalar f2245 = r(sum)
display "s_59580_CA = " %20.6f f2245
* f2246 = c_59580_CA; expected 73491.0
quietly summarize value if role == "c_59580_CA"
scalar f2246 = r(sum)
display "c_59580_CA = " %20.6f f2246
* f2247 = mwh_home_59580_CA; expected 6.583350342218775
scalar f2247 = f2245/f2246
display "mwh_home_59580_CA = " %20.6f f2247
* f2248 = s_59647_AZ; expected 503393.0
quietly summarize value if role == "s_59647_AZ"
scalar f2248 = r(sum)
display "s_59647_AZ = " %20.6f f2248
* f2249 = c_59647_AZ; expected 40046.0
quietly summarize value if role == "c_59647_AZ"
scalar f2249 = r(sum)
display "c_59647_AZ = " %20.6f f2249
* f2250 = mwh_home_59647_AZ; expected 12.570369075563102
scalar f2250 = f2248/f2249
display "mwh_home_59647_AZ = " %20.6f f2250
* f2251 = s_59647_CA; expected 2606888.0
quietly summarize value if role == "s_59647_CA"
scalar f2251 = r(sum)
display "s_59647_CA = " %20.6f f2251
* f2252 = c_59647_CA; expected 359783.0
quietly summarize value if role == "c_59647_CA"
scalar f2252 = r(sum)
display "c_59647_CA = " %20.6f f2252
* f2253 = mwh_home_59647_CA; expected 7.245723116434073
scalar f2253 = f2251/f2252
display "mwh_home_59647_CA = " %20.6f f2253
* f2254 = s_59647_CT; expected 134332.0
quietly summarize value if role == "s_59647_CT"
scalar f2254 = r(sum)
display "s_59647_CT = " %20.6f f2254
* f2255 = c_59647_CT; expected 19341.0
quietly summarize value if role == "c_59647_CT"
scalar f2255 = r(sum)
display "c_59647_CT = " %20.6f f2255
* f2256 = mwh_home_59647_CT; expected 6.945452665322372
scalar f2256 = f2254/f2255
display "mwh_home_59647_CT = " %20.6f f2256
* f2257 = s_59647_FL; expected 206756.0
quietly summarize value if role == "s_59647_FL"
scalar f2257 = r(sum)
display "s_59647_FL = " %20.6f f2257
* f2258 = c_59647_FL; expected 16514.0
quietly summarize value if role == "c_59647_FL"
scalar f2258 = r(sum)
display "c_59647_FL = " %20.6f f2258
* f2259 = mwh_home_59647_FL; expected 12.520043599370231
scalar f2259 = f2257/f2258
display "mwh_home_59647_FL = " %20.6f f2259
* f2260 = s_59647_HI; expected 139118.0
quietly summarize value if role == "s_59647_HI"
scalar f2260 = r(sum)
display "s_59647_HI = " %20.6f f2260
* f2261 = c_59647_HI; expected 17565.0
quietly summarize value if role == "c_59647_HI"
scalar f2261 = r(sum)
display "c_59647_HI = " %20.6f f2261
* f2262 = mwh_home_59647_HI; expected 7.920182180472531
scalar f2262 = f2260/f2261
display "mwh_home_59647_HI = " %20.6f f2262
* f2263 = s_59647_IL; expected 302331.0
quietly summarize value if role == "s_59647_IL"
scalar f2263 = r(sum)
display "s_59647_IL = " %20.6f f2263
* f2264 = c_59647_IL; expected 38135.0
quietly summarize value if role == "c_59647_IL"
scalar f2264 = r(sum)
display "c_59647_IL = " %20.6f f2264
* f2265 = mwh_home_59647_IL; expected 7.927913989773174
scalar f2265 = f2263/f2264
display "mwh_home_59647_IL = " %20.6f f2265
* f2266 = s_59647_MA; expected 440570.0
quietly summarize value if role == "s_59647_MA"
scalar f2266 = r(sum)
display "s_59647_MA = " %20.6f f2266
* f2267 = c_59647_MA; expected 65770.0
quietly summarize value if role == "c_59647_MA"
scalar f2267 = r(sum)
display "c_59647_MA = " %20.6f f2267
* f2268 = mwh_home_59647_MA; expected 6.698646799452638
scalar f2268 = f2266/f2267
display "mwh_home_59647_MA = " %20.6f f2268
* f2269 = s_59647_MD; expected 172911.0
quietly summarize value if role == "s_59647_MD"
scalar f2269 = r(sum)
display "s_59647_MD = " %20.6f f2269
* f2270 = c_59647_MD; expected 25906.0
quietly summarize value if role == "c_59647_MD"
scalar f2270 = r(sum)
display "c_59647_MD = " %20.6f f2270
* f2271 = mwh_home_59647_MD; expected 6.6745541573380684
scalar f2271 = f2269/f2270
display "mwh_home_59647_MD = " %20.6f f2271
* f2272 = s_59647_NJ; expected 335604.0
quietly summarize value if role == "s_59647_NJ"
scalar f2272 = r(sum)
display "s_59647_NJ = " %20.6f f2272
* f2273 = c_59647_NJ; expected 48497.0
quietly summarize value if role == "c_59647_NJ"
scalar f2273 = r(sum)
display "c_59647_NJ = " %20.6f f2273
* f2274 = mwh_home_59647_NJ; expected 6.9200981504010555
scalar f2274 = f2272/f2273
display "mwh_home_59647_NJ = " %20.6f f2274
* f2275 = s_59647_NV; expected 271594.0
quietly summarize value if role == "s_59647_NV"
scalar f2275 = r(sum)
display "s_59647_NV = " %20.6f f2275
* f2276 = c_59647_NV; expected 24985.0
quietly summarize value if role == "c_59647_NV"
scalar f2276 = r(sum)
display "c_59647_NV = " %20.6f f2276
* f2277 = mwh_home_59647_NV; expected 10.87028216930158
scalar f2277 = f2275/f2276
display "mwh_home_59647_NV = " %20.6f f2277
* f2278 = s_59647_NY; expected 281952.0
quietly summarize value if role == "s_59647_NY"
scalar f2278 = r(sum)
display "s_59647_NY = " %20.6f f2278
* f2279 = c_59647_NY; expected 42658.0
quietly summarize value if role == "c_59647_NY"
scalar f2279 = r(sum)
display "c_59647_NY = " %20.6f f2279
* f2280 = mwh_home_59647_NY; expected 6.609592573491491
scalar f2280 = f2278/f2279
display "mwh_home_59647_NY = " %20.6f f2280
* f2281 = s_59647_PR; expected 393675.0
quietly summarize value if role == "s_59647_PR"
scalar f2281 = r(sum)
display "s_59647_PR = " %20.6f f2281
* f2282 = c_59647_PR; expected 47598.0
quietly summarize value if role == "c_59647_PR"
scalar f2282 = r(sum)
display "c_59647_PR = " %20.6f f2282
* f2283 = mwh_home_59647_PR; expected 8.27083070717257
scalar f2283 = f2281/f2282
display "mwh_home_59647_PR = " %20.6f f2283
* f2284 = s_59647_TX; expected 126330.0
quietly summarize value if role == "s_59647_TX"
scalar f2284 = r(sum)
display "s_59647_TX = " %20.6f f2284
* f2285 = c_59647_TX; expected 12989.0
quietly summarize value if role == "c_59647_TX"
scalar f2285 = r(sum)
display "c_59647_TX = " %20.6f f2285
* f2286 = mwh_home_59647_TX; expected 9.725921933944107
scalar f2286 = f2284/f2285
display "mwh_home_59647_TX = " %20.6f f2286
* f2287 = s_5964_FL; expected 182629.0
quietly summarize value if role == "s_5964_FL"
scalar f2287 = r(sum)
display "s_5964_FL = " %20.6f f2287
* f2288 = c_5964_FL; expected 12199.0
quietly summarize value if role == "c_5964_FL"
scalar f2288 = r(sum)
display "c_5964_FL = " %20.6f f2288
* f2289 = mwh_home_5964_FL; expected 14.970817280104926
scalar f2289 = f2287/f2288
display "mwh_home_5964_FL = " %20.6f f2289
* f2290 = s_59943_CA; expected 197686.0
quietly summarize value if role == "s_59943_CA"
scalar f2290 = r(sum)
display "s_59943_CA = " %20.6f f2290
* f2291 = c_59943_CA; expected 25201.0
quietly summarize value if role == "c_59943_CA"
scalar f2291 = r(sum)
display "c_59943_CA = " %20.6f f2291
* f2292 = mwh_home_59943_CA; expected 7.844371255108924
scalar f2292 = f2290/f2291
display "mwh_home_59943_CA = " %20.6f f2292
* f2293 = s_59943_NJ; expected 140909.0
quietly summarize value if role == "s_59943_NJ"
scalar f2293 = r(sum)
display "s_59943_NJ = " %20.6f f2293
* f2294 = c_59943_NJ; expected 14507.0
quietly summarize value if role == "c_59943_NJ"
scalar f2294 = r(sum)
display "c_59943_NJ = " %20.6f f2294
* f2295 = mwh_home_59943_NJ; expected 9.713172950989177
scalar f2295 = f2293/f2294
display "mwh_home_59943_NJ = " %20.6f f2295
* f2296 = s_6022_OR; expected 944906.0
quietly summarize value if role == "s_6022_OR"
scalar f2296 = r(sum)
display "s_6022_OR = " %20.6f f2296
* f2297 = c_6022_OR; expected 90395.0
quietly summarize value if role == "c_6022_OR"
scalar f2297 = r(sum)
display "c_6022_OR = " %20.6f f2297
* f2298 = mwh_home_6022_OR; expected 10.453078156977709
scalar f2298 = f2296/f2297
display "mwh_home_6022_OR = " %20.6f f2298
* f2299 = s_60482_OK; expected 271719.0
quietly summarize value if role == "s_60482_OK"
scalar f2299 = r(sum)
display "s_60482_OK = " %20.6f f2299
* f2300 = c_60482_OK; expected 22775.0
quietly summarize value if role == "c_60482_OK"
scalar f2300 = r(sum)
display "c_60482_OK = " %20.6f f2300
* f2301 = mwh_home_60482_OK; expected 11.930581778265642
scalar f2301 = f2299/f2300
display "mwh_home_60482_OK = " %20.6f f2301
* f2302 = s_60631_MI; expected 231386.0
quietly summarize value if role == "s_60631_MI"
scalar f2302 = r(sum)
display "s_60631_MI = " %20.6f f2302
* f2303 = c_60631_MI; expected 33339.0
quietly summarize value if role == "c_60631_MI"
scalar f2303 = r(sum)
display "c_60631_MI = " %20.6f f2303
* f2304 = mwh_home_60631_MI; expected 6.9404001319775634
scalar f2304 = f2302/f2303
display "mwh_home_60631_MI = " %20.6f f2304
* f2305 = s_60839_KS; expected 114476.0
quietly summarize value if role == "s_60839_KS"
scalar f2305 = r(sum)
display "s_60839_KS = " %20.6f f2305
* f2306 = c_60839_KS; expected 12608.0
quietly summarize value if role == "c_60839_KS"
scalar f2306 = r(sum)
display "c_60839_KS = " %20.6f f2306
* f2307 = mwh_home_60839_KS; expected 9.079631979695431
scalar f2307 = f2305/f2306
display "mwh_home_60839_KS = " %20.6f f2307
* f2308 = s_6169_ID; expected 224258.0
quietly summarize value if role == "s_6169_ID"
scalar f2308 = r(sum)
display "s_6169_ID = " %20.6f f2308
* f2309 = c_6169_ID; expected 15952.0
quietly summarize value if role == "c_6169_ID"
scalar f2309 = r(sum)
display "c_6169_ID = " %20.6f f2309
* f2310 = mwh_home_6169_ID; expected 14.058299899699097
scalar f2310 = f2308/f2309
display "mwh_home_6169_ID = " %20.6f f2310
* f2311 = s_6173_TX; expected 168571.0
quietly summarize value if role == "s_6173_TX"
scalar f2311 = r(sum)
display "s_6173_TX = " %20.6f f2311
* f2312 = c_6173_TX; expected 11962.0
quietly summarize value if role == "c_6173_TX"
scalar f2312 = r(sum)
display "c_6173_TX = " %20.6f f2312
* f2313 = mwh_home_6173_TX; expected 14.09220866075907
scalar f2313 = f2311/f2312
display "mwh_home_6173_TX = " %20.6f f2313
* f2314 = s_6181_MO; expected 170867.0
quietly summarize value if role == "s_6181_MO"
scalar f2314 = r(sum)
display "s_6181_MO = " %20.6f f2314
* f2315 = c_6181_MO; expected 12497.0
quietly summarize value if role == "c_6181_MO"
scalar f2315 = r(sum)
display "c_6181_MO = " %20.6f f2315
* f2316 = mwh_home_6181_MO; expected 13.672641433944147
scalar f2316 = f2314/f2315
display "mwh_home_6181_MO = " %20.6f f2316
* f2317 = s_6182_TX; expected 1308131.0
quietly summarize value if role == "s_6182_TX"
scalar f2317 = r(sum)
display "s_6182_TX = " %20.6f f2317
* f2318 = c_6182_TX; expected 88221.0
quietly summarize value if role == "c_6182_TX"
scalar f2318 = r(sum)
display "c_6182_TX = " %20.6f f2318
* f2319 = mwh_home_6182_TX; expected 14.827886784325727
scalar f2319 = f2317/f2318
display "mwh_home_6182_TX = " %20.6f f2319
* f2320 = s_6183_TX; expected 178777.0
quietly summarize value if role == "s_6183_TX"
scalar f2320 = r(sum)
display "s_6183_TX = " %20.6f f2320
* f2321 = c_6183_TX; expected 14439.0
quietly summarize value if role == "c_6183_TX"
scalar f2321 = r(sum)
display "c_6183_TX = " %20.6f f2321
* f2322 = mwh_home_6183_TX; expected 12.381536117459659
scalar f2322 = f2320/f2321
display "mwh_home_6183_TX = " %20.6f f2322
* f2323 = s_6194_KY; expected 329976.0
quietly summarize value if role == "s_6194_KY"
scalar f2323 = r(sum)
display "s_6194_KY = " %20.6f f2323
* f2324 = c_6194_KY; expected 25109.0
quietly summarize value if role == "c_6194_KY"
scalar f2324 = r(sum)
display "c_6194_KY = " %20.6f f2324
* f2325 = mwh_home_6194_KY; expected 13.141742004858816
scalar f2325 = f2323/f2324
display "mwh_home_6194_KY = " %20.6f f2325
* f2326 = s_6198_NM; expected 101267.0
quietly summarize value if role == "s_6198_NM"
scalar f2326 = r(sum)
display "s_6198_NM = " %20.6f f2326
* f2327 = c_6198_NM; expected 10310.0
quietly summarize value if role == "c_6198_NM"
scalar f2327 = r(sum)
display "c_6198_NM = " %20.6f f2327
* f2328 = mwh_home_6198_NM; expected 9.822211445198835
scalar f2328 = f2326/f2327
display "mwh_home_6198_NM = " %20.6f f2328
* f2329 = s_6204_NM; expected 281475.0
quietly summarize value if role == "s_6204_NM"
scalar f2329 = r(sum)
display "s_6204_NM = " %20.6f f2329
* f2330 = c_6204_NM; expected 36031.0
quietly summarize value if role == "c_6204_NM"
scalar f2330 = r(sum)
display "c_6204_NM = " %20.6f f2330
* f2331 = mwh_home_6204_NM; expected 7.812022980211484
scalar f2331 = f2329/f2330
display "mwh_home_6204_NM = " %20.6f f2331
* f2332 = s_6234_TN; expected 259701.0
quietly summarize value if role == "s_6234_TN"
scalar f2332 = r(sum)
display "s_6234_TN = " %20.6f f2332
* f2333 = c_6234_TN; expected 16729.0
quietly summarize value if role == "c_6234_TN"
scalar f2333 = r(sum)
display "c_6234_TN = " %20.6f f2333
* f2334 = mwh_home_6234_TN; expected 15.524000239105744
scalar f2334 = f2332/f2333
display "mwh_home_6234_TN = " %20.6f f2334
* f2335 = s_6235_NC; expected 911444.0
quietly summarize value if role == "s_6235_NC"
scalar f2335 = r(sum)
display "s_6235_NC = " %20.6f f2335
* f2336 = c_6235_NC; expected 75618.0
quietly summarize value if role == "c_6235_NC"
scalar f2336 = r(sum)
display "c_6235_NC = " %20.6f f2336
* f2337 = mwh_home_6235_NC; expected 12.05326774048507
scalar f2337 = f2335/f2336
display "mwh_home_6235_NC = " %20.6f f2337
* f2338 = s_6342_AR; expected 1394620.0
quietly summarize value if role == "s_6342_AR"
scalar f2338 = r(sum)
display "s_6342_AR = " %20.6f f2338
* f2339 = c_6342_AR; expected 96685.0
quietly summarize value if role == "c_6342_AR"
scalar f2339 = r(sum)
display "c_6342_AR = " %20.6f f2339
* f2340 = mwh_home_6342_AR; expected 14.42436779231525
scalar f2340 = f2338/f2339
display "mwh_home_6342_AR = " %20.6f f2340
* f2341 = s_636_IN; expected 302732.0
quietly summarize value if role == "s_636_IN"
scalar f2341 = r(sum)
display "s_636_IN = " %20.6f f2341
* f2342 = c_636_IN; expected 29600.0
quietly summarize value if role == "c_636_IN"
scalar f2342 = r(sum)
display "c_636_IN = " %20.6f f2342
* f2343 = mwh_home_636_IN; expected 10.227432432432433
scalar f2343 = f2341/f2342
display "mwh_home_636_IN = " %20.6f f2343
* f2344 = s_6395_MT; expected 913729.0
quietly summarize value if role == "s_6395_MT"
scalar f2344 = r(sum)
display "s_6395_MT = " %20.6f f2344
* f2345 = c_6395_MT; expected 64334.0
quietly summarize value if role == "c_6395_MT"
scalar f2345 = r(sum)
display "c_6395_MT = " %20.6f f2345
* f2346 = mwh_home_6395_MT; expected 14.202894270525695
scalar f2346 = f2344/f2345
display "mwh_home_6395_MT = " %20.6f f2346
* f2347 = s_6411_GA; expected 1299949.0
quietly summarize value if role == "s_6411_GA"
scalar f2347 = r(sum)
display "s_6411_GA = " %20.6f f2347
* f2348 = c_6411_GA; expected 85358.0
quietly summarize value if role == "c_6411_GA"
scalar f2348 = r(sum)
display "c_6411_GA = " %20.6f f2348
* f2349 = mwh_home_6411_GA; expected 15.229375102509431
scalar f2349 = f2347/f2348
display "mwh_home_6411_GA = " %20.6f f2349
* f2350 = s_6422_AL; expected 639410.0
quietly summarize value if role == "s_6422_AL"
scalar f2350 = r(sum)
display "s_6422_AL = " %20.6f f2350
* f2351 = c_6422_AL; expected 41690.0
quietly summarize value if role == "c_6422_AL"
scalar f2351 = r(sum)
display "c_6422_AL = " %20.6f f2351
* f2352 = mwh_home_6422_AL; expected 15.337251139361957
scalar f2352 = f2350/f2351
display "mwh_home_6422_AL = " %20.6f f2352
* f2353 = s_6427_TX; expected 271865.0
quietly summarize value if role == "s_6427_TX"
scalar f2353 = r(sum)
display "s_6427_TX = " %20.6f f2353
* f2354 = c_6427_TX; expected 16149.0
quietly summarize value if role == "c_6427_TX"
scalar f2354 = r(sum)
display "c_6427_TX = " %20.6f f2354
* f2355 = mwh_home_6427_TX; expected 16.834788531797635
scalar f2355 = f2353/f2354
display "mwh_home_6427_TX = " %20.6f f2355
* f2356 = s_6442_KY; expected 308605.0
quietly summarize value if role == "s_6442_KY"
scalar f2356 = r(sum)
display "s_6442_KY = " %20.6f f2356
* f2357 = c_6442_KY; expected 23845.0
quietly summarize value if role == "c_6442_KY"
scalar f2357 = r(sum)
display "c_6442_KY = " %20.6f f2357
* f2358 = mwh_home_6442_KY; expected 12.942126231914447
scalar f2358 = f2356/f2357
display "mwh_home_6442_KY = " %20.6f f2358
* f2359 = s_6443_FL; expected 462889.0
quietly summarize value if role == "s_6443_FL"
scalar f2359 = r(sum)
display "s_6443_FL = " %20.6f f2359
* f2360 = c_6443_FL; expected 29098.0
quietly summarize value if role == "c_6443_FL"
scalar f2360 = r(sum)
display "c_6443_FL = " %20.6f f2360
* f2361 = mwh_home_6443_FL; expected 15.9079318166197
scalar f2361 = f2359/f2360
display "mwh_home_6443_FL = " %20.6f f2361
* f2362 = s_6452_FL; expected 71155041.0
quietly summarize value if role == "s_6452_FL"
scalar f2362 = r(sum)
display "s_6452_FL = " %20.6f f2362
* f2363 = c_6452_FL; expected 5337118.0
quietly summarize value if role == "c_6452_FL"
scalar f2363 = r(sum)
display "c_6452_FL = " %20.6f f2363
* f2364 = mwh_home_6452_FL; expected 13.332109389374565
scalar f2364 = f2362/f2363
display "mwh_home_6452_FL = " %20.6f f2364
* f2365 = s_6455_FL; expected 22032433.0
quietly summarize value if role == "s_6455_FL"
scalar f2365 = r(sum)
display "s_6455_FL = " %20.6f f2365
* f2366 = c_6455_FL; expected 1819962.0
quietly summarize value if role == "c_6455_FL"
scalar f2366 = r(sum)
display "c_6455_FL = " %20.6f f2366
* f2367 = mwh_home_6455_FL; expected 12.10598517991035
scalar f2367 = f2365/f2366
display "mwh_home_6455_FL = " %20.6f f2367
* f2368 = s_6457_FL; expected 318748.0
quietly summarize value if role == "s_6457_FL"
scalar f2368 = r(sum)
display "s_6457_FL = " %20.6f f2368
* f2369 = c_6457_FL; expected 26053.0
quietly summarize value if role == "c_6457_FL"
scalar f2369 = r(sum)
display "c_6457_FL = " %20.6f f2369
* f2370 = mwh_home_6457_FL; expected 12.23459870264461
scalar f2370 = f2368/f2369
display "mwh_home_6457_FL = " %20.6f f2370
* f2371 = s_6491_AL; expected 760645.0
quietly summarize value if role == "s_6491_AL"
scalar f2371 = r(sum)
display "s_6491_AL = " %20.6f f2371
* f2372 = c_6491_AL; expected 53818.0
quietly summarize value if role == "c_6491_AL"
scalar f2372 = r(sum)
display "c_6491_AL = " %20.6f f2372
* f2373 = mwh_home_6491_AL; expected 14.133654167750567
scalar f2373 = f2371/f2372
display "mwh_home_6491_AL = " %20.6f f2373
* f2374 = s_6582_OR; expected 121388.0
quietly summarize value if role == "s_6582_OR"
scalar f2374 = r(sum)
display "s_6582_OR = " %20.6f f2374
* f2375 = c_6582_OR; expected 10484.0
quietly summarize value if role == "c_6582_OR"
scalar f2375 = r(sum)
display "c_6582_OR = " %20.6f f2375
* f2376 = mwh_home_6582_OR; expected 11.578405188859215
scalar f2376 = f2374/f2375
display "mwh_home_6582_OR = " %20.6f f2376
* f2377 = s_66036_CA; expected 215432.0
quietly summarize value if role == "s_66036_CA"
scalar f2377 = r(sum)
display "s_66036_CA = " %20.6f f2377
* f2378 = c_66036_CA; expected 26148.0
quietly summarize value if role == "c_66036_CA"
scalar f2378 = r(sum)
display "c_66036_CA = " %20.6f f2378
* f2379 = mwh_home_66036_CA; expected 8.238947529447758
scalar f2379 = f2377/f2378
display "mwh_home_66036_CA = " %20.6f f2379
* f2380 = s_66036_IL; expected 101238.0
quietly summarize value if role == "s_66036_IL"
scalar f2380 = r(sum)
display "s_66036_IL = " %20.6f f2380
* f2381 = c_66036_IL; expected 10410.0
quietly summarize value if role == "c_66036_IL"
scalar f2381 = r(sum)
display "c_66036_IL = " %20.6f f2381
* f2382 = mwh_home_66036_IL; expected 9.72507204610951
scalar f2382 = f2380/f2381
display "mwh_home_66036_IL = " %20.6f f2382
* f2383 = s_6604_CO; expected 525336.0
quietly summarize value if role == "s_6604_CO"
scalar f2383 = r(sum)
display "s_6604_CO = " %20.6f f2383
* f2384 = c_6604_CO; expected 71804.0
quietly summarize value if role == "c_6604_CO"
scalar f2384 = r(sum)
display "c_6604_CO = " %20.6f f2384
* f2385 = mwh_home_6604_CO; expected 7.316249791097989
scalar f2385 = f2383/f2384
display "mwh_home_6604_CO = " %20.6f f2385
* f2386 = s_66073_SC; expected 505876.0
quietly summarize value if role == "s_66073_SC"
scalar f2386 = r(sum)
display "s_66073_SC = " %20.6f f2386
* f2387 = c_66073_SC; expected 32130.0
quietly summarize value if role == "c_66073_SC"
scalar f2387 = r(sum)
display "c_66073_SC = " %20.6f f2387
* f2388 = mwh_home_66073_SC; expected 15.744662309368191
scalar f2388 = f2386/f2387
display "mwh_home_66073_SC = " %20.6f f2388
* f2389 = s_6608_TN; expected 504773.0
quietly summarize value if role == "s_6608_TN"
scalar f2389 = r(sum)
display "s_6608_TN = " %20.6f f2389
* f2390 = c_6608_TN; expected 30743.0
quietly summarize value if role == "c_6608_TN"
scalar f2390 = r(sum)
display "c_6608_TN = " %20.6f f2390
* f2391 = mwh_home_6608_TN; expected 16.419119799629183
scalar f2391 = f2389/f2390
display "mwh_home_6608_TN = " %20.6f f2391
* f2392 = s_66101_PA; expected 15613670.0
quietly summarize value if role == "s_66101_PA"
scalar f2392 = r(sum)
display "s_66101_PA = " %20.6f f2392
* f2393 = c_66101_PA; expected 1471463.0
quietly summarize value if role == "c_66101_PA"
scalar f2393 = r(sum)
display "c_66101_PA = " %20.6f f2393
* f2394 = mwh_home_66101_PA; expected 10.610983762418762
scalar f2394 = f2392/f2393
display "mwh_home_66101_PA = " %20.6f f2394
* f2395 = s_6616_FL; expected 257734.0
quietly summarize value if role == "s_6616_FL"
scalar f2395 = r(sum)
display "s_6616_FL = " %20.6f f2395
* f2396 = c_6616_FL; expected 24790.0
quietly summarize value if role == "c_6616_FL"
scalar f2396 = r(sum)
display "c_6616_FL = " %20.6f f2396
* f2397 = mwh_home_6616_FL; expected 10.396692214602663
scalar f2397 = f2395/f2396
display "mwh_home_6616_FL = " %20.6f f2397
* f2398 = s_6638_CO; expected 146123.0
quietly summarize value if role == "s_6638_CO"
scalar f2398 = r(sum)
display "s_6638_CO = " %20.6f f2398
* f2399 = c_6638_CO; expected 17088.0
quietly summarize value if role == "c_6638_CO"
scalar f2399 = r(sum)
display "c_6638_CO = " %20.6f f2399
* f2400 = mwh_home_6638_CO; expected 8.551205524344569
scalar f2400 = f2398/f2399
display "mwh_home_6638_CO = " %20.6f f2400
* f2401 = s_6640_NC; expected 479057.0
quietly summarize value if role == "s_6640_NC"
scalar f2401 = r(sum)
display "s_6640_NC = " %20.6f f2401
* f2402 = c_6640_NC; expected 31222.0
quietly summarize value if role == "c_6640_NC"
scalar f2402 = r(sum)
display "c_6640_NC = " %20.6f f2402
* f2403 = mwh_home_6640_NC; expected 15.34357184036897
scalar f2403 = f2401/f2402
display "mwh_home_6640_NC = " %20.6f f2403
* f2404 = s_6641_MS; expected 601910.0
quietly summarize value if role == "s_6641_MS"
scalar f2404 = r(sum)
display "s_6641_MS = " %20.6f f2404
* f2405 = c_6641_MS; expected 41491.0
quietly summarize value if role == "c_6641_MS"
scalar f2405 = r(sum)
display "c_6641_MS = " %20.6f f2405
* f2406 = mwh_home_6641_MS; expected 14.507001518401582
scalar f2406 = f2404/f2405
display "mwh_home_6641_MS = " %20.6f f2406
* f2407 = s_6708_KY; expected 216546.0
quietly summarize value if role == "s_6708_KY"
scalar f2407 = r(sum)
display "s_6708_KY = " %20.6f f2407
* f2408 = c_6708_KY; expected 17258.0
quietly summarize value if role == "c_6708_KY"
scalar f2408 = r(sum)
display "c_6708_KY = " %20.6f f2408
* f2409 = mwh_home_6708_KY; expected 12.5475721404566
scalar f2409 = f2407/f2408
display "mwh_home_6708_KY = " %20.6f f2409
* f2410 = s_6709_SC; expected 188451.0
quietly summarize value if role == "s_6709_SC"
scalar f2410 = r(sum)
display "s_6709_SC = " %20.6f f2410
* f2411 = c_6709_SC; expected 16019.0
quietly summarize value if role == "c_6709_SC"
scalar f2411 = r(sum)
display "c_6709_SC = " %20.6f f2411
* f2412 = mwh_home_6709_SC; expected 11.764217491728573
scalar f2412 = f2410/f2411
display "mwh_home_6709_SC = " %20.6f f2412
* f2413 = s_6716_WA; expected 403542.0
quietly summarize value if role == "s_6716_WA"
scalar f2413 = r(sum)
display "s_6716_WA = " %20.6f f2413
* f2414 = c_6716_WA; expected 27692.0
quietly summarize value if role == "c_6716_WA"
scalar f2414 = r(sum)
display "c_6716_WA = " %20.6f f2414
* f2415 = mwh_home_6716_WA; expected 14.572511916799076
scalar f2415 = f2413/f2414
display "mwh_home_6716_WA = " %20.6f f2415
* f2416 = s_6775_NY; expected 128242.0
quietly summarize value if role == "s_6775_NY"
scalar f2416 = r(sum)
display "s_6775_NY = " %20.6f f2416
* f2417 = c_6775_NY; expected 13422.0
quietly summarize value if role == "c_6775_NY"
scalar f2417 = r(sum)
display "c_6775_NY = " %20.6f f2417
* f2418 = mwh_home_6775_NY; expected 9.554611831321711
scalar f2418 = f2416/f2417
display "mwh_home_6775_NY = " %20.6f f2418
* f2419 = s_6779_NE; expected 150504.0
quietly summarize value if role == "s_6779_NE"
scalar f2419 = r(sum)
display "s_6779_NE = " %20.6f f2419
* f2420 = c_6779_NE; expected 14170.0
quietly summarize value if role == "c_6779_NE"
scalar f2420 = r(sum)
display "c_6779_NE = " %20.6f f2420
* f2421 = mwh_home_6779_NE; expected 10.621312632321807
scalar f2421 = f2419/f2420
display "mwh_home_6779_NE = " %20.6f f2421
* f2422 = s_6782_MN; expected 189216.0
quietly summarize value if role == "s_6782_MN"
scalar f2422 = r(sum)
display "s_6782_MN = " %20.6f f2422
* f2423 = c_6782_MN; expected 17664.0
quietly summarize value if role == "c_6782_MN"
scalar f2423 = r(sum)
display "c_6782_MN = " %20.6f f2423
* f2424 = mwh_home_6782_MN; expected 10.71195652173913
scalar f2424 = f2422/f2423
display "mwh_home_6782_MN = " %20.6f f2424
* f2425 = s_6784_NC; expected 349337.0
quietly summarize value if role == "s_6784_NC"
scalar f2425 = r(sum)
display "s_6784_NC = " %20.6f f2425
* f2426 = c_6784_NC; expected 36049.0
quietly summarize value if role == "c_6784_NC"
scalar f2426 = r(sum)
display "c_6784_NC = " %20.6f f2426
* f2427 = mwh_home_6784_NC; expected 9.690615551055508
scalar f2427 = f2425/f2426
display "mwh_home_6784_NC = " %20.6f f2427
* f2428 = s_689_MN; expected 1309448.0
quietly summarize value if role == "s_689_MN"
scalar f2428 = r(sum)
display "s_689_MN = " %20.6f f2428
* f2429 = c_689_MN; expected 136082.0
quietly summarize value if role == "c_689_MN"
scalar f2429 = r(sum)
display "c_689_MN = " %20.6f f2429
* f2430 = mwh_home_689_MN; expected 9.622492320806572
scalar f2430 = f2428/f2429
display "mwh_home_689_MN = " %20.6f f2430
* f2431 = s_6909_FL; expected 892097.0
quietly summarize value if role == "s_6909_FL"
scalar f2431 = r(sum)
display "s_6909_FL = " %20.6f f2431
* f2432 = c_6909_FL; expected 93214.0
quietly summarize value if role == "c_6909_FL"
scalar f2432 = r(sum)
display "c_6909_FL = " %20.6f f2432
* f2433 = mwh_home_6909_FL; expected 9.57041860664707
scalar f2433 = f2431/f2432
display "mwh_home_6909_FL = " %20.6f f2433
* f2434 = s_691_MN; expected 79162.0
quietly summarize value if role == "s_691_MN"
scalar f2434 = r(sum)
display "s_691_MN = " %20.6f f2434
* f2435 = c_691_MN; expected 11624.0
quietly summarize value if role == "c_691_MN"
scalar f2435 = r(sum)
display "c_691_MN = " %20.6f f2435
* f2436 = mwh_home_691_MN; expected 6.810220233998623
scalar f2436 = f2434/f2435
display "mwh_home_691_MN = " %20.6f f2436
* f2437 = s_6923_TN; expected 305110.0
quietly summarize value if role == "s_6923_TN"
scalar f2437 = r(sum)
display "s_6923_TN = " %20.6f f2437
* f2438 = c_6923_TN; expected 23744.0
quietly summarize value if role == "c_6923_TN"
scalar f2438 = r(sum)
display "c_6923_TN = " %20.6f f2438
* f2439 = mwh_home_6923_TN; expected 12.849983153638814
scalar f2439 = f2437/f2438
display "mwh_home_6923_TN = " %20.6f f2439
* f2440 = s_6941_KS; expected 85289.0
quietly summarize value if role == "s_6941_KS"
scalar f2440 = r(sum)
display "s_6941_KS = " %20.6f f2440
* f2441 = c_6941_KS; expected 10458.0
quietly summarize value if role == "c_6941_KS"
scalar f2441 = r(sum)
display "c_6941_KS = " %20.6f f2441
* f2442 = mwh_home_6941_KS; expected 8.155383438515969
scalar f2442 = f2440/f2441
display "mwh_home_6941_KS = " %20.6f f2442
* f2443 = s_6957_UT; expected 124692.0
quietly summarize value if role == "s_6957_UT"
scalar f2443 = r(sum)
display "s_6957_UT = " %20.6f f2443
* f2444 = c_6957_UT; expected 11895.0
quietly summarize value if role == "c_6957_UT"
scalar f2444 = r(sum)
display "c_6957_UT = " %20.6f f2444
* f2445 = mwh_home_6957_UT; expected 10.482723833543506
scalar f2445 = f2443/f2444
display "mwh_home_6957_UT = " %20.6f f2445
* f2446 = s_6958_TX; expected 903705.0
quietly summarize value if role == "s_6958_TX"
scalar f2446 = r(sum)
display "s_6958_TX = " %20.6f f2446
* f2447 = c_6958_TX; expected 70627.0
quietly summarize value if role == "c_6958_TX"
scalar f2447 = r(sum)
display "c_6958_TX = " %20.6f f2447
* f2448 = mwh_home_6958_TX; expected 12.795460659521146
scalar f2448 = f2446/f2447
display "mwh_home_6958_TX = " %20.6f f2448
* f2449 = s_7027_NC; expected 298074.0
quietly summarize value if role == "s_7027_NC"
scalar f2449 = r(sum)
display "s_7027_NC = " %20.6f f2449
* f2450 = c_7027_NC; expected 27524.0
quietly summarize value if role == "c_7027_NC"
scalar f2450 = r(sum)
display "c_7027_NC = " %20.6f f2450
* f2451 = mwh_home_7027_NC; expected 10.829603255340794
scalar f2451 = f2449/f2450
display "mwh_home_7027_NC = " %20.6f f2451
* f2452 = s_7090_GA; expected 2038091.0
quietly summarize value if role == "s_7090_GA"
scalar f2452 = r(sum)
display "s_7090_GA = " %20.6f f2452
* f2453 = c_7090_GA; expected 142841.0
quietly summarize value if role == "c_7090_GA"
scalar f2453 = r(sum)
display "c_7090_GA = " %20.6f f2453
* f2454 = mwh_home_7090_GA; expected 14.268249312172275
scalar f2454 = f2452/f2453
display "mwh_home_7090_GA = " %20.6f f2454
* f2455 = s_7129_TX; expected 333871.0
quietly summarize value if role == "s_7129_TX"
scalar f2455 = r(sum)
display "s_7129_TX = " %20.6f f2455
* f2456 = c_7129_TX; expected 31654.0
quietly summarize value if role == "c_7129_TX"
scalar f2456 = r(sum)
display "c_7129_TX = " %20.6f f2456
* f2457 = mwh_home_7129_TX; expected 10.54751374233904
scalar f2457 = f2455/f2456
display "mwh_home_7129_TX = " %20.6f f2457
* f2458 = s_7140_GA; expected 29462359.0
quietly summarize value if role == "s_7140_GA"
scalar f2458 = r(sum)
display "s_7140_GA = " %20.6f f2458
* f2459 = c_7140_GA; expected 2480484.0
quietly summarize value if role == "c_7140_GA"
scalar f2459 = r(sum)
display "c_7140_GA = " %20.6f f2459
* f2460 = mwh_home_7140_GA; expected 11.877665407235039
scalar f2460 = f2458/f2459
display "mwh_home_7140_GA = " %20.6f f2460
* f2461 = s_7174_TN; expected 467932.0
quietly summarize value if role == "s_7174_TN"
scalar f2461 = r(sum)
display "s_7174_TN = " %20.6f f2461
* f2462 = c_7174_TN; expected 29483.0
quietly summarize value if role == "c_7174_TN"
scalar f2462 = r(sum)
display "c_7174_TN = " %20.6f f2462
* f2463 = mwh_home_7174_TN; expected 15.871247837737
scalar f2463 = f2461/f2462
display "mwh_home_7174_TN = " %20.6f f2463
* f2464 = s_719_NC; expected 272026.0
quietly summarize value if role == "s_719_NC"
scalar f2464 = r(sum)
display "s_719_NC = " %20.6f f2464
* f2465 = c_719_NC; expected 29754.0
quietly summarize value if role == "c_719_NC"
scalar f2465 = r(sum)
display "c_719_NC = " %20.6f f2465
* f2466 = mwh_home_719_NC; expected 9.142501848490959
scalar f2466 = f2464/f2465
display "mwh_home_719_NC = " %20.6f f2466
* f2467 = s_7222_WY; expected 151063.0
quietly summarize value if role == "s_7222_WY"
scalar f2467 = r(sum)
display "s_7222_WY = " %20.6f f2467
* f2468 = c_7222_WY; expected 14134.0
quietly summarize value if role == "c_7222_WY"
scalar f2468 = r(sum)
display "c_7222_WY = " %20.6f f2468
* f2469 = mwh_home_7222_WY; expected 10.687915664355454
scalar f2469 = f2467/f2468
display "mwh_home_7222_WY = " %20.6f f2469
* f2470 = s_7264_FL; expected 194180.0
quietly summarize value if role == "s_7264_FL"
scalar f2470 = r(sum)
display "s_7264_FL = " %20.6f f2470
* f2471 = c_7264_FL; expected 14819.0
quietly summarize value if role == "c_7264_FL"
scalar f2471 = r(sum)
display "c_7264_FL = " %20.6f f2471
* f2472 = mwh_home_7264_FL; expected 13.10344827586207
scalar f2472 = f2470/f2471
display "mwh_home_7264_FL = " %20.6f f2472
* f2473 = s_727_TN; expected 670850.0
quietly summarize value if role == "s_727_TN"
scalar f2473 = r(sum)
display "s_727_TN = " %20.6f f2473
* f2474 = c_727_TN; expected 44280.0
quietly summarize value if role == "c_727_TN"
scalar f2474 = r(sum)
display "c_727_TN = " %20.6f f2474
* f2475 = mwh_home_727_TN; expected 15.150180668473352
scalar f2475 = f2473/f2474
display "mwh_home_727_TN = " %20.6f f2475
* f2476 = s_7294_CA; expected 366411.0
quietly summarize value if role == "s_7294_CA"
scalar f2476 = r(sum)
display "s_7294_CA = " %20.6f f2476
* f2477 = c_7294_CA; expected 78071.0
quietly summarize value if role == "c_7294_CA"
scalar f2477 = r(sum)
display "c_7294_CA = " %20.6f f2477
* f2478 = mwh_home_7294_CA; expected 4.693304812286252
scalar f2478 = f2476/f2477
display "mwh_home_7294_CA = " %20.6f f2478
* f2479 = s_733_VA; expected 6080422.0
quietly summarize value if role == "s_733_VA"
scalar f2479 = r(sum)
display "s_733_VA = " %20.6f f2479
* f2480 = c_733_VA; expected 467581.0
quietly summarize value if role == "c_733_VA"
scalar f2480 = r(sum)
display "c_733_VA = " %20.6f f2480
* f2481 = mwh_home_733_VA; expected 13.003997168405046
scalar f2481 = f2479/f2480
display "mwh_home_733_VA = " %20.6f f2481
* f2482 = s_733_WV; expected 4828303.0
quietly summarize value if role == "s_733_WV"
scalar f2482 = r(sum)
display "s_733_WV = " %20.6f f2482
* f2483 = c_733_WV; expected 347654.0
quietly summarize value if role == "c_733_WV"
scalar f2483 = r(sum)
display "c_733_WV = " %20.6f f2483
* f2484 = mwh_home_733_WV; expected 13.8882423328942
scalar f2484 = f2482/f2483
display "mwh_home_733_WV = " %20.6f f2484
* f2485 = s_7353_AK; expected 278550.0
quietly summarize value if role == "s_7353_AK"
scalar f2485 = r(sum)
display "s_7353_AK = " %20.6f f2485
* f2486 = c_7353_AK; expected 40931.0
quietly summarize value if role == "c_7353_AK"
scalar f2486 = r(sum)
display "c_7353_AK = " %20.6f f2486
* f2487 = mwh_home_7353_AK; expected 6.805355354132565
scalar f2487 = f2485/f2486
display "mwh_home_7353_AK = " %20.6f f2487
* f2488 = s_7450_GA; expected 267958.0
quietly summarize value if role == "s_7450_GA"
scalar f2488 = r(sum)
display "s_7450_GA = " %20.6f f2488
* f2489 = c_7450_GA; expected 19416.0
quietly summarize value if role == "c_7450_GA"
scalar f2489 = r(sum)
display "c_7450_GA = " %20.6f f2489
* f2490 = mwh_home_7450_GA; expected 13.800885867325917
scalar f2490 = f2488/f2489
display "mwh_home_7450_GA = " %20.6f f2490
* f2491 = s_7483_MI; expected 92642.0
quietly summarize value if role == "s_7483_MI"
scalar f2491 = r(sum)
display "s_7483_MI = " %20.6f f2491
* f2492 = c_7483_MI; expected 13290.0
quietly summarize value if role == "c_7483_MI"
scalar f2492 = r(sum)
display "c_7483_MI = " %20.6f f2492
* f2493 = mwh_home_7483_MI; expected 6.970805116629045
scalar f2493 = f2491/f2492
display "mwh_home_7483_MI = " %20.6f f2493
* f2494 = s_750_AL; expected 212765.0
quietly summarize value if role == "s_750_AL"
scalar f2494 = r(sum)
display "s_750_AL = " %20.6f f2494
* f2495 = c_750_AL; expected 14159.0
quietly summarize value if role == "c_750_AL"
scalar f2495 = r(sum)
display "c_750_AL = " %20.6f f2495
* f2496 = mwh_home_750_AL; expected 15.026838053534854
scalar f2496 = f2494/f2495
display "mwh_home_750_AL = " %20.6f f2496
* f2497 = s_7548_WA; expected 503006.0
quietly summarize value if role == "s_7548_WA"
scalar f2497 = r(sum)
display "s_7548_WA = " %20.6f f2497
* f2498 = c_7548_WA; expected 40116.0
quietly summarize value if role == "c_7548_WA"
scalar f2498 = r(sum)
display "c_7548_WA = " %20.6f f2498
* f2499 = mwh_home_7548_WA; expected 12.538787516203012
scalar f2499 = f2497/f2498
display "mwh_home_7548_WA = " %20.6f f2499
* f2500 = s_7558_KY; expected 175023.0
quietly summarize value if role == "s_7558_KY"
scalar f2500 = r(sum)
display "s_7558_KY = " %20.6f f2500
* f2501 = c_7558_KY; expected 14471.0
quietly summarize value if role == "c_7558_KY"
scalar f2501 = r(sum)
display "c_7558_KY = " %20.6f f2501
* f2502 = mwh_home_7558_KY; expected 12.094741206551033
scalar f2502 = f2500/f2501
display "mwh_home_7558_KY = " %20.6f f2502
* f2503 = s_7559_TX; expected 1326414.0
quietly summarize value if role == "s_7559_TX"
scalar f2503 = r(sum)
display "s_7559_TX = " %20.6f f2503
* f2504 = c_7559_TX; expected 97950.0
quietly summarize value if role == "c_7559_TX"
scalar f2504 = r(sum)
display "c_7559_TX = " %20.6f f2504
* f2505 = mwh_home_7559_TX; expected 13.541745788667688
scalar f2505 = f2503/f2504
display "mwh_home_7559_TX = " %20.6f f2505
* f2506 = s_7563_CO; expected 168696.0
quietly summarize value if role == "s_7563_CO"
scalar f2506 = r(sum)
display "s_7563_CO = " %20.6f f2506
* f2507 = c_7563_CO; expected 17657.0
quietly summarize value if role == "c_7563_CO"
scalar f2507 = r(sum)
display "c_7563_CO = " %20.6f f2507
* f2508 = mwh_home_7563_CO; expected 9.554057880727191
scalar f2508 = f2506/f2507
display "mwh_home_7563_CO = " %20.6f f2508
* f2509 = s_7601_VT; expected 1641614.0
quietly summarize value if role == "s_7601_VT"
scalar f2509 = r(sum)
display "s_7601_VT = " %20.6f f2509
* f2510 = c_7601_VT; expected 227727.0
quietly summarize value if role == "c_7601_VT"
scalar f2510 = r(sum)
display "c_7601_VT = " %20.6f f2510
* f2511 = mwh_home_7601_VT; expected 7.208692864702034
scalar f2511 = f2509/f2510
display "mwh_home_7601_VT = " %20.6f f2511
* f2512 = s_7625_TN; expected 488122.0
quietly summarize value if role == "s_7625_TN"
scalar f2512 = r(sum)
display "s_7625_TN = " %20.6f f2512
* f2513 = c_7625_TN; expected 32686.0
quietly summarize value if role == "c_7625_TN"
scalar f2513 = r(sum)
display "c_7625_TN = " %20.6f f2513
* f2514 = mwh_home_7625_TN; expected 14.933671908462339
scalar f2514 = f2512/f2513
display "mwh_home_7625_TN = " %20.6f f2514
* f2515 = s_7627_IN; expected 117176.0
quietly summarize value if role == "s_7627_IN"
scalar f2515 = r(sum)
display "s_7627_IN = " %20.6f f2515
* f2516 = c_7627_IN; expected 12009.0
quietly summarize value if role == "c_7627_IN"
scalar f2516 = r(sum)
display "c_7627_IN = " %20.6f f2516
* f2517 = mwh_home_7627_IN; expected 9.757348655175285
scalar f2517 = f2515/f2516
display "mwh_home_7627_IN = " %20.6f f2517
* f2518 = s_7634_TX; expected 201661.0
quietly summarize value if role == "s_7634_TX"
scalar f2518 = r(sum)
display "s_7634_TX = " %20.6f f2518
* f2519 = c_7634_TX; expected 16117.0
quietly summarize value if role == "c_7634_TX"
scalar f2519 = r(sum)
display "c_7634_TX = " %20.6f f2519
* f2520 = mwh_home_7634_TX; expected 12.512316187876156
scalar f2520 = f2518/f2519
display "mwh_home_7634_TX = " %20.6f f2520
* f2521 = s_7639_NC; expected 827060.0
quietly summarize value if role == "s_7639_NC"
scalar f2521 = r(sum)
display "s_7639_NC = " %20.6f f2521
* f2522 = c_7639_NC; expected 66779.0
quietly summarize value if role == "c_7639_NC"
scalar f2522 = r(sum)
display "c_7639_NC = " %20.6f f2522
* f2523 = mwh_home_7639_NC; expected 12.385031222390273
scalar f2523 = f2521/f2522
display "mwh_home_7639_NC = " %20.6f f2523
* f2524 = s_7646_SC; expected 116438.0
quietly summarize value if role == "s_7646_SC"
scalar f2524 = r(sum)
display "s_7646_SC = " %20.6f f2524
* f2525 = c_7646_SC; expected 11676.0
quietly summarize value if role == "c_7646_SC"
scalar f2525 = r(sum)
display "c_7646_SC = " %20.6f f2525
* f2526 = mwh_home_7646_SC; expected 9.97242206235012
scalar f2526 = f2524/f2525
display "mwh_home_7646_SC = " %20.6f f2526
* f2527 = s_7654_SC; expected 250032.0
quietly summarize value if role == "s_7654_SC"
scalar f2527 = r(sum)
display "s_7654_SC = " %20.6f f2527
* f2528 = c_7654_SC; expected 23192.0
quietly summarize value if role == "c_7654_SC"
scalar f2528 = r(sum)
display "c_7654_SC = " %20.6f f2528
* f2529 = mwh_home_7654_SC; expected 10.780958951362539
scalar f2529 = f2527/f2528
display "mwh_home_7654_SC = " %20.6f f2529
* f2530 = s_7679_GA; expected 164610.0
quietly summarize value if role == "s_7679_GA"
scalar f2530 = r(sum)
display "s_7679_GA = " %20.6f f2530
* f2531 = c_7679_GA; expected 13584.0
quietly summarize value if role == "c_7679_GA"
scalar f2531 = r(sum)
display "c_7679_GA = " %20.6f f2531
* f2532 = mwh_home_7679_GA; expected 12.117932862190813
scalar f2532 = f2530/f2531
display "mwh_home_7679_GA = " %20.6f f2532
* f2533 = s_7716_CT; expected 111899.0
quietly summarize value if role == "s_7716_CT"
scalar f2533 = r(sum)
display "s_7716_CT = " %20.6f f2533
* f2534 = c_7716_CT; expected 12596.0
quietly summarize value if role == "c_7716_CT"
scalar f2534 = r(sum)
display "c_7716_CT = " %20.6f f2534
* f2535 = mwh_home_7716_CT; expected 8.88369323594792
scalar f2535 = f2533/f2534
display "mwh_home_7716_CT = " %20.6f f2535
* f2536 = s_7752_TX; expected 1401441.0
quietly summarize value if role == "s_7752_TX"
scalar f2536 = r(sum)
display "s_7752_TX = " %20.6f f2536
* f2537 = c_7752_TX; expected 95358.0
quietly summarize value if role == "c_7752_TX"
scalar f2537 = r(sum)
display "c_7752_TX = " %20.6f f2537
* f2538 = mwh_home_7752_TX; expected 14.69662744604543
scalar f2538 = f2536/f2537
display "mwh_home_7752_TX = " %20.6f f2538
* f2539 = s_7785_FL; expected 311318.0
quietly summarize value if role == "s_7785_FL"
scalar f2539 = r(sum)
display "s_7785_FL = " %20.6f f2539
* f2540 = c_7785_FL; expected 21703.0
quietly summarize value if role == "c_7785_FL"
scalar f2540 = r(sum)
display "c_7785_FL = " %20.6f f2540
* f2541 = mwh_home_7785_FL; expected 14.344468506658066
scalar f2541 = f2539/f2540
display "mwh_home_7785_FL = " %20.6f f2541
* f2542 = s_7887_GA; expected 459601.0
quietly summarize value if role == "s_7887_GA"
scalar f2542 = r(sum)
display "s_7887_GA = " %20.6f f2542
* f2543 = c_7887_GA; expected 35519.0
quietly summarize value if role == "c_7887_GA"
scalar f2543 = r(sum)
display "c_7887_GA = " %20.6f f2543
* f2544 = mwh_home_7887_GA; expected 12.939581632365776
scalar f2544 = f2542/f2543
display "mwh_home_7887_GA = " %20.6f f2544
* f2545 = s_7891_OH; expected 179569.0
quietly summarize value if role == "s_7891_OH"
scalar f2545 = r(sum)
display "s_7891_OH = " %20.6f f2545
* f2546 = c_7891_OH; expected 15349.0
quietly summarize value if role == "c_7891_OH"
scalar f2546 = r(sum)
display "c_7891_OH = " %20.6f f2546
* f2547 = mwh_home_7891_OH; expected 11.699068343214542
scalar f2547 = f2545/f2546
display "mwh_home_7891_OH = " %20.6f f2547
* f2548 = s_7908_MD; expected 169160.0
quietly summarize value if role == "s_7908_MD"
scalar f2548 = r(sum)
display "s_7908_MD = " %20.6f f2548
* f2549 = c_7908_MD; expected 14878.0
quietly summarize value if role == "c_7908_MD"
scalar f2549 = r(sum)
display "c_7908_MD = " %20.6f f2549
* f2550 = mwh_home_7908_MD; expected 11.369807769861541
scalar f2550 = f2548/f2549
display "mwh_home_7908_MD = " %20.6f f2550
* f2551 = s_7977_OH; expected 259270.0
quietly summarize value if role == "s_7977_OH"
scalar f2551 = r(sum)
display "s_7977_OH = " %20.6f f2551
* f2552 = c_7977_OH; expected 27209.0
quietly summarize value if role == "c_7977_OH"
scalar f2552 = r(sum)
display "c_7977_OH = " %20.6f f2552
* f2553 = mwh_home_7977_OH; expected 9.528832371641736
scalar f2553 = f2551/f2552
display "mwh_home_7977_OH = " %20.6f f2553
* f2554 = s_7979_TX; expected 240311.0
quietly summarize value if role == "s_7979_TX"
scalar f2554 = r(sum)
display "s_7979_TX = " %20.6f f2554
* f2555 = c_7979_TX; expected 19876.0
quietly summarize value if role == "c_7979_TX"
scalar f2555 = r(sum)
display "c_7979_TX = " %20.6f f2555
* f2556 = mwh_home_7979_TX; expected 12.090511169249346
scalar f2556 = f2554/f2555
display "mwh_home_7979_TX = " %20.6f f2556
* f2557 = s_8000_IN; expected 283086.0
quietly summarize value if role == "s_8000_IN"
scalar f2557 = r(sum)
display "s_8000_IN = " %20.6f f2557
* f2558 = c_8000_IN; expected 18751.0
quietly summarize value if role == "c_8000_IN"
scalar f2558 = r(sum)
display "c_8000_IN = " %20.6f f2558
* f2559 = mwh_home_8000_IN; expected 15.097114820542904
scalar f2559 = f2557/f2558
display "mwh_home_8000_IN = " %20.6f f2559
* f2560 = s_8034_OH; expected 152746.0
quietly summarize value if role == "s_8034_OH"
scalar f2560 = r(sum)
display "s_8034_OH = " %20.6f f2560
* f2561 = c_8034_OH; expected 11292.0
quietly summarize value if role == "c_8034_OH"
scalar f2561 = r(sum)
display "c_8034_OH = " %20.6f f2561
* f2562 = mwh_home_8034_OH; expected 13.526921714488132
scalar f2562 = f2560/f2561
display "mwh_home_8034_OH = " %20.6f f2562
* f2563 = s_803_AZ; expected 14921985.0
quietly summarize value if role == "s_803_AZ"
scalar f2563 = r(sum)
display "s_803_AZ = " %20.6f f2563
* f2564 = c_803_AZ; expected 1287097.0
quietly summarize value if role == "c_803_AZ"
scalar f2564 = r(sum)
display "c_803_AZ = " %20.6f f2564
* f2565 = mwh_home_803_AZ; expected 11.593520146500225
scalar f2565 = f2563/f2564
display "mwh_home_803_AZ = " %20.6f f2565
* f2566 = s_814_AR; expected 7970238.0
quietly summarize value if role == "s_814_AR"
scalar f2566 = r(sum)
display "s_814_AR = " %20.6f f2566
* f2567 = c_814_AR; expected 612254.0
quietly summarize value if role == "c_814_AR"
scalar f2567 = r(sum)
display "c_814_AR = " %20.6f f2567
* f2568 = mwh_home_814_AR; expected 13.017861867786898
scalar f2568 = f2566/f2567
display "mwh_home_814_AR = " %20.6f f2568
* f2569 = s_8179_IN; expected 375609.0
quietly summarize value if role == "s_8179_IN"
scalar f2569 = r(sum)
display "s_8179_IN = " %20.6f f2569
* f2570 = c_8179_IN; expected 23482.0
quietly summarize value if role == "c_8179_IN"
scalar f2570 = r(sum)
display "c_8179_IN = " %20.6f f2570
* f2571 = mwh_home_8179_IN; expected 15.99561366152798
scalar f2571 = f2569/f2570
display "mwh_home_8179_IN = " %20.6f f2571
* f2572 = s_817_AR; expected 727835.0
quietly summarize value if role == "s_817_AR"
scalar f2572 = r(sum)
display "s_817_AR = " %20.6f f2572
* f2573 = c_817_AR; expected 55000.0
quietly summarize value if role == "c_817_AR"
scalar f2573 = r(sum)
display "c_817_AR = " %20.6f f2573
* f2574 = mwh_home_817_AR; expected 13.233363636363636
scalar f2574 = f2572/f2573
display "mwh_home_817_AR = " %20.6f f2574
* f2575 = s_8198_VA; expected 211855.0
quietly summarize value if role == "s_8198_VA"
scalar f2575 = r(sum)
display "s_8198_VA = " %20.6f f2575
* f2576 = c_8198_VA; expected 18133.0
quietly summarize value if role == "c_8198_VA"
scalar f2576 = r(sum)
display "c_8198_VA = " %20.6f f2576
* f2577 = mwh_home_8198_VA; expected 11.683394915347709
scalar f2577 = f2575/f2576
display "mwh_home_8198_VA = " %20.6f f2577
* f2578 = s_8210_GA; expected 424446.0
quietly summarize value if role == "s_8210_GA"
scalar f2578 = r(sum)
display "s_8210_GA = " %20.6f f2578
* f2579 = c_8210_GA; expected 30698.0
quietly summarize value if role == "c_8210_GA"
scalar f2579 = r(sum)
display "c_8210_GA = " %20.6f f2579
* f2580 = mwh_home_8210_GA; expected 13.826503355267445
scalar f2580 = f2578/f2579
display "mwh_home_8210_GA = " %20.6f f2580
* f2581 = s_8245_NE; expected 113774.0
quietly summarize value if role == "s_8245_NE"
scalar f2581 = r(sum)
display "s_8245_NE = " %20.6f f2581
* f2582 = c_8245_NE; expected 11655.0
quietly summarize value if role == "c_8245_NE"
scalar f2582 = r(sum)
display "c_8245_NE = " %20.6f f2582
* f2583 = mwh_home_8245_NE; expected 9.761818961818962
scalar f2583 = f2581/f2582
display "mwh_home_8245_NE = " %20.6f f2583
* f2584 = s_8287_HI; expected 428256.0
quietly summarize value if role == "s_8287_HI"
scalar f2584 = r(sum)
display "s_8287_HI = " %20.6f f2584
* f2585 = c_8287_HI; expected 79318.0
quietly summarize value if role == "c_8287_HI"
scalar f2585 = r(sum)
display "c_8287_HI = " %20.6f f2585
* f2586 = mwh_home_8287_HI; expected 5.399228422300109
scalar f2586 = f2584/f2585
display "mwh_home_8287_HI = " %20.6f f2586
* f2587 = s_8333_NC; expected 299189.0
quietly summarize value if role == "s_8333_NC"
scalar f2587 = r(sum)
display "s_8333_NC = " %20.6f f2587
* f2588 = c_8333_NC; expected 30307.0
quietly summarize value if role == "c_8333_NC"
scalar f2588 = r(sum)
display "c_8333_NC = " %20.6f f2588
* f2589 = mwh_home_8333_NC; expected 9.871943775365427
scalar f2589 = f2587/f2588
display "mwh_home_8333_NC = " %20.6f f2589
* f2590 = s_8366_UT; expected 136740.0
quietly summarize value if role == "s_8366_UT"
scalar f2590 = r(sum)
display "s_8366_UT = " %20.6f f2590
* f2591 = c_8366_UT; expected 13903.0
quietly summarize value if role == "c_8366_UT"
scalar f2591 = r(sum)
display "c_8366_UT = " %20.6f f2591
* f2592 = mwh_home_8366_UT; expected 9.835287348054377
scalar f2592 = f2590/f2591
display "mwh_home_8366_UT = " %20.6f f2592
* f2593 = s_8447_IN; expected 560231.0
quietly summarize value if role == "s_8447_IN"
scalar f2593 = r(sum)
display "s_8447_IN = " %20.6f f2593
* f2594 = c_8447_IN; expected 38554.0
quietly summarize value if role == "c_8447_IN"
scalar f2594 = r(sum)
display "c_8447_IN = " %20.6f f2594
* f2595 = mwh_home_8447_IN; expected 14.53107329978731
scalar f2595 = f2593/f2594
display "mwh_home_8447_IN = " %20.6f f2595
* f2596 = s_8449_KY; expected 122512.0
quietly summarize value if role == "s_8449_KY"
scalar f2596 = r(sum)
display "s_8449_KY = " %20.6f f2596
* f2597 = c_8449_KY; expected 10505.0
quietly summarize value if role == "c_8449_KY"
scalar f2597 = r(sum)
display "c_8449_KY = " %20.6f f2597
* f2598 = mwh_home_8449_KY; expected 11.662256068538792
scalar f2598 = f2596/f2597
display "mwh_home_8449_KY = " %20.6f f2598
* f2599 = s_84_VA; expected 393431.0
quietly summarize value if role == "s_84_VA"
scalar f2599 = r(sum)
display "s_84_VA = " %20.6f f2599
* f2600 = c_84_VA; expected 33035.0
quietly summarize value if role == "c_84_VA"
scalar f2600 = r(sum)
display "c_84_VA = " %20.6f f2600
* f2601 = mwh_home_84_VA; expected 11.909520205842288
scalar f2601 = f2599/f2600
display "mwh_home_84_VA = " %20.6f f2601
* f2602 = s_8566_WY; expected 146298.0
quietly summarize value if role == "s_8566_WY"
scalar f2602 = r(sum)
display "s_8566_WY = " %20.6f f2602
* f2603 = c_8566_WY; expected 12868.0
quietly summarize value if role == "c_8566_WY"
scalar f2603 = r(sum)
display "c_8566_WY = " %20.6f f2603
* f2604 = mwh_home_8566_WY; expected 11.369132732359342
scalar f2604 = f2602/f2603
display "mwh_home_8566_WY = " %20.6f f2604
* f2605 = s_8571_NC; expected 430971.0
quietly summarize value if role == "s_8571_NC"
scalar f2605 = r(sum)
display "s_8571_NC = " %20.6f f2605
* f2606 = c_8571_NC; expected 38553.0
quietly summarize value if role == "c_8571_NC"
scalar f2606 = r(sum)
display "c_8571_NC = " %20.6f f2606
* f2607 = mwh_home_8571_NC; expected 11.178663139055326
scalar f2607 = f2605/f2606
display "mwh_home_8571_NC = " %20.6f f2607
* f2608 = s_8620_TX; expected 490935.0
quietly summarize value if role == "s_8620_TX"
scalar f2608 = r(sum)
display "s_8620_TX = " %20.6f f2608
* f2609 = c_8620_TX; expected 27850.0
quietly summarize value if role == "c_8620_TX"
scalar f2609 = r(sum)
display "c_8620_TX = " %20.6f f2609
* f2610 = mwh_home_8620_TX; expected 17.627827648114902
scalar f2610 = f2608/f2609
display "mwh_home_8620_TX = " %20.6f f2610
* f2611 = s_8699_WA; expected 729511.0
quietly summarize value if role == "s_8699_WA"
scalar f2611 = r(sum)
display "s_8699_WA = " %20.6f f2611
* f2612 = c_8699_WA; expected 42351.0
quietly summarize value if role == "c_8699_WA"
scalar f2612 = r(sum)
display "c_8699_WA = " %20.6f f2612
* f2613 = mwh_home_8699_WA; expected 17.225354773204884
scalar f2613 = f2611/f2612
display "mwh_home_8699_WA = " %20.6f f2613
* f2614 = s_8723_MI; expected 198712.0
quietly summarize value if role == "s_8723_MI"
scalar f2614 = r(sum)
display "s_8723_MI = " %20.6f f2614
* f2615 = c_8723_MI; expected 27007.0
quietly summarize value if role == "c_8723_MI"
scalar f2615 = r(sum)
display "c_8723_MI = " %20.6f f2615
* f2616 = mwh_home_8723_MI; expected 7.357796126930055
scalar f2616 = f2614/f2615
display "mwh_home_8723_MI = " %20.6f f2616
* f2617 = s_8761_OH; expected 184851.0
quietly summarize value if role == "s_8761_OH"
scalar f2617 = r(sum)
display "s_8761_OH = " %20.6f f2617
* f2618 = c_8761_OH; expected 14793.0
quietly summarize value if role == "c_8761_OH"
scalar f2618 = r(sum)
display "c_8761_OH = " %20.6f f2618
* f2619 = mwh_home_8761_OH; expected 12.495842628270127
scalar f2619 = f2617/f2618
display "mwh_home_8761_OH = " %20.6f f2619
* f2620 = s_8764_TN; expected 369578.0
quietly summarize value if role == "s_8764_TN"
scalar f2620 = r(sum)
display "s_8764_TN = " %20.6f f2620
* f2621 = c_8764_TN; expected 25947.0
quietly summarize value if role == "c_8764_TN"
scalar f2621 = r(sum)
display "c_8764_TN = " %20.6f f2621
* f2622 = mwh_home_8764_TN; expected 14.243573438162407
scalar f2622 = f2620/f2621
display "mwh_home_8764_TN = " %20.6f f2622
* f2623 = s_8773_CO; expected 680330.0
quietly summarize value if role == "s_8773_CO"
scalar f2623 = r(sum)
display "s_8773_CO = " %20.6f f2623
* f2624 = c_8773_CO; expected 50431.0
quietly summarize value if role == "c_8773_CO"
scalar f2624 = r(sum)
display "c_8773_CO = " %20.6f f2624
* f2625 = mwh_home_8773_CO; expected 13.490313497650256
scalar f2625 = f2623/f2624
display "mwh_home_8773_CO = " %20.6f f2625
* f2626 = s_8774_MA; expected 112532.0
quietly summarize value if role == "s_8774_MA"
scalar f2626 = r(sum)
display "s_8774_MA = " %20.6f f2626
* f2627 = c_8774_MA; expected 15155.0
quietly summarize value if role == "c_8774_MA"
scalar f2627 = r(sum)
display "c_8774_MA = " %20.6f f2627
* f2628 = mwh_home_8774_MA; expected 7.42540415704388
scalar f2628 = f2626/f2627
display "mwh_home_8774_MA = " %20.6f f2628
* f2629 = s_8786_SC; expected 1177360.0
quietly summarize value if role == "s_8786_SC"
scalar f2629 = r(sum)
display "s_8786_SC = " %20.6f f2629
* f2630 = c_8786_SC; expected 91545.0
quietly summarize value if role == "c_8786_SC"
scalar f2630 = r(sum)
display "c_8786_SC = " %20.6f f2630
* f2631 = mwh_home_8786_SC; expected 12.860997323720575
scalar f2631 = f2629/f2630
display "mwh_home_8786_SC = " %20.6f f2631
* f2632 = s_8795_FL; expected 408747.0
quietly summarize value if role == "s_8795_FL"
scalar f2632 = r(sum)
display "s_8795_FL = " %20.6f f2632
* f2633 = c_8795_FL; expected 24277.0
quietly summarize value if role == "c_8795_FL"
scalar f2633 = r(sum)
display "c_8795_FL = " %20.6f f2633
* f2634 = mwh_home_8795_FL; expected 16.836800263624006
scalar f2634 = f2632/f2633
display "mwh_home_8795_FL = " %20.6f f2634
* f2635 = s_8884_LA; expected 174885.0
quietly summarize value if role == "s_8884_LA"
scalar f2635 = r(sum)
display "s_8884_LA = " %20.6f f2635
* f2636 = c_8884_LA; expected 11403.0
quietly summarize value if role == "c_8884_LA"
scalar f2636 = r(sum)
display "c_8884_LA = " %20.6f f2636
* f2637 = mwh_home_8884_LA; expected 15.336753485924756
scalar f2637 = f2635/f2636
display "mwh_home_8884_LA = " %20.6f f2637
* f2638 = s_8898_TX; expected 227991.0
quietly summarize value if role == "s_8898_TX"
scalar f2638 = r(sum)
display "s_8898_TX = " %20.6f f2638
* f2639 = c_8898_TX; expected 21761.0
quietly summarize value if role == "c_8898_TX"
scalar f2639 = r(sum)
display "c_8898_TX = " %20.6f f2639
* f2640 = mwh_home_8898_TX; expected 10.477046091631818
scalar f2640 = f2638/f2639
display "mwh_home_8898_TX = " %20.6f f2640
* f2641 = s_8934_MO; expected 317807.0
quietly summarize value if role == "s_8934_MO"
scalar f2641 = r(sum)
display "s_8934_MO = " %20.6f f2641
* f2642 = c_8934_MO; expected 23203.0
quietly summarize value if role == "c_8934_MO"
scalar f2642 = r(sum)
display "c_8934_MO = " %20.6f f2642
* f2643 = mwh_home_8934_MO; expected 13.69680644744214
scalar f2643 = f2641/f2642
display "mwh_home_8934_MO = " %20.6f f2643
* f2644 = s_8973_MA; expected 108327.0
quietly summarize value if role == "s_8973_MA"
scalar f2644 = r(sum)
display "s_8973_MA = " %20.6f f2644
* f2645 = c_8973_MA; expected 11582.0
quietly summarize value if role == "c_8973_MA"
scalar f2645 = r(sum)
display "c_8973_MA = " %20.6f f2645
* f2646 = mwh_home_8973_MA; expected 9.353047832844068
scalar f2646 = f2644/f2645
display "mwh_home_8973_MA = " %20.6f f2646
* f2647 = s_9094_AL; expected 2781067.0
quietly summarize value if role == "s_9094_AL"
scalar f2647 = r(sum)
display "s_9094_AL = " %20.6f f2647
* f2648 = c_9094_AL; expected 201803.0
quietly summarize value if role == "c_9094_AL"
scalar f2648 = r(sum)
display "c_9094_AL = " %20.6f f2648
* f2649 = mwh_home_9094_AL; expected 13.781098397942548
scalar f2649 = f2647/f2648
display "mwh_home_9094_AL = " %20.6f f2649
* f2650 = s_9096_LA; expected 878743.0
quietly summarize value if role == "s_9096_LA"
scalar f2650 = r(sum)
display "s_9096_LA = " %20.6f f2650
* f2651 = c_9096_LA; expected 60634.0
quietly summarize value if role == "c_9096_LA"
scalar f2651 = r(sum)
display "c_9096_LA = " %20.6f f2651
* f2652 = mwh_home_9096_LA; expected 14.492578421347758
scalar f2652 = f2650/f2651
display "mwh_home_9096_LA = " %20.6f f2652
* f2653 = s_9187_ID; expected 326506.0
quietly summarize value if role == "s_9187_ID"
scalar f2653 = r(sum)
display "s_9187_ID = " %20.6f f2653
* f2654 = c_9187_ID; expected 29403.0
quietly summarize value if role == "c_9187_ID"
scalar f2654 = r(sum)
display "c_9187_ID = " %20.6f f2654
* f2655 = mwh_home_9187_ID; expected 11.104513144917185
scalar f2655 = f2653/f2654
display "mwh_home_9187_ID = " %20.6f f2655
* f2656 = s_9191_ID; expected 5826205.0
quietly summarize value if role == "s_9191_ID"
scalar f2656 = r(sum)
display "s_9191_ID = " %20.6f f2656
* f2657 = c_9191_ID; expected 540032.0
quietly summarize value if role == "c_9191_ID"
scalar f2657 = r(sum)
display "c_9191_ID = " %20.6f f2657
* f2658 = mwh_home_9191_ID; expected 10.788629192344157
scalar f2658 = f2656/f2657
display "mwh_home_9191_ID = " %20.6f f2658
* f2659 = s_9191_OR; expected 184087.0
quietly summarize value if role == "s_9191_OR"
scalar f2659 = r(sum)
display "s_9191_OR = " %20.6f f2659
* f2660 = c_9191_OR; expected 14179.0
quietly summarize value if role == "c_9191_OR"
scalar f2660 = r(sum)
display "c_9191_OR = " %20.6f f2660
* f2661 = mwh_home_9191_OR; expected 12.983073559489386
scalar f2661 = f2659/f2660
display "mwh_home_9191_OR = " %20.6f f2661
* f2662 = s_9216_CA; expected 1856744.0
quietly summarize value if role == "s_9216_CA"
scalar f2662 = r(sum)
display "s_9216_CA = " %20.6f f2662
* f2663 = c_9216_CA; expected 142916.0
quietly summarize value if role == "c_9216_CA"
scalar f2663 = r(sum)
display "c_9216_CA = " %20.6f f2663
* f2664 = mwh_home_9216_CA; expected 12.991855355593495
scalar f2664 = f2662/f2663
display "mwh_home_9216_CA = " %20.6f f2664
* f2665 = s_9231_MO; expected 527332.0
quietly summarize value if role == "s_9231_MO"
scalar f2665 = r(sum)
display "s_9231_MO = " %20.6f f2665
* f2666 = c_9231_MO; expected 54199.0
quietly summarize value if role == "c_9231_MO"
scalar f2666 = r(sum)
display "c_9231_MO = " %20.6f f2666
* f2667 = mwh_home_9231_MO; expected 9.729552205760253
scalar f2667 = f2665/f2666
display "mwh_home_9231_MO = " %20.6f f2667
* f2668 = s_9246_OK; expected 232499.0
quietly summarize value if role == "s_9246_OK"
scalar f2668 = r(sum)
display "s_9246_OK = " %20.6f f2668
* f2669 = c_9246_OK; expected 14832.0
quietly summarize value if role == "c_9246_OK"
scalar f2669 = r(sum)
display "c_9246_OK = " %20.6f f2669
* f2670 = mwh_home_9246_OK; expected 15.675498921251348
scalar f2670 = f2668/f2669
display "mwh_home_9246_OK = " %20.6f f2670
* f2671 = s_9273_IN; expected 5304187.0
quietly summarize value if role == "s_9273_IN"
scalar f2671 = r(sum)
display "s_9273_IN = " %20.6f f2671
* f2672 = c_9273_IN; expected 469634.0
quietly summarize value if role == "c_9273_IN"
scalar f2672 = r(sum)
display "c_9273_IN = " %20.6f f2672
* f2673 = mwh_home_9273_IN; expected 11.294299390589268
scalar f2673 = f2671/f2672
display "mwh_home_9273_IN = " %20.6f f2673
* f2674 = s_9292_KY; expected 374468.0
quietly summarize value if role == "s_9292_KY"
scalar f2674 = r(sum)
display "s_9292_KY = " %20.6f f2674
* f2675 = c_9292_KY; expected 26993.0
quietly summarize value if role == "c_9292_KY"
scalar f2675 = r(sum)
display "c_9292_KY = " %20.6f f2675
* f2676 = mwh_home_9292_KY; expected 13.872781832326899
scalar f2676 = f2674/f2675
display "mwh_home_9292_KY = " %20.6f f2676
* f2677 = s_9324_IN; expected 4348366.0
quietly summarize value if role == "s_9324_IN"
scalar f2677 = r(sum)
display "s_9324_IN = " %20.6f f2677
* f2678 = c_9324_IN; expected 425007.0
quietly summarize value if role == "c_9324_IN"
scalar f2678 = r(sum)
display "c_9324_IN = " %20.6f f2678
* f2679 = mwh_home_9324_IN; expected 10.23128089654994
scalar f2679 = f2677/f2678
display "mwh_home_9324_IN = " %20.6f f2679
* f2680 = s_9324_MI; expected 1124815.0
quietly summarize value if role == "s_9324_MI"
scalar f2680 = r(sum)
display "s_9324_MI = " %20.6f f2680
* f2681 = c_9324_MI; expected 112973.0
quietly summarize value if role == "c_9324_MI"
scalar f2681 = r(sum)
display "c_9324_MI = " %20.6f f2681
* f2682 = mwh_home_9324_MI; expected 9.956494029546883
scalar f2682 = f2680/f2681
display "mwh_home_9324_MI = " %20.6f f2682
* f2683 = s_9331_MO; expected 453279.0
quietly summarize value if role == "s_9331_MO"
scalar f2683 = r(sum)
display "s_9331_MO = " %20.6f f2683
* f2684 = c_9331_MO; expected 30009.0
quietly summarize value if role == "c_9331_MO"
scalar f2684 = r(sum)
display "c_9331_MO = " %20.6f f2684
* f2685 = mwh_home_9331_MO; expected 15.10476856942917
scalar f2685 = f2683/f2684
display "mwh_home_9331_MO = " %20.6f f2685
* f2686 = s_9336_CO; expected 1706292.0
quietly summarize value if role == "s_9336_CO"
scalar f2686 = r(sum)
display "s_9336_CO = " %20.6f f2686
* f2687 = c_9336_CO; expected 168587.0
quietly summarize value if role == "c_9336_CO"
scalar f2687 = r(sum)
display "c_9336_CO = " %20.6f f2687
* f2688 = mwh_home_9336_CO; expected 10.121136267921013
scalar f2688 = f2686/f2687
display "mwh_home_9336_CO = " %20.6f f2688
* f2689 = s_9417_IA; expected 3721680.0
quietly summarize value if role == "s_9417_IA"
scalar f2689 = r(sum)
display "s_9417_IA = " %20.6f f2689
* f2690 = c_9417_IA; expected 419451.0
quietly summarize value if role == "c_9417_IA"
scalar f2690 = r(sum)
display "c_9417_IA = " %20.6f f2690
* f2691 = mwh_home_9417_IA; expected 8.872740796898803
scalar f2691 = f2689/f2690
display "mwh_home_9417_IA = " %20.6f f2691
* f2692 = s_944_AL; expected 822074.0
quietly summarize value if role == "s_944_AL"
scalar f2692 = r(sum)
display "s_944_AL = " %20.6f f2692
* f2693 = c_944_AL; expected 52200.0
quietly summarize value if role == "c_944_AL"
scalar f2693 = r(sum)
display "c_944_AL = " %20.6f f2693
* f2694 = mwh_home_944_AL; expected 15.748544061302683
scalar f2694 = f2692/f2693
display "mwh_home_944_AL = " %20.6f f2694
* f2695 = s_9475_MN; expected 132640.0
quietly summarize value if role == "s_9475_MN"
scalar f2695 = r(sum)
display "s_9475_MN = " %20.6f f2695
* f2696 = c_9475_MN; expected 11412.0
quietly summarize value if role == "c_9475_MN"
scalar f2696 = r(sum)
display "c_9475_MN = " %20.6f f2696
* f2697 = mwh_home_9475_MN; expected 11.62285313704872
scalar f2697 = f2695/f2696
display "mwh_home_9475_MN = " %20.6f f2697
* f2698 = s_947_TN; expected 165283.0
quietly summarize value if role == "s_947_TN"
scalar f2698 = r(sum)
display "s_947_TN = " %20.6f f2698
* f2699 = c_947_TN; expected 11761.0
quietly summarize value if role == "c_947_TN"
scalar f2699 = r(sum)
display "c_947_TN = " %20.6f f2699
* f2700 = mwh_home_947_TN; expected 14.053481846781736
scalar f2700 = f2698/f2699
display "mwh_home_947_TN = " %20.6f f2700
* f2701 = s_9575_KY; expected 704810.0
quietly summarize value if role == "s_9575_KY"
scalar f2701 = r(sum)
display "s_9575_KY = " %20.6f f2701
* f2702 = c_9575_KY; expected 49590.0
quietly summarize value if role == "c_9575_KY"
scalar f2702 = r(sum)
display "c_9575_KY = " %20.6f f2702
* f2703 = mwh_home_9575_KY; expected 14.212744504940511
scalar f2703 = f2701/f2702
display "mwh_home_9575_KY = " %20.6f f2703
* f2704 = s_9576_IN; expected 392746.0
quietly summarize value if role == "s_9576_IN"
scalar f2704 = r(sum)
display "s_9576_IN = " %20.6f f2704
* f2705 = c_9576_IN; expected 24354.0
quietly summarize value if role == "c_9576_IN"
scalar f2705 = r(sum)
display "c_9576_IN = " %20.6f f2705
* f2706 = mwh_home_9576_IN; expected 16.126550053379322
scalar f2706 = f2704/f2705
display "mwh_home_9576_IN = " %20.6f f2706
* f2707 = s_9590_TX; expected 177715.0
quietly summarize value if role == "s_9590_TX"
scalar f2707 = r(sum)
display "s_9590_TX = " %20.6f f2707
* f2708 = c_9590_TX; expected 15670.0
quietly summarize value if role == "c_9590_TX"
scalar f2708 = r(sum)
display "c_9590_TX = " %20.6f f2708
* f2709 = mwh_home_9590_TX; expected 11.341097638800255
scalar f2709 = f2707/f2708
display "mwh_home_9590_TX = " %20.6f f2709
* f2710 = s_9601_GA; expected 3573331.0
quietly summarize value if role == "s_9601_GA"
scalar f2710 = r(sum)
display "s_9601_GA = " %20.6f f2710
* f2711 = c_9601_GA; expected 245849.0
quietly summarize value if role == "c_9601_GA"
scalar f2711 = r(sum)
display "c_9601_GA = " %20.6f f2711
* f2712 = mwh_home_9601_GA; expected 14.53465745233863
scalar f2712 = f2710/f2711
display "mwh_home_9601_GA = " %20.6f f2712
* f2713 = s_9605_KY; expected 349497.0
quietly summarize value if role == "s_9605_KY"
scalar f2713 = r(sum)
display "s_9605_KY = " %20.6f f2713
* f2714 = c_9605_KY; expected 23989.0
quietly summarize value if role == "c_9605_KY"
scalar f2714 = r(sum)
display "c_9605_KY = " %20.6f f2714
* f2715 = mwh_home_9605_KY; expected 14.569052482387761
scalar f2715 = f2713/f2714
display "mwh_home_9605_KY = " %20.6f f2715
* f2716 = s_9612_TN; expected 421671.0
quietly summarize value if role == "s_9612_TN"
scalar f2716 = r(sum)
display "s_9612_TN = " %20.6f f2716
* f2717 = c_9612_TN; expected 32264.0
quietly summarize value if role == "c_9612_TN"
scalar f2717 = r(sum)
display "c_9612_TN = " %20.6f f2717
* f2718 = mwh_home_9612_TN; expected 13.069396231093478
scalar f2718 = f2716/f2717
display "mwh_home_9612_TN = " %20.6f f2718
* f2719 = s_9616_FL; expected 441771.0
quietly summarize value if role == "s_9616_FL"
scalar f2719 = r(sum)
display "s_9616_FL = " %20.6f f2719
* f2720 = c_9616_FL; expected 30738.0
quietly summarize value if role == "c_9616_FL"
scalar f2720 = r(sum)
display "c_9616_FL = " %20.6f f2720
* f2721 = mwh_home_9616_FL; expected 14.372145227405817
scalar f2721 = f2719/f2720
display "mwh_home_9616_FL = " %20.6f f2721
* f2722 = s_9617_FL; expected 6081248.0
quietly summarize value if role == "s_9617_FL"
scalar f2722 = r(sum)
display "s_9617_FL = " %20.6f f2722
* f2723 = c_9617_FL; expected 479288.0
quietly summarize value if role == "c_9617_FL"
scalar f2723 = r(sum)
display "c_9617_FL = " %20.6f f2723
* f2724 = mwh_home_9617_FL; expected 12.688087329538815
scalar f2724 = f2722/f2723
display "mwh_home_9617_FL = " %20.6f f2724
* f2725 = s_963_NJ; expected 3610381.0
quietly summarize value if role == "s_963_NJ"
scalar f2725 = r(sum)
display "s_963_NJ = " %20.6f f2725
* f2726 = c_963_NJ; expected 473195.0
quietly summarize value if role == "c_963_NJ"
scalar f2726 = r(sum)
display "c_963_NJ = " %20.6f f2726
* f2727 = mwh_home_963_NJ; expected 7.629795327507687
scalar f2727 = f2725/f2726
display "mwh_home_963_NJ = " %20.6f f2727
* f2728 = s_9645_NY; expected 163077.0
quietly summarize value if role == "s_9645_NY"
scalar f2728 = r(sum)
display "s_9645_NY = " %20.6f f2728
* f2729 = c_9645_NY; expected 15518.0
quietly summarize value if role == "c_9645_NY"
scalar f2729 = r(sum)
display "c_9645_NY = " %20.6f f2729
* f2730 = mwh_home_9645_NY; expected 10.508892898569403
scalar f2730 = f2728/f2729
display "mwh_home_9645_NY = " %20.6f f2730
* f2731 = s_9668_TX; expected 283328.0
quietly summarize value if role == "s_9668_TX"
scalar f2731 = r(sum)
display "s_9668_TX = " %20.6f f2731
* f2732 = c_9668_TX; expected 21316.0
quietly summarize value if role == "c_9668_TX"
scalar f2732 = r(sum)
display "c_9668_TX = " %20.6f f2732
* f2733 = mwh_home_9668_TX; expected 13.29179958716457
scalar f2733 = f2731/f2732
display "mwh_home_9668_TX = " %20.6f f2733
* f2734 = s_9689_GA; expected 465807.0
quietly summarize value if role == "s_9689_GA"
scalar f2734 = r(sum)
display "s_9689_GA = " %20.6f f2734
* f2735 = c_9689_GA; expected 34651.0
quietly summarize value if role == "c_9689_GA"
scalar f2735 = r(sum)
display "c_9689_GA = " %20.6f f2735
* f2736 = mwh_home_9689_GA; expected 13.442815503160082
scalar f2736 = f2734/f2735
display "mwh_home_9689_GA = " %20.6f f2736
* f2737 = s_9699_NM; expected 192778.0
quietly summarize value if role == "s_9699_NM"
scalar f2737 = r(sum)
display "s_9699_NM = " %20.6f f2737
* f2738 = c_9699_NM; expected 28185.0
quietly summarize value if role == "c_9699_NM"
scalar f2738 = r(sum)
display "c_9699_NM = " %20.6f f2738
* f2739 = mwh_home_9699_NM; expected 6.839737448997694
scalar f2739 = f2737/f2738
display "mwh_home_9699_NM = " %20.6f f2739
* f2740 = s_9726_NJ; expected 9034595.0
quietly summarize value if role == "s_9726_NJ"
scalar f2740 = r(sum)
display "s_9726_NJ = " %20.6f f2740
* f2741 = c_9726_NJ; expected 955852.0
quietly summarize value if role == "c_9726_NJ"
scalar f2741 = r(sum)
display "c_9726_NJ = " %20.6f f2741
* f2742 = mwh_home_9726_NJ; expected 9.451876441122684
scalar f2742 = f2740/f2741
display "mwh_home_9726_NJ = " %20.6f f2742
* f2743 = s_9739_AL; expected 605305.0
quietly summarize value if role == "s_9739_AL"
scalar f2743 = r(sum)
display "s_9739_AL = " %20.6f f2743
* f2744 = c_9739_AL; expected 37109.0
quietly summarize value if role == "c_9739_AL"
scalar f2744 = r(sum)
display "c_9739_AL = " %20.6f f2744
* f2745 = mwh_home_9739_AL; expected 16.311541674526396
scalar f2745 = f2743/f2744
display "mwh_home_9739_AL = " %20.6f f2745
* f2746 = s_9750_IL; expected 150720.0
quietly summarize value if role == "s_9750_IL"
scalar f2746 = r(sum)
display "s_9750_IL = " %20.6f f2746
* f2747 = c_9750_IL; expected 17278.0
quietly summarize value if role == "c_9750_IL"
scalar f2747 = r(sum)
display "c_9750_IL = " %20.6f f2747
* f2748 = mwh_home_9750_IL; expected 8.723231855538836
scalar f2748 = f2746/f2747
display "mwh_home_9750_IL = " %20.6f f2748
* f2749 = s_9777_TN; expected 1033247.0
quietly summarize value if role == "s_9777_TN"
scalar f2749 = r(sum)
display "s_9777_TN = " %20.6f f2749
* f2750 = c_9777_TN; expected 72729.0
quietly summarize value if role == "c_9777_TN"
scalar f2750 = r(sum)
display "c_9777_TN = " %20.6f f2750
* f2751 = mwh_home_9777_TN; expected 14.20680883829009
scalar f2751 = f2749/f2750
display "mwh_home_9777_TN = " %20.6f f2751
* f2752 = s_9778_IN; expected 391832.0
quietly summarize value if role == "s_9778_IN"
scalar f2752 = r(sum)
display "s_9778_IN = " %20.6f f2752
* f2753 = c_9778_IN; expected 29132.0
quietly summarize value if role == "c_9778_IN"
scalar f2753 = r(sum)
display "c_9778_IN = " %20.6f f2753
* f2754 = mwh_home_9778_IN; expected 13.450226554991074
scalar f2754 = f2752/f2753
display "mwh_home_9778_IN = " %20.6f f2754
* f2755 = s_9837_NC; expected 1100487.0
quietly summarize value if role == "s_9837_NC"
scalar f2755 = r(sum)
display "s_9837_NC = " %20.6f f2755
* f2756 = c_9837_NC; expected 81070.0
quietly summarize value if role == "c_9837_NC"
scalar f2756 = r(sum)
display "c_9837_NC = " %20.6f f2756
* f2757 = mwh_home_9837_NC; expected 13.574528185518687
scalar f2757 = f2755/f2756
display "mwh_home_9837_NC = " %20.6f f2757
* f2758 = s_9879_AR; expected 533442.0
quietly summarize value if role == "s_9879_AR"
scalar f2758 = r(sum)
display "s_9879_AR = " %20.6f f2758
* f2759 = c_9879_AR; expected 35335.0
quietly summarize value if role == "c_9879_AR"
scalar f2759 = r(sum)
display "c_9879_AR = " %20.6f f2759
* f2760 = mwh_home_9879_AR; expected 15.096702985708221
scalar f2760 = f2758/f2759
display "mwh_home_9879_AR = " %20.6f f2760
* f2761 = s_9964_KY; expected 700642.0
quietly summarize value if role == "s_9964_KY"
scalar f2761 = r(sum)
display "s_9964_KY = " %20.6f f2761
* f2762 = c_9964_KY; expected 47514.0
quietly summarize value if role == "c_9964_KY"
scalar f2762 = r(sum)
display "c_9964_KY = " %20.6f f2762
* f2763 = mwh_home_9964_KY; expected 14.746011701814203
scalar f2763 = f2761/f2762
display "mwh_home_9964_KY = " %20.6f f2763
* f2764 = s_9996_KS; expected 598560.0
quietly summarize value if role == "s_9996_KS"
scalar f2764 = r(sum)
display "s_9996_KS = " %20.6f f2764
* f2765 = c_9996_KS; expected 62103.0
quietly summarize value if role == "c_9996_KS"
scalar f2765 = r(sum)
display "c_9996_KS = " %20.6f f2765
* f2766 = mwh_home_9996_KS; expected 9.63818173035119
scalar f2766 = f2764/f2765
display "mwh_home_9996_KS = " %20.6f f2766
* f2767 = s_9999_IN; expected 225167.0
quietly summarize value if role == "s_9999_IN"
scalar f2767 = r(sum)
display "s_9999_IN = " %20.6f f2767
* f2768 = c_9999_IN; expected 19027.0
quietly summarize value if role == "c_9999_IN"
scalar f2768 = r(sum)
display "c_9999_IN = " %20.6f f2768
* f2769 = mwh_home_9999_IN; expected 11.834077889315184
scalar f2769 = f2767/f2768
display "mwh_home_9999_IN = " %20.6f f2769
* f2770 = s_all; expected 1249478916.0
quietly summarize value if role == "s_all"
scalar f2770 = r(sum)
display "s_all = " %20.6f f2770
* f2771 = c_all; expected 119746364.0
quietly summarize value if role == "c_all"
scalar f2771 = r(sum)
display "c_all = " %20.6f f2771
* f2772 = mwh_home_all; expected 10.434378750740189
scalar f2772 = f2770/f2771
display "mwh_home_all = " %20.6f f2772
