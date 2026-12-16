* Reprint the figures of question q308 of chain 920 from q308.csv (Stata; not run here).
* Do businesses pay less than homes for natural gas, and in how many states?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q308.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pr_mean_AK; expected 13.828333333333333
quietly summarize value if role == "pr_AK"
scalar f1 = r(mean)
display "pr_mean_AK = " %20.6f f1
* f2 = pc_mean_AK; expected 12.37
quietly summarize value if role == "pc_AK"
scalar f2 = r(mean)
display "pc_mean_AK = " %20.6f f2
* f3 = pr_mean_AL; expected 20.660833333333333
quietly summarize value if role == "pr_AL"
scalar f3 = r(mean)
display "pr_mean_AL = " %20.6f f3
* f4 = pc_mean_AL; expected 13.699166666666668
quietly summarize value if role == "pc_AL"
scalar f4 = r(mean)
display "pc_mean_AL = " %20.6f f4
* f5 = pr_mean_AR; expected 25.679166666666664
quietly summarize value if role == "pr_AR"
scalar f5 = r(mean)
display "pr_mean_AR = " %20.6f f5
* f6 = pc_mean_AR; expected 11.653333333333334
quietly summarize value if role == "pc_AR"
scalar f6 = r(mean)
display "pc_mean_AR = " %20.6f f6
* f7 = pr_mean_AZ; expected 20.953333333333333
quietly summarize value if role == "pr_AZ"
scalar f7 = r(mean)
display "pr_mean_AZ = " %20.6f f7
* f8 = pc_mean_AZ; expected 9.393333333333333
quietly summarize value if role == "pc_AZ"
scalar f8 = r(mean)
display "pc_mean_AZ = " %20.6f f8
* f9 = pr_mean_CA; expected 21.9575
quietly summarize value if role == "pr_CA"
scalar f9 = r(mean)
display "pr_mean_CA = " %20.6f f9
* f10 = pc_mean_CA; expected 16.416666666666668
quietly summarize value if role == "pc_CA"
scalar f10 = r(mean)
display "pc_mean_CA = " %20.6f f10
* f11 = pr_mean_CO; expected 12.938333333333333
quietly summarize value if role == "pr_CO"
scalar f11 = r(mean)
display "pr_mean_CO = " %20.6f f11
* f12 = pc_mean_CO; expected 9.765833333333333
quietly summarize value if role == "pc_CO"
scalar f12 = r(mean)
display "pc_mean_CO = " %20.6f f12
* f13 = pr_mean_DC; expected 20.099999999999998
quietly summarize value if role == "pr_DC"
scalar f13 = r(mean)
display "pr_mean_DC = " %20.6f f13
* f14 = pc_mean_DC; expected 14.553333333333335
quietly summarize value if role == "pc_DC"
scalar f14 = r(mean)
display "pc_mean_DC = " %20.6f f14
* f15 = pr_mean_DE; expected 21.793333333333337
quietly summarize value if role == "pr_DE"
scalar f15 = r(mean)
display "pr_mean_DE = " %20.6f f15
* f16 = pc_mean_DE; expected 13.296666666666667
quietly summarize value if role == "pc_DE"
scalar f16 = r(mean)
display "pc_mean_DE = " %20.6f f16
* f17 = pr_mean_FL; expected 26.97083333333333
quietly summarize value if role == "pr_FL"
scalar f17 = r(mean)
display "pr_mean_FL = " %20.6f f17
* f18 = pc_mean_FL; expected 12.051666666666668
quietly summarize value if role == "pc_FL"
scalar f18 = r(mean)
display "pc_mean_FL = " %20.6f f18
* f19 = pr_mean_GA; expected 26.734166666666667
quietly summarize value if role == "pr_GA"
scalar f19 = r(mean)
display "pr_mean_GA = " %20.6f f19
* f20 = pc_mean_GA; expected 9.920833333333333
quietly summarize value if role == "pc_GA"
scalar f20 = r(mean)
display "pc_mean_GA = " %20.6f f20
* f21 = pr_mean_HI; expected 52.58833333333334
quietly summarize value if role == "pr_HI"
scalar f21 = r(mean)
display "pr_mean_HI = " %20.6f f21
* f22 = pc_mean_HI; expected 39.123333333333335
quietly summarize value if role == "pc_HI"
scalar f22 = r(mean)
display "pc_mean_HI = " %20.6f f22
* f23 = pr_mean_IA; expected 14.859166666666667
quietly summarize value if role == "pr_IA"
scalar f23 = r(mean)
display "pr_mean_IA = " %20.6f f23
* f24 = pc_mean_IA; expected 9.098333333333334
quietly summarize value if role == "pc_IA"
scalar f24 = r(mean)
display "pc_mean_IA = " %20.6f f24
* f25 = pr_mean_ID; expected 9.496666666666666
quietly summarize value if role == "pr_ID"
scalar f25 = r(mean)
display "pr_mean_ID = " %20.6f f25
* f26 = pc_mean_ID; expected 6.915
quietly summarize value if role == "pc_ID"
scalar f26 = r(mean)
display "pc_mean_ID = " %20.6f f26
* f27 = pr_mean_IL; expected 15.146666666666667
quietly summarize value if role == "pr_IL"
scalar f27 = r(mean)
display "pr_mean_IL = " %20.6f f27
* f28 = pc_mean_IL; expected 12.959166666666667
quietly summarize value if role == "pc_IL"
scalar f28 = r(mean)
display "pc_mean_IL = " %20.6f f28
* f29 = pr_mean_IN; expected 15.954166666666666
quietly summarize value if role == "pr_IN"
scalar f29 = r(mean)
display "pr_mean_IN = " %20.6f f29
* f30 = pc_mean_IN; expected 10.099166666666667
quietly summarize value if role == "pc_IN"
scalar f30 = r(mean)
display "pc_mean_IN = " %20.6f f30
* f31 = pr_mean_KS; expected 20.503333333333334
quietly summarize value if role == "pr_KS"
scalar f31 = r(mean)
display "pr_mean_KS = " %20.6f f31
* f32 = pc_mean_KS; expected 13.614166666666668
quietly summarize value if role == "pc_KS"
scalar f32 = r(mean)
display "pc_mean_KS = " %20.6f f32
* f33 = pr_mean_KY; expected 21.435000000000002
quietly summarize value if role == "pr_KY"
scalar f33 = r(mean)
display "pr_mean_KY = " %20.6f f33
* f34 = pc_mean_KY; expected 13.594166666666666
quietly summarize value if role == "pc_KY"
scalar f34 = r(mean)
display "pc_mean_KY = " %20.6f f34
* f35 = pr_mean_LA; expected 21.124166666666667
quietly summarize value if role == "pr_LA"
scalar f35 = r(mean)
display "pr_mean_LA = " %20.6f f35
* f36 = pc_mean_LA; expected 12.863333333333335
quietly summarize value if role == "pc_LA"
scalar f36 = r(mean)
display "pc_mean_LA = " %20.6f f36
* f37 = pr_mean_MA; expected 25.56833333333333
quietly summarize value if role == "pr_MA"
scalar f37 = r(mean)
display "pr_mean_MA = " %20.6f f37
* f38 = pc_mean_MA; expected 16.44333333333333
quietly summarize value if role == "pc_MA"
scalar f38 = r(mean)
display "pc_mean_MA = " %20.6f f38
* f39 = pr_mean_MI; expected 13.1975
quietly summarize value if role == "pr_MI"
scalar f39 = r(mean)
display "pr_mean_MI = " %20.6f f39
* f40 = pc_mean_MI; expected 10.614166666666668
quietly summarize value if role == "pc_MI"
scalar f40 = r(mean)
display "pc_mean_MI = " %20.6f f40
* f41 = pr_mean_MS; expected 22.104166666666668
quietly summarize value if role == "pr_MS"
scalar f41 = r(mean)
display "pr_mean_MS = " %20.6f f41
* f42 = pc_mean_MS; expected 12.825000000000001
quietly summarize value if role == "pc_MS"
scalar f42 = r(mean)
display "pc_mean_MS = " %20.6f f42
* f43 = pr_mean_MT; expected 10.4825
quietly summarize value if role == "pr_MT"
scalar f43 = r(mean)
display "pr_mean_MT = " %20.6f f43
* f44 = pc_mean_MT; expected 9.61
quietly summarize value if role == "pc_MT"
scalar f44 = r(mean)
display "pc_mean_MT = " %20.6f f44
* f45 = pr_mean_ND; expected 14.108333333333334
quietly summarize value if role == "pr_ND"
scalar f45 = r(mean)
display "pr_mean_ND = " %20.6f f45
* f46 = pc_mean_ND; expected 7.145
quietly summarize value if role == "pc_ND"
scalar f46 = r(mean)
display "pc_mean_ND = " %20.6f f46
* f47 = pr_mean_NE; expected 15.9275
quietly summarize value if role == "pr_NE"
scalar f47 = r(mean)
display "pr_mean_NE = " %20.6f f47
* f48 = pc_mean_NE; expected 8.9225
quietly summarize value if role == "pc_NE"
scalar f48 = r(mean)
display "pc_mean_NE = " %20.6f f48
* f49 = pr_mean_NH; expected 21.006666666666668
quietly summarize value if role == "pr_NH"
scalar f49 = r(mean)
display "pr_mean_NH = " %20.6f f49
* f50 = pc_mean_NH; expected 14.745
quietly summarize value if role == "pc_NH"
scalar f50 = r(mean)
display "pc_mean_NH = " %20.6f f50
* f51 = pr_mean_NM; expected 11.495
quietly summarize value if role == "pr_NM"
scalar f51 = r(mean)
display "pr_mean_NM = " %20.6f f51
* f52 = pc_mean_NM; expected 6.266666666666667
quietly summarize value if role == "pc_NM"
scalar f52 = r(mean)
display "pc_mean_NM = " %20.6f f52
* f53 = pr_mean_NV; expected 14.097500000000002
quietly summarize value if role == "pr_NV"
scalar f53 = r(mean)
display "pr_mean_NV = " %20.6f f53
* f54 = pc_mean_NV; expected 7.366666666666666
quietly summarize value if role == "pc_NV"
scalar f54 = r(mean)
display "pc_mean_NV = " %20.6f f54
* f55 = pr_mean_NY; expected 21.096666666666668
quietly summarize value if role == "pr_NY"
scalar f55 = r(mean)
display "pr_mean_NY = " %20.6f f55
* f56 = pc_mean_NY; expected 11.2525
quietly summarize value if role == "pc_NY"
scalar f56 = r(mean)
display "pc_mean_NY = " %20.6f f56
* f57 = pr_mean_OH; expected 23.574166666666667
quietly summarize value if role == "pr_OH"
scalar f57 = r(mean)
display "pr_mean_OH = " %20.6f f57
* f58 = pc_mean_OH; expected 9.075833333333334
quietly summarize value if role == "pc_OH"
scalar f58 = r(mean)
display "pc_mean_OH = " %20.6f f58
* f59 = pr_mean_OK; expected 23.575833333333335
quietly summarize value if role == "pr_OK"
scalar f59 = r(mean)
display "pr_mean_OK = " %20.6f f59
* f60 = pc_mean_OK; expected 13.850833333333334
quietly summarize value if role == "pc_OK"
scalar f60 = r(mean)
display "pc_mean_OK = " %20.6f f60
* f61 = pr_mean_OR; expected 18.62333333333333
quietly summarize value if role == "pr_OR"
scalar f61 = r(mean)
display "pr_mean_OR = " %20.6f f61
* f62 = pc_mean_OR; expected 12.5875
quietly summarize value if role == "pc_OR"
scalar f62 = r(mean)
display "pc_mean_OR = " %20.6f f62
* f63 = pr_mean_PA; expected 19.0925
quietly summarize value if role == "pr_PA"
scalar f63 = r(mean)
display "pr_mean_PA = " %20.6f f63
* f64 = pc_mean_PA; expected 14.408333333333333
quietly summarize value if role == "pc_PA"
scalar f64 = r(mean)
display "pc_mean_PA = " %20.6f f64
* f65 = pr_mean_SD; expected 12.473333333333334
quietly summarize value if role == "pr_SD"
scalar f65 = r(mean)
display "pr_mean_SD = " %20.6f f65
* f66 = pc_mean_SD; expected 8.14
quietly summarize value if role == "pc_SD"
scalar f66 = r(mean)
display "pc_mean_SD = " %20.6f f66
* f67 = pr_mean_TN; expected 15.706666666666665
quietly summarize value if role == "pr_TN"
scalar f67 = r(mean)
display "pr_mean_TN = " %20.6f f67
* f68 = pc_mean_TN; expected 10.75
quietly summarize value if role == "pc_TN"
scalar f68 = r(mean)
display "pc_mean_TN = " %20.6f f68
* f69 = pr_mean_TX; expected 24.814999999999998
quietly summarize value if role == "pr_TX"
scalar f69 = r(mean)
display "pr_mean_TX = " %20.6f f69
* f70 = pc_mean_TX; expected 11.286666666666667
quietly summarize value if role == "pc_TX"
scalar f70 = r(mean)
display "pc_mean_TX = " %20.6f f70
* f71 = pr_mean_UT; expected 10.715000000000002
quietly summarize value if role == "pr_UT"
scalar f71 = r(mean)
display "pr_mean_UT = " %20.6f f71
* f72 = pc_mean_UT; expected 8.272499999999999
quietly summarize value if role == "pc_UT"
scalar f72 = r(mean)
display "pc_mean_UT = " %20.6f f72
* f73 = pr_mean_VA; expected 21.0475
quietly summarize value if role == "pr_VA"
scalar f73 = r(mean)
display "pr_mean_VA = " %20.6f f73
* f74 = pc_mean_VA; expected 11.701666666666666
quietly summarize value if role == "pc_VA"
scalar f74 = r(mean)
display "pc_mean_VA = " %20.6f f74
* f75 = pr_mean_VT; expected 21.919166666666666
quietly summarize value if role == "pr_VT"
scalar f75 = r(mean)
display "pr_mean_VT = " %20.6f f75
* f76 = pc_mean_VT; expected 7.447500000000001
quietly summarize value if role == "pc_VT"
scalar f76 = r(mean)
display "pc_mean_VT = " %20.6f f76
* f77 = pr_mean_WA; expected 19.6275
quietly summarize value if role == "pr_WA"
scalar f77 = r(mean)
display "pr_mean_WA = " %20.6f f77
* f78 = pc_mean_WA; expected 14.780000000000001
quietly summarize value if role == "pc_WA"
scalar f78 = r(mean)
display "pc_mean_WA = " %20.6f f78
* f79 = pr_mean_WI; expected 12.405000000000001
quietly summarize value if role == "pr_WI"
scalar f79 = r(mean)
display "pr_mean_WI = " %20.6f f79
* f80 = pc_mean_WI; expected 8.125833333333334
quietly summarize value if role == "pc_WI"
scalar f80 = r(mean)
display "pc_mean_WI = " %20.6f f80
* f81 = pr_mean_WV; expected 20.253333333333334
quietly summarize value if role == "pr_WV"
scalar f81 = r(mean)
display "pr_mean_WV = " %20.6f f81
* f82 = pc_mean_WV; expected 11.43
quietly summarize value if role == "pc_WV"
scalar f82 = r(mean)
display "pc_mean_WV = " %20.6f f82
* f83 = pr_mean_WY; expected 16.4375
quietly summarize value if role == "pr_WY"
scalar f83 = r(mean)
display "pr_mean_WY = " %20.6f f83
* f84 = pc_mean_WY; expected 8.975833333333332
quietly summarize value if role == "pc_WY"
scalar f84 = r(mean)
display "pc_mean_WY = " %20.6f f84
* f85 = pr_mean_US; expected 18.63083333333333
quietly summarize value if role == "pr_US"
scalar f85 = r(mean)
display "pr_mean_US = " %20.6f f85
* f86 = pc_mean_US; expected 11.435
quietly summarize value if role == "pc_US"
scalar f86 = r(mean)
display "pc_mean_US = " %20.6f f86
