* Reprint the figures of question q216 of chain 920 from q216.csv (Stata; not run here).
* Which part of the grid leans most on power from its neighbours?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q216.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = CAL_ti; expected -43588150.0
quietly summarize value if role == "CAL_ti"
scalar f1 = r(sum)
display "CAL_ti = " %20.6f f1
* f2 = CAL_d; expected 270765415.0
quietly summarize value if role == "CAL_d"
scalar f2 = r(sum)
display "CAL_d = " %20.6f f2
* f3 = CAL_ti_share; expected -16.098123166874913
scalar f3 = f1/f2*100
display "CAL_ti_share = " %20.6f f3
* f4 = CAL_days; expected 344.0
quietly summarize value if role == "CAL_d"
scalar f4 = r(N)
display "CAL_days = " %20.6f f4
* f5 = CAR_ti; expected -3911339.0
quietly summarize value if role == "CAR_ti"
scalar f5 = r(sum)
display "CAR_ti = " %20.6f f5
* f6 = CAR_d; expected 221191261.0
quietly summarize value if role == "CAR_d"
scalar f6 = r(sum)
display "CAR_d = " %20.6f f6
* f7 = CAR_ti_share; expected -1.768306298502453
scalar f7 = f5/f6*100
display "CAR_ti_share = " %20.6f f7
* f8 = CAR_days; expected 343.0
quietly summarize value if role == "CAR_d"
scalar f8 = r(N)
display "CAR_days = " %20.6f f8
* f9 = CENT_ti; expected 6054269.0
quietly summarize value if role == "CENT_ti"
scalar f9 = r(sum)
display "CENT_ti = " %20.6f f9
* f10 = CENT_d; expected 294208268.0
quietly summarize value if role == "CENT_d"
scalar f10 = r(sum)
display "CENT_d = " %20.6f f10
* f11 = CENT_ti_share; expected 2.057817423404294
scalar f11 = f9/f10*100
display "CENT_ti_share = " %20.6f f11
* f12 = CENT_days; expected 344.0
quietly summarize value if role == "CENT_d"
scalar f12 = r(N)
display "CENT_days = " %20.6f f12
* f13 = FLA_ti; expected -3263750.0
quietly summarize value if role == "FLA_ti"
scalar f13 = r(sum)
display "FLA_ti = " %20.6f f13
* f14 = FLA_d; expected 260436251.0
quietly summarize value if role == "FLA_d"
scalar f14 = r(sum)
display "FLA_d = " %20.6f f14
* f15 = FLA_ti_share; expected -1.2531857556189443
scalar f15 = f13/f14*100
display "FLA_ti_share = " %20.6f f15
* f16 = FLA_days; expected 344.0
quietly summarize value if role == "FLA_d"
scalar f16 = r(N)
display "FLA_days = " %20.6f f16
* f17 = MIDA_ti; expected 8962556.0
quietly summarize value if role == "MIDA_ti"
scalar f17 = r(sum)
display "MIDA_ti = " %20.6f f17
* f18 = MIDA_d; expected 809850704.0
quietly summarize value if role == "MIDA_d"
scalar f18 = r(sum)
display "MIDA_d = " %20.6f f18
* f19 = MIDA_ti_share; expected 1.106692376228397
scalar f19 = f17/f18*100
display "MIDA_ti_share = " %20.6f f19
* f20 = MIDA_days; expected 342.0
quietly summarize value if role == "MIDA_d"
scalar f20 = r(N)
display "MIDA_days = " %20.6f f20
* f21 = MIDW_ti; expected -21428424.0
quietly summarize value if role == "MIDW_ti"
scalar f21 = r(sum)
display "MIDW_ti = " %20.6f f21
* f22 = MIDW_d; expected 697693682.0
quietly summarize value if role == "MIDW_d"
scalar f22 = r(sum)
display "MIDW_d = " %20.6f f22
* f23 = MIDW_ti_share; expected -3.0713226381201486
scalar f23 = f21/f22*100
display "MIDW_ti_share = " %20.6f f23
* f24 = MIDW_days; expected 344.0
quietly summarize value if role == "MIDW_d"
scalar f24 = r(N)
display "MIDW_days = " %20.6f f24
* f25 = NE_ti; expected -5242351.0
quietly summarize value if role == "NE_ti"
scalar f25 = r(sum)
display "NE_ti = " %20.6f f25
* f26 = NE_d; expected 107561620.0
quietly summarize value if role == "NE_d"
scalar f26 = r(sum)
display "NE_d = " %20.6f f26
* f27 = NE_ti_share; expected -4.873811867095345
scalar f27 = f25/f26*100
display "NE_ti_share = " %20.6f f27
* f28 = NE_days; expected 339.0
quietly summarize value if role == "NE_d"
scalar f28 = r(N)
display "NE_days = " %20.6f f28
* f29 = NW_ti; expected 10546561.0
quietly summarize value if role == "NW_ti"
scalar f29 = r(sum)
display "NW_ti = " %20.6f f29
* f30 = NW_d; expected 353773844.0
quietly summarize value if role == "NW_d"
scalar f30 = r(sum)
display "NW_d = " %20.6f f30
* f31 = NW_ti_share; expected 2.981159059345269
scalar f31 = f29/f30*100
display "NW_ti_share = " %20.6f f31
* f32 = NW_days; expected 344.0
quietly summarize value if role == "NW_d"
scalar f32 = r(N)
display "NW_days = " %20.6f f32
* f33 = NY_ti; expected -15986547.0
quietly summarize value if role == "NY_ti"
scalar f33 = r(sum)
display "NY_ti = " %20.6f f33
* f34 = NY_d; expected 139007713.0
quietly summarize value if role == "NY_d"
scalar f34 = r(sum)
display "NY_d = " %20.6f f34
* f35 = NY_ti_share; expected -11.500474797394876
scalar f35 = f33/f34*100
display "NY_ti_share = " %20.6f f35
* f36 = NY_days; expected 340.0
quietly summarize value if role == "NY_d"
scalar f36 = r(N)
display "NY_days = " %20.6f f36
* f37 = SE_ti; expected 12720724.0
quietly summarize value if role == "SE_ti"
scalar f37 = r(sum)
display "SE_ti = " %20.6f f37
* f38 = SE_d; expected 231101808.0
quietly summarize value if role == "SE_d"
scalar f38 = r(sum)
display "SE_d = " %20.6f f38
* f39 = SE_ti_share; expected 5.504380995582691
scalar f39 = f37/f38*100
display "SE_ti_share = " %20.6f f39
* f40 = SE_days; expected 344.0
quietly summarize value if role == "SE_d"
scalar f40 = r(N)
display "SE_days = " %20.6f f40
* f41 = SW_ti; expected 14310386.0
quietly summarize value if role == "SW_ti"
scalar f41 = r(sum)
display "SW_ti = " %20.6f f41
* f42 = SW_d; expected 119550695.0
quietly summarize value if role == "SW_d"
scalar f42 = r(sum)
display "SW_d = " %20.6f f42
* f43 = SW_ti_share; expected 11.970140365976125
scalar f43 = f41/f42*100
display "SW_ti_share = " %20.6f f43
* f44 = SW_days; expected 344.0
quietly summarize value if role == "SW_d"
scalar f44 = r(N)
display "SW_days = " %20.6f f44
* f45 = TEN_ti; expected -6725233.0
quietly summarize value if role == "TEN_ti"
scalar f45 = r(sum)
display "TEN_ti = " %20.6f f45
* f46 = TEN_d; expected 155278148.0
quietly summarize value if role == "TEN_d"
scalar f46 = r(sum)
display "TEN_d = " %20.6f f46
* f47 = TEN_ti_share; expected -4.331087848883927
scalar f47 = f45/f46*100
display "TEN_ti_share = " %20.6f f47
* f48 = TEN_days; expected 324.0
quietly summarize value if role == "TEN_d"
scalar f48 = r(N)
display "TEN_days = " %20.6f f48
* f49 = TEX_ti; expected -430522.0
quietly summarize value if role == "TEX_ti"
scalar f49 = r(sum)
display "TEX_ti = " %20.6f f49
* f50 = TEX_d; expected 471628957.0
quietly summarize value if role == "TEX_d"
scalar f50 = r(sum)
display "TEX_d = " %20.6f f50
* f51 = TEX_ti_share; expected -0.0912840472600583
scalar f51 = f49/f50*100
display "TEX_ti_share = " %20.6f f51
* f52 = TEX_days; expected 336.0
quietly summarize value if role == "TEX_d"
scalar f52 = r(N)
display "TEX_days = " %20.6f f52
