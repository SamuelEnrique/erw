* Reprint the figures of question q327 of chain 920 from q327.csv (Stata; not run here).
* How many times a year does the average customer's power go out, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q327.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_AK; expected 5.0
quietly summarize value if role == "cust_AK"
scalar f1 = r(N)
display "n_AK = " %20.6f f1
* f2 = n_AL; expected 11.0
quietly summarize value if role == "cust_AL"
scalar f2 = r(N)
display "n_AL = " %20.6f f2
* f3 = n_AR; expected 15.0
quietly summarize value if role == "cust_AR"
scalar f3 = r(N)
display "n_AR = " %20.6f f3
* f4 = n_AZ; expected 10.0
quietly summarize value if role == "cust_AZ"
scalar f4 = r(N)
display "n_AZ = " %20.6f f4
* f5 = n_CA; expected 22.0
quietly summarize value if role == "cust_CA"
scalar f5 = r(N)
display "n_CA = " %20.6f f5
* f6 = n_CO; expected 18.0
quietly summarize value if role == "cust_CO"
scalar f6 = r(N)
display "n_CO = " %20.6f f6
* f7 = n_CT; expected 5.0
quietly summarize value if role == "cust_CT"
scalar f7 = r(N)
display "n_CT = " %20.6f f7
* f8 = n_DC; expected 1.0
quietly summarize value if role == "cust_DC"
scalar f8 = r(N)
display "n_DC = " %20.6f f8
* f9 = n_DE; expected 3.0
quietly summarize value if role == "cust_DE"
scalar f9 = r(N)
display "n_DE = " %20.6f f9
* f10 = n_FL; expected 20.0
quietly summarize value if role == "cust_FL"
scalar f10 = r(N)
display "n_FL = " %20.6f f10
* f11 = n_GA; expected 29.0
quietly summarize value if role == "cust_GA"
scalar f11 = r(N)
display "n_GA = " %20.6f f11
* f12 = n_HI; expected 1.0
quietly summarize value if role == "cust_HI"
scalar f12 = r(N)
display "n_HI = " %20.6f f12
* f13 = n_IA; expected 13.0
quietly summarize value if role == "cust_IA"
scalar f13 = r(N)
display "n_IA = " %20.6f f13
* f14 = n_ID; expected 9.0
quietly summarize value if role == "cust_ID"
scalar f14 = r(N)
display "n_ID = " %20.6f f14
* f15 = n_IL; expected 16.0
quietly summarize value if role == "cust_IL"
scalar f15 = r(N)
display "n_IL = " %20.6f f15
* f16 = n_IN; expected 28.0
quietly summarize value if role == "cust_IN"
scalar f16 = r(N)
display "n_IN = " %20.6f f16
* f17 = n_KS; expected 11.0
quietly summarize value if role == "cust_KS"
scalar f17 = r(N)
display "n_KS = " %20.6f f17
* f18 = n_KY; expected 31.0
quietly summarize value if role == "cust_KY"
scalar f18 = r(N)
display "n_KY = " %20.6f f18
* f19 = n_LA; expected 8.0
quietly summarize value if role == "cust_LA"
scalar f19 = r(N)
display "n_LA = " %20.6f f19
* f20 = n_MA; expected 14.0
quietly summarize value if role == "cust_MA"
scalar f20 = r(N)
display "n_MA = " %20.6f f20
* f21 = n_MD; expected 7.0
quietly summarize value if role == "cust_MD"
scalar f21 = r(N)
display "n_MD = " %20.6f f21
* f22 = n_ME; expected 3.0
quietly summarize value if role == "cust_ME"
scalar f22 = r(N)
display "n_ME = " %20.6f f22
* f23 = n_MI; expected 20.0
quietly summarize value if role == "cust_MI"
scalar f23 = r(N)
display "n_MI = " %20.6f f23
* f24 = n_MN; expected 37.0
quietly summarize value if role == "cust_MN"
scalar f24 = r(N)
display "n_MN = " %20.6f f24
* f25 = n_MO; expected 26.0
quietly summarize value if role == "cust_MO"
scalar f25 = r(N)
display "n_MO = " %20.6f f25
* f26 = n_MS; expected 10.0
quietly summarize value if role == "cust_MS"
scalar f26 = r(N)
display "n_MS = " %20.6f f26
* f27 = n_MT; expected 6.0
quietly summarize value if role == "cust_MT"
scalar f27 = r(N)
display "n_MT = " %20.6f f27
* f28 = n_NC; expected 35.0
quietly summarize value if role == "cust_NC"
scalar f28 = r(N)
display "n_NC = " %20.6f f28
* f29 = n_ND; expected 10.0
quietly summarize value if role == "cust_ND"
scalar f29 = r(N)
display "n_ND = " %20.6f f29
* f30 = n_NE; expected 9.0
quietly summarize value if role == "cust_NE"
scalar f30 = r(N)
display "n_NE = " %20.6f f30
* f31 = n_NH; expected 3.0
quietly summarize value if role == "cust_NH"
scalar f31 = r(N)
display "n_NH = " %20.6f f31
* f32 = n_NJ; expected 3.0
quietly summarize value if role == "cust_NJ"
scalar f32 = r(N)
display "n_NJ = " %20.6f f32
* f33 = n_NM; expected 10.0
quietly summarize value if role == "cust_NM"
scalar f33 = r(N)
display "n_NM = " %20.6f f33
* f34 = n_NV; expected 5.0
quietly summarize value if role == "cust_NV"
scalar f34 = r(N)
display "n_NV = " %20.6f f34
* f35 = n_NY; expected 4.0
quietly summarize value if role == "cust_NY"
scalar f35 = r(N)
display "n_NY = " %20.6f f35
* f36 = n_OH; expected 28.0
quietly summarize value if role == "cust_OH"
scalar f36 = r(N)
display "n_OH = " %20.6f f36
* f37 = n_OK; expected 20.0
quietly summarize value if role == "cust_OK"
scalar f37 = r(N)
display "n_OK = " %20.6f f37
* f38 = n_OR; expected 12.0
quietly summarize value if role == "cust_OR"
scalar f38 = r(N)
display "n_OR = " %20.6f f38
* f39 = n_PA; expected 5.0
quietly summarize value if role == "cust_PA"
scalar f39 = r(N)
display "n_PA = " %20.6f f39
* f40 = n_RI; expected 1.0
quietly summarize value if role == "cust_RI"
scalar f40 = r(N)
display "n_RI = " %20.6f f40
* f41 = n_SC; expected 19.0
quietly summarize value if role == "cust_SC"
scalar f41 = r(N)
display "n_SC = " %20.6f f41
* f42 = n_SD; expected 13.0
quietly summarize value if role == "cust_SD"
scalar f42 = r(N)
display "n_SD = " %20.6f f42
* f43 = n_TN; expected 41.0
quietly summarize value if role == "cust_TN"
scalar f43 = r(N)
display "n_TN = " %20.6f f43
* f44 = n_TX; expected 45.0
quietly summarize value if role == "cust_TX"
scalar f44 = r(N)
display "n_TX = " %20.6f f44
* f45 = n_UT; expected 7.0
quietly summarize value if role == "cust_UT"
scalar f45 = r(N)
display "n_UT = " %20.6f f45
* f46 = n_VA; expected 12.0
quietly summarize value if role == "cust_VA"
scalar f46 = r(N)
display "n_VA = " %20.6f f46
* f47 = n_VT; expected 1.0
quietly summarize value if role == "cust_VT"
scalar f47 = r(N)
display "n_VT = " %20.6f f47
* f48 = n_WA; expected 20.0
quietly summarize value if role == "cust_WA"
scalar f48 = r(N)
display "n_WA = " %20.6f f48
* f49 = n_WI; expected 25.0
quietly summarize value if role == "cust_WI"
scalar f49 = r(N)
display "n_WI = " %20.6f f49
* f50 = n_WV; expected 4.0
quietly summarize value if role == "cust_WV"
scalar f50 = r(N)
display "n_WV = " %20.6f f50
* f51 = n_WY; expected 6.0
quietly summarize value if role == "cust_WY"
scalar f51 = r(N)
display "n_WY = " %20.6f f51
