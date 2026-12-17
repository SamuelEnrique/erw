* Reprint the figures of question q18 of chain 920 from q18.csv (Stata; not run here).
* Which state added the most grid batteries this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q18.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = add26_AZ; expected 1937.0
quietly summarize value if role == "add26_AZ"
scalar f1 = r(sum)
display "add26_AZ = " %20.6f f1
* f2 = add26_CA; expected 1565.8
quietly summarize value if role == "add26_CA"
scalar f2 = r(sum)
display "add26_CA = " %20.6f f2
* f3 = add26_CO; expected 200.0
quietly summarize value if role == "add26_CO"
scalar f3 = r(sum)
display "add26_CO = " %20.6f f3
* f4 = add26_FL; expected 20.0
quietly summarize value if role == "add26_FL"
scalar f4 = r(sum)
display "add26_FL = " %20.6f f4
* f5 = add26_GA; expected 775.0
quietly summarize value if role == "add26_GA"
scalar f5 = r(sum)
display "add26_GA = " %20.6f f5
* f6 = add26_IA; expected 99.0
quietly summarize value if role == "add26_IA"
scalar f6 = r(sum)
display "add26_IA = " %20.6f f6
* f7 = add26_ID; expected 200.0
quietly summarize value if role == "add26_ID"
scalar f7 = r(sum)
display "add26_ID = " %20.6f f7
* f8 = add26_IL; expected 2.0
quietly summarize value if role == "add26_IL"
scalar f8 = r(sum)
display "add26_IL = " %20.6f f8
* f9 = add26_IN; expected 250.0
quietly summarize value if role == "add26_IN"
scalar f9 = r(sum)
display "add26_IN = " %20.6f f9
* f10 = add26_MA; expected 250.0
quietly summarize value if role == "add26_MA"
scalar f10 = r(sum)
display "add26_MA = " %20.6f f10
* f11 = add26_MS; expected 50.0
quietly summarize value if role == "add26_MS"
scalar f11 = r(sum)
display "add26_MS = " %20.6f f11
* f12 = add26_NC; expected 82.3
quietly summarize value if role == "add26_NC"
scalar f12 = r(sum)
display "add26_NC = " %20.6f f12
* f13 = add26_NE; expected 3.0
quietly summarize value if role == "add26_NE"
scalar f13 = r(sum)
display "add26_NE = " %20.6f f13
* f14 = add26_NJ; expected 23.2
quietly summarize value if role == "add26_NJ"
scalar f14 = r(sum)
display "add26_NJ = " %20.6f f14
* f15 = add26_NM; expected 476.0
quietly summarize value if role == "add26_NM"
scalar f15 = r(sum)
display "add26_NM = " %20.6f f15
* f16 = add26_NV; expected 400.0
quietly summarize value if role == "add26_NV"
scalar f16 = r(sum)
display "add26_NV = " %20.6f f16
* f17 = add26_NY; expected 13.5
quietly summarize value if role == "add26_NY"
scalar f17 = r(sum)
display "add26_NY = " %20.6f f17
* f18 = add26_OH; expected 15.6
quietly summarize value if role == "add26_OH"
scalar f18 = r(sum)
display "add26_OH = " %20.6f f18
* f19 = add26_TX; expected 5695.6
quietly summarize value if role == "add26_TX"
scalar f19 = r(sum)
display "add26_TX = " %20.6f f19
* f20 = add26_UT; expected 870.0
quietly summarize value if role == "add26_UT"
scalar f20 = r(sum)
display "add26_UT = " %20.6f f20
* f21 = add26_VA; expected 150.0
quietly summarize value if role == "add26_VA"
scalar f21 = r(sum)
display "add26_VA = " %20.6f f21
* f22 = add26_WI; expected 21.0
quietly summarize value if role == "add26_WI"
scalar f22 = r(sum)
display "add26_WI = " %20.6f f22
* f23 = fleet_TX; expected 19809.9
quietly summarize value if role == "fleet_TX"
scalar f23 = r(sum)
display "fleet_TX = " %20.6f f23
* f24 = fleet_CA; expected 20211.2
quietly summarize value if role == "fleet_CA"
scalar f24 = r(sum)
display "fleet_CA = " %20.6f f24
* f25 = fleet25_TX; expected 14114.3
quietly summarize value if role == "fleet25_TX"
scalar f25 = r(sum)
display "fleet25_TX = " %20.6f f25
* f26 = fleet25_CA; expected 18645.4
quietly summarize value if role == "fleet25_CA"
scalar f26 = r(sum)
display "fleet25_CA = " %20.6f f26
* f27 = tx_over_ca_added; expected 3.637501596627922
scalar f27 = f19/f2
display "tx_over_ca_added = " %20.6f f27
