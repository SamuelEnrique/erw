* Reprint the figures of question q372 of chain 920 from q372.csv (Stata; not run here).
* How many wind turbines stand in the US, and which state has the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q372.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n; expected 77839.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "n = " %20.6f f1
* f2 = mw; expected 159586.768
quietly summarize value if role == "all"
scalar f2 = r(sum)
display "mw = " %20.6f f2
* f3 = n_AK; expected 144.0
quietly summarize value if role == "s_AK"
scalar f3 = r(N)
display "n_AK = " %20.6f f3
* f4 = n_AR; expected 63.0
quietly summarize value if role == "s_AR"
scalar f4 = r(N)
display "n_AR = " %20.6f f4
* f5 = n_AZ; expected 537.0
quietly summarize value if role == "s_AZ"
scalar f5 = r(N)
display "n_AZ = " %20.6f f5
* f6 = n_CA; expected 4947.0
quietly summarize value if role == "s_CA"
scalar f6 = r(N)
display "n_CA = " %20.6f f6
* f7 = n_CO; expected 3320.0
quietly summarize value if role == "s_CO"
scalar f7 = r(N)
display "n_CO = " %20.6f f7
* f8 = n_CT; expected 3.0
quietly summarize value if role == "s_CT"
scalar f8 = r(N)
display "n_CT = " %20.6f f8
* f9 = n_DE; expected 1.0
quietly summarize value if role == "s_DE"
scalar f9 = r(N)
display "n_DE = " %20.6f f9
* f10 = n_GU; expected 1.0
quietly summarize value if role == "s_GU"
scalar f10 = r(N)
display "n_GU = " %20.6f f10
* f11 = n_HI; expected 128.0
quietly summarize value if role == "s_HI"
scalar f11 = r(N)
display "n_HI = " %20.6f f11
* f12 = n_IA; expected 6514.0
quietly summarize value if role == "s_IA"
scalar f12 = r(N)
display "n_IA = " %20.6f f12
* f13 = n_ID; expected 588.0
quietly summarize value if role == "s_ID"
scalar f13 = r(N)
display "n_ID = " %20.6f f13
* f14 = n_IL; expected 3951.0
quietly summarize value if role == "s_IL"
scalar f14 = r(N)
display "n_IL = " %20.6f f14
* f15 = n_IN; expected 1762.0
quietly summarize value if role == "s_IN"
scalar f15 = r(N)
display "n_IN = " %20.6f f15
* f16 = n_KS; expected 4415.0
quietly summarize value if role == "s_KS"
scalar f16 = r(N)
display "n_KS = " %20.6f f16
* f17 = n_KY; expected 1.0
quietly summarize value if role == "s_KY"
scalar f17 = r(N)
display "n_KY = " %20.6f f17
* f18 = n_MA; expected 91.0
quietly summarize value if role == "s_MA"
scalar f18 = r(N)
display "n_MA = " %20.6f f18
* f19 = n_MD; expected 90.0
quietly summarize value if role == "s_MD"
scalar f19 = r(N)
display "n_MD = " %20.6f f19
* f20 = n_ME; expected 466.0
quietly summarize value if role == "s_ME"
scalar f20 = r(N)
display "n_ME = " %20.6f f20
* f21 = n_MI; expected 1713.0
quietly summarize value if role == "s_MI"
scalar f21 = r(N)
display "n_MI = " %20.6f f21
* f22 = n_MN; expected 2726.0
quietly summarize value if role == "s_MN"
scalar f22 = r(N)
display "n_MN = " %20.6f f22
* f23 = n_MO; expected 1107.0
quietly summarize value if role == "s_MO"
scalar f23 = r(N)
display "n_MO = " %20.6f f23
* f24 = n_MS; expected 41.0
quietly summarize value if role == "s_MS"
scalar f24 = r(N)
display "n_MS = " %20.6f f24
* f25 = n_MT; expected 1031.0
quietly summarize value if role == "s_MT"
scalar f25 = r(N)
display "n_MT = " %20.6f f25
* f26 = n_NC; expected 152.0
quietly summarize value if role == "s_NC"
scalar f26 = r(N)
display "n_NC = " %20.6f f26
* f27 = n_ND; expected 2334.0
quietly summarize value if role == "s_ND"
scalar f27 = r(N)
display "n_ND = " %20.6f f27
* f28 = n_NE; expected 1505.0
quietly summarize value if role == "s_NE"
scalar f28 = r(N)
display "n_NE = " %20.6f f28
* f29 = n_NH; expected 84.0
quietly summarize value if role == "s_NH"
scalar f29 = r(N)
display "n_NH = " %20.6f f29
* f30 = n_NJ; expected 6.0
quietly summarize value if role == "s_NJ"
scalar f30 = r(N)
display "n_NJ = " %20.6f f30
* f31 = n_NM; expected 2866.0
quietly summarize value if role == "s_NM"
scalar f31 = r(N)
display "n_NM = " %20.6f f31
* f32 = n_NV; expected 68.0
quietly summarize value if role == "s_NV"
scalar f32 = r(N)
display "n_NV = " %20.6f f32
* f33 = n_NY; expected 1461.0
quietly summarize value if role == "s_NY"
scalar f33 = r(N)
display "n_NY = " %20.6f f33
* f34 = n_OH; expected 525.0
quietly summarize value if role == "s_OH"
scalar f34 = r(N)
display "n_OH = " %20.6f f34
* f35 = n_OK; expected 5849.0
quietly summarize value if role == "s_OK"
scalar f35 = r(N)
display "n_OK = " %20.6f f35
* f36 = n_OR; expected 2187.0
quietly summarize value if role == "s_OR"
scalar f36 = r(N)
display "n_OR = " %20.6f f36
* f37 = n_PA; expected 814.0
quietly summarize value if role == "s_PA"
scalar f37 = r(N)
display "n_PA = " %20.6f f37
* f38 = n_PR; expected 63.0
quietly summarize value if role == "s_PR"
scalar f38 = r(N)
display "n_PR = " %20.6f f38
* f39 = n_RI; expected 35.0
quietly summarize value if role == "s_RI"
scalar f39 = r(N)
display "n_RI = " %20.6f f39
* f40 = n_SD; expected 1502.0
quietly summarize value if role == "s_SD"
scalar f40 = r(N)
display "n_SD = " %20.6f f40
* f41 = n_TN; expected 15.0
quietly summarize value if role == "s_TN"
scalar f41 = r(N)
display "n_TN = " %20.6f f41
* f42 = n_TX; expected 19943.0
quietly summarize value if role == "s_TX"
scalar f42 = r(N)
display "n_TX = " %20.6f f42
* f43 = n_UT; expected 208.0
quietly summarize value if role == "s_UT"
scalar f43 = r(N)
display "n_UT = " %20.6f f43
* f44 = n_VA; expected 15.0
quietly summarize value if role == "s_VA"
scalar f44 = r(N)
display "n_VA = " %20.6f f44
* f45 = n_VT; expected 73.0
quietly summarize value if role == "s_VT"
scalar f45 = r(N)
display "n_VT = " %20.6f f45
* f46 = n_WA; expected 1825.0
quietly summarize value if role == "s_WA"
scalar f46 = r(N)
display "n_WA = " %20.6f f46
* f47 = n_WI; expected 480.0
quietly summarize value if role == "s_WI"
scalar f47 = r(N)
display "n_WI = " %20.6f f47
* f48 = n_WV; expected 367.0
quietly summarize value if role == "s_WV"
scalar f48 = r(N)
display "n_WV = " %20.6f f48
* f49 = n_WY; expected 1698.0
quietly summarize value if role == "s_WY"
scalar f49 = r(N)
display "n_WY = " %20.6f f49
* f50 = mw_AK; expected 67.95
quietly summarize value if role == "s_AK"
scalar f50 = r(sum)
display "mw_AK = " %20.6f f50
* f51 = mw_AR; expected 144.1
quietly summarize value if role == "s_AR"
scalar f51 = r(sum)
display "mw_AR = " %20.6f f51
* f52 = mw_AZ; expected 1234.86
quietly summarize value if role == "s_AZ"
scalar f52 = r(sum)
display "mw_AZ = " %20.6f f52
* f53 = mw_CA; expected 6022.631
quietly summarize value if role == "s_CA"
scalar f53 = r(sum)
display "mw_CA = " %20.6f f53
* f54 = mw_CO; expected 5385.02
quietly summarize value if role == "s_CO"
scalar f54 = r(sum)
display "mw_CO = " %20.6f f54
* f55 = mw_CT; expected 5.8
quietly summarize value if role == "s_CT"
scalar f55 = r(sum)
display "mw_CT = " %20.6f f55
* f56 = mw_DE; expected 2.0
quietly summarize value if role == "s_DE"
scalar f56 = r(sum)
display "mw_DE = " %20.6f f56
* f57 = mw_GU; expected 0.275
quietly summarize value if role == "s_GU"
scalar f57 = r(sum)
display "mw_GU = " %20.6f f57
* f58 = mw_HI; expected 236.46
quietly summarize value if role == "s_HI"
scalar f58 = r(sum)
display "mw_HI = " %20.6f f58
* f59 = mw_IA; expected 13654.495
quietly summarize value if role == "s_IA"
scalar f59 = r(sum)
display "mw_IA = " %20.6f f59
* f60 = mw_ID; expected 1132.3
quietly summarize value if role == "s_ID"
scalar f60 = r(sum)
display "mw_ID = " %20.6f f60
* f61 = mw_IL; expected 8478.853
quietly summarize value if role == "s_IL"
scalar f61 = r(sum)
display "mw_IL = " %20.6f f61
* f62 = mw_IN; expected 3622.48
quietly summarize value if role == "s_IN"
scalar f62 = r(sum)
display "mw_IN = " %20.6f f62
* f63 = mw_KS; expected 9696.635
quietly summarize value if role == "s_KS"
scalar f63 = r(sum)
display "mw_KS = " %20.6f f63
* f64 = mw_KY; expected 0.0
quietly summarize value if role == "s_KY"
scalar f64 = r(sum)
display "mw_KY = " %20.6f f64
* f65 = mw_MA; expected 122.87
quietly summarize value if role == "s_MA"
scalar f65 = r(sum)
display "mw_MA = " %20.6f f65
* f66 = mw_MD; expected 240.35
quietly summarize value if role == "s_MD"
scalar f66 = r(sum)
display "mw_MD = " %20.6f f66
* f67 = mw_ME; expected 1216.0
quietly summarize value if role == "s_ME"
scalar f67 = r(sum)
display "mw_ME = " %20.6f f67
* f68 = mw_MI; expected 3731.87
quietly summarize value if role == "s_MI"
scalar f68 = r(sum)
display "mw_MI = " %20.6f f68
* f69 = mw_MN; expected 4824.13
quietly summarize value if role == "s_MN"
scalar f69 = r(sum)
display "mw_MN = " %20.6f f69
* f70 = mw_MO; expected 2433.21
quietly summarize value if role == "s_MO"
scalar f70 = r(sum)
display "mw_MO = " %20.6f f70
* f71 = mw_MS; expected 184.5
quietly summarize value if role == "s_MS"
scalar f71 = r(sum)
display "mw_MS = " %20.6f f71
* f72 = mw_MT; expected 2138.38
quietly summarize value if role == "s_MT"
scalar f72 = r(sum)
display "mw_MT = " %20.6f f72
* f73 = mw_NC; expected 397.0
quietly summarize value if role == "s_NC"
scalar f73 = r(sum)
display "mw_NC = " %20.6f f73
* f74 = mw_ND; expected 4942.02
quietly summarize value if role == "s_ND"
scalar f74 = r(sum)
display "mw_ND = " %20.6f f74
* f75 = mw_NE; expected 3442.83
quietly summarize value if role == "s_NE"
scalar f75 = r(sum)
display "mw_NE = " %20.6f f75
* f76 = mw_NH; expected 214.15
quietly summarize value if role == "s_NH"
scalar f76 = r(sum)
display "mw_NH = " %20.6f f76
* f77 = mw_NJ; expected 9.0
quietly summarize value if role == "s_NJ"
scalar f77 = r(sum)
display "mw_NJ = " %20.6f f77
* f78 = mw_NM; expected 4322.2699999999995
quietly summarize value if role == "s_NM"
scalar f78 = r(sum)
display "mw_NM = " %20.6f f78
* f79 = mw_NV; expected 151.79999999999998
quietly summarize value if role == "s_NV"
scalar f79 = r(sum)
display "mw_NV = " %20.6f f79
* f80 = mw_NY; expected 2854.26
quietly summarize value if role == "s_NY"
scalar f80 = r(sum)
display "mw_NY = " %20.6f f80
* f81 = mw_OH; expected 1108.38
quietly summarize value if role == "s_OH"
scalar f81 = r(sum)
display "mw_OH = " %20.6f f81
* f82 = mw_OK; expected 12941.975
quietly summarize value if role == "s_OK"
scalar f82 = r(sum)
display "mw_OK = " %20.6f f82
* f83 = mw_OR; expected 4299.38
quietly summarize value if role == "s_OR"
scalar f83 = r(sum)
display "mw_OR = " %20.6f f83
* f84 = mw_PA; expected 1546.8
quietly summarize value if role == "s_PA"
scalar f84 = r(sum)
display "mw_PA = " %20.6f f84
* f85 = mw_PR; expected 128.525
quietly summarize value if role == "s_PR"
scalar f85 = r(sum)
display "mw_PR = " %20.6f f85
* f86 = mw_RI; expected 79.385
quietly summarize value if role == "s_RI"
scalar f86 = r(sum)
display "mw_RI = " %20.6f f86
* f87 = mw_SD; expected 3614.274
quietly summarize value if role == "s_SD"
scalar f87 = r(sum)
display "mw_SD = " %20.6f f87
* f88 = mw_TN; expected 27.0
quietly summarize value if role == "s_TN"
scalar f88 = r(sum)
display "mw_TN = " %20.6f f88
* f89 = mw_TX; expected 43928.365
quietly summarize value if role == "s_TX"
scalar f89 = r(sum)
display "mw_TX = " %20.6f f89
* f90 = mw_UT; expected 390.675
quietly summarize value if role == "s_UT"
scalar f90 = r(sum)
display "mw_UT = " %20.6f f90
* f91 = mw_VA; expected 0.0
quietly summarize value if role == "s_VA"
scalar f91 = r(sum)
display "mw_VA = " %20.6f f91
* f92 = mw_VT; expected 149.6
quietly summarize value if role == "s_VT"
scalar f92 = r(sum)
display "mw_VT = " %20.6f f92
* f93 = mw_WA; expected 3395.45
quietly summarize value if role == "s_WA"
scalar f93 = r(sum)
display "mw_WA = " %20.6f f93
* f94 = mw_WI; expected 827.77
quietly summarize value if role == "s_WI"
scalar f94 = r(sum)
display "mw_WI = " %20.6f f94
* f95 = mw_WV; expected 602.0
quietly summarize value if role == "s_WV"
scalar f95 = r(sum)
display "mw_WV = " %20.6f f95
* f96 = mw_WY; expected 4630.69
quietly summarize value if role == "s_WY"
scalar f96 = r(sum)
display "mw_WY = " %20.6f f96
