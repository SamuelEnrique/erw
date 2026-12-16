* Reprint the figures of question q463 of chain 920 from q463.csv (Stata; not run here).
* How many of the country's gas power plants can switch to oil when gas runs short?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q463.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_gas; expected 1820.0
quietly summarize value if role == "gas"
scalar f1 = r(N)
display "n_gas = " %20.6f f1
* f2 = mw_gas; expected 162097.9
quietly summarize value if role == "gas"
scalar f2 = r(sum)
display "mw_gas = " %20.6f f2
* f3 = n_switch; expected 1629.0
quietly summarize value if role == "switch"
scalar f3 = r(N)
display "n_switch = " %20.6f f3
* f4 = mw_switch; expected 147098.8
quietly summarize value if role == "switch"
scalar f4 = r(sum)
display "mw_switch = " %20.6f f4
* f5 = n_switch_1h; expected 1255.0
quietly summarize value if role == "switch_1h"
scalar f5 = r(N)
display "n_switch_1h = " %20.6f f5
* f6 = mw_switch_1h; expected 91653.1
quietly summarize value if role == "switch_1h"
scalar f6 = r(sum)
display "mw_switch_1h = " %20.6f f6
* f7 = n_gas_ne; expected 97.0
quietly summarize value if role == "gas_ne"
scalar f7 = r(N)
display "n_gas_ne = " %20.6f f7
* f8 = mw_gas_ne; expected 6625.0
quietly summarize value if role == "gas_ne"
scalar f8 = r(sum)
display "mw_gas_ne = " %20.6f f8
* f9 = n_switch_ne; expected 97.0
quietly summarize value if role == "switch_ne"
scalar f9 = r(N)
display "n_switch_ne = " %20.6f f9
* f10 = mw_switch_ne; expected 6625.0
quietly summarize value if role == "switch_ne"
scalar f10 = r(sum)
display "mw_switch_ne = " %20.6f f10
* f11 = n_switch_1h_ne; expected 76.0
quietly summarize value if role == "switch_1h_ne"
scalar f11 = r(N)
display "n_switch_1h_ne = " %20.6f f11
* f12 = mw_switch_1h_ne; expected 3824.3
quietly summarize value if role == "switch_1h_ne"
scalar f12 = r(sum)
display "mw_switch_1h_ne = " %20.6f f12
* f13 = n_switch_air; expected 1050.0
quietly summarize value if role == "switch_air"
scalar f13 = r(N)
display "n_switch_air = " %20.6f f13
* f14 = mw_switch_air; expected 99831.1
quietly summarize value if role == "switch_air"
scalar f14 = r(sum)
display "mw_switch_air = " %20.6f f14
* f15 = n_switch_storage; expected 742.0
quietly summarize value if role == "switch_storage"
scalar f15 = r(N)
display "n_switch_storage = " %20.6f f15
* f16 = mw_switch_storage; expected 69100.8
quietly summarize value if role == "switch_storage"
scalar f16 = r(sum)
display "mw_switch_storage = " %20.6f f16
* f17 = n_switch_neither; expected 406.0
quietly summarize value if role == "switch_neither"
scalar f17 = r(N)
display "n_switch_neither = " %20.6f f17
* f18 = mw_switch_neither; expected 32986.6
quietly summarize value if role == "switch_neither"
scalar f18 = r(sum)
display "mw_switch_neither = " %20.6f f18
* f19 = mw_switch_st_AK; expected 321.7
quietly summarize value if role == "switch_st_AK"
scalar f19 = r(sum)
display "mw_switch_st_AK = " %20.6f f19
* f20 = mw_switch_st_AL; expected 3363.3
quietly summarize value if role == "switch_st_AL"
scalar f20 = r(sum)
display "mw_switch_st_AL = " %20.6f f20
* f21 = mw_switch_st_AR; expected 883.4
quietly summarize value if role == "switch_st_AR"
scalar f21 = r(sum)
display "mw_switch_st_AR = " %20.6f f21
* f22 = mw_switch_st_AZ; expected 1269.3
quietly summarize value if role == "switch_st_AZ"
scalar f22 = r(sum)
display "mw_switch_st_AZ = " %20.6f f22
* f23 = mw_switch_st_CA; expected 2488.5
quietly summarize value if role == "switch_st_CA"
scalar f23 = r(sum)
display "mw_switch_st_CA = " %20.6f f23
* f24 = mw_switch_st_CO; expected 1583.9
quietly summarize value if role == "switch_st_CO"
scalar f24 = r(sum)
display "mw_switch_st_CO = " %20.6f f24
* f25 = mw_switch_st_CT; expected 2580.3
quietly summarize value if role == "switch_st_CT"
scalar f25 = r(sum)
display "mw_switch_st_CT = " %20.6f f25
* f26 = mw_switch_st_DC; expected 18.3
quietly summarize value if role == "switch_st_DC"
scalar f26 = r(sum)
display "mw_switch_st_DC = " %20.6f f26
* f27 = mw_switch_st_DE; expected 2348.1
quietly summarize value if role == "switch_st_DE"
scalar f27 = r(sum)
display "mw_switch_st_DE = " %20.6f f27
* f28 = mw_switch_st_FL; expected 33319.1
quietly summarize value if role == "switch_st_FL"
scalar f28 = r(sum)
display "mw_switch_st_FL = " %20.6f f28
* f29 = mw_switch_st_GA; expected 6404.4
quietly summarize value if role == "switch_st_GA"
scalar f29 = r(sum)
display "mw_switch_st_GA = " %20.6f f29
* f30 = mw_switch_st_IA; expected 1063.9
quietly summarize value if role == "switch_st_IA"
scalar f30 = r(sum)
display "mw_switch_st_IA = " %20.6f f30
* f31 = mw_switch_st_ID; expected 5.6
quietly summarize value if role == "switch_st_ID"
scalar f31 = r(sum)
display "mw_switch_st_ID = " %20.6f f31
* f32 = mw_switch_st_IL; expected 1256.3
quietly summarize value if role == "switch_st_IL"
scalar f32 = r(sum)
display "mw_switch_st_IL = " %20.6f f32
* f33 = mw_switch_st_IN; expected 875.3
quietly summarize value if role == "switch_st_IN"
scalar f33 = r(sum)
display "mw_switch_st_IN = " %20.6f f33
* f34 = mw_switch_st_KS; expected 1143.1
quietly summarize value if role == "switch_st_KS"
scalar f34 = r(sum)
display "mw_switch_st_KS = " %20.6f f34
* f35 = mw_switch_st_KY; expected 2594.2
quietly summarize value if role == "switch_st_KY"
scalar f35 = r(sum)
display "mw_switch_st_KY = " %20.6f f35
* f36 = mw_switch_st_LA; expected 3105.1
quietly summarize value if role == "switch_st_LA"
scalar f36 = r(sum)
display "mw_switch_st_LA = " %20.6f f36
* f37 = mw_switch_st_MA; expected 2588.3
quietly summarize value if role == "switch_st_MA"
scalar f37 = r(sum)
display "mw_switch_st_MA = " %20.6f f37
* f38 = mw_switch_st_MD; expected 1432.0
quietly summarize value if role == "switch_st_MD"
scalar f38 = r(sum)
display "mw_switch_st_MD = " %20.6f f38
* f39 = mw_switch_st_ME; expected 190.60000000000002
quietly summarize value if role == "switch_st_ME"
scalar f39 = r(sum)
display "mw_switch_st_ME = " %20.6f f39
* f40 = mw_switch_st_MI; expected 2558.4
quietly summarize value if role == "switch_st_MI"
scalar f40 = r(sum)
display "mw_switch_st_MI = " %20.6f f40
* f41 = mw_switch_st_MN; expected 2933.5
quietly summarize value if role == "switch_st_MN"
scalar f41 = r(sum)
display "mw_switch_st_MN = " %20.6f f41
* f42 = mw_switch_st_MO; expected 1666.3
quietly summarize value if role == "switch_st_MO"
scalar f42 = r(sum)
display "mw_switch_st_MO = " %20.6f f42
* f43 = mw_switch_st_MS; expected 540.0
quietly summarize value if role == "switch_st_MS"
scalar f43 = r(sum)
display "mw_switch_st_MS = " %20.6f f43
* f44 = mw_switch_st_MT; expected 313.7
quietly summarize value if role == "switch_st_MT"
scalar f44 = r(sum)
display "mw_switch_st_MT = " %20.6f f44
* f45 = mw_switch_st_NC; expected 11843.0
quietly summarize value if role == "switch_st_NC"
scalar f45 = r(sum)
display "mw_switch_st_NC = " %20.6f f45
* f46 = mw_switch_st_NE; expected 1875.0
quietly summarize value if role == "switch_st_NE"
scalar f46 = r(sum)
display "mw_switch_st_NE = " %20.6f f46
* f47 = mw_switch_st_NH; expected 371.2
quietly summarize value if role == "switch_st_NH"
scalar f47 = r(sum)
display "mw_switch_st_NH = " %20.6f f47
* f48 = mw_switch_st_NJ; expected 6578.3
quietly summarize value if role == "switch_st_NJ"
scalar f48 = r(sum)
display "mw_switch_st_NJ = " %20.6f f48
* f49 = mw_switch_st_NM; expected 336.0
quietly summarize value if role == "switch_st_NM"
scalar f49 = r(sum)
display "mw_switch_st_NM = " %20.6f f49
* f50 = mw_switch_st_NV; expected 312.2
quietly summarize value if role == "switch_st_NV"
scalar f50 = r(sum)
display "mw_switch_st_NV = " %20.6f f50
* f51 = mw_switch_st_NY; expected 14644.1
quietly summarize value if role == "switch_st_NY"
scalar f51 = r(sum)
display "mw_switch_st_NY = " %20.6f f51
* f52 = mw_switch_st_OH; expected 3579.4
quietly summarize value if role == "switch_st_OH"
scalar f52 = r(sum)
display "mw_switch_st_OH = " %20.6f f52
* f53 = mw_switch_st_OK; expected 136.0
quietly summarize value if role == "switch_st_OK"
scalar f53 = r(sum)
display "mw_switch_st_OK = " %20.6f f53
* f54 = mw_switch_st_OR; expected 417.29999999999995
quietly summarize value if role == "switch_st_OR"
scalar f54 = r(sum)
display "mw_switch_st_OR = " %20.6f f54
* f55 = mw_switch_st_PA; expected 6212.5
quietly summarize value if role == "switch_st_PA"
scalar f55 = r(sum)
display "mw_switch_st_PA = " %20.6f f55
* f56 = mw_switch_st_RI; expected 894.6
quietly summarize value if role == "switch_st_RI"
scalar f56 = r(sum)
display "mw_switch_st_RI = " %20.6f f56
* f57 = mw_switch_st_SC; expected 3997.3
quietly summarize value if role == "switch_st_SC"
scalar f57 = r(sum)
display "mw_switch_st_SC = " %20.6f f57
* f58 = mw_switch_st_SD; expected 430.3
quietly summarize value if role == "switch_st_SD"
scalar f58 = r(sum)
display "mw_switch_st_SD = " %20.6f f58
* f59 = mw_switch_st_TN; expected 2702.0
quietly summarize value if role == "switch_st_TN"
scalar f59 = r(sum)
display "mw_switch_st_TN = " %20.6f f59
* f60 = mw_switch_st_TX; expected 5752.0
quietly summarize value if role == "switch_st_TX"
scalar f60 = r(sum)
display "mw_switch_st_TX = " %20.6f f60
* f61 = mw_switch_st_UT; expected 10.2
quietly summarize value if role == "switch_st_UT"
scalar f61 = r(sum)
display "mw_switch_st_UT = " %20.6f f61
* f62 = mw_switch_st_VA; expected 6032.1
quietly summarize value if role == "switch_st_VA"
scalar f62 = r(sum)
display "mw_switch_st_VA = " %20.6f f62
* f63 = mw_switch_st_WA; expected 1036.0
quietly summarize value if role == "switch_st_WA"
scalar f63 = r(sum)
display "mw_switch_st_WA = " %20.6f f63
* f64 = mw_switch_st_WI; expected 2709.9
quietly summarize value if role == "switch_st_WI"
scalar f64 = r(sum)
display "mw_switch_st_WI = " %20.6f f64
* f65 = mw_switch_st_WV; expected 382.8
quietly summarize value if role == "switch_st_WV"
scalar f65 = r(sum)
display "mw_switch_st_WV = " %20.6f f65
* f66 = switch_share; expected 90.74688814599078
scalar f66 = f4/f2*100
display "switch_share = " %20.6f f66
* f67 = switch_1h_share; expected 56.54181824687428
scalar f67 = f6/f2*100
display "switch_1h_share = " %20.6f f67
