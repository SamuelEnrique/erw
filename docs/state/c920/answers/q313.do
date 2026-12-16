* Reprint the figures of question q313 of chain 920 from q313.csv (Stata; not run here).
* How much electricity do the country's trains, subways and trams buy, and in which states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q313.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tra_AK; expected 0.0
quietly summarize value if role == "tra_AK"
scalar f1 = r(sum)
display "tra_AK = " %20.6f f1
* f2 = tra_AL; expected 0.0
quietly summarize value if role == "tra_AL"
scalar f2 = r(sum)
display "tra_AL = " %20.6f f2
* f3 = tra_AR; expected 287.0
quietly summarize value if role == "tra_AR"
scalar f3 = r(sum)
display "tra_AR = " %20.6f f3
* f4 = tra_AZ; expected 10969.0
quietly summarize value if role == "tra_AZ"
scalar f4 = r(sum)
display "tra_AZ = " %20.6f f4
* f5 = tra_CA; expected 706354.01
quietly summarize value if role == "tra_CA"
scalar f5 = r(sum)
display "tra_CA = " %20.6f f5
* f6 = tra_CO; expected 87773.0
quietly summarize value if role == "tra_CO"
scalar f6 = r(sum)
display "tra_CO = " %20.6f f6
* f7 = tra_CT; expected 171876.01
quietly summarize value if role == "tra_CT"
scalar f7 = r(sum)
display "tra_CT = " %20.6f f7
* f8 = tra_DC; expected 334336.0
quietly summarize value if role == "tra_DC"
scalar f8 = r(sum)
display "tra_DC = " %20.6f f8
* f9 = tra_DE; expected 0.0
quietly summarize value if role == "tra_DE"
scalar f9 = r(sum)
display "tra_DE = " %20.6f f9
* f10 = tra_FL; expected 67780.01
quietly summarize value if role == "tra_FL"
scalar f10 = r(sum)
display "tra_FL = " %20.6f f10
* f11 = tra_GA; expected 164100.02
quietly summarize value if role == "tra_GA"
scalar f11 = r(sum)
display "tra_GA = " %20.6f f11
* f12 = tra_HI; expected 0.0
quietly summarize value if role == "tra_HI"
scalar f12 = r(sum)
display "tra_HI = " %20.6f f12
* f13 = tra_IA; expected 0.0
quietly summarize value if role == "tra_IA"
scalar f13 = r(sum)
display "tra_IA = " %20.6f f13
* f14 = tra_ID; expected 0.0
quietly summarize value if role == "tra_ID"
scalar f14 = r(sum)
display "tra_ID = " %20.6f f14
* f15 = tra_IL; expected 542668.0
quietly summarize value if role == "tra_IL"
scalar f15 = r(sum)
display "tra_IL = " %20.6f f15
* f16 = tra_IN; expected 21776.010000000002
quietly summarize value if role == "tra_IN"
scalar f16 = r(sum)
display "tra_IN = " %20.6f f16
* f17 = tra_KS; expected 0.0
quietly summarize value if role == "tra_KS"
scalar f17 = r(sum)
display "tra_KS = " %20.6f f17
* f18 = tra_KY; expected 0.0
quietly summarize value if role == "tra_KY"
scalar f18 = r(sum)
display "tra_KY = " %20.6f f18
* f19 = tra_LA; expected 9358.0
quietly summarize value if role == "tra_LA"
scalar f19 = r(sum)
display "tra_LA = " %20.6f f19
* f20 = tra_MA; expected 300519.99
quietly summarize value if role == "tra_MA"
scalar f20 = r(sum)
display "tra_MA = " %20.6f f20
* f21 = tra_MD; expected 409453.02
quietly summarize value if role == "tra_MD"
scalar f21 = r(sum)
display "tra_MD = " %20.6f f21
* f22 = tra_ME; expected 0.0
quietly summarize value if role == "tra_ME"
scalar f22 = r(sum)
display "tra_ME = " %20.6f f22
* f23 = tra_MI; expected 6139.02
quietly summarize value if role == "tra_MI"
scalar f23 = r(sum)
display "tra_MI = " %20.6f f23
* f24 = tra_MN; expected 14806.01
quietly summarize value if role == "tra_MN"
scalar f24 = r(sum)
display "tra_MN = " %20.6f f24
* f25 = tra_MO; expected 26512.0
quietly summarize value if role == "tra_MO"
scalar f25 = r(sum)
display "tra_MO = " %20.6f f25
* f26 = tra_MS; expected 0.0
quietly summarize value if role == "tra_MS"
scalar f26 = r(sum)
display "tra_MS = " %20.6f f26
* f27 = tra_MT; expected 0.0
quietly summarize value if role == "tra_MT"
scalar f27 = r(sum)
display "tra_MT = " %20.6f f27
* f28 = tra_NC; expected 12494.0
quietly summarize value if role == "tra_NC"
scalar f28 = r(sum)
display "tra_NC = " %20.6f f28
* f29 = tra_ND; expected 0.0
quietly summarize value if role == "tra_ND"
scalar f29 = r(sum)
display "tra_ND = " %20.6f f29
* f30 = tra_NE; expected 0.0
quietly summarize value if role == "tra_NE"
scalar f30 = r(sum)
display "tra_NE = " %20.6f f30
* f31 = tra_NH; expected 0.0
quietly summarize value if role == "tra_NH"
scalar f31 = r(sum)
display "tra_NH = " %20.6f f31
* f32 = tra_NJ; expected 408209.99
quietly summarize value if role == "tra_NJ"
scalar f32 = r(sum)
display "tra_NJ = " %20.6f f32
* f33 = tra_NM; expected 0.0
quietly summarize value if role == "tra_NM"
scalar f33 = r(sum)
display "tra_NM = " %20.6f f33
* f34 = tra_NV; expected 7407.02
quietly summarize value if role == "tra_NV"
scalar f34 = r(sum)
display "tra_NV = " %20.6f f34
* f35 = tra_NY; expected 2929664.0
quietly summarize value if role == "tra_NY"
scalar f35 = r(sum)
display "tra_NY = " %20.6f f35
* f36 = tra_OH; expected 33821.01
quietly summarize value if role == "tra_OH"
scalar f36 = r(sum)
display "tra_OH = " %20.6f f36
* f37 = tra_OK; expected 0.0
quietly summarize value if role == "tra_OK"
scalar f37 = r(sum)
display "tra_OK = " %20.6f f37
* f38 = tra_OR; expected 22715.02
quietly summarize value if role == "tra_OR"
scalar f38 = r(sum)
display "tra_OR = " %20.6f f38
* f39 = tra_PA; expected 537701.0
quietly summarize value if role == "tra_PA"
scalar f39 = r(sum)
display "tra_PA = " %20.6f f39
* f40 = tra_RI; expected 24571.01
quietly summarize value if role == "tra_RI"
scalar f40 = r(sum)
display "tra_RI = " %20.6f f40
* f41 = tra_SC; expected 0.0
quietly summarize value if role == "tra_SC"
scalar f41 = r(sum)
display "tra_SC = " %20.6f f41
* f42 = tra_SD; expected 0.0
quietly summarize value if role == "tra_SD"
scalar f42 = r(sum)
display "tra_SD = " %20.6f f42
* f43 = tra_TN; expected 0.0
quietly summarize value if role == "tra_TN"
scalar f43 = r(sum)
display "tra_TN = " %20.6f f43
* f44 = tra_TX; expected 11454.01
quietly summarize value if role == "tra_TX"
scalar f44 = r(sum)
display "tra_TX = " %20.6f f44
* f45 = tra_UT; expected 52050.01
quietly summarize value if role == "tra_UT"
scalar f45 = r(sum)
display "tra_UT = " %20.6f f45
* f46 = tra_VA; expected 295623.01
quietly summarize value if role == "tra_VA"
scalar f46 = r(sum)
display "tra_VA = " %20.6f f46
* f47 = tra_VT; expected 0.0
quietly summarize value if role == "tra_VT"
scalar f47 = r(sum)
display "tra_VT = " %20.6f f47
* f48 = tra_WA; expected 102624.01000000001
quietly summarize value if role == "tra_WA"
scalar f48 = r(sum)
display "tra_WA = " %20.6f f48
* f49 = tra_WI; expected 1319.01
quietly summarize value if role == "tra_WI"
scalar f49 = r(sum)
display "tra_WI = " %20.6f f49
* f50 = tra_WV; expected 0.0
quietly summarize value if role == "tra_WV"
scalar f50 = r(sum)
display "tra_WV = " %20.6f f50
* f51 = tra_WY; expected 0.0
quietly summarize value if role == "tra_WY"
scalar f51 = r(sum)
display "tra_WY = " %20.6f f51
* f52 = tra_US; expected 7314360.01
quietly summarize value if role == "tra_US"
scalar f52 = r(sum)
display "tra_US = " %20.6f f52
* f53 = us_ALL; expected 4079909353.79
quietly summarize value if role == "us_ALL"
scalar f53 = r(sum)
display "us_ALL = " %20.6f f53
* f54 = us_RES; expected 1519150969.1
quietly summarize value if role == "us_RES"
scalar f54 = r(sum)
display "us_RES = " %20.6f f54
* f55 = tra_share_us; expected 0.17927751270271194
scalar f55 = f52/f53*100
display "tra_share_us = " %20.6f f55
* f56 = tra_vs_res; expected 0.4814768353360753
scalar f56 = f52/f54*100
display "tra_vs_res = " %20.6f f56
