* Reprint the figures of question q318 of chain 920 from q318.csv (Stata; not run here).
* In how many states do homes buy less electricity than in 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q318.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_AK_2010; expected 2093217.01
quietly summarize value if role == "s_AK_2010"
scalar f1 = r(sum)
display "mwh_AK_2010 = " %20.6f f1
* f2 = acc_AK_2010; expected 271955.4166666667
quietly summarize value if role == "c_AK_2010"
scalar f2 = r(mean)
display "acc_AK_2010 = " %20.6f f2
* f3 = per_AK_2010; expected 7.696912367682815
scalar f3 = f1/f2
display "per_AK_2010 = " %20.6f f3
* f4 = mwh_AK_2025; expected 2039337.02
quietly summarize value if role == "s_AK_2025"
scalar f4 = r(sum)
display "mwh_AK_2025 = " %20.6f f4
* f5 = acc_AK_2025; expected 301472.5833333333
quietly summarize value if role == "c_AK_2025"
scalar f5 = r(mean)
display "acc_AK_2025 = " %20.6f f5
* f6 = per_AK_2025; expected 6.764585347866072
scalar f6 = f4/f5
display "per_AK_2025 = " %20.6f f6
* f7 = pct_AK; expected -2.5740279074074612
scalar f7 = (f4/f1-1)*100
display "pct_AK = " %20.6f f7
* f8 = per_pct_AK; expected -12.113000321158951
scalar f8 = (f6/f3-1)*100
display "per_pct_AK = " %20.6f f8
* f9 = mwh_AL_2010; expected 35529292.01
quietly summarize value if role == "s_AL_2010"
scalar f9 = r(sum)
display "mwh_AL_2010 = " %20.6f f9
* f10 = acc_AL_2010; expected 2138905.3333333335
quietly summarize value if role == "c_AL_2010"
scalar f10 = r(mean)
display "acc_AL_2010 = " %20.6f f10
* f11 = per_AL_2010; expected 16.61096985280321
scalar f11 = f9/f10
display "per_AL_2010 = " %20.6f f11
* f12 = mwh_AL_2025; expected 33304290.0
quietly summarize value if role == "s_AL_2025"
scalar f12 = r(sum)
display "mwh_AL_2025 = " %20.6f f12
* f13 = acc_AL_2025; expected 2422978.9166666665
quietly summarize value if role == "c_AL_2025"
scalar f13 = r(mean)
display "acc_AL_2025 = " %20.6f f13
* f14 = per_AL_2025; expected 13.745183571723885
scalar f14 = f12/f13
display "per_AL_2025 = " %20.6f f14
* f15 = pct_AL; expected -6.262443983892929
scalar f15 = (f12/f9-1)*100
display "pct_AL = " %20.6f f15
* f16 = per_pct_AL; expected -17.252371814976854
scalar f16 = (f14/f11-1)*100
display "per_pct_AL = " %20.6f f16
* f17 = mwh_AR_2010; expected 19230961.02
quietly summarize value if role == "s_AR_2010"
scalar f17 = r(sum)
display "mwh_AR_2010 = " %20.6f f17
* f18 = acc_AR_2010; expected 1322832.5
quietly summarize value if role == "c_AR_2010"
scalar f18 = r(mean)
display "acc_AR_2010 = " %20.6f f18
* f19 = per_AR_2010; expected 14.537714351590243
scalar f19 = f17/f18
display "per_AR_2010 = " %20.6f f19
* f20 = mwh_AR_2025; expected 19246458.01
quietly summarize value if role == "s_AR_2025"
scalar f20 = r(sum)
display "mwh_AR_2025 = " %20.6f f20
* f21 = acc_AR_2025; expected 1491029.0833333333
quietly summarize value if role == "c_AR_2025"
scalar f21 = r(mean)
display "acc_AR_2025 = " %20.6f f21
* f22 = per_AR_2025; expected 12.908170756114808
scalar f22 = f20/f21
display "per_AR_2025 = " %20.6f f22
* f23 = pct_AR; expected 0.08058354433710946
scalar f23 = (f20/f17-1)*100
display "pct_AR = " %20.6f f23
* f24 = per_pct_AR; expected -11.209076998387868
scalar f24 = (f22/f19-1)*100
display "per_pct_AR = " %20.6f f24
* f25 = mwh_AZ_2010; expected 32448138.01
quietly summarize value if role == "s_AZ_2010"
scalar f25 = r(sum)
display "mwh_AZ_2010 = " %20.6f f25
* f26 = acc_AZ_2010; expected 2554211.6666666665
quietly summarize value if role == "c_AZ_2010"
scalar f26 = r(mean)
display "acc_AZ_2010 = " %20.6f f26
* f27 = per_AZ_2010; expected 12.70377801239391
scalar f27 = f25/f26
display "per_AZ_2010 = " %20.6f f27
* f28 = mwh_AZ_2025; expected 39595028.01
quietly summarize value if role == "s_AZ_2025"
scalar f28 = r(sum)
display "mwh_AZ_2025 = " %20.6f f28
* f29 = acc_AZ_2025; expected 3203579.75
quietly summarize value if role == "c_AZ_2025"
scalar f29 = r(mean)
display "acc_AZ_2025 = " %20.6f f29
* f30 = per_AZ_2025; expected 12.35961989396393
scalar f30 = f28/f29
display "per_AZ_2025 = " %20.6f f30
* f31 = pct_AZ; expected 22.025578163521864
scalar f31 = (f28/f25-1)*100
display "pct_AZ = " %20.6f f31
* f32 = per_pct_AZ; expected -2.7091005376055466
scalar f32 = (f30/f27-1)*100
display "per_pct_AZ = " %20.6f f32
* f33 = mwh_CA_2010; expected 87256946.03
quietly summarize value if role == "s_CA_2010"
scalar f33 = r(sum)
display "mwh_CA_2010 = " %20.6f f33
* f34 = acc_CA_2010; expected 12947912.583333334
quietly summarize value if role == "c_CA_2010"
scalar f34 = r(mean)
display "acc_CA_2010 = " %20.6f f34
* f35 = per_CA_2010; expected 6.739074385033917
scalar f35 = f33/f34
display "per_CA_2010 = " %20.6f f35
* f36 = mwh_CA_2025; expected 85113825.0
quietly summarize value if role == "s_CA_2025"
scalar f36 = r(sum)
display "mwh_CA_2025 = " %20.6f f36
* f37 = acc_CA_2025; expected 14371584.333333334
quietly summarize value if role == "c_CA_2025"
scalar f37 = r(mean)
display "acc_CA_2025 = " %20.6f f37
* f38 = per_CA_2025; expected 5.9223689626611105
scalar f38 = f36/f37
display "per_CA_2025 = " %20.6f f38
* f39 = pct_CA; expected -2.4561036427554694
scalar f39 = (f36/f33-1)*100
display "pct_CA = " %20.6f f39
* f40 = per_pct_CA; expected -12.11895544863757
scalar f40 = (f38/f35-1)*100
display "per_pct_CA = " %20.6f f40
* f41 = mwh_CO_2010; expected 18102386.0
quietly summarize value if role == "s_CO_2010"
scalar f41 = r(sum)
display "mwh_CO_2010 = " %20.6f f41
* f42 = acc_CO_2010; expected 2128503.1666666665
quietly summarize value if role == "c_CO_2010"
scalar f42 = r(mean)
display "acc_CO_2010 = " %20.6f f42
* f43 = per_CO_2010; expected 8.504749386090491
scalar f43 = f41/f42
display "per_CO_2010 = " %20.6f f43
* f44 = mwh_CO_2025; expected 20548680.990000002
quietly summarize value if role == "s_CO_2025"
scalar f44 = r(sum)
display "mwh_CO_2025 = " %20.6f f44
* f45 = acc_CO_2025; expected 2601457.3333333335
quietly summarize value if role == "c_CO_2025"
scalar f45 = r(mean)
display "acc_CO_2025 = " %20.6f f45
* f46 = per_CO_2025; expected 7.898911401199226
scalar f46 = f44/f45
display "per_CO_2025 = " %20.6f f46
* f47 = pct_CO; expected 13.513660519668512
scalar f47 = (f44/f41-1)*100
display "pct_CO = " %20.6f f47
* f48 = per_pct_CO; expected -7.123525425477117
scalar f48 = (f46/f43-1)*100
display "per_pct_CO = " %20.6f f48
* f49 = mwh_CT_2010; expected 13065275.01
quietly summarize value if role == "s_CT_2010"
scalar f49 = r(sum)
display "mwh_CT_2010 = " %20.6f f49
* f50 = acc_CT_2010; expected 1451806.1666666667
quietly summarize value if role == "c_CT_2010"
scalar f50 = r(mean)
display "acc_CT_2010 = " %20.6f f50
* f51 = per_CT_2010; expected 8.999324641248595
scalar f51 = f49/f50
display "per_CT_2010 = " %20.6f f51
* f52 = mwh_CT_2025; expected 13367238.02
quietly summarize value if role == "s_CT_2025"
scalar f52 = r(sum)
display "mwh_CT_2025 = " %20.6f f52
* f53 = acc_CT_2025; expected 1581524.1666666667
quietly summarize value if role == "c_CT_2025"
scalar f53 = r(mean)
display "acc_CT_2025 = " %20.6f f53
* f54 = per_CT_2025; expected 8.452123781436578
scalar f54 = f52/f53
display "per_CT_2025 = " %20.6f f54
* f55 = pct_CT; expected 2.311187554558791
scalar f55 = (f52/f49-1)*100
display "pct_CT = " %20.6f f55
* f56 = per_pct_CT; expected -6.080465830779236
scalar f56 = (f54/f51-1)*100
display "per_pct_CT = " %20.6f f56
* f57 = mwh_DC_2010; expected 2123312.02
quietly summarize value if role == "s_DC_2010"
scalar f57 = r(sum)
display "mwh_DC_2010 = " %20.6f f57
* f58 = acc_DC_2010; expected 227549.16666666666
quietly summarize value if role == "c_DC_2010"
scalar f58 = r(mean)
display "acc_DC_2010 = " %20.6f f58
* f59 = per_DC_2010; expected 9.33122301041167
scalar f59 = f57/f58
display "per_DC_2010 = " %20.6f f59
* f60 = mwh_DC_2025; expected 2489890.02
quietly summarize value if role == "s_DC_2025"
scalar f60 = r(sum)
display "mwh_DC_2025 = " %20.6f f60
* f61 = acc_DC_2025; expected 324762.25
quietly summarize value if role == "c_DC_2025"
scalar f61 = r(mean)
display "acc_DC_2025 = " %20.6f f61
* f62 = per_DC_2025; expected 7.666808626926313
scalar f62 = f60/f61
display "per_DC_2025 = " %20.6f f62
* f63 = pct_DC; expected 17.26444331059738
scalar f63 = (f60/f57-1)*100
display "pct_DC = " %20.6f f63
* f64 = per_pct_DC; expected -17.837044314857998
scalar f64 = (f62/f59-1)*100
display "per_pct_DC = " %20.6f f64
* f65 = mwh_DE_2010; expected 4759973.01
quietly summarize value if role == "s_DE_2010"
scalar f65 = r(sum)
display "mwh_DE_2010 = " %20.6f f65
* f66 = acc_DE_2010; expected 396113.4166666667
quietly summarize value if role == "c_DE_2010"
scalar f66 = r(mean)
display "acc_DE_2010 = " %20.6f f66
* f67 = per_DE_2010; expected 12.0166922142038
scalar f67 = f65/f66
display "per_DE_2010 = " %20.6f f67
* f68 = mwh_DE_2025; expected 5320069.01
quietly summarize value if role == "s_DE_2025"
scalar f68 = r(sum)
display "mwh_DE_2025 = " %20.6f f68
* f69 = acc_DE_2025; expected 481800.8333333333
quietly summarize value if role == "c_DE_2025"
scalar f69 = r(mean)
display "acc_DE_2025 = " %20.6f f69
* f70 = per_DE_2025; expected 11.042050245519846
scalar f70 = f68/f69
display "per_DE_2025 = " %20.6f f70
* f71 = pct_DE; expected 11.7667894087492
scalar f71 = (f68/f65-1)*100
display "pct_DE = " %20.6f f71
* f72 = per_pct_DE; expected -8.110734229607065
scalar f72 = (f70/f67-1)*100
display "per_pct_DE = " %20.6f f72
* f73 = mwh_FL_2010; expected 122244649.99
quietly summarize value if role == "s_FL_2010"
scalar f73 = r(sum)
display "mwh_FL_2010 = " %20.6f f73
* f74 = acc_FL_2010; expected 8529202.166666666
quietly summarize value if role == "c_FL_2010"
scalar f74 = r(mean)
display "acc_FL_2010 = " %20.6f f74
* f75 = per_FL_2010; expected 14.33248357832922
scalar f75 = f73/f74
display "per_FL_2010 = " %20.6f f75
* f76 = mwh_FL_2025; expected 141435638.99
quietly summarize value if role == "s_FL_2025"
scalar f76 = r(sum)
display "mwh_FL_2025 = " %20.6f f76
* f77 = acc_FL_2025; expected 10682968.5
quietly summarize value if role == "c_FL_2025"
scalar f77 = r(mean)
display "acc_FL_2025 = " %20.6f f77
* f78 = per_FL_2025; expected 13.239357486638664
scalar f78 = f76/f77
display "per_FL_2025 = " %20.6f f78
* f79 = pct_FL; expected 15.69883753732364
scalar f79 = (f76/f73-1)*100
display "pct_FL = " %20.6f f79
* f80 = per_pct_FL; expected -7.626913268146829
scalar f80 = (f78/f75-1)*100
display "per_pct_FL = " %20.6f f80
* f81 = mwh_GA_2010; expected 61554497.98
quietly summarize value if role == "s_GA_2010"
scalar f81 = r(sum)
display "mwh_GA_2010 = " %20.6f f81
* f82 = acc_GA_2010; expected 4054134.1666666665
quietly summarize value if role == "c_GA_2010"
scalar f82 = r(mean)
display "acc_GA_2010 = " %20.6f f82
* f83 = per_GA_2010; expected 15.183142799294794
scalar f83 = f81/f82
display "per_GA_2010 = " %20.6f f83
* f84 = mwh_GA_2025; expected 62917702.99
quietly summarize value if role == "s_GA_2025"
scalar f84 = r(sum)
display "mwh_GA_2025 = " %20.6f f84
* f85 = acc_GA_2025; expected 4870225.583333333
quietly summarize value if role == "c_GA_2025"
scalar f85 = r(mean)
display "acc_GA_2025 = " %20.6f f85
* f86 = per_GA_2025; expected 12.918847785062388
scalar f86 = f84/f85
display "per_GA_2025 = " %20.6f f86
* f87 = pct_GA; expected 2.2146310257341817
scalar f87 = (f84/f81-1)*100
display "pct_GA = " %20.6f f87
* f88 = per_pct_GA; expected -14.913216875873514
scalar f88 = (f86/f83-1)*100
display "per_pct_GA = " %20.6f f88
* f89 = mwh_HI_2010; expected 2989499.01
quietly summarize value if role == "s_HI_2010"
scalar f89 = r(sum)
display "mwh_HI_2010 = " %20.6f f89
* f90 = acc_HI_2010; expected 414567.5
quietly summarize value if role == "c_HI_2010"
scalar f90 = r(mean)
display "acc_HI_2010 = " %20.6f f90
* f91 = per_HI_2010; expected 7.211127283253028
scalar f91 = f89/f90
display "per_HI_2010 = " %20.6f f91
* f92 = mwh_HI_2025; expected 2772081.0
quietly summarize value if role == "s_HI_2025"
scalar f92 = r(sum)
display "mwh_HI_2025 = " %20.6f f92
* f93 = acc_HI_2025; expected 448868.9166666667
quietly summarize value if role == "c_HI_2025"
scalar f93 = r(mean)
display "acc_HI_2025 = " %20.6f f93
* f94 = per_HI_2025; expected 6.175702743209923
scalar f94 = f92/f93
display "per_HI_2025 = " %20.6f f94
* f95 = pct_HI; expected -7.272723933767078
scalar f95 = (f92/f89-1)*100
display "pct_HI = " %20.6f f95
* f96 = per_pct_HI; expected -14.358705641595781
scalar f96 = (f94/f91-1)*100
display "per_pct_HI = " %20.6f f96
* f97 = mwh_IA_2010; expected 14554887.98
quietly summarize value if role == "s_IA_2010"
scalar f97 = r(sum)
display "mwh_IA_2010 = " %20.6f f97
* f98 = acc_IA_2010; expected 1327892.3333333333
quietly summarize value if role == "c_IA_2010"
scalar f98 = r(mean)
display "acc_IA_2010 = " %20.6f f98
* f99 = per_IA_2010; expected 10.96089465586693
scalar f99 = f97/f98
display "per_IA_2010 = " %20.6f f99
* f100 = mwh_IA_2025; expected 15089329.0
quietly summarize value if role == "s_IA_2025"
scalar f100 = r(sum)
display "mwh_IA_2025 = " %20.6f f100
* f101 = acc_IA_2025; expected 1460587.1666666667
quietly summarize value if role == "c_IA_2025"
scalar f101 = r(mean)
display "acc_IA_2025 = " %20.6f f101
* f102 = per_IA_2025; expected 10.33100204107412
scalar f102 = f100/f101
display "per_IA_2025 = " %20.6f f102
* f103 = pct_IA; expected 3.671900606410583
scalar f103 = (f100/f97-1)*100
display "pct_IA = " %20.6f f103
* f104 = per_pct_IA; expected -5.746726289862236
scalar f104 = (f102/f99-1)*100
display "per_pct_IA = " %20.6f f104
* f105 = mwh_ID_2010; expected 8136736.02
quietly summarize value if role == "s_ID_2010"
scalar f105 = r(sum)
display "mwh_ID_2010 = " %20.6f f105
* f106 = acc_ID_2010; expected 664716.4166666666
quietly summarize value if role == "c_ID_2010"
scalar f106 = r(mean)
display "acc_ID_2010 = " %20.6f f106
* f107 = per_ID_2010; expected 12.240913291720767
scalar f107 = f105/f106
display "per_ID_2010 = " %20.6f f107
* f108 = mwh_ID_2025; expected 9936216.01
quietly summarize value if role == "s_ID_2025"
scalar f108 = r(sum)
display "mwh_ID_2025 = " %20.6f f108
* f109 = acc_ID_2025; expected 887744.6666666666
quietly summarize value if role == "c_ID_2025"
scalar f109 = r(mean)
display "acc_ID_2025 = " %20.6f f109
* f110 = per_ID_2025; expected 11.192650750929134
scalar f110 = f108/f109
display "per_ID_2025 = " %20.6f f110
* f111 = pct_ID; expected 22.11550166524883
scalar f111 = (f108/f105-1)*100
display "pct_ID = " %20.6f f111
* f112 = per_pct_ID; expected -8.563597468667904
scalar f112 = (f110/f107-1)*100
display "per_pct_ID = " %20.6f f112
* f113 = mwh_IL_2010; expected 48582984.019999996
quietly summarize value if role == "s_IL_2010"
scalar f113 = r(sum)
display "mwh_IL_2010 = " %20.6f f113
* f114 = acc_IL_2010; expected 5070047.083333333
quietly summarize value if role == "c_IL_2010"
scalar f114 = r(mean)
display "acc_IL_2010 = " %20.6f f114
* f115 = per_IL_2010; expected 9.582353619497123
scalar f115 = f113/f114
display "per_IL_2010 = " %20.6f f115
* f116 = mwh_IL_2025; expected 46625606.0
quietly summarize value if role == "s_IL_2025"
scalar f116 = r(sum)
display "mwh_IL_2025 = " %20.6f f116
* f117 = acc_IL_2025; expected 5423182.416666667
quietly summarize value if role == "c_IL_2025"
scalar f117 = r(mean)
display "acc_IL_2025 = " %20.6f f117
* f118 = per_IL_2025; expected 8.597462231163194
scalar f118 = f116/f117
display "per_IL_2025 = " %20.6f f118
* f119 = pct_IL; expected -4.028937413960021
scalar f119 = (f116/f113-1)*100
display "pct_IL = " %20.6f f119
* f120 = per_pct_IL; expected -10.278178278977101
scalar f120 = (f118/f115-1)*100
display "per_pct_IL = " %20.6f f120
* f121 = mwh_IN_2010; expected 35058372.01
quietly summarize value if role == "s_IN_2010"
scalar f121 = r(sum)
display "mwh_IN_2010 = " %20.6f f121
* f122 = acc_IN_2010; expected 2742782.8333333335
quietly summarize value if role == "c_IN_2010"
scalar f122 = r(mean)
display "acc_IN_2010 = " %20.6f f122
* f123 = per_IN_2010; expected 12.782044419970786
scalar f123 = f121/f122
display "per_IN_2010 = " %20.6f f123
* f124 = mwh_IN_2025; expected 34713250.0
quietly summarize value if role == "s_IN_2025"
scalar f124 = r(sum)
display "mwh_IN_2025 = " %20.6f f124
* f125 = acc_IN_2025; expected 3084068.5
quietly summarize value if role == "c_IN_2025"
scalar f125 = r(mean)
display "acc_IN_2025 = " %20.6f f125
* f126 = per_IN_2025; expected 11.255667635138455
scalar f126 = f124/f125
display "per_IN_2025 = " %20.6f f126
* f127 = pct_IN; expected -0.9844210960553323
scalar f127 = (f124/f121-1)*100
display "pct_IN = " %20.6f f127
* f128 = per_pct_IN; expected -11.94157002339552
scalar f128 = (f126/f123-1)*100
display "per_pct_IN = " %20.6f f128
* f129 = mwh_KS_2010; expected 14334086.0
quietly summarize value if role == "s_KS_2010"
scalar f129 = r(sum)
display "mwh_KS_2010 = " %20.6f f129
* f130 = acc_KS_2010; expected 1213025.6666666667
quietly summarize value if role == "c_KS_2010"
scalar f130 = r(mean)
display "acc_KS_2010 = " %20.6f f130
* f131 = per_KS_2010; expected 11.816803546613604
scalar f131 = f129/f130
display "per_KS_2010 = " %20.6f f131
* f132 = mwh_KS_2025; expected 13943811.98
quietly summarize value if role == "s_KS_2025"
scalar f132 = r(sum)
display "mwh_KS_2025 = " %20.6f f132
* f133 = acc_KS_2025; expected 1326775.5
quietly summarize value if role == "c_KS_2025"
scalar f133 = r(mean)
display "acc_KS_2025 = " %20.6f f133
* f134 = per_KS_2025; expected 10.509548887509606
scalar f134 = f132/f133
display "per_KS_2025 = " %20.6f f134
* f135 = pct_KS; expected -2.722699026641806
scalar f135 = (f132/f129-1)*100
display "pct_KS = " %20.6f f135
* f136 = per_pct_KS; expected -11.062675739232585
scalar f136 = (f134/f131-1)*100
display "per_pct_KS = " %20.6f f136
* f137 = mwh_KY_2010; expected 29136517.99
quietly summarize value if role == "s_KY_2010"
scalar f137 = r(sum)
display "mwh_KY_2010 = " %20.6f f137
* f138 = acc_KY_2010; expected 1930663.5833333333
quietly summarize value if role == "c_KY_2010"
scalar f138 = r(mean)
display "acc_KY_2010 = " %20.6f f138
* f139 = per_KY_2010; expected 15.0914526184283
scalar f139 = f137/f138
display "per_KY_2010 = " %20.6f f139
* f140 = mwh_KY_2025; expected 27428973.0
quietly summarize value if role == "s_KY_2025"
scalar f140 = r(sum)
display "mwh_KY_2025 = " %20.6f f140
* f141 = acc_KY_2025; expected 2088932.3333333333
quietly summarize value if role == "c_KY_2025"
scalar f141 = r(mean)
display "acc_KY_2025 = " %20.6f f141
* f142 = per_KY_2025; expected 13.13061824086531
scalar f142 = f140/f141
display "per_KY_2025 = " %20.6f f142
* f143 = pct_KY; expected -5.8604977800918
scalar f143 = (f140/f137-1)*100
display "pct_KY = " %20.6f f143
* f144 = per_pct_KY; expected -12.993012847342467
scalar f144 = (f142/f139-1)*100
display "per_pct_KY = " %20.6f f144
* f145 = mwh_LA_2010; expected 32678931.009999998
quietly summarize value if role == "s_LA_2010"
scalar f145 = r(sum)
display "mwh_LA_2010 = " %20.6f f145
* f146 = acc_LA_2010; expected 1973171.9166666667
quietly summarize value if role == "c_LA_2010"
scalar f146 = r(mean)
display "acc_LA_2010 = " %20.6f f146
* f147 = per_LA_2010; expected 16.5616238169482
scalar f147 = f145/f146
display "per_LA_2010 = " %20.6f f147
* f148 = mwh_LA_2025; expected 31699833.03
quietly summarize value if role == "s_LA_2025"
scalar f148 = r(sum)
display "mwh_LA_2025 = " %20.6f f148
* f149 = acc_LA_2025; expected 2156710.75
quietly summarize value if role == "c_LA_2025"
scalar f149 = r(mean)
display "acc_LA_2025 = " %20.6f f149
* f150 = per_LA_2025; expected 14.69823110493607
scalar f150 = f148/f149
display "per_LA_2025 = " %20.6f f150
* f151 = pct_LA; expected -2.996113856051119
scalar f151 = (f148/f145-1)*100
display "pct_LA = " %20.6f f151
* f152 = per_pct_LA; expected -11.251268188480656
scalar f152 = (f150/f147-1)*100
display "per_pct_LA = " %20.6f f152
* f153 = mwh_MA_2010; expected 21409005.01
quietly summarize value if role == "s_MA_2010"
scalar f153 = r(sum)
display "mwh_MA_2010 = " %20.6f f153
* f154 = acc_MA_2010; expected 2674716.5833333335
quietly summarize value if role == "c_MA_2010"
scalar f154 = r(mean)
display "acc_MA_2010 = " %20.6f f154
* f155 = per_MA_2010; expected 8.004214406641651
scalar f155 = f153/f154
display "per_MA_2010 = " %20.6f f155
* f156 = mwh_MA_2025; expected 20861216.0
quietly summarize value if role == "s_MA_2025"
scalar f156 = r(sum)
display "mwh_MA_2025 = " %20.6f f156
* f157 = acc_MA_2025; expected 2919186.5833333335
quietly summarize value if role == "c_MA_2025"
scalar f157 = r(mean)
display "acc_MA_2025 = " %20.6f f157
* f158 = per_MA_2025; expected 7.146242764715365
scalar f158 = f156/f157
display "per_MA_2025 = " %20.6f f158
* f159 = pct_MA; expected -2.558685047456122
scalar f159 = (f156/f153-1)*100
display "pct_MA = " %20.6f f159
* f160 = per_pct_MA; expected -10.718998746639874
scalar f160 = (f158/f155-1)*100
display "per_pct_MA = " %20.6f f160
* f161 = mwh_MD_2010; expected 28934074.01
quietly summarize value if role == "s_MD_2010"
scalar f161 = r(sum)
display "mwh_MD_2010 = " %20.6f f161
* f162 = acc_MD_2010; expected 2200367.9166666665
quietly summarize value if role == "c_MD_2010"
scalar f162 = r(mean)
display "acc_MD_2010 = " %20.6f f162
* f163 = per_MD_2010; expected 13.149652742543246
scalar f163 = f161/f162
display "per_MD_2010 = " %20.6f f163
* f164 = mwh_MD_2025; expected 28008354.01
quietly summarize value if role == "s_MD_2025"
scalar f164 = r(sum)
display "mwh_MD_2025 = " %20.6f f164
* f165 = acc_MD_2025; expected 2471218.5
quietly summarize value if role == "c_MD_2025"
scalar f165 = r(mean)
display "acc_MD_2025 = " %20.6f f165
* f166 = per_MD_2025; expected 11.333823379033461
scalar f166 = f164/f165
display "per_MD_2025 = " %20.6f f166
* f167 = pct_MD; expected -3.1994111844742545
scalar f167 = (f164/f161-1)*100
display "pct_MD = " %20.6f f167
* f168 = per_pct_MD; expected -13.808952974362644
scalar f168 = (f166/f163-1)*100
display "per_pct_MD = " %20.6f f168
* f169 = mwh_ME_2010; expected 4371834.99
quietly summarize value if role == "s_ME_2010"
scalar f169 = r(sum)
display "mwh_ME_2010 = " %20.6f f169
* f170 = acc_ME_2010; expected 699623.5
quietly summarize value if role == "c_ME_2010"
scalar f170 = r(mean)
display "acc_ME_2010 = " %20.6f f170
* f171 = per_ME_2010; expected 6.248839540124082
scalar f171 = f169/f170
display "per_ME_2010 = " %20.6f f171
* f172 = mwh_ME_2025; expected 4793977.02
quietly summarize value if role == "s_ME_2025"
scalar f172 = r(sum)
display "mwh_ME_2025 = " %20.6f f172
* f173 = acc_ME_2025; expected 749230.1666666666
quietly summarize value if role == "c_ME_2025"
scalar f173 = r(mean)
display "acc_ME_2025 = " %20.6f f173
* f174 = per_ME_2025; expected 6.398537102861804
scalar f174 = f172/f173
display "per_ME_2025 = " %20.6f f174
* f175 = pct_ME; expected 9.655946095074363
scalar f175 = (f172/f169-1)*100
display "pct_ME = " %20.6f f175
* f176 = per_pct_ME; expected 2.395605804509904
scalar f176 = (f174/f171-1)*100
display "per_pct_ME = " %20.6f f176
* f177 = mwh_MI_2010; expected 34680715.04
quietly summarize value if role == "s_MI_2010"
scalar f177 = r(sum)
display "mwh_MI_2010 = " %20.6f f177
* f178 = acc_MI_2010; expected 4245155.416666667
quietly summarize value if role == "c_MI_2010"
scalar f178 = r(mean)
display "acc_MI_2010 = " %20.6f f178
* f179 = per_MI_2010; expected 8.169480651719367
scalar f179 = f177/f178
display "per_MI_2010 = " %20.6f f179
* f180 = mwh_MI_2025; expected 34574788.01
quietly summarize value if role == "s_MI_2025"
scalar f180 = r(sum)
display "mwh_MI_2025 = " %20.6f f180
* f181 = acc_MI_2025; expected 4538578.916666667
quietly summarize value if role == "c_MI_2025"
scalar f181 = r(mean)
display "acc_MI_2025 = " %20.6f f181
* f182 = per_MI_2025; expected 7.6179766056361204
scalar f182 = f180/f181
display "per_MI_2025 = " %20.6f f182
* f183 = pct_MI; expected -0.3054349654493249
scalar f183 = (f180/f177-1)*100
display "pct_MI = " %20.6f f183
* f184 = per_pct_MI; expected -6.750784653210184
scalar f184 = (f182/f179-1)*100
display "per_pct_MI = " %20.6f f184
* f185 = mwh_MN_2010; expected 22464797.009999998
quietly summarize value if role == "s_MN_2010"
scalar f185 = r(sum)
display "mwh_MN_2010 = " %20.6f f185
* f186 = acc_MN_2010; expected 2300289.3333333335
quietly summarize value if role == "c_MN_2010"
scalar f186 = r(mean)
display "acc_MN_2010 = " %20.6f f186
* f187 = per_MN_2010; expected 9.76607450396095
scalar f187 = f185/f186
display "per_MN_2010 = " %20.6f f187
* f188 = mwh_MN_2025; expected 23246776.0
quietly summarize value if role == "s_MN_2025"
scalar f188 = r(sum)
display "mwh_MN_2025 = " %20.6f f188
* f189 = acc_MN_2025; expected 2605550.75
quietly summarize value if role == "c_MN_2025"
scalar f189 = r(mean)
display "acc_MN_2025 = " %20.6f f189
* f190 = per_MN_2025; expected 8.922020037414354
scalar f190 = f188/f189
display "per_MN_2025 = " %20.6f f190
* f191 = pct_MN; expected 3.480908328047261
scalar f191 = (f188/f185-1)*100
display "pct_MN = " %20.6f f191
* f192 = per_pct_MN; expected -8.642719919904984
scalar f192 = (f190/f187-1)*100
display "per_pct_MN = " %20.6f f192
* f193 = mwh_MO_2010; expected 37302279.0
quietly summarize value if role == "s_MO_2010"
scalar f193 = r(sum)
display "mwh_MO_2010 = " %20.6f f193
* f194 = acc_MO_2010; expected 2695792.25
quietly summarize value if role == "c_MO_2010"
scalar f194 = r(mean)
display "acc_MO_2010 = " %20.6f f194
* f195 = per_MO_2010; expected 13.837223176229548
scalar f195 = f193/f194
display "per_MO_2010 = " %20.6f f195
* f196 = mwh_MO_2025; expected 36770042.02
quietly summarize value if role == "s_MO_2025"
scalar f196 = r(sum)
display "mwh_MO_2025 = " %20.6f f196
* f197 = acc_MO_2025; expected 2953505.1666666665
quietly summarize value if role == "c_MO_2025"
scalar f197 = r(mean)
display "acc_MO_2025 = " %20.6f f197
* f198 = per_MO_2025; expected 12.449628473648064
scalar f198 = f196/f197
display "per_MO_2025 = " %20.6f f198
* f199 = pct_MO; expected -1.4268216159125213
scalar f199 = (f196/f193-1)*100
display "pct_MO = " %20.6f f199
* f200 = per_pct_MO; expected -10.027985275002148
scalar f200 = (f198/f195-1)*100
display "per_pct_MO = " %20.6f f200
* f201 = mwh_MS_2010; expected 20174826.01
quietly summarize value if role == "s_MS_2010"
scalar f201 = r(sum)
display "mwh_MS_2010 = " %20.6f f201
* f202 = acc_MS_2010; expected 1250146.5833333333
quietly summarize value if role == "c_MS_2010"
scalar f202 = r(mean)
display "acc_MS_2010 = " %20.6f f202
* f203 = per_MS_2010; expected 16.13796836224339
scalar f203 = f201/f202
display "per_MS_2010 = " %20.6f f203
* f204 = mwh_MS_2025; expected 19147827.009999998
quietly summarize value if role == "s_MS_2025"
scalar f204 = r(sum)
display "mwh_MS_2025 = " %20.6f f204
* f205 = acc_MS_2025; expected 1347949.25
quietly summarize value if role == "c_MS_2025"
scalar f205 = r(mean)
display "acc_MS_2025 = " %20.6f f205
* f206 = per_MS_2025; expected 14.205154244493995
scalar f206 = f204/f205
display "per_MS_2025 = " %20.6f f206
* f207 = pct_MS; expected -5.09049743225024
scalar f207 = (f204/f201-1)*100
display "pct_MS = " %20.6f f207
* f208 = per_pct_MS; expected -11.976811915627705
scalar f208 = (f206/f203-1)*100
display "per_pct_MS = " %20.6f f208
* f209 = mwh_MT_2010; expected 4742794.01
quietly summarize value if role == "s_MT_2010"
scalar f209 = r(sum)
display "mwh_MT_2010 = " %20.6f f209
* f210 = acc_MT_2010; expected 467877.75
quietly summarize value if role == "c_MT_2010"
scalar f210 = r(mean)
display "acc_MT_2010 = " %20.6f f210
* f211 = per_MT_2010; expected 10.13682315519385
scalar f211 = f209/f210
display "per_MT_2010 = " %20.6f f211
* f212 = mwh_MT_2025; expected 5790124.99
quietly summarize value if role == "s_MT_2025"
scalar f212 = r(sum)
display "mwh_MT_2025 = " %20.6f f212
* f213 = acc_MT_2025; expected 565902.6666666666
quietly summarize value if role == "c_MT_2025"
scalar f213 = r(mean)
display "acc_MT_2025 = " %20.6f f213
* f214 = per_MT_2025; expected 10.231662317665936
scalar f214 = f212/f213
display "per_MT_2025 = " %20.6f f214
* f215 = pct_MT; expected 22.082573643125624
scalar f215 = (f212/f209-1)*100
display "pct_MT = " %20.6f f215
* f216 = per_pct_MT; expected 0.9355905792190145
scalar f216 = (f214/f211-1)*100
display "per_pct_MT = " %20.6f f216
* f217 = mwh_NC_2010; expected 62160107.02
quietly summarize value if role == "s_NC_2010"
scalar f217 = r(sum)
display "mwh_NC_2010 = " %20.6f f217
* f218 = acc_NC_2010; expected 4185533.9166666665
quietly summarize value if role == "c_NC_2010"
scalar f218 = r(mean)
display "acc_NC_2010 = " %20.6f f218
* f219 = per_NC_2010; expected 14.851177474032735
scalar f219 = f217/f218
display "per_NC_2010 = " %20.6f f219
* f220 = mwh_NC_2025; expected 64684660.03
quietly summarize value if role == "s_NC_2025"
scalar f220 = r(sum)
display "mwh_NC_2025 = " %20.6f f220
* f221 = acc_NC_2025; expected 5162891.416666667
quietly summarize value if role == "c_NC_2025"
scalar f221 = r(mean)
display "acc_NC_2025 = " %20.6f f221
* f222 = per_NC_2025; expected 12.528766307419758
scalar f222 = f220/f221
display "per_NC_2025 = " %20.6f f222
* f223 = pct_NC; expected 4.061371723809493
scalar f223 = (f220/f217-1)*100
display "pct_NC = " %20.6f f223
* f224 = per_pct_NC; expected -15.637892488145866
scalar f224 = (f222/f219-1)*100
display "per_pct_NC = " %20.6f f224
* f225 = mwh_ND_2010; expected 4392596.01
quietly summarize value if role == "s_ND_2010"
scalar f225 = r(sum)
display "mwh_ND_2010 = " %20.6f f225
* f226 = acc_ND_2010; expected 326407.75
quietly summarize value if role == "c_ND_2010"
scalar f226 = r(mean)
display "acc_ND_2010 = " %20.6f f226
* f227 = per_ND_2010; expected 13.457388833445284
scalar f227 = f225/f226
display "per_ND_2010 = " %20.6f f227
* f228 = mwh_ND_2025; expected 5137259.02
quietly summarize value if role == "s_ND_2025"
scalar f228 = r(sum)
display "mwh_ND_2025 = " %20.6f f228
* f229 = acc_ND_2025; expected 400160.3333333333
quietly summarize value if role == "c_ND_2025"
scalar f229 = r(mean)
display "acc_ND_2025 = " %20.6f f229
* f230 = per_ND_2025; expected 12.838001651004888
scalar f230 = f228/f229
display "per_ND_2025 = " %20.6f f230
* f231 = pct_ND; expected 16.95268602677622
scalar f231 = (f228/f225-1)*100
display "pct_ND = " %20.6f f231
* f232 = per_pct_ND; expected -4.602580709424475
scalar f232 = (f230/f227-1)*100
display "per_pct_ND = " %20.6f f232
* f233 = mwh_NE_2010; expected 10106673.0
quietly summarize value if role == "s_NE_2010"
scalar f233 = r(sum)
display "mwh_NE_2010 = " %20.6f f233
* f234 = acc_NE_2010; expected 801099.1666666666
quietly summarize value if role == "c_NE_2010"
scalar f234 = r(mean)
display "acc_NE_2010 = " %20.6f f234
* f235 = per_NE_2010; expected 12.61600738152476
scalar f235 = f233/f234
display "per_NE_2010 = " %20.6f f235
* f236 = mwh_NE_2025; expected 10687424.02
quietly summarize value if role == "s_NE_2025"
scalar f236 = r(sum)
display "mwh_NE_2025 = " %20.6f f236
* f237 = acc_NE_2025; expected 915753.6666666666
quietly summarize value if role == "c_NE_2025"
scalar f237 = r(mean)
display "acc_NE_2025 = " %20.6f f237
* f238 = per_NE_2025; expected 11.670631971261558
scalar f238 = f236/f237
display "per_NE_2025 = " %20.6f f238
* f239 = pct_NE; expected 5.746213615499385
scalar f239 = (f236/f233-1)*100
display "pct_NE = " %20.6f f239
* f240 = per_pct_NE; expected -7.4934595524067005
scalar f240 = (f238/f235-1)*100
display "per_pct_NE = " %20.6f f240
* f241 = mwh_NH_2010; expected 4485468.99
quietly summarize value if role == "s_NH_2010"
scalar f241 = r(sum)
display "mwh_NH_2010 = " %20.6f f241
* f242 = acc_NH_2010; expected 597409.0
quietly summarize value if role == "c_NH_2010"
scalar f242 = r(mean)
display "acc_NH_2010 = " %20.6f f242
* f243 = per_NH_2010; expected 7.508204580111783
scalar f243 = f241/f242
display "per_NH_2010 = " %20.6f f243
* f244 = mwh_NH_2025; expected 5053198.02
quietly summarize value if role == "s_NH_2025"
scalar f244 = r(sum)
display "mwh_NH_2025 = " %20.6f f244
* f245 = acc_NH_2025; expected 658104.0833333334
quietly summarize value if role == "c_NH_2025"
scalar f245 = r(mean)
display "acc_NH_2025 = " %20.6f f245
* f246 = per_NH_2025; expected 7.678417666709001
scalar f246 = f244/f245
display "per_NH_2025 = " %20.6f f246
* f247 = pct_NH; expected 12.657071785931562
scalar f247 = (f244/f241-1)*100
display "pct_NH = " %20.6f f247
* f248 = per_pct_NH; expected 2.2670278197811866
scalar f248 = (f246/f243-1)*100
display "per_pct_NH = " %20.6f f248
* f249 = mwh_NJ_2010; expected 30307268.03
quietly summarize value if role == "s_NJ_2010"
scalar f249 = r(sum)
display "mwh_NJ_2010 = " %20.6f f249
* f250 = acc_NJ_2010; expected 3454839.5
quietly summarize value if role == "c_NJ_2010"
scalar f250 = r(mean)
display "acc_NJ_2010 = " %20.6f f250
* f251 = per_NJ_2010; expected 8.77240984132548
scalar f251 = f249/f250
display "per_NJ_2010 = " %20.6f f251
* f252 = mwh_NJ_2025; expected 30403688.0
quietly summarize value if role == "s_NJ_2025"
scalar f252 = r(sum)
display "mwh_NJ_2025 = " %20.6f f252
* f253 = acc_NJ_2025; expected 3782912.25
quietly summarize value if role == "c_NJ_2025"
scalar f253 = r(mean)
display "acc_NJ_2025 = " %20.6f f253
* f254 = per_NJ_2025; expected 8.037111619493684
scalar f254 = f252/f253
display "per_NJ_2025 = " %20.6f f254
* f255 = pct_NJ; expected 0.318141410517625
scalar f255 = (f252/f249-1)*100
display "pct_NJ = " %20.6f f255
* f256 = per_pct_NJ; expected -8.38194105304928
scalar f256 = (f254/f251-1)*100
display "per_pct_NJ = " %20.6f f256
* f257 = mwh_NM_2010; expected 6752473.01
quietly summarize value if role == "s_NM_2010"
scalar f257 = r(sum)
display "mwh_NM_2010 = " %20.6f f257
* f258 = acc_NM_2010; expected 853807.5
quietly summarize value if role == "c_NM_2010"
scalar f258 = r(mean)
display "acc_NM_2010 = " %20.6f f258
* f259 = per_NM_2010; expected 7.908659750587808
scalar f259 = f257/f258
display "per_NM_2010 = " %20.6f f259
* f260 = mwh_NM_2025; expected 7239364.01
quietly summarize value if role == "s_NM_2025"
scalar f260 = r(sum)
display "mwh_NM_2025 = " %20.6f f260
* f261 = acc_NM_2025; expected 946306.25
quietly summarize value if role == "c_NM_2025"
scalar f261 = r(mean)
display "acc_NM_2025 = " %20.6f f261
* f262 = per_NM_2025; expected 7.650128074288847
scalar f262 = f260/f261
display "per_NM_2025 = " %20.6f f262
* f263 = pct_NM; expected 7.210558254419452
scalar f263 = (f260/f257-1)*100
display "pct_NM = " %20.6f f263
* f264 = per_pct_NM; expected -3.2689695150906695
scalar f264 = (f262/f259-1)*100
display "per_pct_NM = " %20.6f f264
* f265 = mwh_NV_2010; expected 11614669.01
quietly summarize value if role == "s_NV_2010"
scalar f265 = r(sum)
display "mwh_NV_2010 = " %20.6f f265
* f266 = acc_NV_2010; expected 1058517.8333333333
quietly summarize value if role == "c_NV_2010"
scalar f266 = r(mean)
display "acc_NV_2010 = " %20.6f f266
* f267 = per_NV_2010; expected 10.972577545930182
scalar f267 = f265/f266
display "per_NV_2010 = " %20.6f f267
* f268 = mwh_NV_2025; expected 13905209.02
quietly summarize value if role == "s_NV_2025"
scalar f268 = r(sum)
display "mwh_NV_2025 = " %20.6f f268
* f269 = acc_NV_2025; expected 1335578.1666666667
quietly summarize value if role == "c_NV_2025"
scalar f269 = r(mean)
display "acc_NV_2025 = " %20.6f f269
* f270 = per_NV_2025; expected 10.41137790886818
scalar f270 = f268/f269
display "per_NV_2025 = " %20.6f f270
* f271 = pct_NV; expected 19.721095866166216
scalar f271 = (f268/f265-1)*100
display "pct_NV = " %20.6f f271
* f272 = per_pct_NV; expected -5.114565239688417
scalar f272 = (f270/f267-1)*100
display "per_pct_NV = " %20.6f f272
* f273 = mwh_NY_2010; expected 50945648.0
quietly summarize value if role == "s_NY_2010"
scalar f273 = r(sum)
display "mwh_NY_2010 = " %20.6f f273
* f274 = acc_NY_2010; expected 6954906.25
quietly summarize value if role == "c_NY_2010"
scalar f274 = r(mean)
display "acc_NY_2010 = " %20.6f f274
* f275 = per_NY_2010; expected 7.325137991615631
scalar f275 = f273/f274
display "per_NY_2010 = " %20.6f f275
* f276 = mwh_NY_2025; expected 52505369.04
quietly summarize value if role == "s_NY_2025"
scalar f276 = r(sum)
display "mwh_NY_2025 = " %20.6f f276
* f277 = acc_NY_2025; expected 7462706.916666667
quietly summarize value if role == "c_NY_2025"
scalar f277 = r(mean)
display "acc_NY_2025 = " %20.6f f277
* f278 = per_NY_2025; expected 7.03570026617799
scalar f278 = f276/f277
display "per_NY_2025 = " %20.6f f278
* f279 = pct_NY; expected 3.0615393095009713
scalar f279 = (f276/f273-1)*100
display "pct_NY = " %20.6f f279
* f280 = per_pct_NY; expected -3.9512938291255684
scalar f280 = (f278/f275-1)*100
display "per_pct_NY = " %20.6f f280
* f281 = mwh_OH_2010; expected 54474377.0
quietly summarize value if role == "s_OH_2010"
scalar f281 = r(sum)
display "mwh_OH_2010 = " %20.6f f281
* f282 = acc_OH_2010; expected 4877214.083333333
quietly summarize value if role == "c_OH_2010"
scalar f282 = r(mean)
display "acc_OH_2010 = " %20.6f f282
* f283 = per_OH_2010; expected 11.169158472282906
scalar f283 = f281/f282
display "per_OH_2010 = " %20.6f f283
* f284 = mwh_OH_2025; expected 54014836.019999996
quietly summarize value if role == "s_OH_2025"
scalar f284 = r(sum)
display "mwh_OH_2025 = " %20.6f f284
* f285 = acc_OH_2025; expected 5149875.583333333
quietly summarize value if role == "c_OH_2025"
scalar f285 = r(mean)
display "acc_OH_2025 = " %20.6f f285
* f286 = per_OH_2025; expected 10.4885710627281
scalar f286 = f284/f285
display "per_OH_2025 = " %20.6f f286
* f287 = pct_OH; expected -0.8435910703485483
scalar f287 = (f284/f281-1)*100
display "pct_OH = " %20.6f f287
* f288 = per_pct_OH; expected -6.093452888538852
scalar f288 = (f286/f283-1)*100
display "per_pct_OH = " %20.6f f288
* f289 = mwh_OK_2010; expected 23688861.02
quietly summarize value if role == "s_OK_2010"
scalar f289 = r(sum)
display "mwh_OK_2010 = " %20.6f f289
* f290 = acc_OK_2010; expected 1660645.5833333333
quietly summarize value if role == "c_OK_2010"
scalar f290 = r(mean)
display "acc_OK_2010 = " %20.6f f290
* f291 = per_OK_2010; expected 14.26485052424642
scalar f291 = f289/f290
display "per_OK_2010 = " %20.6f f291
* f292 = mwh_OK_2025; expected 24229540.03
quietly summarize value if role == "s_OK_2025"
scalar f292 = r(sum)
display "mwh_OK_2025 = " %20.6f f292
* f293 = acc_OK_2025; expected 1897460.3333333333
quietly summarize value if role == "c_OK_2025"
scalar f293 = r(mean)
display "acc_OK_2025 = " %20.6f f293
* f294 = per_OK_2025; expected 12.769457998331456
scalar f294 = f292/f293
display "per_OK_2025 = " %20.6f f294
* f295 = pct_OK; expected 2.2824187686504516
scalar f295 = (f292/f289-1)*100
display "pct_OK = " %20.6f f295
* f296 = per_pct_OK; expected -10.483057802626094
scalar f296 = (f294/f291-1)*100
display "per_pct_OK = " %20.6f f296
* f297 = mwh_OR_2010; expected 18838666.009999998
quietly summarize value if role == "s_OR_2010"
scalar f297 = r(sum)
display "mwh_OR_2010 = " %20.6f f297
* f298 = acc_OR_2010; expected 1629074.8333333333
quietly summarize value if role == "c_OR_2010"
scalar f298 = r(mean)
display "acc_OR_2010 = " %20.6f f298
* f299 = per_OR_2010; expected 11.564027400419194
scalar f299 = f297/f298
display "per_OR_2010 = " %20.6f f299
* f300 = mwh_OR_2025; expected 19630147.990000002
quietly summarize value if role == "s_OR_2025"
scalar f300 = r(sum)
display "mwh_OR_2025 = " %20.6f f300
* f301 = acc_OR_2025; expected 1889289.0833333333
quietly summarize value if role == "c_OR_2025"
scalar f301 = r(mean)
display "acc_OR_2025 = " %20.6f f301
* f302 = per_OR_2025; expected 10.390229935254748
scalar f302 = f300/f301
display "per_OR_2025 = " %20.6f f302
* f303 = pct_OR; expected 4.201369563958868
scalar f303 = (f300/f297-1)*100
display "pct_OR = " %20.6f f303
* f304 = per_pct_OR; expected -10.150420995386922
scalar f304 = (f302/f299-1)*100
display "per_pct_OR = " %20.6f f304
* f305 = mwh_PA_2010; expected 55252837.01
quietly summarize value if role == "s_PA_2010"
scalar f305 = r(sum)
display "mwh_PA_2010 = " %20.6f f305
* f306 = acc_PA_2010; expected 5244273.5
quietly summarize value if role == "c_PA_2010"
scalar f306 = r(mean)
display "acc_PA_2010 = " %20.6f f306
* f307 = per_PA_2010; expected 10.535842001756773
scalar f307 = f305/f306
display "per_PA_2010 = " %20.6f f307
* f308 = mwh_PA_2025; expected 56056917.019999996
quietly summarize value if role == "s_PA_2025"
scalar f308 = r(sum)
display "mwh_PA_2025 = " %20.6f f308
* f309 = acc_PA_2025; expected 5565990.0
quietly summarize value if role == "c_PA_2025"
scalar f309 = r(mean)
display "acc_PA_2025 = " %20.6f f309
* f310 = per_PA_2025; expected 10.071329093296969
scalar f310 = f308/f309
display "per_PA_2025 = " %20.6f f310
* f311 = pct_PA; expected 1.4552737081255485
scalar f311 = (f308/f305-1)*100
display "pct_PA = " %20.6f f311
* f312 = per_pct_PA; expected -4.408882634936539
scalar f312 = (f310/f307-1)*100
display "per_pct_PA = " %20.6f f312
* f313 = mwh_RI_2010; expected 3117808.02
quietly summarize value if role == "s_RI_2010"
scalar f313 = r(sum)
display "mwh_RI_2010 = " %20.6f f313
* f314 = acc_RI_2010; expected 430623.25
quietly summarize value if role == "c_RI_2010"
scalar f314 = r(mean)
display "acc_RI_2010 = " %20.6f f314
* f315 = per_RI_2010; expected 7.2402222128043485
scalar f315 = f313/f314
display "per_RI_2010 = " %20.6f f315
* f316 = mwh_RI_2025; expected 3134178.0100000002
quietly summarize value if role == "s_RI_2025"
scalar f316 = r(sum)
display "mwh_RI_2025 = " %20.6f f316
* f317 = acc_RI_2025; expected 464880.0
quietly summarize value if role == "c_RI_2025"
scalar f317 = r(mean)
display "acc_RI_2025 = " %20.6f f317
* f318 = per_RI_2025; expected 6.741907610566168
scalar f318 = f316/f317
display "per_RI_2025 = " %20.6f f318
* f319 = pct_RI; expected 0.5250480432082538
scalar f319 = (f316/f313-1)*100
display "pct_RI = " %20.6f f319
* f320 = per_pct_RI; expected -6.882587130501472
scalar f320 = (f318/f315-1)*100
display "per_pct_RI = " %20.6f f320
* f321 = mwh_SC_2010; expected 32852086.01
quietly summarize value if role == "s_SC_2010"
scalar f321 = r(sum)
display "mwh_SC_2010 = " %20.6f f321
* f322 = acc_SC_2010; expected 2089299.25
quietly summarize value if role == "c_SC_2010"
scalar f322 = r(mean)
display "acc_SC_2010 = " %20.6f f322
* f323 = per_SC_2010; expected 15.72397348536836
scalar f323 = f321/f322
display "per_SC_2010 = " %20.6f f323
* f324 = mwh_SC_2025; expected 33649192.01
quietly summarize value if role == "s_SC_2025"
scalar f324 = r(sum)
display "mwh_SC_2025 = " %20.6f f324
* f325 = acc_SC_2025; expected 2629290.0
quietly summarize value if role == "c_SC_2025"
scalar f325 = r(mean)
display "acc_SC_2025 = " %20.6f f325
* f326 = per_SC_2025; expected 12.797824511560155
scalar f326 = f324/f325
display "per_SC_2025 = " %20.6f f326
* f327 = pct_SC; expected 2.4263482074087017
scalar f327 = (f324/f321-1)*100
display "pct_SC = " %20.6f f327
* f328 = per_pct_SC; expected -18.609475375490025
scalar f328 = (f326/f323-1)*100
display "per_pct_SC = " %20.6f f328
* f329 = mwh_SD_2010; expected 4628123.03
quietly summarize value if role == "s_SD_2010"
scalar f329 = r(sum)
display "mwh_SD_2010 = " %20.6f f329
* f330 = acc_SD_2010; expected 370564.8333333333
quietly summarize value if role == "c_SD_2010"
scalar f330 = r(mean)
display "acc_SD_2010 = " %20.6f f330
* f331 = per_SD_2010; expected 12.489374634847975
scalar f331 = f329/f330
display "per_SD_2010 = " %20.6f f331
* f332 = mwh_SD_2025; expected 5266829.01
quietly summarize value if role == "s_SD_2025"
scalar f332 = r(sum)
display "mwh_SD_2025 = " %20.6f f332
* f333 = acc_SD_2025; expected 446015.0
quietly summarize value if role == "c_SD_2025"
scalar f333 = r(mean)
display "acc_SD_2025 = " %20.6f f333
* f334 = per_SD_2025; expected 11.808636503256617
scalar f334 = f332/f333
display "per_SD_2025 = " %20.6f f334
* f335 = pct_SD; expected 13.800540215976053
scalar f335 = (f332/f329-1)*100
display "pct_SD = " %20.6f f335
* f336 = per_pct_SD; expected -5.450538169396857
scalar f336 = (f334/f331-1)*100
display "per_pct_SD = " %20.6f f336
* f337 = mwh_TN_2010; expected 45191027.01
quietly summarize value if role == "s_TN_2010"
scalar f337 = r(sum)
display "mwh_TN_2010 = " %20.6f f337
* f338 = acc_TN_2010; expected 2704050.8333333335
quietly summarize value if role == "c_TN_2010"
scalar f338 = r(mean)
display "acc_TN_2010 = " %20.6f f338
* f339 = per_TN_2010; expected 16.712343737374265
scalar f339 = f337/f338
display "per_TN_2010 = " %20.6f f339
* f340 = mwh_TN_2025; expected 45320108.0
quietly summarize value if role == "s_TN_2025"
scalar f340 = r(sum)
display "mwh_TN_2025 = " %20.6f f340
* f341 = acc_TN_2025; expected 3199487.6666666665
quietly summarize value if role == "c_TN_2025"
scalar f341 = r(mean)
display "acc_TN_2025 = " %20.6f f341
* f342 = per_TN_2025; expected 14.164801593755168
scalar f342 = f340/f341
display "per_TN_2025 = " %20.6f f342
* f343 = pct_TN; expected 0.2856341148685049
scalar f343 = (f340/f337-1)*100
display "pct_TN = " %20.6f f343
* f344 = per_pct_TN; expected -15.243476221243347
scalar f344 = (f342/f339-1)*100
display "per_pct_TN = " %20.6f f344
* f345 = mwh_TX_2010; expected 137161401.99
quietly summarize value if role == "s_TX_2010"
scalar f345 = r(sum)
display "mwh_TX_2010 = " %20.6f f345
* f346 = acc_TX_2010; expected 9536767.416666666
quietly summarize value if role == "c_TX_2010"
scalar f346 = r(mean)
display "acc_TX_2010 = " %20.6f f346
* f347 = per_TX_2010; expected 14.382378849912362
scalar f347 = f345/f346
display "per_TX_2010 = " %20.6f f347
* f348 = mwh_TX_2025; expected 170458129.01
quietly summarize value if role == "s_TX_2025"
scalar f348 = r(sum)
display "mwh_TX_2025 = " %20.6f f348
* f349 = acc_TX_2025; expected 12794150.333333334
quietly summarize value if role == "c_TX_2025"
scalar f349 = r(mean)
display "acc_TX_2025 = " %20.6f f349
* f350 = per_TX_2025; expected 13.323130068738966
scalar f350 = f348/f349
display "per_TX_2025 = " %20.6f f350
* f351 = pct_TX; expected 24.275580839008583
scalar f351 = (f348/f345-1)*100
display "pct_TX = " %20.6f f351
* f352 = per_pct_TX; expected -7.364906683568906
scalar f352 = (f350/f347-1)*100
display "per_pct_TX = " %20.6f f352
* f353 = mwh_UT_2010; expected 8834230.01
quietly summarize value if role == "s_UT_2010"
scalar f353 = r(sum)
display "mwh_UT_2010 = " %20.6f f353
* f354 = acc_UT_2010; expected 936600.0833333334
quietly summarize value if role == "c_UT_2010"
scalar f354 = r(mean)
display "acc_UT_2010 = " %20.6f f354
* f355 = per_UT_2010; expected 9.43223278238373
scalar f355 = f353/f354
display "per_UT_2010 = " %20.6f f355
* f356 = mwh_UT_2025; expected 11922485.01
quietly summarize value if role == "s_UT_2025"
scalar f356 = r(sum)
display "mwh_UT_2025 = " %20.6f f356
* f357 = acc_UT_2025; expected 1305509.9166666667
quietly summarize value if role == "c_UT_2025"
scalar f357 = r(mean)
display "acc_UT_2025 = " %20.6f f357
* f358 = per_UT_2025; expected 9.132435424497924
scalar f358 = f356/f357
display "per_UT_2025 = " %20.6f f358
* f359 = pct_UT; expected 34.95782876950473
scalar f359 = (f356/f353-1)*100
display "pct_UT = " %20.6f f359
* f360 = per_pct_UT; expected -3.178434680341302
scalar f360 = (f358/f355-1)*100
display "per_pct_UT = " %20.6f f360
* f361 = mwh_VA_2010; expected 48438958.019999996
quietly summarize value if role == "s_VA_2010"
scalar f361 = r(sum)
display "mwh_VA_2010 = " %20.6f f361
* f362 = acc_VA_2010; expected 3258963.75
quietly summarize value if role == "c_VA_2010"
scalar f362 = r(mean)
display "acc_VA_2010 = " %20.6f f362
* f363 = per_VA_2010; expected 14.863300648864227
scalar f363 = f361/f362
display "per_VA_2010 = " %20.6f f363
* f364 = mwh_VA_2025; expected 47172714.01
quietly summarize value if role == "s_VA_2025"
scalar f364 = r(sum)
display "mwh_VA_2025 = " %20.6f f364
* f365 = acc_VA_2025; expected 3684498.5
quietly summarize value if role == "c_VA_2025"
scalar f365 = r(mean)
display "acc_VA_2025 = " %20.6f f365
* f366 = per_VA_2025; expected 12.803021635101764
scalar f366 = f364/f365
display "per_VA_2025 = " %20.6f f366
* f367 = pct_VA; expected -2.6141024946845004
scalar f367 = (f364/f361-1)*100
display "pct_VA = " %20.6f f367
* f368 = per_pct_VA; expected -13.8615174545359
scalar f368 = (f366/f363-1)*100
display "per_pct_VA = " %20.6f f368
* f369 = mwh_VT_2010; expected 2127934.99
quietly summarize value if role == "s_VT_2010"
scalar f369 = r(sum)
display "mwh_VT_2010 = " %20.6f f369
* f370 = acc_VT_2010; expected 307836.5833333333
quietly summarize value if role == "c_VT_2010"
scalar f370 = r(mean)
display "acc_VT_2010 = " %20.6f f370
* f371 = per_VT_2010; expected 6.912547452801664
scalar f371 = f369/f370
display "per_VT_2010 = " %20.6f f371
* f372 = mwh_VT_2025; expected 2228407.0
quietly summarize value if role == "s_VT_2025"
scalar f372 = r(sum)
display "mwh_VT_2025 = " %20.6f f372
* f373 = acc_VT_2025; expected 313954.25
quietly summarize value if role == "c_VT_2025"
scalar f373 = r(mean)
display "acc_VT_2025 = " %20.6f f373
* f374 = per_VT_2025; expected 7.09787174405188
scalar f374 = f372/f373
display "per_VT_2025 = " %20.6f f374
* f375 = pct_VT; expected 4.721573284529712
scalar f375 = (f372/f369-1)*100
display "pct_VT = " %20.6f f375
* f376 = per_pct_VT; expected 2.6809840006972285
scalar f376 = (f374/f371-1)*100
display "per_pct_VT = " %20.6f f376
* f377 = mwh_WA_2010; expected 34906926.01
quietly summarize value if role == "s_WA_2010"
scalar f377 = r(sum)
display "mwh_WA_2010 = " %20.6f f377
* f378 = acc_WA_2010; expected 2825278.8333333335
quietly summarize value if role == "c_WA_2010"
scalar f378 = r(mean)
display "acc_WA_2010 = " %20.6f f378
* f379 = per_WA_2010; expected 12.35521450065725
scalar f379 = f377/f378
display "per_WA_2010 = " %20.6f f379
* f380 = mwh_WA_2025; expected 38623803.99
quietly summarize value if role == "s_WA_2025"
scalar f380 = r(sum)
display "mwh_WA_2025 = " %20.6f f380
* f381 = acc_WA_2025; expected 3407720.5833333335
quietly summarize value if role == "c_WA_2025"
scalar f381 = r(mean)
display "acc_WA_2025 = " %20.6f f381
* f382 = per_WA_2025; expected 11.33420509266617
scalar f382 = f380/f381
display "per_WA_2025 = " %20.6f f382
* f383 = pct_WA; expected 10.647967050823116
scalar f383 = (f380/f377-1)*100
display "pct_WA = " %20.6f f383
* f384 = per_pct_WA; expected -8.26379346094529
scalar f384 = (f382/f379-1)*100
display "per_pct_WA = " %20.6f f384
* f385 = mwh_WI_2010; expected 22299492.990000002
quietly summarize value if role == "s_WI_2010"
scalar f385 = r(sum)
display "mwh_WI_2010 = " %20.6f f385
* f386 = acc_WI_2010; expected 2594695.4166666665
quietly summarize value if role == "c_WI_2010"
scalar f386 = r(mean)
display "acc_WI_2010 = " %20.6f f386
* f387 = per_WI_2010; expected 8.594262296361375
scalar f387 = f385/f386
display "per_WI_2010 = " %20.6f f387
* f388 = mwh_WI_2025; expected 22954686.0
quietly summarize value if role == "s_WI_2025"
scalar f388 = r(sum)
display "mwh_WI_2025 = " %20.6f f388
* f389 = acc_WI_2025; expected 2867569.25
quietly summarize value if role == "c_WI_2025"
scalar f389 = r(mean)
display "acc_WI_2025 = " %20.6f f389
* f390 = per_WI_2025; expected 8.004928215770203
scalar f390 = f388/f389
display "per_WI_2025 = " %20.6f f390
* f391 = pct_WI; expected 2.9381520480928014
scalar f391 = (f388/f385-1)*100
display "pct_WI = " %20.6f f391
* f392 = per_pct_WI; expected -6.857296883301823
scalar f392 = (f390/f387-1)*100
display "per_pct_WI = " %20.6f f392
* f393 = mwh_WV_2010; expected 12442583.0
quietly summarize value if role == "s_WV_2010"
scalar f393 = r(sum)
display "mwh_WV_2010 = " %20.6f f393
* f394 = acc_WV_2010; expected 867947.3333333334
quietly summarize value if role == "c_WV_2010"
scalar f394 = r(mean)
display "acc_WV_2010 = " %20.6f f394
* f395 = per_WV_2010; expected 14.335642869267797
scalar f395 = f393/f394
display "per_WV_2010 = " %20.6f f395
* f396 = mwh_WV_2025; expected 11161711.01
quietly summarize value if role == "s_WV_2025"
scalar f396 = r(sum)
display "mwh_WV_2025 = " %20.6f f396
* f397 = acc_WV_2025; expected 866816.6666666666
quietly summarize value if role == "c_WV_2025"
scalar f397 = r(mean)
display "acc_WV_2025 = " %20.6f f397
* f398 = per_WV_2025; expected 12.876668665038743
scalar f398 = f396/f397
display "per_WV_2025 = " %20.6f f398
* f399 = pct_WV; expected -10.294261167476238
scalar f399 = (f396/f393-1)*100
display "pct_WV = " %20.6f f399
* f400 = per_pct_WV; expected -10.17724993245157
scalar f400 = (f398/f395-1)*100
display "per_pct_WV = " %20.6f f400
* f401 = mwh_WY_2010; expected 2727200.99
quietly summarize value if role == "s_WY_2010"
scalar f401 = r(sum)
display "mwh_WY_2010 = " %20.6f f401
* f402 = acc_WY_2010; expected 257447.58333333334
quietly summarize value if role == "c_WY_2010"
scalar f402 = r(mean)
display "acc_WY_2010 = " %20.6f f402
* f403 = per_WY_2010; expected 10.593228161978605
scalar f403 = f401/f402
display "per_WY_2010 = " %20.6f f403
* f404 = mwh_WY_2025; expected 2930750.99
quietly summarize value if role == "s_WY_2025"
scalar f404 = r(sum)
display "mwh_WY_2025 = " %20.6f f404
* f405 = acc_WY_2025; expected 292566.1666666667
quietly summarize value if role == "c_WY_2025"
scalar f405 = r(mean)
display "acc_WY_2025 = " %20.6f f405
* f406 = per_WY_2025; expected 10.017395460969798
scalar f406 = f404/f405
display "per_WY_2025 = " %20.6f f406
* f407 = pct_WY; expected 7.463696322580171
scalar f407 = (f404/f401-1)*100
display "pct_WY = " %20.6f f407
* f408 = per_pct_WY; expected -5.435856683193096
scalar f408 = (f406/f403-1)*100
display "per_pct_WY = " %20.6f f408
* f409 = mwh_US_2010; expected 1445708402.93
quietly summarize value if role == "s_US_2010"
scalar f409 = r(sum)
display "mwh_US_2010 = " %20.6f f409
* f410 = acc_US_2010; expected 125717766.5
quietly summarize value if role == "c_US_2010"
scalar f410 = r(mean)
display "acc_US_2010 = " %20.6f f410
* f411 = per_US_2010; expected 11.499634802452524
scalar f411 = f409/f410
display "per_US_2010 = " %20.6f f411
* f412 = mwh_US_2025; expected 1519150969.1
quietly summarize value if role == "s_US_2025"
scalar f412 = r(sum)
display "mwh_US_2025 = " %20.6f f412
* f413 = acc_US_2025; expected 144800862.0
quietly summarize value if role == "c_US_2025"
scalar f413 = r(mean)
display "acc_US_2025 = " %20.6f f413
* f414 = per_US_2025; expected 10.491311640810535
scalar f414 = f412/f413
display "per_US_2025 = " %20.6f f414
* f415 = pct_US; expected 5.080040070401104
scalar f415 = (f412/f409-1)*100
display "pct_US = " %20.6f f415
* f416 = per_pct_US; expected -8.768305941567334
scalar f416 = (f414/f411-1)*100
display "per_pct_US = " %20.6f f416
