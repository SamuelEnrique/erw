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
* f9 = mwh_AK_2015; expected 2044184.01
quietly summarize value if role == "s_AK_2015"
scalar f9 = r(sum)
display "mwh_AK_2015 = " %20.6f f9
* f10 = acc_AK_2015; expected 282282.8333333333
quietly summarize value if role == "c_AK_2015"
scalar f10 = r(mean)
display "acc_AK_2015 = " %20.6f f10
* f11 = per_AK_2015; expected 7.2416164520572455
scalar f11 = f9/f10
display "per_AK_2015 = " %20.6f f11
* f12 = per_pct15_AK; expected -6.587356667524902
scalar f12 = (f6/f11-1)*100
display "per_pct15_AK = " %20.6f f12
* f13 = mwh_AL_2010; expected 35529292.01
quietly summarize value if role == "s_AL_2010"
scalar f13 = r(sum)
display "mwh_AL_2010 = " %20.6f f13
* f14 = acc_AL_2010; expected 2138905.3333333335
quietly summarize value if role == "c_AL_2010"
scalar f14 = r(mean)
display "acc_AL_2010 = " %20.6f f14
* f15 = per_AL_2010; expected 16.61096985280321
scalar f15 = f13/f14
display "per_AL_2010 = " %20.6f f15
* f16 = mwh_AL_2025; expected 33304290.0
quietly summarize value if role == "s_AL_2025"
scalar f16 = r(sum)
display "mwh_AL_2025 = " %20.6f f16
* f17 = acc_AL_2025; expected 2422978.9166666665
quietly summarize value if role == "c_AL_2025"
scalar f17 = r(mean)
display "acc_AL_2025 = " %20.6f f17
* f18 = per_AL_2025; expected 13.745183571723885
scalar f18 = f16/f17
display "per_AL_2025 = " %20.6f f18
* f19 = pct_AL; expected -6.262443983892929
scalar f19 = (f16/f13-1)*100
display "pct_AL = " %20.6f f19
* f20 = per_pct_AL; expected -17.252371814976854
scalar f20 = (f18/f15-1)*100
display "per_pct_AL = " %20.6f f20
* f21 = mwh_AL_2015; expected 31908530.01
quietly summarize value if role == "s_AL_2015"
scalar f21 = r(sum)
display "mwh_AL_2015 = " %20.6f f21
* f22 = acc_AL_2015; expected 2182614.0833333335
quietly summarize value if role == "c_AL_2015"
scalar f22 = r(mean)
display "acc_AL_2015 = " %20.6f f22
* f23 = per_AL_2015; expected 14.619409933096662
scalar f23 = f21/f22
display "per_AL_2015 = " %20.6f f23
* f24 = per_pct15_AL; expected -5.979901824858402
scalar f24 = (f18/f23-1)*100
display "per_pct15_AL = " %20.6f f24
* f25 = mwh_AR_2010; expected 19230961.02
quietly summarize value if role == "s_AR_2010"
scalar f25 = r(sum)
display "mwh_AR_2010 = " %20.6f f25
* f26 = acc_AR_2010; expected 1322832.5
quietly summarize value if role == "c_AR_2010"
scalar f26 = r(mean)
display "acc_AR_2010 = " %20.6f f26
* f27 = per_AR_2010; expected 14.537714351590243
scalar f27 = f25/f26
display "per_AR_2010 = " %20.6f f27
* f28 = mwh_AR_2025; expected 19246458.01
quietly summarize value if role == "s_AR_2025"
scalar f28 = r(sum)
display "mwh_AR_2025 = " %20.6f f28
* f29 = acc_AR_2025; expected 1491029.0833333333
quietly summarize value if role == "c_AR_2025"
scalar f29 = r(mean)
display "acc_AR_2025 = " %20.6f f29
* f30 = per_AR_2025; expected 12.908170756114808
scalar f30 = f28/f29
display "per_AR_2025 = " %20.6f f30
* f31 = pct_AR; expected 0.08058354433710946
scalar f31 = (f28/f25-1)*100
display "pct_AR = " %20.6f f31
* f32 = per_pct_AR; expected -11.209076998387868
scalar f32 = (f30/f27-1)*100
display "per_pct_AR = " %20.6f f32
* f33 = mwh_AR_2015; expected 18273389.0
quietly summarize value if role == "s_AR_2015"
scalar f33 = r(sum)
display "mwh_AR_2015 = " %20.6f f33
* f34 = acc_AR_2015; expected 1356658.0
quietly summarize value if role == "c_AR_2015"
scalar f34 = r(mean)
display "acc_AR_2015 = " %20.6f f34
* f35 = per_AR_2015; expected 13.469414546628553
scalar f35 = f33/f34
display "per_AR_2015 = " %20.6f f35
* f36 = per_pct15_AR; expected -4.166801671823417
scalar f36 = (f30/f35-1)*100
display "per_pct15_AR = " %20.6f f36
* f37 = mwh_AZ_2010; expected 32448138.01
quietly summarize value if role == "s_AZ_2010"
scalar f37 = r(sum)
display "mwh_AZ_2010 = " %20.6f f37
* f38 = acc_AZ_2010; expected 2554211.6666666665
quietly summarize value if role == "c_AZ_2010"
scalar f38 = r(mean)
display "acc_AZ_2010 = " %20.6f f38
* f39 = per_AZ_2010; expected 12.70377801239391
scalar f39 = f37/f38
display "per_AZ_2010 = " %20.6f f39
* f40 = mwh_AZ_2025; expected 39595028.01
quietly summarize value if role == "s_AZ_2025"
scalar f40 = r(sum)
display "mwh_AZ_2025 = " %20.6f f40
* f41 = acc_AZ_2025; expected 3203579.75
quietly summarize value if role == "c_AZ_2025"
scalar f41 = r(mean)
display "acc_AZ_2025 = " %20.6f f41
* f42 = per_AZ_2025; expected 12.35961989396393
scalar f42 = f40/f41
display "per_AZ_2025 = " %20.6f f42
* f43 = pct_AZ; expected 22.025578163521864
scalar f43 = (f40/f37-1)*100
display "pct_AZ = " %20.6f f43
* f44 = per_pct_AZ; expected -2.7091005376055466
scalar f44 = (f42/f39-1)*100
display "per_pct_AZ = " %20.6f f44
* f45 = mwh_AZ_2015; expected 33167204.98
quietly summarize value if role == "s_AZ_2015"
scalar f45 = r(sum)
display "mwh_AZ_2015 = " %20.6f f45
* f46 = acc_AZ_2015; expected 2689225.3333333335
quietly summarize value if role == "c_AZ_2015"
scalar f46 = r(mean)
display "acc_AZ_2015 = " %20.6f f46
* f47 = per_AZ_2015; expected 12.333367743077435
scalar f47 = f45/f46
display "per_AZ_2015 = " %20.6f f47
* f48 = per_pct15_AZ; expected 0.21285468359792947
scalar f48 = (f42/f47-1)*100
display "per_pct15_AZ = " %20.6f f48
* f49 = mwh_CA_2010; expected 87256946.03
quietly summarize value if role == "s_CA_2010"
scalar f49 = r(sum)
display "mwh_CA_2010 = " %20.6f f49
* f50 = acc_CA_2010; expected 12947912.583333334
quietly summarize value if role == "c_CA_2010"
scalar f50 = r(mean)
display "acc_CA_2010 = " %20.6f f50
* f51 = per_CA_2010; expected 6.739074385033917
scalar f51 = f49/f50
display "per_CA_2010 = " %20.6f f51
* f52 = mwh_CA_2025; expected 85113825.0
quietly summarize value if role == "s_CA_2025"
scalar f52 = r(sum)
display "mwh_CA_2025 = " %20.6f f52
* f53 = acc_CA_2025; expected 14371584.333333334
quietly summarize value if role == "c_CA_2025"
scalar f53 = r(mean)
display "acc_CA_2025 = " %20.6f f53
* f54 = per_CA_2025; expected 5.9223689626611105
scalar f54 = f52/f53
display "per_CA_2025 = " %20.6f f54
* f55 = pct_CA; expected -2.4561036427554694
scalar f55 = (f52/f49-1)*100
display "pct_CA = " %20.6f f55
* f56 = per_pct_CA; expected -12.11895544863757
scalar f56 = (f54/f51-1)*100
display "per_pct_CA = " %20.6f f56
* f57 = mwh_CA_2015; expected 89386373.01
quietly summarize value if role == "s_CA_2015"
scalar f57 = r(sum)
display "mwh_CA_2015 = " %20.6f f57
* f58 = acc_CA_2015; expected 13380682.416666666
quietly summarize value if role == "c_CA_2015"
scalar f58 = r(mean)
display "acc_CA_2015 = " %20.6f f58
* f59 = per_CA_2015; expected 6.680255178813781
scalar f59 = f57/f58
display "per_CA_2015 = " %20.6f f59
* f60 = per_pct15_CA; expected -11.34516864799242
scalar f60 = (f54/f59-1)*100
display "per_pct15_CA = " %20.6f f60
* f61 = mwh_CO_2010; expected 18102386.0
quietly summarize value if role == "s_CO_2010"
scalar f61 = r(sum)
display "mwh_CO_2010 = " %20.6f f61
* f62 = acc_CO_2010; expected 2128503.1666666665
quietly summarize value if role == "c_CO_2010"
scalar f62 = r(mean)
display "acc_CO_2010 = " %20.6f f62
* f63 = per_CO_2010; expected 8.504749386090491
scalar f63 = f61/f62
display "per_CO_2010 = " %20.6f f63
* f64 = mwh_CO_2025; expected 20548680.990000002
quietly summarize value if role == "s_CO_2025"
scalar f64 = r(sum)
display "mwh_CO_2025 = " %20.6f f64
* f65 = acc_CO_2025; expected 2601457.3333333335
quietly summarize value if role == "c_CO_2025"
scalar f65 = r(mean)
display "acc_CO_2025 = " %20.6f f65
* f66 = per_CO_2025; expected 7.898911401199226
scalar f66 = f64/f65
display "per_CO_2025 = " %20.6f f66
* f67 = pct_CO; expected 13.513660519668512
scalar f67 = (f64/f61-1)*100
display "pct_CO = " %20.6f f67
* f68 = per_pct_CO; expected -7.123525425477117
scalar f68 = (f66/f63-1)*100
display "per_pct_CO = " %20.6f f68
* f69 = mwh_CO_2015; expected 18384936.0
quietly summarize value if role == "s_CO_2015"
scalar f69 = r(sum)
display "mwh_CO_2015 = " %20.6f f69
* f70 = acc_CO_2015; expected 2225723.0833333335
quietly summarize value if role == "c_CO_2015"
scalar f70 = r(mean)
display "acc_CO_2015 = " %20.6f f70
* f71 = per_CO_2015; expected 8.260208171299537
scalar f71 = f69/f70
display "per_CO_2015 = " %20.6f f71
* f72 = per_pct15_CO; expected -4.37394267320832
scalar f72 = (f66/f71-1)*100
display "per_pct15_CO = " %20.6f f72
* f73 = mwh_CT_2010; expected 13065275.01
quietly summarize value if role == "s_CT_2010"
scalar f73 = r(sum)
display "mwh_CT_2010 = " %20.6f f73
* f74 = acc_CT_2010; expected 1451806.1666666667
quietly summarize value if role == "c_CT_2010"
scalar f74 = r(mean)
display "acc_CT_2010 = " %20.6f f74
* f75 = per_CT_2010; expected 8.999324641248595
scalar f75 = f73/f74
display "per_CT_2010 = " %20.6f f75
* f76 = mwh_CT_2025; expected 13367238.02
quietly summarize value if role == "s_CT_2025"
scalar f76 = r(sum)
display "mwh_CT_2025 = " %20.6f f76
* f77 = acc_CT_2025; expected 1581524.1666666667
quietly summarize value if role == "c_CT_2025"
scalar f77 = r(mean)
display "acc_CT_2025 = " %20.6f f77
* f78 = per_CT_2025; expected 8.452123781436578
scalar f78 = f76/f77
display "per_CT_2025 = " %20.6f f78
* f79 = pct_CT; expected 2.311187554558791
scalar f79 = (f76/f73-1)*100
display "pct_CT = " %20.6f f79
* f80 = per_pct_CT; expected -6.080465830779236
scalar f80 = (f78/f75-1)*100
display "per_pct_CT = " %20.6f f80
* f81 = mwh_CT_2015; expected 12892862.0
quietly summarize value if role == "s_CT_2015"
scalar f81 = r(sum)
display "mwh_CT_2015 = " %20.6f f81
* f82 = acc_CT_2015; expected 1468956.5833333333
quietly summarize value if role == "c_CT_2015"
scalar f82 = r(mean)
display "acc_CT_2015 = " %20.6f f82
* f83 = per_CT_2015; expected 8.776884317944727
scalar f83 = f81/f82
display "per_CT_2015 = " %20.6f f83
* f84 = per_pct15_CT; expected -3.700180209099513
scalar f84 = (f78/f83-1)*100
display "per_pct15_CT = " %20.6f f84
* f85 = mwh_DC_2010; expected 2123312.02
quietly summarize value if role == "s_DC_2010"
scalar f85 = r(sum)
display "mwh_DC_2010 = " %20.6f f85
* f86 = acc_DC_2010; expected 227549.16666666666
quietly summarize value if role == "c_DC_2010"
scalar f86 = r(mean)
display "acc_DC_2010 = " %20.6f f86
* f87 = per_DC_2010; expected 9.33122301041167
scalar f87 = f85/f86
display "per_DC_2010 = " %20.6f f87
* f88 = mwh_DC_2025; expected 2489890.02
quietly summarize value if role == "s_DC_2025"
scalar f88 = r(sum)
display "mwh_DC_2025 = " %20.6f f88
* f89 = acc_DC_2025; expected 324762.25
quietly summarize value if role == "c_DC_2025"
scalar f89 = r(mean)
display "acc_DC_2025 = " %20.6f f89
* f90 = per_DC_2025; expected 7.666808626926313
scalar f90 = f88/f89
display "per_DC_2025 = " %20.6f f90
* f91 = pct_DC; expected 17.26444331059738
scalar f91 = (f88/f85-1)*100
display "pct_DC = " %20.6f f91
* f92 = per_pct_DC; expected -17.837044314857998
scalar f92 = (f90/f87-1)*100
display "per_pct_DC = " %20.6f f92
* f93 = mwh_DC_2015; expected 2497559.02
quietly summarize value if role == "s_DC_2015"
scalar f93 = r(sum)
display "mwh_DC_2015 = " %20.6f f93
* f94 = acc_DC_2015; expected 247468.75
quietly summarize value if role == "c_DC_2015"
scalar f94 = r(mean)
display "acc_DC_2015 = " %20.6f f94
* f95 = per_DC_2015; expected 10.092421851243843
scalar f95 = f93/f94
display "per_DC_2015 = " %20.6f f95
* f96 = per_pct15_DC; expected -24.034005514925884
scalar f96 = (f90/f95-1)*100
display "per_pct15_DC = " %20.6f f96
* f97 = mwh_DE_2010; expected 4759973.01
quietly summarize value if role == "s_DE_2010"
scalar f97 = r(sum)
display "mwh_DE_2010 = " %20.6f f97
* f98 = acc_DE_2010; expected 396113.4166666667
quietly summarize value if role == "c_DE_2010"
scalar f98 = r(mean)
display "acc_DE_2010 = " %20.6f f98
* f99 = per_DE_2010; expected 12.0166922142038
scalar f99 = f97/f98
display "per_DE_2010 = " %20.6f f99
* f100 = mwh_DE_2025; expected 5320069.01
quietly summarize value if role == "s_DE_2025"
scalar f100 = r(sum)
display "mwh_DE_2025 = " %20.6f f100
* f101 = acc_DE_2025; expected 481800.8333333333
quietly summarize value if role == "c_DE_2025"
scalar f101 = r(mean)
display "acc_DE_2025 = " %20.6f f101
* f102 = per_DE_2025; expected 11.042050245519846
scalar f102 = f100/f101
display "per_DE_2025 = " %20.6f f102
* f103 = pct_DE; expected 11.7667894087492
scalar f103 = (f100/f97-1)*100
display "pct_DE = " %20.6f f103
* f104 = per_pct_DE; expected -8.110734229607065
scalar f104 = (f102/f99-1)*100
display "per_pct_DE = " %20.6f f104
* f105 = mwh_DE_2015; expected 4848997.98
quietly summarize value if role == "s_DE_2015"
scalar f105 = r(sum)
display "mwh_DE_2015 = " %20.6f f105
* f106 = acc_DE_2015; expected 413444.3333333333
quietly summarize value if role == "c_DE_2015"
scalar f106 = r(mean)
display "acc_DE_2015 = " %20.6f f106
* f107 = per_DE_2015; expected 11.728297110534028
scalar f107 = f105/f106
display "per_DE_2015 = " %20.6f f107
* f108 = per_pct15_DE; expected -5.851206347746885
scalar f108 = (f102/f107-1)*100
display "per_pct15_DE = " %20.6f f108
* f109 = mwh_FL_2010; expected 122244649.99
quietly summarize value if role == "s_FL_2010"
scalar f109 = r(sum)
display "mwh_FL_2010 = " %20.6f f109
* f110 = acc_FL_2010; expected 8529202.166666666
quietly summarize value if role == "c_FL_2010"
scalar f110 = r(mean)
display "acc_FL_2010 = " %20.6f f110
* f111 = per_FL_2010; expected 14.33248357832922
scalar f111 = f109/f110
display "per_FL_2010 = " %20.6f f111
* f112 = mwh_FL_2025; expected 141435638.99
quietly summarize value if role == "s_FL_2025"
scalar f112 = r(sum)
display "mwh_FL_2025 = " %20.6f f112
* f113 = acc_FL_2025; expected 10682968.5
quietly summarize value if role == "c_FL_2025"
scalar f113 = r(mean)
display "acc_FL_2025 = " %20.6f f113
* f114 = per_FL_2025; expected 13.239357486638664
scalar f114 = f112/f113
display "per_FL_2025 = " %20.6f f114
* f115 = pct_FL; expected 15.69883753732364
scalar f115 = (f112/f109-1)*100
display "pct_FL = " %20.6f f115
* f116 = per_pct_FL; expected -7.626913268146829
scalar f116 = (f114/f111-1)*100
display "per_pct_FL = " %20.6f f116
* f117 = mwh_FL_2015; expected 122759472.01
quietly summarize value if role == "s_FL_2015"
scalar f117 = r(sum)
display "mwh_FL_2015 = " %20.6f f117
* f118 = acc_FL_2015; expected 8963967.333333334
quietly summarize value if role == "c_FL_2015"
scalar f118 = r(mean)
display "acc_FL_2015 = " %20.6f f118
* f119 = per_FL_2015; expected 13.69477012187535
scalar f119 = f117/f118
display "per_FL_2015 = " %20.6f f119
* f120 = per_pct15_FL; expected -3.3254492859959295
scalar f120 = (f114/f119-1)*100
display "per_pct15_FL = " %20.6f f120
* f121 = mwh_GA_2010; expected 61554497.98
quietly summarize value if role == "s_GA_2010"
scalar f121 = r(sum)
display "mwh_GA_2010 = " %20.6f f121
* f122 = acc_GA_2010; expected 4054134.1666666665
quietly summarize value if role == "c_GA_2010"
scalar f122 = r(mean)
display "acc_GA_2010 = " %20.6f f122
* f123 = per_GA_2010; expected 15.183142799294794
scalar f123 = f121/f122
display "per_GA_2010 = " %20.6f f123
* f124 = mwh_GA_2025; expected 62917702.99
quietly summarize value if role == "s_GA_2025"
scalar f124 = r(sum)
display "mwh_GA_2025 = " %20.6f f124
* f125 = acc_GA_2025; expected 4870225.583333333
quietly summarize value if role == "c_GA_2025"
scalar f125 = r(mean)
display "acc_GA_2025 = " %20.6f f125
* f126 = per_GA_2025; expected 12.918847785062388
scalar f126 = f124/f125
display "per_GA_2025 = " %20.6f f126
* f127 = pct_GA; expected 2.2146310257341817
scalar f127 = (f124/f121-1)*100
display "pct_GA = " %20.6f f127
* f128 = per_pct_GA; expected -14.913216875873514
scalar f128 = (f126/f123-1)*100
display "per_pct_GA = " %20.6f f128
* f129 = mwh_GA_2015; expected 56421650.0
quietly summarize value if role == "s_GA_2015"
scalar f129 = r(sum)
display "mwh_GA_2015 = " %20.6f f129
* f130 = acc_GA_2015; expected 4191206.25
quietly summarize value if role == "c_GA_2015"
scalar f130 = r(mean)
display "acc_GA_2015 = " %20.6f f130
* f131 = per_GA_2015; expected 13.461912068870388
scalar f131 = f129/f130
display "per_GA_2015 = " %20.6f f131
* f132 = per_pct15_GA; expected -4.034079861981821
scalar f132 = (f126/f131-1)*100
display "per_pct15_GA = " %20.6f f132
* f133 = mwh_HI_2010; expected 2989499.01
quietly summarize value if role == "s_HI_2010"
scalar f133 = r(sum)
display "mwh_HI_2010 = " %20.6f f133
* f134 = acc_HI_2010; expected 414567.5
quietly summarize value if role == "c_HI_2010"
scalar f134 = r(mean)
display "acc_HI_2010 = " %20.6f f134
* f135 = per_HI_2010; expected 7.211127283253028
scalar f135 = f133/f134
display "per_HI_2010 = " %20.6f f135
* f136 = mwh_HI_2025; expected 2772081.0
quietly summarize value if role == "s_HI_2025"
scalar f136 = r(sum)
display "mwh_HI_2025 = " %20.6f f136
* f137 = acc_HI_2025; expected 448868.9166666667
quietly summarize value if role == "c_HI_2025"
scalar f137 = r(mean)
display "acc_HI_2025 = " %20.6f f137
* f138 = per_HI_2025; expected 6.175702743209923
scalar f138 = f136/f137
display "per_HI_2025 = " %20.6f f138
* f139 = pct_HI; expected -7.272723933767078
scalar f139 = (f136/f133-1)*100
display "pct_HI = " %20.6f f139
* f140 = per_pct_HI; expected -14.358705641595781
scalar f140 = (f138/f135-1)*100
display "per_pct_HI = " %20.6f f140
* f141 = mwh_HI_2015; expected 2641336.02
quietly summarize value if role == "s_HI_2015"
scalar f141 = r(sum)
display "mwh_HI_2015 = " %20.6f f141
* f142 = acc_HI_2015; expected 428339.6666666667
quietly summarize value if role == "c_HI_2015"
scalar f142 = r(mean)
display "acc_HI_2015 = " %20.6f f142
* f143 = per_HI_2015; expected 6.166452060241911
scalar f143 = f141/f142
display "per_HI_2015 = " %20.6f f143
* f144 = per_pct15_HI; expected 0.15001629588036192
scalar f144 = (f138/f143-1)*100
display "per_pct15_HI = " %20.6f f144
* f145 = mwh_IA_2010; expected 14554887.98
quietly summarize value if role == "s_IA_2010"
scalar f145 = r(sum)
display "mwh_IA_2010 = " %20.6f f145
* f146 = acc_IA_2010; expected 1327892.3333333333
quietly summarize value if role == "c_IA_2010"
scalar f146 = r(mean)
display "acc_IA_2010 = " %20.6f f146
* f147 = per_IA_2010; expected 10.96089465586693
scalar f147 = f145/f146
display "per_IA_2010 = " %20.6f f147
* f148 = mwh_IA_2025; expected 15089329.0
quietly summarize value if role == "s_IA_2025"
scalar f148 = r(sum)
display "mwh_IA_2025 = " %20.6f f148
* f149 = acc_IA_2025; expected 1460587.1666666667
quietly summarize value if role == "c_IA_2025"
scalar f149 = r(mean)
display "acc_IA_2025 = " %20.6f f149
* f150 = per_IA_2025; expected 10.33100204107412
scalar f150 = f148/f149
display "per_IA_2025 = " %20.6f f150
* f151 = pct_IA; expected 3.671900606410583
scalar f151 = (f148/f145-1)*100
display "pct_IA = " %20.6f f151
* f152 = per_pct_IA; expected -5.746726289862236
scalar f152 = (f150/f147-1)*100
display "per_pct_IA = " %20.6f f152
* f153 = mwh_IA_2015; expected 13786327.92
quietly summarize value if role == "s_IA_2015"
scalar f153 = r(sum)
display "mwh_IA_2015 = " %20.6f f153
* f154 = acc_IA_2015; expected 1356597.9166666667
quietly summarize value if role == "c_IA_2015"
scalar f154 = r(mean)
display "acc_IA_2015 = " %20.6f f154
* f155 = per_IA_2015; expected 10.162427459622492
scalar f155 = f153/f154
display "per_IA_2015 = " %20.6f f155
* f156 = per_pct15_IA; expected 1.658802309993468
scalar f156 = (f150/f155-1)*100
display "per_pct15_IA = " %20.6f f156
* f157 = mwh_ID_2010; expected 8136736.02
quietly summarize value if role == "s_ID_2010"
scalar f157 = r(sum)
display "mwh_ID_2010 = " %20.6f f157
* f158 = acc_ID_2010; expected 664716.4166666666
quietly summarize value if role == "c_ID_2010"
scalar f158 = r(mean)
display "acc_ID_2010 = " %20.6f f158
* f159 = per_ID_2010; expected 12.240913291720767
scalar f159 = f157/f158
display "per_ID_2010 = " %20.6f f159
* f160 = mwh_ID_2025; expected 9936216.01
quietly summarize value if role == "s_ID_2025"
scalar f160 = r(sum)
display "mwh_ID_2025 = " %20.6f f160
* f161 = acc_ID_2025; expected 887744.6666666666
quietly summarize value if role == "c_ID_2025"
scalar f161 = r(mean)
display "acc_ID_2025 = " %20.6f f161
* f162 = per_ID_2025; expected 11.192650750929134
scalar f162 = f160/f161
display "per_ID_2025 = " %20.6f f162
* f163 = pct_ID; expected 22.11550166524883
scalar f163 = (f160/f157-1)*100
display "pct_ID = " %20.6f f163
* f164 = per_pct_ID; expected -8.563597468667904
scalar f164 = (f162/f159-1)*100
display "per_pct_ID = " %20.6f f164
* f165 = mwh_ID_2015; expected 8054693.0200000005
quietly summarize value if role == "s_ID_2015"
scalar f165 = r(sum)
display "mwh_ID_2015 = " %20.6f f165
* f166 = acc_ID_2015; expected 701447.5833333334
quietly summarize value if role == "c_ID_2015"
scalar f166 = r(mean)
display "acc_ID_2015 = " %20.6f f166
* f167 = per_ID_2015; expected 11.482957830895181
scalar f167 = f165/f166
display "per_ID_2015 = " %20.6f f167
* f168 = per_pct15_ID; expected -2.5281559354417227
scalar f168 = (f162/f167-1)*100
display "per_pct15_ID = " %20.6f f168
* f169 = mwh_IL_2010; expected 48582984.019999996
quietly summarize value if role == "s_IL_2010"
scalar f169 = r(sum)
display "mwh_IL_2010 = " %20.6f f169
* f170 = acc_IL_2010; expected 5070047.083333333
quietly summarize value if role == "c_IL_2010"
scalar f170 = r(mean)
display "acc_IL_2010 = " %20.6f f170
* f171 = per_IL_2010; expected 9.582353619497123
scalar f171 = f169/f170
display "per_IL_2010 = " %20.6f f171
* f172 = mwh_IL_2025; expected 46625606.0
quietly summarize value if role == "s_IL_2025"
scalar f172 = r(sum)
display "mwh_IL_2025 = " %20.6f f172
* f173 = acc_IL_2025; expected 5423182.416666667
quietly summarize value if role == "c_IL_2025"
scalar f173 = r(mean)
display "acc_IL_2025 = " %20.6f f173
* f174 = per_IL_2025; expected 8.597462231163194
scalar f174 = f172/f173
display "per_IL_2025 = " %20.6f f174
* f175 = pct_IL; expected -4.028937413960021
scalar f175 = (f172/f169-1)*100
display "pct_IL = " %20.6f f175
* f176 = per_pct_IL; expected -10.278178278977101
scalar f176 = (f174/f171-1)*100
display "per_pct_IL = " %20.6f f176
* f177 = mwh_IL_2015; expected 44645638.0
quietly summarize value if role == "s_IL_2015"
scalar f177 = r(sum)
display "mwh_IL_2015 = " %20.6f f177
* f178 = acc_IL_2015; expected 5172652.666666667
quietly summarize value if role == "c_IL_2015"
scalar f178 = r(mean)
display "acc_IL_2015 = " %20.6f f178
* f179 = per_IL_2015; expected 8.6310914103518
scalar f179 = f177/f178
display "per_IL_2015 = " %20.6f f179
* f180 = per_pct15_IL; expected -0.38962835161580056
scalar f180 = (f174/f179-1)*100
display "per_pct15_IL = " %20.6f f180
* f181 = mwh_IN_2010; expected 35058372.01
quietly summarize value if role == "s_IN_2010"
scalar f181 = r(sum)
display "mwh_IN_2010 = " %20.6f f181
* f182 = acc_IN_2010; expected 2742782.8333333335
quietly summarize value if role == "c_IN_2010"
scalar f182 = r(mean)
display "acc_IN_2010 = " %20.6f f182
* f183 = per_IN_2010; expected 12.782044419970786
scalar f183 = f181/f182
display "per_IN_2010 = " %20.6f f183
* f184 = mwh_IN_2025; expected 34713250.0
quietly summarize value if role == "s_IN_2025"
scalar f184 = r(sum)
display "mwh_IN_2025 = " %20.6f f184
* f185 = acc_IN_2025; expected 3084068.5
quietly summarize value if role == "c_IN_2025"
scalar f185 = r(mean)
display "acc_IN_2025 = " %20.6f f185
* f186 = per_IN_2025; expected 11.255667635138455
scalar f186 = f184/f185
display "per_IN_2025 = " %20.6f f186
* f187 = pct_IN; expected -0.9844210960553323
scalar f187 = (f184/f181-1)*100
display "pct_IN = " %20.6f f187
* f188 = per_pct_IN; expected -11.94157002339552
scalar f188 = (f186/f183-1)*100
display "per_pct_IN = " %20.6f f188
* f189 = mwh_IN_2015; expected 32441693.009999998
quietly summarize value if role == "s_IN_2015"
scalar f189 = r(sum)
display "mwh_IN_2015 = " %20.6f f189
* f190 = acc_IN_2015; expected 2804860.75
quietly summarize value if role == "c_IN_2015"
scalar f190 = r(mean)
display "acc_IN_2015 = " %20.6f f190
* f191 = per_IN_2015; expected 11.566240145789768
scalar f191 = f189/f190
display "per_IN_2015 = " %20.6f f191
* f192 = per_pct15_IN; expected -2.6851639490155788
scalar f192 = (f186/f191-1)*100
display "per_pct15_IN = " %20.6f f192
* f193 = mwh_KS_2010; expected 14334086.0
quietly summarize value if role == "s_KS_2010"
scalar f193 = r(sum)
display "mwh_KS_2010 = " %20.6f f193
* f194 = acc_KS_2010; expected 1213025.6666666667
quietly summarize value if role == "c_KS_2010"
scalar f194 = r(mean)
display "acc_KS_2010 = " %20.6f f194
* f195 = per_KS_2010; expected 11.816803546613604
scalar f195 = f193/f194
display "per_KS_2010 = " %20.6f f195
* f196 = mwh_KS_2025; expected 13943811.98
quietly summarize value if role == "s_KS_2025"
scalar f196 = r(sum)
display "mwh_KS_2025 = " %20.6f f196
* f197 = acc_KS_2025; expected 1326775.5
quietly summarize value if role == "c_KS_2025"
scalar f197 = r(mean)
display "acc_KS_2025 = " %20.6f f197
* f198 = per_KS_2025; expected 10.509548887509606
scalar f198 = f196/f197
display "per_KS_2025 = " %20.6f f198
* f199 = pct_KS; expected -2.722699026641806
scalar f199 = (f196/f193-1)*100
display "pct_KS = " %20.6f f199
* f200 = per_pct_KS; expected -11.062675739232585
scalar f200 = (f198/f195-1)*100
display "per_pct_KS = " %20.6f f200
* f201 = mwh_KS_2015; expected 13241682.02
quietly summarize value if role == "s_KS_2015"
scalar f201 = r(sum)
display "mwh_KS_2015 = " %20.6f f201
* f202 = acc_KS_2015; expected 1231825.25
quietly summarize value if role == "c_KS_2015"
scalar f202 = r(mean)
display "acc_KS_2015 = " %20.6f f202
* f203 = per_KS_2015; expected 10.749643279353139
scalar f203 = f201/f202
display "per_KS_2015 = " %20.6f f203
* f204 = per_pct15_KS; expected -2.2335103184743077
scalar f204 = (f198/f203-1)*100
display "per_pct15_KS = " %20.6f f204
* f205 = mwh_KY_2010; expected 29136517.99
quietly summarize value if role == "s_KY_2010"
scalar f205 = r(sum)
display "mwh_KY_2010 = " %20.6f f205
* f206 = acc_KY_2010; expected 1930663.5833333333
quietly summarize value if role == "c_KY_2010"
scalar f206 = r(mean)
display "acc_KY_2010 = " %20.6f f206
* f207 = per_KY_2010; expected 15.0914526184283
scalar f207 = f205/f206
display "per_KY_2010 = " %20.6f f207
* f208 = mwh_KY_2025; expected 27428973.0
quietly summarize value if role == "s_KY_2025"
scalar f208 = r(sum)
display "mwh_KY_2025 = " %20.6f f208
* f209 = acc_KY_2025; expected 2088932.3333333333
quietly summarize value if role == "c_KY_2025"
scalar f209 = r(mean)
display "acc_KY_2025 = " %20.6f f209
* f210 = per_KY_2025; expected 13.13061824086531
scalar f210 = f208/f209
display "per_KY_2025 = " %20.6f f210
* f211 = pct_KY; expected -5.8604977800918
scalar f211 = (f208/f205-1)*100
display "pct_KY = " %20.6f f211
* f212 = per_pct_KY; expected -12.993012847342467
scalar f212 = (f210/f207-1)*100
display "per_pct_KY = " %20.6f f212
* f213 = mwh_KY_2015; expected 26168093.0
quietly summarize value if role == "s_KY_2015"
scalar f213 = r(sum)
display "mwh_KY_2015 = " %20.6f f213
* f214 = acc_KY_2015; expected 1947068.0
quietly summarize value if role == "c_KY_2015"
scalar f214 = r(mean)
display "acc_KY_2015 = " %20.6f f214
* f215 = per_KY_2015; expected 13.439742731121871
scalar f215 = f213/f214
display "per_KY_2015 = " %20.6f f215
* f216 = per_pct15_KY; expected -2.3000774377974875
scalar f216 = (f210/f215-1)*100
display "per_pct15_KY = " %20.6f f216
* f217 = mwh_LA_2010; expected 32678931.009999998
quietly summarize value if role == "s_LA_2010"
scalar f217 = r(sum)
display "mwh_LA_2010 = " %20.6f f217
* f218 = acc_LA_2010; expected 1973171.9166666667
quietly summarize value if role == "c_LA_2010"
scalar f218 = r(mean)
display "acc_LA_2010 = " %20.6f f218
* f219 = per_LA_2010; expected 16.5616238169482
scalar f219 = f217/f218
display "per_LA_2010 = " %20.6f f219
* f220 = mwh_LA_2025; expected 31699833.03
quietly summarize value if role == "s_LA_2025"
scalar f220 = r(sum)
display "mwh_LA_2025 = " %20.6f f220
* f221 = acc_LA_2025; expected 2156710.75
quietly summarize value if role == "c_LA_2025"
scalar f221 = r(mean)
display "acc_LA_2025 = " %20.6f f221
* f222 = per_LA_2025; expected 14.69823110493607
scalar f222 = f220/f221
display "per_LA_2025 = " %20.6f f222
* f223 = pct_LA; expected -2.996113856051119
scalar f223 = (f220/f217-1)*100
display "pct_LA = " %20.6f f223
* f224 = per_pct_LA; expected -11.251268188480656
scalar f224 = (f222/f219-1)*100
display "per_pct_LA = " %20.6f f224
* f225 = mwh_LA_2015; expected 31545313.009999998
quietly summarize value if role == "s_LA_2015"
scalar f225 = r(sum)
display "mwh_LA_2015 = " %20.6f f225
* f226 = acc_LA_2015; expected 2043759.4166666667
quietly summarize value if role == "c_LA_2015"
scalar f226 = r(mean)
display "acc_LA_2015 = " %20.6f f226
* f227 = per_LA_2015; expected 15.434944422886042
scalar f227 = f225/f226
display "per_LA_2015 = " %20.6f f227
* f228 = per_pct15_LA; expected -4.773022161697038
scalar f228 = (f222/f227-1)*100
display "per_pct15_LA = " %20.6f f228
* f229 = mwh_MA_2010; expected 21409005.01
quietly summarize value if role == "s_MA_2010"
scalar f229 = r(sum)
display "mwh_MA_2010 = " %20.6f f229
* f230 = acc_MA_2010; expected 2674716.5833333335
quietly summarize value if role == "c_MA_2010"
scalar f230 = r(mean)
display "acc_MA_2010 = " %20.6f f230
* f231 = per_MA_2010; expected 8.004214406641651
scalar f231 = f229/f230
display "per_MA_2010 = " %20.6f f231
* f232 = mwh_MA_2025; expected 20861216.0
quietly summarize value if role == "s_MA_2025"
scalar f232 = r(sum)
display "mwh_MA_2025 = " %20.6f f232
* f233 = acc_MA_2025; expected 2919186.5833333335
quietly summarize value if role == "c_MA_2025"
scalar f233 = r(mean)
display "acc_MA_2025 = " %20.6f f233
* f234 = per_MA_2025; expected 7.146242764715365
scalar f234 = f232/f233
display "per_MA_2025 = " %20.6f f234
* f235 = pct_MA; expected -2.558685047456122
scalar f235 = (f232/f229-1)*100
display "pct_MA = " %20.6f f235
* f236 = per_pct_MA; expected -10.718998746639874
scalar f236 = (f234/f231-1)*100
display "per_pct_MA = " %20.6f f236
* f237 = mwh_MA_2015; expected 20175317.02
quietly summarize value if role == "s_MA_2015"
scalar f237 = r(sum)
display "mwh_MA_2015 = " %20.6f f237
* f238 = acc_MA_2015; expected 2794918.0
quietly summarize value if role == "c_MA_2015"
scalar f238 = r(mean)
display "acc_MA_2015 = " %20.6f f238
* f239 = per_MA_2015; expected 7.218572072597478
scalar f239 = f237/f238
display "per_MA_2015 = " %20.6f f239
* f240 = per_pct15_MA; expected -1.001989135173753
scalar f240 = (f234/f239-1)*100
display "per_pct15_MA = " %20.6f f240
* f241 = mwh_MD_2010; expected 28934074.01
quietly summarize value if role == "s_MD_2010"
scalar f241 = r(sum)
display "mwh_MD_2010 = " %20.6f f241
* f242 = acc_MD_2010; expected 2200367.9166666665
quietly summarize value if role == "c_MD_2010"
scalar f242 = r(mean)
display "acc_MD_2010 = " %20.6f f242
* f243 = per_MD_2010; expected 13.149652742543246
scalar f243 = f241/f242
display "per_MD_2010 = " %20.6f f243
* f244 = mwh_MD_2025; expected 28008354.01
quietly summarize value if role == "s_MD_2025"
scalar f244 = r(sum)
display "mwh_MD_2025 = " %20.6f f244
* f245 = acc_MD_2025; expected 2471218.5
quietly summarize value if role == "c_MD_2025"
scalar f245 = r(mean)
display "acc_MD_2025 = " %20.6f f245
* f246 = per_MD_2025; expected 11.333823379033461
scalar f246 = f244/f245
display "per_MD_2025 = " %20.6f f246
* f247 = pct_MD; expected -3.1994111844742545
scalar f247 = (f244/f241-1)*100
display "pct_MD = " %20.6f f247
* f248 = per_pct_MD; expected -13.808952974362644
scalar f248 = (f246/f243-1)*100
display "per_pct_MD = " %20.6f f248
* f249 = mwh_MD_2015; expected 27403336.009999998
quietly summarize value if role == "s_MD_2015"
scalar f249 = r(sum)
display "mwh_MD_2015 = " %20.6f f249
* f250 = acc_MD_2015; expected 2255557.3333333335
quietly summarize value if role == "c_MD_2015"
scalar f250 = r(mean)
display "acc_MD_2015 = " %20.6f f250
* f251 = per_MD_2015; expected 12.149252694677678
scalar f251 = f249/f250
display "per_MD_2015 = " %20.6f f251
* f252 = per_pct15_MD; expected -6.711765210064636
scalar f252 = (f246/f251-1)*100
display "per_pct15_MD = " %20.6f f252
* f253 = mwh_ME_2010; expected 4371834.99
quietly summarize value if role == "s_ME_2010"
scalar f253 = r(sum)
display "mwh_ME_2010 = " %20.6f f253
* f254 = acc_ME_2010; expected 699623.5
quietly summarize value if role == "c_ME_2010"
scalar f254 = r(mean)
display "acc_ME_2010 = " %20.6f f254
* f255 = per_ME_2010; expected 6.248839540124082
scalar f255 = f253/f254
display "per_ME_2010 = " %20.6f f255
* f256 = mwh_ME_2025; expected 4793977.02
quietly summarize value if role == "s_ME_2025"
scalar f256 = r(sum)
display "mwh_ME_2025 = " %20.6f f256
* f257 = acc_ME_2025; expected 749230.1666666666
quietly summarize value if role == "c_ME_2025"
scalar f257 = r(mean)
display "acc_ME_2025 = " %20.6f f257
* f258 = per_ME_2025; expected 6.398537102861804
scalar f258 = f256/f257
display "per_ME_2025 = " %20.6f f258
* f259 = pct_ME; expected 9.655946095074363
scalar f259 = (f256/f253-1)*100
display "pct_ME = " %20.6f f259
* f260 = per_pct_ME; expected 2.395605804509904
scalar f260 = (f258/f255-1)*100
display "per_pct_ME = " %20.6f f260
* f261 = mwh_ME_2015; expected 4662300.99
quietly summarize value if role == "s_ME_2015"
scalar f261 = r(sum)
display "mwh_ME_2015 = " %20.6f f261
* f262 = acc_ME_2015; expected 699241.0
quietly summarize value if role == "c_ME_2015"
scalar f262 = r(mean)
display "acc_ME_2015 = " %20.6f f262
* f263 = per_ME_2015; expected 6.667659633802938
scalar f263 = f261/f262
display "per_ME_2015 = " %20.6f f263
* f264 = per_pct15_ME; expected -4.036236786544523
scalar f264 = (f258/f263-1)*100
display "per_pct15_ME = " %20.6f f264
* f265 = mwh_MI_2010; expected 34680715.04
quietly summarize value if role == "s_MI_2010"
scalar f265 = r(sum)
display "mwh_MI_2010 = " %20.6f f265
* f266 = acc_MI_2010; expected 4245155.416666667
quietly summarize value if role == "c_MI_2010"
scalar f266 = r(mean)
display "acc_MI_2010 = " %20.6f f266
* f267 = per_MI_2010; expected 8.169480651719367
scalar f267 = f265/f266
display "per_MI_2010 = " %20.6f f267
* f268 = mwh_MI_2025; expected 34574788.01
quietly summarize value if role == "s_MI_2025"
scalar f268 = r(sum)
display "mwh_MI_2025 = " %20.6f f268
* f269 = acc_MI_2025; expected 4538578.916666667
quietly summarize value if role == "c_MI_2025"
scalar f269 = r(mean)
display "acc_MI_2025 = " %20.6f f269
* f270 = per_MI_2025; expected 7.6179766056361204
scalar f270 = f268/f269
display "per_MI_2025 = " %20.6f f270
* f271 = pct_MI; expected -0.3054349654493249
scalar f271 = (f268/f265-1)*100
display "pct_MI = " %20.6f f271
* f272 = per_pct_MI; expected -6.750784653210184
scalar f272 = (f270/f267-1)*100
display "per_pct_MI = " %20.6f f272
* f273 = mwh_MI_2015; expected 33357875.99
quietly summarize value if role == "s_MI_2015"
scalar f273 = r(sum)
display "mwh_MI_2015 = " %20.6f f273
* f274 = acc_MI_2015; expected 4282857.166666667
quietly summarize value if role == "c_MI_2015"
scalar f274 = r(mean)
display "acc_MI_2015 = " %20.6f f274
* f275 = per_MI_2015; expected 7.788696818942089
scalar f275 = f273/f274
display "per_MI_2015 = " %20.6f f275
* f276 = per_pct15_MI; expected -2.1918970178782304
scalar f276 = (f270/f275-1)*100
display "per_pct15_MI = " %20.6f f276
* f277 = mwh_MN_2010; expected 22464797.009999998
quietly summarize value if role == "s_MN_2010"
scalar f277 = r(sum)
display "mwh_MN_2010 = " %20.6f f277
* f278 = acc_MN_2010; expected 2300289.3333333335
quietly summarize value if role == "c_MN_2010"
scalar f278 = r(mean)
display "acc_MN_2010 = " %20.6f f278
* f279 = per_MN_2010; expected 9.76607450396095
scalar f279 = f277/f278
display "per_MN_2010 = " %20.6f f279
* f280 = mwh_MN_2025; expected 23246776.0
quietly summarize value if role == "s_MN_2025"
scalar f280 = r(sum)
display "mwh_MN_2025 = " %20.6f f280
* f281 = acc_MN_2025; expected 2605550.75
quietly summarize value if role == "c_MN_2025"
scalar f281 = r(mean)
display "acc_MN_2025 = " %20.6f f281
* f282 = per_MN_2025; expected 8.922020037414354
scalar f282 = f280/f281
display "per_MN_2025 = " %20.6f f282
* f283 = pct_MN; expected 3.480908328047261
scalar f283 = (f280/f277-1)*100
display "pct_MN = " %20.6f f283
* f284 = per_pct_MN; expected -8.642719919904984
scalar f284 = (f282/f279-1)*100
display "per_pct_MN = " %20.6f f284
* f285 = mwh_MN_2015; expected 21713969.96
quietly summarize value if role == "s_MN_2015"
scalar f285 = r(sum)
display "mwh_MN_2015 = " %20.6f f285
* f286 = acc_MN_2015; expected 2374674.0833333335
quietly summarize value if role == "c_MN_2015"
scalar f286 = r(mean)
display "acc_MN_2015 = " %20.6f f286
* f287 = per_MN_2015; expected 9.143979004276693
scalar f287 = f285/f286
display "per_MN_2015 = " %20.6f f287
* f288 = per_pct15_MN; expected -2.427378352012044
scalar f288 = (f282/f287-1)*100
display "per_pct15_MN = " %20.6f f288
* f289 = mwh_MO_2010; expected 37302279.0
quietly summarize value if role == "s_MO_2010"
scalar f289 = r(sum)
display "mwh_MO_2010 = " %20.6f f289
* f290 = acc_MO_2010; expected 2695792.25
quietly summarize value if role == "c_MO_2010"
scalar f290 = r(mean)
display "acc_MO_2010 = " %20.6f f290
* f291 = per_MO_2010; expected 13.837223176229548
scalar f291 = f289/f290
display "per_MO_2010 = " %20.6f f291
* f292 = mwh_MO_2025; expected 36770042.02
quietly summarize value if role == "s_MO_2025"
scalar f292 = r(sum)
display "mwh_MO_2025 = " %20.6f f292
* f293 = acc_MO_2025; expected 2953505.1666666665
quietly summarize value if role == "c_MO_2025"
scalar f293 = r(mean)
display "acc_MO_2025 = " %20.6f f293
* f294 = per_MO_2025; expected 12.449628473648064
scalar f294 = f292/f293
display "per_MO_2025 = " %20.6f f294
* f295 = pct_MO; expected -1.4268216159125213
scalar f295 = (f292/f289-1)*100
display "pct_MO = " %20.6f f295
* f296 = per_pct_MO; expected -10.027985275002148
scalar f296 = (f294/f291-1)*100
display "per_pct_MO = " %20.6f f296
* f297 = mwh_MO_2015; expected 33911760.0
quietly summarize value if role == "s_MO_2015"
scalar f297 = r(sum)
display "mwh_MO_2015 = " %20.6f f297
* f298 = acc_MO_2015; expected 2734548.4166666665
quietly summarize value if role == "c_MO_2015"
scalar f298 = r(mean)
display "acc_MO_2015 = " %20.6f f298
* f299 = per_MO_2015; expected 12.401228587986543
scalar f299 = f297/f298
display "per_MO_2015 = " %20.6f f299
* f300 = per_pct15_MO; expected 0.39028298944838724
scalar f300 = (f294/f299-1)*100
display "per_pct15_MO = " %20.6f f300
* f301 = mwh_MS_2010; expected 20174826.01
quietly summarize value if role == "s_MS_2010"
scalar f301 = r(sum)
display "mwh_MS_2010 = " %20.6f f301
* f302 = acc_MS_2010; expected 1250146.5833333333
quietly summarize value if role == "c_MS_2010"
scalar f302 = r(mean)
display "acc_MS_2010 = " %20.6f f302
* f303 = per_MS_2010; expected 16.13796836224339
scalar f303 = f301/f302
display "per_MS_2010 = " %20.6f f303
* f304 = mwh_MS_2025; expected 19147827.009999998
quietly summarize value if role == "s_MS_2025"
scalar f304 = r(sum)
display "mwh_MS_2025 = " %20.6f f304
* f305 = acc_MS_2025; expected 1347949.25
quietly summarize value if role == "c_MS_2025"
scalar f305 = r(mean)
display "acc_MS_2025 = " %20.6f f305
* f306 = per_MS_2025; expected 14.205154244493995
scalar f306 = f304/f305
display "per_MS_2025 = " %20.6f f306
* f307 = pct_MS; expected -5.09049743225024
scalar f307 = (f304/f301-1)*100
display "pct_MS = " %20.6f f307
* f308 = per_pct_MS; expected -11.976811915627705
scalar f308 = (f306/f303-1)*100
display "per_pct_MS = " %20.6f f308
* f309 = mwh_MS_2015; expected 18561101.01
quietly summarize value if role == "s_MS_2015"
scalar f309 = r(sum)
display "mwh_MS_2015 = " %20.6f f309
* f310 = acc_MS_2015; expected 1270397.8333333333
quietly summarize value if role == "c_MS_2015"
scalar f310 = r(mean)
display "acc_MS_2015 = " %20.6f f310
* f311 = per_MS_2015; expected 14.610463370595067
scalar f311 = f309/f310
display "per_MS_2015 = " %20.6f f311
* f312 = per_pct15_MS; expected -2.7741017914380106
scalar f312 = (f306/f311-1)*100
display "per_pct15_MS = " %20.6f f312
* f313 = mwh_MT_2010; expected 4742794.01
quietly summarize value if role == "s_MT_2010"
scalar f313 = r(sum)
display "mwh_MT_2010 = " %20.6f f313
* f314 = acc_MT_2010; expected 467877.75
quietly summarize value if role == "c_MT_2010"
scalar f314 = r(mean)
display "acc_MT_2010 = " %20.6f f314
* f315 = per_MT_2010; expected 10.13682315519385
scalar f315 = f313/f314
display "per_MT_2010 = " %20.6f f315
* f316 = mwh_MT_2025; expected 5790124.99
quietly summarize value if role == "s_MT_2025"
scalar f316 = r(sum)
display "mwh_MT_2025 = " %20.6f f316
* f317 = acc_MT_2025; expected 565902.6666666666
quietly summarize value if role == "c_MT_2025"
scalar f317 = r(mean)
display "acc_MT_2025 = " %20.6f f317
* f318 = per_MT_2025; expected 10.231662317665936
scalar f318 = f316/f317
display "per_MT_2025 = " %20.6f f318
* f319 = pct_MT; expected 22.082573643125624
scalar f319 = (f316/f313-1)*100
display "pct_MT = " %20.6f f319
* f320 = per_pct_MT; expected 0.9355905792190145
scalar f320 = (f318/f315-1)*100
display "per_pct_MT = " %20.6f f320
* f321 = mwh_MT_2015; expected 4825213.02
quietly summarize value if role == "s_MT_2015"
scalar f321 = r(sum)
display "mwh_MT_2015 = " %20.6f f321
* f322 = acc_MT_2015; expected 491420.9166666667
quietly summarize value if role == "c_MT_2015"
scalar f322 = r(mean)
display "acc_MT_2015 = " %20.6f f322
* f323 = per_MT_2015; expected 9.818900369014951
scalar f323 = f321/f322
display "per_MT_2015 = " %20.6f f323
* f324 = per_pct15_MT; expected 4.203749229939424
scalar f324 = (f318/f323-1)*100
display "per_pct15_MT = " %20.6f f324
* f325 = mwh_NC_2010; expected 62160107.02
quietly summarize value if role == "s_NC_2010"
scalar f325 = r(sum)
display "mwh_NC_2010 = " %20.6f f325
* f326 = acc_NC_2010; expected 4185533.9166666665
quietly summarize value if role == "c_NC_2010"
scalar f326 = r(mean)
display "acc_NC_2010 = " %20.6f f326
* f327 = per_NC_2010; expected 14.851177474032735
scalar f327 = f325/f326
display "per_NC_2010 = " %20.6f f327
* f328 = mwh_NC_2025; expected 64684660.03
quietly summarize value if role == "s_NC_2025"
scalar f328 = r(sum)
display "mwh_NC_2025 = " %20.6f f328
* f329 = acc_NC_2025; expected 5162891.416666667
quietly summarize value if role == "c_NC_2025"
scalar f329 = r(mean)
display "acc_NC_2025 = " %20.6f f329
* f330 = per_NC_2025; expected 12.528766307419758
scalar f330 = f328/f329
display "per_NC_2025 = " %20.6f f330
* f331 = pct_NC; expected 4.061371723809493
scalar f331 = (f328/f325-1)*100
display "pct_NC = " %20.6f f331
* f332 = per_pct_NC; expected -15.637892488145866
scalar f332 = (f330/f327-1)*100
display "per_pct_NC = " %20.6f f332
* f333 = mwh_NC_2015; expected 57901556.99
quietly summarize value if role == "s_NC_2015"
scalar f333 = r(sum)
display "mwh_NC_2015 = " %20.6f f333
* f334 = acc_NC_2015; expected 4336694.25
quietly summarize value if role == "c_NC_2015"
scalar f334 = r(mean)
display "acc_NC_2015 = " %20.6f f334
* f335 = per_NC_2015; expected 13.351542362019181
scalar f335 = f333/f334
display "per_NC_2015 = " %20.6f f335
* f336 = per_pct15_NC; expected -6.1624045543978045
scalar f336 = (f330/f335-1)*100
display "per_pct15_NC = " %20.6f f336
* f337 = mwh_ND_2010; expected 4392596.01
quietly summarize value if role == "s_ND_2010"
scalar f337 = r(sum)
display "mwh_ND_2010 = " %20.6f f337
* f338 = acc_ND_2010; expected 326407.75
quietly summarize value if role == "c_ND_2010"
scalar f338 = r(mean)
display "acc_ND_2010 = " %20.6f f338
* f339 = per_ND_2010; expected 13.457388833445284
scalar f339 = f337/f338
display "per_ND_2010 = " %20.6f f339
* f340 = mwh_ND_2025; expected 5137259.02
quietly summarize value if role == "s_ND_2025"
scalar f340 = r(sum)
display "mwh_ND_2025 = " %20.6f f340
* f341 = acc_ND_2025; expected 400160.3333333333
quietly summarize value if role == "c_ND_2025"
scalar f341 = r(mean)
display "acc_ND_2025 = " %20.6f f341
* f342 = per_ND_2025; expected 12.838001651004888
scalar f342 = f340/f341
display "per_ND_2025 = " %20.6f f342
* f343 = pct_ND; expected 16.95268602677622
scalar f343 = (f340/f337-1)*100
display "pct_ND = " %20.6f f343
* f344 = per_pct_ND; expected -4.602580709424475
scalar f344 = (f342/f339-1)*100
display "per_pct_ND = " %20.6f f344
* f345 = mwh_ND_2015; expected 4862542.0
quietly summarize value if role == "s_ND_2015"
scalar f345 = r(sum)
display "mwh_ND_2015 = " %20.6f f345
* f346 = acc_ND_2015; expected 371502.6666666667
quietly summarize value if role == "c_ND_2015"
scalar f346 = r(mean)
display "acc_ND_2015 = " %20.6f f346
* f347 = per_ND_2015; expected 13.08884817336439
scalar f347 = f345/f346
display "per_ND_2015 = " %20.6f f347
* f348 = per_pct15_ND; expected -1.916490427858819
scalar f348 = (f342/f347-1)*100
display "per_pct15_ND = " %20.6f f348
* f349 = mwh_NE_2010; expected 10106673.0
quietly summarize value if role == "s_NE_2010"
scalar f349 = r(sum)
display "mwh_NE_2010 = " %20.6f f349
* f350 = acc_NE_2010; expected 801099.1666666666
quietly summarize value if role == "c_NE_2010"
scalar f350 = r(mean)
display "acc_NE_2010 = " %20.6f f350
* f351 = per_NE_2010; expected 12.61600738152476
scalar f351 = f349/f350
display "per_NE_2010 = " %20.6f f351
* f352 = mwh_NE_2025; expected 10687424.02
quietly summarize value if role == "s_NE_2025"
scalar f352 = r(sum)
display "mwh_NE_2025 = " %20.6f f352
* f353 = acc_NE_2025; expected 915753.6666666666
quietly summarize value if role == "c_NE_2025"
scalar f353 = r(mean)
display "acc_NE_2025 = " %20.6f f353
* f354 = per_NE_2025; expected 11.670631971261558
scalar f354 = f352/f353
display "per_NE_2025 = " %20.6f f354
* f355 = pct_NE; expected 5.746213615499385
scalar f355 = (f352/f349-1)*100
display "pct_NE = " %20.6f f355
* f356 = per_pct_NE; expected -7.4934595524067005
scalar f356 = (f354/f351-1)*100
display "per_pct_NE = " %20.6f f356
* f357 = mwh_NE_2015; expected 9532131.94
quietly summarize value if role == "s_NE_2015"
scalar f357 = r(sum)
display "mwh_NE_2015 = " %20.6f f357
* f358 = acc_NE_2015; expected 825941.9166666666
quietly summarize value if role == "c_NE_2015"
scalar f358 = r(mean)
display "acc_NE_2015 = " %20.6f f358
* f359 = per_NE_2015; expected 11.540922851415198
scalar f359 = f357/f358
display "per_NE_2015 = " %20.6f f359
* f360 = per_pct15_NE; expected 1.1239059606958035
scalar f360 = (f354/f359-1)*100
display "per_pct15_NE = " %20.6f f360
* f361 = mwh_NH_2010; expected 4485468.99
quietly summarize value if role == "s_NH_2010"
scalar f361 = r(sum)
display "mwh_NH_2010 = " %20.6f f361
* f362 = acc_NH_2010; expected 597409.0
quietly summarize value if role == "c_NH_2010"
scalar f362 = r(mean)
display "acc_NH_2010 = " %20.6f f362
* f363 = per_NH_2010; expected 7.508204580111783
scalar f363 = f361/f362
display "per_NH_2010 = " %20.6f f363
* f364 = mwh_NH_2025; expected 5053198.02
quietly summarize value if role == "s_NH_2025"
scalar f364 = r(sum)
display "mwh_NH_2025 = " %20.6f f364
* f365 = acc_NH_2025; expected 658104.0833333334
quietly summarize value if role == "c_NH_2025"
scalar f365 = r(mean)
display "acc_NH_2025 = " %20.6f f365
* f366 = per_NH_2025; expected 7.678417666709001
scalar f366 = f364/f365
display "per_NH_2025 = " %20.6f f366
* f367 = pct_NH; expected 12.657071785931562
scalar f367 = (f364/f361-1)*100
display "pct_NH = " %20.6f f367
* f368 = per_pct_NH; expected 2.2670278197811866
scalar f368 = (f366/f363-1)*100
display "per_pct_NH = " %20.6f f368
* f369 = mwh_NH_2015; expected 4526948.0
quietly summarize value if role == "s_NH_2015"
scalar f369 = r(sum)
display "mwh_NH_2015 = " %20.6f f369
* f370 = acc_NH_2015; expected 607463.4166666666
quietly summarize value if role == "c_NH_2015"
scalar f370 = r(mean)
display "acc_NH_2015 = " %20.6f f370
* f371 = per_NH_2015; expected 7.4522150236482005
scalar f371 = f369/f370
display "per_NH_2015 = " %20.6f f371
* f372 = per_pct15_NH; expected 3.035374614701669
scalar f372 = (f366/f371-1)*100
display "per_pct15_NH = " %20.6f f372
* f373 = mwh_NJ_2010; expected 30307268.03
quietly summarize value if role == "s_NJ_2010"
scalar f373 = r(sum)
display "mwh_NJ_2010 = " %20.6f f373
* f374 = acc_NJ_2010; expected 3454839.5
quietly summarize value if role == "c_NJ_2010"
scalar f374 = r(mean)
display "acc_NJ_2010 = " %20.6f f374
* f375 = per_NJ_2010; expected 8.77240984132548
scalar f375 = f373/f374
display "per_NJ_2010 = " %20.6f f375
* f376 = mwh_NJ_2025; expected 30403688.0
quietly summarize value if role == "s_NJ_2025"
scalar f376 = r(sum)
display "mwh_NJ_2025 = " %20.6f f376
* f377 = acc_NJ_2025; expected 3782912.25
quietly summarize value if role == "c_NJ_2025"
scalar f377 = r(mean)
display "acc_NJ_2025 = " %20.6f f377
* f378 = per_NJ_2025; expected 8.037111619493684
scalar f378 = f376/f377
display "per_NJ_2025 = " %20.6f f378
* f379 = pct_NJ; expected 0.318141410517625
scalar f379 = (f376/f373-1)*100
display "pct_NJ = " %20.6f f379
* f380 = per_pct_NJ; expected -8.38194105304928
scalar f380 = (f378/f375-1)*100
display "per_pct_NJ = " %20.6f f380
* f381 = mwh_NJ_2015; expected 29142283.0
quietly summarize value if role == "s_NJ_2015"
scalar f381 = r(sum)
display "mwh_NJ_2015 = " %20.6f f381
* f382 = acc_NJ_2015; expected 3489108.0
quietly summarize value if role == "c_NJ_2015"
scalar f382 = r(mean)
display "acc_NJ_2015 = " %20.6f f382
* f383 = per_NJ_2015; expected 8.352359112988191
scalar f383 = f381/f382
display "per_NJ_2015 = " %20.6f f383
* f384 = per_pct15_NJ; expected -3.7743527215477024
scalar f384 = (f378/f383-1)*100
display "per_pct15_NJ = " %20.6f f384
* f385 = mwh_NM_2010; expected 6752473.01
quietly summarize value if role == "s_NM_2010"
scalar f385 = r(sum)
display "mwh_NM_2010 = " %20.6f f385
* f386 = acc_NM_2010; expected 853807.5
quietly summarize value if role == "c_NM_2010"
scalar f386 = r(mean)
display "acc_NM_2010 = " %20.6f f386
* f387 = per_NM_2010; expected 7.908659750587808
scalar f387 = f385/f386
display "per_NM_2010 = " %20.6f f387
* f388 = mwh_NM_2025; expected 7239364.01
quietly summarize value if role == "s_NM_2025"
scalar f388 = r(sum)
display "mwh_NM_2025 = " %20.6f f388
* f389 = acc_NM_2025; expected 946306.25
quietly summarize value if role == "c_NM_2025"
scalar f389 = r(mean)
display "acc_NM_2025 = " %20.6f f389
* f390 = per_NM_2025; expected 7.650128074288847
scalar f390 = f388/f389
display "per_NM_2025 = " %20.6f f390
* f391 = pct_NM; expected 7.210558254419452
scalar f391 = (f388/f385-1)*100
display "pct_NM = " %20.6f f391
* f392 = per_pct_NM; expected -3.2689695150906695
scalar f392 = (f390/f387-1)*100
display "per_pct_NM = " %20.6f f392
* f393 = mwh_NM_2015; expected 6641724.01
quietly summarize value if role == "s_NM_2015"
scalar f393 = r(sum)
display "mwh_NM_2015 = " %20.6f f393
* f394 = acc_NM_2015; expected 871044.0833333334
quietly summarize value if role == "c_NM_2015"
scalar f394 = r(mean)
display "acc_NM_2015 = " %20.6f f394
* f395 = per_NM_2015; expected 7.625014780633471
scalar f395 = f393/f394
display "per_NM_2015 = " %20.6f f395
* f396 = per_pct15_NM; expected 0.32935403245590855
scalar f396 = (f390/f395-1)*100
display "per_pct15_NM = " %20.6f f396
* f397 = mwh_NV_2010; expected 11614669.01
quietly summarize value if role == "s_NV_2010"
scalar f397 = r(sum)
display "mwh_NV_2010 = " %20.6f f397
* f398 = acc_NV_2010; expected 1058517.8333333333
quietly summarize value if role == "c_NV_2010"
scalar f398 = r(mean)
display "acc_NV_2010 = " %20.6f f398
* f399 = per_NV_2010; expected 10.972577545930182
scalar f399 = f397/f398
display "per_NV_2010 = " %20.6f f399
* f400 = mwh_NV_2025; expected 13905209.02
quietly summarize value if role == "s_NV_2025"
scalar f400 = r(sum)
display "mwh_NV_2025 = " %20.6f f400
* f401 = acc_NV_2025; expected 1335578.1666666667
quietly summarize value if role == "c_NV_2025"
scalar f401 = r(mean)
display "acc_NV_2025 = " %20.6f f401
* f402 = per_NV_2025; expected 10.41137790886818
scalar f402 = f400/f401
display "per_NV_2025 = " %20.6f f402
* f403 = pct_NV; expected 19.721095866166216
scalar f403 = (f400/f397-1)*100
display "pct_NV = " %20.6f f403
* f404 = per_pct_NV; expected -5.114565239688417
scalar f404 = (f402/f399-1)*100
display "per_pct_NV = " %20.6f f404
* f405 = mwh_NV_2015; expected 12338538.01
quietly summarize value if role == "s_NV_2015"
scalar f405 = r(sum)
display "mwh_NV_2015 = " %20.6f f405
* f406 = acc_NV_2015; expected 1126219.25
quietly summarize value if role == "c_NV_2015"
scalar f406 = r(mean)
display "acc_NV_2015 = " %20.6f f406
* f407 = per_NV_2015; expected 10.955715780919212
scalar f407 = f405/f406
display "per_NV_2015 = " %20.6f f407
* f408 = per_pct15_NV; expected -4.968528601290167
scalar f408 = (f402/f407-1)*100
display "per_pct15_NV = " %20.6f f408
* f409 = mwh_NY_2010; expected 50945648.0
quietly summarize value if role == "s_NY_2010"
scalar f409 = r(sum)
display "mwh_NY_2010 = " %20.6f f409
* f410 = acc_NY_2010; expected 6954906.25
quietly summarize value if role == "c_NY_2010"
scalar f410 = r(mean)
display "acc_NY_2010 = " %20.6f f410
* f411 = per_NY_2010; expected 7.325137991615631
scalar f411 = f409/f410
display "per_NY_2010 = " %20.6f f411
* f412 = mwh_NY_2025; expected 52505369.04
quietly summarize value if role == "s_NY_2025"
scalar f412 = r(sum)
display "mwh_NY_2025 = " %20.6f f412
* f413 = acc_NY_2025; expected 7462706.916666667
quietly summarize value if role == "c_NY_2025"
scalar f413 = r(mean)
display "acc_NY_2025 = " %20.6f f413
* f414 = per_NY_2025; expected 7.03570026617799
scalar f414 = f412/f413
display "per_NY_2025 = " %20.6f f414
* f415 = pct_NY; expected 3.0615393095009713
scalar f415 = (f412/f409-1)*100
display "pct_NY = " %20.6f f415
* f416 = per_pct_NY; expected -3.9512938291255684
scalar f416 = (f414/f411-1)*100
display "per_pct_NY = " %20.6f f416
* f417 = mwh_NY_2015; expected 51012745.01
quietly summarize value if role == "s_NY_2015"
scalar f417 = r(sum)
display "mwh_NY_2015 = " %20.6f f417
* f418 = acc_NY_2015; expected 7079094.583333333
quietly summarize value if role == "c_NY_2015"
scalar f418 = r(mean)
display "acc_NY_2015 = " %20.6f f418
* f419 = per_NY_2015; expected 7.20611151743923
scalar f419 = f417/f418
display "per_NY_2015 = " %20.6f f419
* f420 = per_pct15_NY; expected -2.36481562696933
scalar f420 = (f414/f419-1)*100
display "per_pct15_NY = " %20.6f f420
* f421 = mwh_OH_2010; expected 54474377.0
quietly summarize value if role == "s_OH_2010"
scalar f421 = r(sum)
display "mwh_OH_2010 = " %20.6f f421
* f422 = acc_OH_2010; expected 4877214.083333333
quietly summarize value if role == "c_OH_2010"
scalar f422 = r(mean)
display "acc_OH_2010 = " %20.6f f422
* f423 = per_OH_2010; expected 11.169158472282906
scalar f423 = f421/f422
display "per_OH_2010 = " %20.6f f423
* f424 = mwh_OH_2025; expected 54014836.019999996
quietly summarize value if role == "s_OH_2025"
scalar f424 = r(sum)
display "mwh_OH_2025 = " %20.6f f424
* f425 = acc_OH_2025; expected 5149875.583333333
quietly summarize value if role == "c_OH_2025"
scalar f425 = r(mean)
display "acc_OH_2025 = " %20.6f f425
* f426 = per_OH_2025; expected 10.4885710627281
scalar f426 = f424/f425
display "per_OH_2025 = " %20.6f f426
* f427 = pct_OH; expected -0.8435910703485483
scalar f427 = (f424/f421-1)*100
display "pct_OH = " %20.6f f427
* f428 = per_pct_OH; expected -6.093452888538852
scalar f428 = (f426/f423-1)*100
display "per_pct_OH = " %20.6f f428
* f429 = mwh_OH_2015; expected 51492953.98
quietly summarize value if role == "s_OH_2015"
scalar f429 = r(sum)
display "mwh_OH_2015 = " %20.6f f429
* f430 = acc_OH_2015; expected 4892912.166666667
quietly summarize value if role == "c_OH_2015"
scalar f430 = r(mean)
display "acc_OH_2015 = " %20.6f f430
* f431 = per_OH_2015; expected 10.523989032707275
scalar f431 = f429/f430
display "per_OH_2015 = " %20.6f f431
* f432 = per_pct15_OH; expected -0.33654510536926807
scalar f432 = (f426/f431-1)*100
display "per_pct15_OH = " %20.6f f432
* f433 = mwh_OK_2010; expected 23688861.02
quietly summarize value if role == "s_OK_2010"
scalar f433 = r(sum)
display "mwh_OK_2010 = " %20.6f f433
* f434 = acc_OK_2010; expected 1660645.5833333333
quietly summarize value if role == "c_OK_2010"
scalar f434 = r(mean)
display "acc_OK_2010 = " %20.6f f434
* f435 = per_OK_2010; expected 14.26485052424642
scalar f435 = f433/f434
display "per_OK_2010 = " %20.6f f435
* f436 = mwh_OK_2025; expected 24229540.03
quietly summarize value if role == "s_OK_2025"
scalar f436 = r(sum)
display "mwh_OK_2025 = " %20.6f f436
* f437 = acc_OK_2025; expected 1897460.3333333333
quietly summarize value if role == "c_OK_2025"
scalar f437 = r(mean)
display "acc_OK_2025 = " %20.6f f437
* f438 = per_OK_2025; expected 12.769457998331456
scalar f438 = f436/f437
display "per_OK_2025 = " %20.6f f438
* f439 = pct_OK; expected 2.2824187686504516
scalar f439 = (f436/f433-1)*100
display "pct_OK = " %20.6f f439
* f440 = per_pct_OK; expected -10.483057802626094
scalar f440 = (f438/f435-1)*100
display "per_pct_OK = " %20.6f f440
* f441 = mwh_OK_2015; expected 22615823.97
quietly summarize value if role == "s_OK_2015"
scalar f441 = r(sum)
display "mwh_OK_2015 = " %20.6f f441
* f442 = acc_OK_2015; expected 1723936.5
quietly summarize value if role == "c_OK_2015"
scalar f442 = r(mean)
display "acc_OK_2015 = " %20.6f f442
* f443 = per_OK_2015; expected 13.118710561554906
scalar f443 = f441/f442
display "per_OK_2015 = " %20.6f f443
* f444 = per_pct15_OK; expected -2.662247646860616
scalar f444 = (f438/f443-1)*100
display "per_pct15_OK = " %20.6f f444
* f445 = mwh_OR_2010; expected 18838666.009999998
quietly summarize value if role == "s_OR_2010"
scalar f445 = r(sum)
display "mwh_OR_2010 = " %20.6f f445
* f446 = acc_OR_2010; expected 1629074.8333333333
quietly summarize value if role == "c_OR_2010"
scalar f446 = r(mean)
display "acc_OR_2010 = " %20.6f f446
* f447 = per_OR_2010; expected 11.564027400419194
scalar f447 = f445/f446
display "per_OR_2010 = " %20.6f f447
* f448 = mwh_OR_2025; expected 19630147.990000002
quietly summarize value if role == "s_OR_2025"
scalar f448 = r(sum)
display "mwh_OR_2025 = " %20.6f f448
* f449 = acc_OR_2025; expected 1889289.0833333333
quietly summarize value if role == "c_OR_2025"
scalar f449 = r(mean)
display "acc_OR_2025 = " %20.6f f449
* f450 = per_OR_2025; expected 10.390229935254748
scalar f450 = f448/f449
display "per_OR_2025 = " %20.6f f450
* f451 = pct_OR; expected 4.201369563958868
scalar f451 = (f448/f445-1)*100
display "pct_OR = " %20.6f f451
* f452 = per_pct_OR; expected -10.150420995386922
scalar f452 = (f450/f447-1)*100
display "per_pct_OR = " %20.6f f452
* f453 = mwh_OR_2015; expected 18269006.98
quietly summarize value if role == "s_OR_2015"
scalar f453 = r(sum)
display "mwh_OR_2015 = " %20.6f f453
* f454 = acc_OR_2015; expected 1686973.5833333333
quietly summarize value if role == "c_OR_2015"
scalar f454 = r(mean)
display "acc_OR_2015 = " %20.6f f454
* f455 = per_OR_2015; expected 10.82945646599979
scalar f455 = f453/f454
display "per_OR_2015 = " %20.6f f455
* f456 = per_pct15_OR; expected -4.055850190857124
scalar f456 = (f450/f455-1)*100
display "per_pct15_OR = " %20.6f f456
* f457 = mwh_PA_2010; expected 55252837.01
quietly summarize value if role == "s_PA_2010"
scalar f457 = r(sum)
display "mwh_PA_2010 = " %20.6f f457
* f458 = acc_PA_2010; expected 5244273.5
quietly summarize value if role == "c_PA_2010"
scalar f458 = r(mean)
display "acc_PA_2010 = " %20.6f f458
* f459 = per_PA_2010; expected 10.535842001756773
scalar f459 = f457/f458
display "per_PA_2010 = " %20.6f f459
* f460 = mwh_PA_2025; expected 56056917.019999996
quietly summarize value if role == "s_PA_2025"
scalar f460 = r(sum)
display "mwh_PA_2025 = " %20.6f f460
* f461 = acc_PA_2025; expected 5565990.0
quietly summarize value if role == "c_PA_2025"
scalar f461 = r(mean)
display "acc_PA_2025 = " %20.6f f461
* f462 = per_PA_2025; expected 10.071329093296969
scalar f462 = f460/f461
display "per_PA_2025 = " %20.6f f462
* f463 = pct_PA; expected 1.4552737081255485
scalar f463 = (f460/f457-1)*100
display "pct_PA = " %20.6f f463
* f464 = per_pct_PA; expected -4.408882634936539
scalar f464 = (f462/f459-1)*100
display "per_pct_PA = " %20.6f f464
* f465 = mwh_PA_2015; expected 54418663.01
quietly summarize value if role == "s_PA_2015"
scalar f465 = r(sum)
display "mwh_PA_2015 = " %20.6f f465
* f466 = acc_PA_2015; expected 5304275.25
quietly summarize value if role == "c_PA_2015"
scalar f466 = r(mean)
display "acc_PA_2015 = " %20.6f f466
* f467 = per_PA_2015; expected 10.259396514160912
scalar f467 = f465/f466
display "per_PA_2015 = " %20.6f f467
* f468 = per_pct15_PA; expected -1.8331236209104151
scalar f468 = (f462/f467-1)*100
display "per_pct15_PA = " %20.6f f468
* f469 = mwh_RI_2010; expected 3117808.02
quietly summarize value if role == "s_RI_2010"
scalar f469 = r(sum)
display "mwh_RI_2010 = " %20.6f f469
* f470 = acc_RI_2010; expected 430623.25
quietly summarize value if role == "c_RI_2010"
scalar f470 = r(mean)
display "acc_RI_2010 = " %20.6f f470
* f471 = per_RI_2010; expected 7.2402222128043485
scalar f471 = f469/f470
display "per_RI_2010 = " %20.6f f471
* f472 = mwh_RI_2025; expected 3134178.0100000002
quietly summarize value if role == "s_RI_2025"
scalar f472 = r(sum)
display "mwh_RI_2025 = " %20.6f f472
* f473 = acc_RI_2025; expected 464880.0
quietly summarize value if role == "c_RI_2025"
scalar f473 = r(mean)
display "acc_RI_2025 = " %20.6f f473
* f474 = per_RI_2025; expected 6.741907610566168
scalar f474 = f472/f473
display "per_RI_2025 = " %20.6f f474
* f475 = pct_RI; expected 0.5250480432082538
scalar f475 = (f472/f469-1)*100
display "pct_RI = " %20.6f f475
* f476 = per_pct_RI; expected -6.882587130501472
scalar f476 = (f474/f471-1)*100
display "per_pct_RI = " %20.6f f476
* f477 = mwh_RI_2015; expected 3135506.01
quietly summarize value if role == "s_RI_2015"
scalar f477 = r(sum)
display "mwh_RI_2015 = " %20.6f f477
* f478 = acc_RI_2015; expected 440190.25
quietly summarize value if role == "c_RI_2015"
scalar f478 = r(mean)
display "acc_RI_2015 = " %20.6f f478
* f479 = per_RI_2015; expected 7.123070104346927
scalar f479 = f477/f478
display "per_RI_2015 = " %20.6f f479
* f480 = per_pct15_RI; expected -5.351098447678493
scalar f480 = (f474/f479-1)*100
display "per_pct15_RI = " %20.6f f480
* f481 = mwh_SC_2010; expected 32852086.01
quietly summarize value if role == "s_SC_2010"
scalar f481 = r(sum)
display "mwh_SC_2010 = " %20.6f f481
* f482 = acc_SC_2010; expected 2089299.25
quietly summarize value if role == "c_SC_2010"
scalar f482 = r(mean)
display "acc_SC_2010 = " %20.6f f482
* f483 = per_SC_2010; expected 15.72397348536836
scalar f483 = f481/f482
display "per_SC_2010 = " %20.6f f483
* f484 = mwh_SC_2025; expected 33649192.01
quietly summarize value if role == "s_SC_2025"
scalar f484 = r(sum)
display "mwh_SC_2025 = " %20.6f f484
* f485 = acc_SC_2025; expected 2629290.0
quietly summarize value if role == "c_SC_2025"
scalar f485 = r(mean)
display "acc_SC_2025 = " %20.6f f485
* f486 = per_SC_2025; expected 12.797824511560155
scalar f486 = f484/f485
display "per_SC_2025 = " %20.6f f486
* f487 = pct_SC; expected 2.4263482074087017
scalar f487 = (f484/f481-1)*100
display "pct_SC = " %20.6f f487
* f488 = per_pct_SC; expected -18.609475375490025
scalar f488 = (f486/f483-1)*100
display "per_pct_SC = " %20.6f f488
* f489 = mwh_SC_2015; expected 30059188.01
quietly summarize value if role == "s_SC_2015"
scalar f489 = r(sum)
display "mwh_SC_2015 = " %20.6f f489
* f490 = acc_SC_2015; expected 2185965.6666666665
quietly summarize value if role == "c_SC_2015"
scalar f490 = r(mean)
display "acc_SC_2015 = " %20.6f f490
* f491 = per_SC_2015; expected 13.75098816434598
scalar f491 = f489/f490
display "per_SC_2015 = " %20.6f f491
* f492 = per_pct15_SC; expected -6.931601143088906
scalar f492 = (f486/f491-1)*100
display "per_pct15_SC = " %20.6f f492
* f493 = mwh_SD_2010; expected 4628123.03
quietly summarize value if role == "s_SD_2010"
scalar f493 = r(sum)
display "mwh_SD_2010 = " %20.6f f493
* f494 = acc_SD_2010; expected 370564.8333333333
quietly summarize value if role == "c_SD_2010"
scalar f494 = r(mean)
display "acc_SD_2010 = " %20.6f f494
* f495 = per_SD_2010; expected 12.489374634847975
scalar f495 = f493/f494
display "per_SD_2010 = " %20.6f f495
* f496 = mwh_SD_2025; expected 5266829.01
quietly summarize value if role == "s_SD_2025"
scalar f496 = r(sum)
display "mwh_SD_2025 = " %20.6f f496
* f497 = acc_SD_2025; expected 446015.0
quietly summarize value if role == "c_SD_2025"
scalar f497 = r(mean)
display "acc_SD_2025 = " %20.6f f497
* f498 = per_SD_2025; expected 11.808636503256617
scalar f498 = f496/f497
display "per_SD_2025 = " %20.6f f498
* f499 = pct_SD; expected 13.800540215976053
scalar f499 = (f496/f493-1)*100
display "pct_SD = " %20.6f f499
* f500 = per_pct_SD; expected -5.450538169396857
scalar f500 = (f498/f495-1)*100
display "per_pct_SD = " %20.6f f500
* f501 = mwh_SD_2015; expected 4571324.99
quietly summarize value if role == "s_SD_2015"
scalar f501 = r(sum)
display "mwh_SD_2015 = " %20.6f f501
* f502 = acc_SD_2015; expected 388374.3333333333
quietly summarize value if role == "c_SD_2015"
scalar f502 = r(mean)
display "acc_SD_2015 = " %20.6f f502
* f503 = per_SD_2015; expected 11.77040962198841
scalar f503 = f501/f502
display "per_SD_2015 = " %20.6f f503
* f504 = per_pct15_SD; expected 0.32477103597816637
scalar f504 = (f498/f503-1)*100
display "per_pct15_SD = " %20.6f f504
* f505 = mwh_TN_2010; expected 45191027.01
quietly summarize value if role == "s_TN_2010"
scalar f505 = r(sum)
display "mwh_TN_2010 = " %20.6f f505
* f506 = acc_TN_2010; expected 2704050.8333333335
quietly summarize value if role == "c_TN_2010"
scalar f506 = r(mean)
display "acc_TN_2010 = " %20.6f f506
* f507 = per_TN_2010; expected 16.712343737374265
scalar f507 = f505/f506
display "per_TN_2010 = " %20.6f f507
* f508 = mwh_TN_2025; expected 45320108.0
quietly summarize value if role == "s_TN_2025"
scalar f508 = r(sum)
display "mwh_TN_2025 = " %20.6f f508
* f509 = acc_TN_2025; expected 3199487.6666666665
quietly summarize value if role == "c_TN_2025"
scalar f509 = r(mean)
display "acc_TN_2025 = " %20.6f f509
* f510 = per_TN_2025; expected 14.164801593755168
scalar f510 = f508/f509
display "per_TN_2025 = " %20.6f f510
* f511 = pct_TN; expected 0.2856341148685049
scalar f511 = (f508/f505-1)*100
display "pct_TN = " %20.6f f511
* f512 = per_pct_TN; expected -15.243476221243347
scalar f512 = (f510/f507-1)*100
display "per_pct_TN = " %20.6f f512
* f513 = mwh_TN_2015; expected 41667411.0
quietly summarize value if role == "s_TN_2015"
scalar f513 = r(sum)
display "mwh_TN_2015 = " %20.6f f513
* f514 = acc_TN_2015; expected 2783056.9166666665
quietly summarize value if role == "c_TN_2015"
scalar f514 = r(mean)
display "acc_TN_2015 = " %20.6f f514
* f515 = per_TN_2015; expected 14.971814176874991
scalar f515 = f513/f514
display "per_TN_2015 = " %20.6f f515
* f516 = per_pct15_TN; expected -5.390212392338601
scalar f516 = (f510/f515-1)*100
display "per_pct15_TN = " %20.6f f516
* f517 = mwh_TX_2010; expected 137161401.99
quietly summarize value if role == "s_TX_2010"
scalar f517 = r(sum)
display "mwh_TX_2010 = " %20.6f f517
* f518 = acc_TX_2010; expected 9536767.416666666
quietly summarize value if role == "c_TX_2010"
scalar f518 = r(mean)
display "acc_TX_2010 = " %20.6f f518
* f519 = per_TX_2010; expected 14.382378849912362
scalar f519 = f517/f518
display "per_TX_2010 = " %20.6f f519
* f520 = mwh_TX_2025; expected 170458129.01
quietly summarize value if role == "s_TX_2025"
scalar f520 = r(sum)
display "mwh_TX_2025 = " %20.6f f520
* f521 = acc_TX_2025; expected 12794150.333333334
quietly summarize value if role == "c_TX_2025"
scalar f521 = r(mean)
display "acc_TX_2025 = " %20.6f f521
* f522 = per_TX_2025; expected 13.323130068738966
scalar f522 = f520/f521
display "per_TX_2025 = " %20.6f f522
* f523 = pct_TX; expected 24.275580839008583
scalar f523 = (f520/f517-1)*100
display "pct_TX = " %20.6f f523
* f524 = per_pct_TX; expected -7.364906683568906
scalar f524 = (f522/f519-1)*100
display "per_pct_TX = " %20.6f f524
* f525 = mwh_TX_2015; expected 145651913.01
quietly summarize value if role == "s_TX_2015"
scalar f525 = r(sum)
display "mwh_TX_2015 = " %20.6f f525
* f526 = acc_TX_2015; expected 10317999.416666666
quietly summarize value if role == "c_TX_2015"
scalar f526 = r(mean)
display "acc_TX_2015 = " %20.6f f526
* f527 = per_TX_2015; expected 14.11629397601326
scalar f527 = f525/f526
display "per_TX_2015 = " %20.6f f527
* f528 = per_pct15_TX; expected -5.618782866254113
scalar f528 = (f522/f527-1)*100
display "per_pct15_TX = " %20.6f f528
* f529 = mwh_UT_2010; expected 8834230.01
quietly summarize value if role == "s_UT_2010"
scalar f529 = r(sum)
display "mwh_UT_2010 = " %20.6f f529
* f530 = acc_UT_2010; expected 936600.0833333334
quietly summarize value if role == "c_UT_2010"
scalar f530 = r(mean)
display "acc_UT_2010 = " %20.6f f530
* f531 = per_UT_2010; expected 9.43223278238373
scalar f531 = f529/f530
display "per_UT_2010 = " %20.6f f531
* f532 = mwh_UT_2025; expected 11922485.01
quietly summarize value if role == "s_UT_2025"
scalar f532 = r(sum)
display "mwh_UT_2025 = " %20.6f f532
* f533 = acc_UT_2025; expected 1305509.9166666667
quietly summarize value if role == "c_UT_2025"
scalar f533 = r(mean)
display "acc_UT_2025 = " %20.6f f533
* f534 = per_UT_2025; expected 9.132435424497924
scalar f534 = f532/f533
display "per_UT_2025 = " %20.6f f534
* f535 = pct_UT; expected 34.95782876950473
scalar f535 = (f532/f529-1)*100
display "pct_UT = " %20.6f f535
* f536 = per_pct_UT; expected -3.178434680341302
scalar f536 = (f534/f531-1)*100
display "per_pct_UT = " %20.6f f536
* f537 = mwh_UT_2015; expected 9117152.99
quietly summarize value if role == "s_UT_2015"
scalar f537 = r(sum)
display "mwh_UT_2015 = " %20.6f f537
* f538 = acc_UT_2015; expected 1021839.3333333334
quietly summarize value if role == "c_UT_2015"
scalar f538 = r(mean)
display "acc_UT_2015 = " %20.6f f538
* f539 = per_UT_2015; expected 8.92229599369503
scalar f539 = f537/f538
display "per_UT_2015 = " %20.6f f539
* f540 = per_pct15_UT; expected 2.3552169862038896
scalar f540 = (f534/f539-1)*100
display "per_pct15_UT = " %20.6f f540
* f541 = mwh_VA_2010; expected 48438958.019999996
quietly summarize value if role == "s_VA_2010"
scalar f541 = r(sum)
display "mwh_VA_2010 = " %20.6f f541
* f542 = acc_VA_2010; expected 3258963.75
quietly summarize value if role == "c_VA_2010"
scalar f542 = r(mean)
display "acc_VA_2010 = " %20.6f f542
* f543 = per_VA_2010; expected 14.863300648864227
scalar f543 = f541/f542
display "per_VA_2010 = " %20.6f f543
* f544 = mwh_VA_2025; expected 47172714.01
quietly summarize value if role == "s_VA_2025"
scalar f544 = r(sum)
display "mwh_VA_2025 = " %20.6f f544
* f545 = acc_VA_2025; expected 3684498.5
quietly summarize value if role == "c_VA_2025"
scalar f545 = r(mean)
display "acc_VA_2025 = " %20.6f f545
* f546 = per_VA_2025; expected 12.803021635101764
scalar f546 = f544/f545
display "per_VA_2025 = " %20.6f f546
* f547 = pct_VA; expected -2.6141024946845004
scalar f547 = (f544/f541-1)*100
display "pct_VA = " %20.6f f547
* f548 = per_pct_VA; expected -13.8615174545359
scalar f548 = (f546/f543-1)*100
display "per_pct_VA = " %20.6f f548
* f549 = mwh_VA_2015; expected 45928411.0
quietly summarize value if role == "s_VA_2015"
scalar f549 = r(sum)
display "mwh_VA_2015 = " %20.6f f549
* f550 = acc_VA_2015; expected 3332081.5833333335
quietly summarize value if role == "c_VA_2015"
scalar f550 = r(mean)
display "acc_VA_2015 = " %20.6f f550
* f551 = per_VA_2015; expected 13.783699423726095
scalar f551 = f549/f550
display "per_VA_2015 = " %20.6f f551
* f552 = per_pct15_VA; expected -7.114764755652425
scalar f552 = (f546/f551-1)*100
display "per_pct15_VA = " %20.6f f552
* f553 = mwh_VT_2010; expected 2127934.99
quietly summarize value if role == "s_VT_2010"
scalar f553 = r(sum)
display "mwh_VT_2010 = " %20.6f f553
* f554 = acc_VT_2010; expected 307836.5833333333
quietly summarize value if role == "c_VT_2010"
scalar f554 = r(mean)
display "acc_VT_2010 = " %20.6f f554
* f555 = per_VT_2010; expected 6.912547452801664
scalar f555 = f553/f554
display "per_VT_2010 = " %20.6f f555
* f556 = mwh_VT_2025; expected 2228407.0
quietly summarize value if role == "s_VT_2025"
scalar f556 = r(sum)
display "mwh_VT_2025 = " %20.6f f556
* f557 = acc_VT_2025; expected 313954.25
quietly summarize value if role == "c_VT_2025"
scalar f557 = r(mean)
display "acc_VT_2025 = " %20.6f f557
* f558 = per_VT_2025; expected 7.09787174405188
scalar f558 = f556/f557
display "per_VT_2025 = " %20.6f f558
* f559 = pct_VT; expected 4.721573284529712
scalar f559 = (f556/f553-1)*100
display "pct_VT = " %20.6f f559
* f560 = per_pct_VT; expected 2.6809840006972285
scalar f560 = (f558/f555-1)*100
display "per_pct_VT = " %20.6f f560
* f561 = mwh_VT_2015; expected 2088939.99
quietly summarize value if role == "s_VT_2015"
scalar f561 = r(sum)
display "mwh_VT_2015 = " %20.6f f561
* f562 = acc_VT_2015; expected 312058.9166666667
quietly summarize value if role == "c_VT_2015"
scalar f562 = r(mean)
display "acc_VT_2015 = " %20.6f f562
* f563 = per_VT_2015; expected 6.694056405481122
scalar f563 = f561/f562
display "per_VT_2015 = " %20.6f f563
* f564 = per_pct15_VT; expected 6.032446010465531
scalar f564 = (f558/f563-1)*100
display "per_pct15_VT = " %20.6f f564
* f565 = mwh_WA_2010; expected 34906926.01
quietly summarize value if role == "s_WA_2010"
scalar f565 = r(sum)
display "mwh_WA_2010 = " %20.6f f565
* f566 = acc_WA_2010; expected 2825278.8333333335
quietly summarize value if role == "c_WA_2010"
scalar f566 = r(mean)
display "acc_WA_2010 = " %20.6f f566
* f567 = per_WA_2010; expected 12.35521450065725
scalar f567 = f565/f566
display "per_WA_2010 = " %20.6f f567
* f568 = mwh_WA_2025; expected 38623803.99
quietly summarize value if role == "s_WA_2025"
scalar f568 = r(sum)
display "mwh_WA_2025 = " %20.6f f568
* f569 = acc_WA_2025; expected 3407720.5833333335
quietly summarize value if role == "c_WA_2025"
scalar f569 = r(mean)
display "acc_WA_2025 = " %20.6f f569
* f570 = per_WA_2025; expected 11.33420509266617
scalar f570 = f568/f569
display "per_WA_2025 = " %20.6f f570
* f571 = pct_WA; expected 10.647967050823116
scalar f571 = (f568/f565-1)*100
display "pct_WA = " %20.6f f571
* f572 = per_pct_WA; expected -8.26379346094529
scalar f572 = (f570/f567-1)*100
display "per_pct_WA = " %20.6f f572
* f573 = mwh_WA_2015; expected 34071987.0
quietly summarize value if role == "s_WA_2015"
scalar f573 = r(sum)
display "mwh_WA_2015 = " %20.6f f573
* f574 = acc_WA_2015; expected 2945759.3333333335
quietly summarize value if role == "c_WA_2015"
scalar f574 = r(mean)
display "acc_WA_2015 = " %20.6f f574
* f575 = per_WA_2015; expected 11.566453041309778
scalar f575 = f573/f574
display "per_WA_2015 = " %20.6f f575
* f576 = per_pct15_WA; expected -2.0079444218044196
scalar f576 = (f570/f575-1)*100
display "per_pct15_WA = " %20.6f f576
* f577 = mwh_WI_2010; expected 22299492.990000002
quietly summarize value if role == "s_WI_2010"
scalar f577 = r(sum)
display "mwh_WI_2010 = " %20.6f f577
* f578 = acc_WI_2010; expected 2594695.4166666665
quietly summarize value if role == "c_WI_2010"
scalar f578 = r(mean)
display "acc_WI_2010 = " %20.6f f578
* f579 = per_WI_2010; expected 8.594262296361375
scalar f579 = f577/f578
display "per_WI_2010 = " %20.6f f579
* f580 = mwh_WI_2025; expected 22954686.0
quietly summarize value if role == "s_WI_2025"
scalar f580 = r(sum)
display "mwh_WI_2025 = " %20.6f f580
* f581 = acc_WI_2025; expected 2867569.25
quietly summarize value if role == "c_WI_2025"
scalar f581 = r(mean)
display "acc_WI_2025 = " %20.6f f581
* f582 = per_WI_2025; expected 8.004928215770203
scalar f582 = f580/f581
display "per_WI_2025 = " %20.6f f582
* f583 = pct_WI; expected 2.9381520480928014
scalar f583 = (f580/f577-1)*100
display "pct_WI = " %20.6f f583
* f584 = per_pct_WI; expected -6.857296883301823
scalar f584 = (f582/f579-1)*100
display "per_pct_WI = " %20.6f f584
* f585 = mwh_WI_2015; expected 21214786.97
quietly summarize value if role == "s_WI_2015"
scalar f585 = r(sum)
display "mwh_WI_2015 = " %20.6f f585
* f586 = acc_WI_2015; expected 2647222.9166666665
quietly summarize value if role == "c_WI_2015"
scalar f586 = r(mean)
display "acc_WI_2015 = " %20.6f f586
* f587 = per_WI_2015; expected 8.013978285105381
scalar f587 = f585/f586
display "per_WI_2015 = " %20.6f f587
* f588 = per_pct15_WI; expected -0.11292854825920573
scalar f588 = (f582/f587-1)*100
display "per_pct15_WI = " %20.6f f588
* f589 = mwh_WV_2010; expected 12442583.0
quietly summarize value if role == "s_WV_2010"
scalar f589 = r(sum)
display "mwh_WV_2010 = " %20.6f f589
* f590 = acc_WV_2010; expected 867947.3333333334
quietly summarize value if role == "c_WV_2010"
scalar f590 = r(mean)
display "acc_WV_2010 = " %20.6f f590
* f591 = per_WV_2010; expected 14.335642869267797
scalar f591 = f589/f590
display "per_WV_2010 = " %20.6f f591
* f592 = mwh_WV_2025; expected 11161711.01
quietly summarize value if role == "s_WV_2025"
scalar f592 = r(sum)
display "mwh_WV_2025 = " %20.6f f592
* f593 = acc_WV_2025; expected 866816.6666666666
quietly summarize value if role == "c_WV_2025"
scalar f593 = r(mean)
display "acc_WV_2025 = " %20.6f f593
* f594 = per_WV_2025; expected 12.876668665038743
scalar f594 = f592/f593
display "per_WV_2025 = " %20.6f f594
* f595 = pct_WV; expected -10.294261167476238
scalar f595 = (f592/f589-1)*100
display "pct_WV = " %20.6f f595
* f596 = per_pct_WV; expected -10.17724993245157
scalar f596 = (f594/f591-1)*100
display "per_pct_WV = " %20.6f f596
* f597 = mwh_WV_2015; expected 11437451.0
quietly summarize value if role == "s_WV_2015"
scalar f597 = r(sum)
display "mwh_WV_2015 = " %20.6f f597
* f598 = acc_WV_2015; expected 861332.3333333334
quietly summarize value if role == "c_WV_2015"
scalar f598 = r(mean)
display "acc_WV_2015 = " %20.6f f598
* f599 = per_WV_2015; expected 13.278789797356575
scalar f599 = f597/f598
display "per_WV_2015 = " %20.6f f599
* f600 = per_pct15_WV; expected -3.028296542489761
scalar f600 = (f594/f599-1)*100
display "per_pct15_WV = " %20.6f f600
* f601 = mwh_WY_2010; expected 2727200.99
quietly summarize value if role == "s_WY_2010"
scalar f601 = r(sum)
display "mwh_WY_2010 = " %20.6f f601
* f602 = acc_WY_2010; expected 257447.58333333334
quietly summarize value if role == "c_WY_2010"
scalar f602 = r(mean)
display "acc_WY_2010 = " %20.6f f602
* f603 = per_WY_2010; expected 10.593228161978605
scalar f603 = f601/f602
display "per_WY_2010 = " %20.6f f603
* f604 = mwh_WY_2025; expected 2930750.99
quietly summarize value if role == "s_WY_2025"
scalar f604 = r(sum)
display "mwh_WY_2025 = " %20.6f f604
* f605 = acc_WY_2025; expected 292566.1666666667
quietly summarize value if role == "c_WY_2025"
scalar f605 = r(mean)
display "acc_WY_2025 = " %20.6f f605
* f606 = per_WY_2025; expected 10.017395460969798
scalar f606 = f604/f605
display "per_WY_2025 = " %20.6f f606
* f607 = pct_WY; expected 7.463696322580171
scalar f607 = (f604/f601-1)*100
display "pct_WY = " %20.6f f607
* f608 = per_pct_WY; expected -5.435856683193096
scalar f608 = (f606/f603-1)*100
display "per_pct_WY = " %20.6f f608
* f609 = mwh_WY_2015; expected 2676702.0
quietly summarize value if role == "s_WY_2015"
scalar f609 = r(sum)
display "mwh_WY_2015 = " %20.6f f609
* f610 = acc_WY_2015; expected 268225.75
quietly summarize value if role == "c_WY_2015"
scalar f610 = r(mean)
display "acc_WY_2015 = " %20.6f f610
* f611 = per_WY_2015; expected 9.979287969182675
scalar f611 = f609/f610
display "per_WY_2015 = " %20.6f f611
* f612 = per_pct15_WY; expected 0.38186583957495746
scalar f612 = (f606/f611-1)*100
display "per_pct15_WY = " %20.6f f612
* f613 = mwh_US_2010; expected 1445708402.93
quietly summarize value if role == "s_US_2010"
scalar f613 = r(sum)
display "mwh_US_2010 = " %20.6f f613
* f614 = acc_US_2010; expected 125717766.5
quietly summarize value if role == "c_US_2010"
scalar f614 = r(mean)
display "acc_US_2010 = " %20.6f f614
* f615 = per_US_2010; expected 11.499634802452524
scalar f615 = f613/f614
display "per_US_2010 = " %20.6f f615
* f616 = mwh_US_2025; expected 1519150969.1
quietly summarize value if role == "s_US_2025"
scalar f616 = r(sum)
display "mwh_US_2025 = " %20.6f f616
* f617 = acc_US_2025; expected 144800862.0
quietly summarize value if role == "c_US_2025"
scalar f617 = r(mean)
display "acc_US_2025 = " %20.6f f617
* f618 = per_US_2025; expected 10.491311640810535
scalar f618 = f616/f617
display "per_US_2025 = " %20.6f f618
* f619 = pct_US; expected 5.080040070401104
scalar f619 = (f616/f613-1)*100
display "pct_US = " %20.6f f619
* f620 = per_pct_US; expected -8.768305941567334
scalar f620 = (f618/f615-1)*100
display "per_pct_US = " %20.6f f620
* f621 = mwh_US_2008; expected 1380661744.95
quietly summarize value if role == "s_US_2008"
scalar f621 = r(sum)
display "mwh_US_2008 = " %20.6f f621
* f622 = acc_US_2008; expected 125037870.16666667
quietly summarize value if role == "c_US_2008"
scalar f622 = r(mean)
display "acc_US_2008 = " %20.6f f622
* f623 = per_US_2008; expected 11.041948676106488
scalar f623 = f621/f622
display "per_US_2008 = " %20.6f f623
* f624 = mwh_US_2009; expected 1364758152.98
quietly summarize value if role == "s_US_2009"
scalar f624 = r(sum)
display "mwh_US_2009 = " %20.6f f624
* f625 = acc_US_2009; expected 125208776.5
quietly summarize value if role == "c_US_2009"
scalar f625 = r(mean)
display "acc_US_2009 = " %20.6f f625
* f626 = per_US_2009; expected 10.899860146624786
scalar f626 = f624/f625
display "per_US_2009 = " %20.6f f626
* f627 = mwh_US_2011; expected 1422801093.0
quietly summarize value if role == "s_US_2011"
scalar f627 = r(sum)
display "mwh_US_2011 = " %20.6f f627
* f628 = acc_US_2011; expected 126143071.75
quietly summarize value if role == "c_US_2011"
scalar f628 = r(mean)
display "acc_US_2011 = " %20.6f f628
* f629 = per_US_2011; expected 11.279264673527344
scalar f629 = f627/f628
display "per_US_2011 = " %20.6f f629
* f630 = mwh_US_2012; expected 1374514707.97
quietly summarize value if role == "s_US_2012"
scalar f630 = r(sum)
display "mwh_US_2012 = " %20.6f f630
* f631 = acc_US_2012; expected 126832252.41666667
quietly summarize value if role == "c_US_2012"
scalar f631 = r(mean)
display "acc_US_2012 = " %20.6f f631
* f632 = per_US_2012; expected 10.837264826413971
scalar f632 = f630/f631
display "per_US_2012 = " %20.6f f632
* f633 = mwh_US_2013; expected 1394812128.93
quietly summarize value if role == "s_US_2013"
scalar f633 = r(sum)
display "mwh_US_2013 = " %20.6f f633
* f634 = acc_US_2013; expected 127776940.91666667
quietly summarize value if role == "c_US_2013"
scalar f634 = r(mean)
display "acc_US_2013 = " %20.6f f634
* f635 = per_US_2013; expected 10.915992501649152
scalar f635 = f633/f634
display "per_US_2013 = " %20.6f f635
* f636 = mwh_US_2014; expected 1407208311.0
quietly summarize value if role == "s_US_2014"
scalar f636 = r(sum)
display "mwh_US_2014 = " %20.6f f636
* f637 = acc_US_2014; expected 128680293.75
quietly summarize value if role == "c_US_2014"
scalar f637 = r(mean)
display "acc_US_2014 = " %20.6f f637
* f638 = per_US_2014; expected 10.935693958967201
scalar f638 = f636/f637
display "per_US_2014 = " %20.6f f638
* f639 = mwh_US_2015; expected 1404096498.74
quietly summarize value if role == "s_US_2015"
scalar f639 = r(sum)
display "mwh_US_2015 = " %20.6f f639
* f640 = acc_US_2015; expected 129811667.41666667
quietly summarize value if role == "c_US_2015"
scalar f640 = r(mean)
display "acc_US_2015 = " %20.6f f640
* f641 = per_US_2015; expected 10.8164121660433
scalar f641 = f639/f640
display "per_US_2015 = " %20.6f f641
* f642 = mwh_US_2016; expected 1411058153.0
quietly summarize value if role == "s_US_2016"
scalar f642 = r(sum)
display "mwh_US_2016 = " %20.6f f642
* f643 = acc_US_2016; expected 131068718.58333333
quietly summarize value if role == "c_US_2016"
scalar f643 = r(mean)
display "acc_US_2016 = " %20.6f f643
* f644 = per_US_2016; expected 10.765788879692533
scalar f644 = f642/f643
display "per_US_2016 = " %20.6f f644
* f645 = mwh_US_2017; expected 1378647742.1
quietly summarize value if role == "s_US_2017"
scalar f645 = r(sum)
display "mwh_US_2017 = " %20.6f f645
* f646 = acc_US_2017; expected 132579660.75
quietly summarize value if role == "c_US_2017"
scalar f646 = r(mean)
display "acc_US_2017 = " %20.6f f646
* f647 = per_US_2017; expected 10.398636821824873
scalar f647 = f645/f646
display "per_US_2017 = " %20.6f f647
* f648 = mwh_US_2018; expected 1469093058.95
quietly summarize value if role == "s_US_2018"
scalar f648 = r(sum)
display "mwh_US_2018 = " %20.6f f648
* f649 = acc_US_2018; expected 133893219.5
quietly summarize value if role == "c_US_2018"
scalar f649 = r(mean)
display "acc_US_2018 = " %20.6f f649
* f650 = per_US_2018; expected 10.972124387150165
scalar f650 = f648/f649
display "per_US_2018 = " %20.6f f650
* f651 = mwh_US_2019; expected 1440288909.0
quietly summarize value if role == "s_US_2019"
scalar f651 = r(sum)
display "mwh_US_2019 = " %20.6f f651
* f652 = acc_US_2019; expected 135249595.41666666
quietly summarize value if role == "c_US_2019"
scalar f652 = r(mean)
display "acc_US_2019 = " %20.6f f652
* f653 = per_US_2019; expected 10.649118058822044
scalar f653 = f651/f652
display "per_US_2019 = " %20.6f f653
* f654 = mwh_US_2020; expected 1464605045.79
quietly summarize value if role == "s_US_2020"
scalar f654 = r(sum)
display "mwh_US_2020 = " %20.6f f654
* f655 = acc_US_2020; expected 136681866.33333334
quietly summarize value if role == "c_US_2020"
scalar f655 = r(mean)
display "acc_US_2020 = " %20.6f f655
* f656 = per_US_2020; expected 10.71543054744504
scalar f656 = f654/f655
display "per_US_2020 = " %20.6f f656
* f657 = mwh_US_2021; expected 1470486882.06
quietly summarize value if role == "s_US_2021"
scalar f657 = r(sum)
display "mwh_US_2021 = " %20.6f f657
* f658 = acc_US_2021; expected 138308655.58333334
quietly summarize value if role == "c_US_2021"
scalar f658 = r(mean)
display "acc_US_2021 = " %20.6f f658
* f659 = per_US_2021; expected 10.631922317934805
scalar f659 = f657/f658
display "per_US_2021 = " %20.6f f659
* f660 = mwh_US_2022; expected 1509233162.35
quietly summarize value if role == "s_US_2022"
scalar f660 = r(sum)
display "mwh_US_2022 = " %20.6f f660
* f661 = acc_US_2022; expected 139854079.91666666
quietly summarize value if role == "c_US_2022"
scalar f661 = r(mean)
display "acc_US_2022 = " %20.6f f661
* f662 = per_US_2022; expected 10.791484690681104
scalar f662 = f660/f661
display "per_US_2022 = " %20.6f f662
* f663 = mwh_US_2023; expected 1450025183.91
quietly summarize value if role == "s_US_2023"
scalar f663 = r(sum)
display "mwh_US_2023 = " %20.6f f663
* f664 = acc_US_2023; expected 141282618.08333334
quietly summarize value if role == "c_US_2023"
scalar f664 = r(mean)
display "acc_US_2023 = " %20.6f f664
* f665 = per_US_2023; expected 10.26329497273844
scalar f665 = f663/f664
display "per_US_2023 = " %20.6f f665
* f666 = mwh_US_2024; expected 1482873585.88
quietly summarize value if role == "s_US_2024"
scalar f666 = r(sum)
display "mwh_US_2024 = " %20.6f f666
* f667 = acc_US_2024; expected 143144073.08333334
quietly summarize value if role == "c_US_2024"
scalar f667 = r(mean)
display "acc_US_2024 = " %20.6f f667
* f668 = per_US_2024; expected 10.359308310423193
scalar f668 = f666/f667
display "per_US_2024 = " %20.6f f668
