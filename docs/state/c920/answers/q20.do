* Reprint the figures of question q20 of chain 920 from q20.csv (Stata; not run here).
* Did the country use more electricity this year than last, and where did use grow most?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q20.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US48_26; expected 4013879807.0
quietly summarize value if role == "US48_26"
scalar f1 = r(sum)
display "US48_26 = " %20.6f f1
* f2 = US48_25; expected 3898656956.0
quietly summarize value if role == "US48_25"
scalar f2 = r(sum)
display "US48_25 = " %20.6f f2
* f3 = US48_pct; expected 2.9554498459443357
scalar f3 = (f1/f2-1)*100
display "US48_pct = " %20.6f f3
* f4 = US48_days; expected 331.0
quietly summarize value if role == "US48_26"
scalar f4 = r(N)
display "US48_days = " %20.6f f4
* f5 = CAL_26; expected 261197487.0
quietly summarize value if role == "CAL_26"
scalar f5 = r(sum)
display "CAL_26 = " %20.6f f5
* f6 = CAL_25; expected 248039172.0
quietly summarize value if role == "CAL_25"
scalar f6 = r(sum)
display "CAL_25 = " %20.6f f6
* f7 = CAL_pct; expected 5.3049342544975175
scalar f7 = (f5/f6-1)*100
display "CAL_pct = " %20.6f f7
* f8 = CAL_days; expected 331.0
quietly summarize value if role == "CAL_26"
scalar f8 = r(N)
display "CAL_days = " %20.6f f8
* f9 = CAR_26; expected 213948472.0
quietly summarize value if role == "CAR_26"
scalar f9 = r(sum)
display "CAR_26 = " %20.6f f9
* f10 = CAR_25; expected 207079805.0
quietly summarize value if role == "CAR_25"
scalar f10 = r(sum)
display "CAR_25 = " %20.6f f10
* f11 = CAR_pct; expected 3.3169178423748225
scalar f11 = (f9/f10-1)*100
display "CAR_pct = " %20.6f f11
* f12 = CAR_days; expected 331.0
quietly summarize value if role == "CAR_26"
scalar f12 = r(N)
display "CAR_days = " %20.6f f12
* f13 = CENT_26; expected 283967959.0
quietly summarize value if role == "CENT_26"
scalar f13 = r(sum)
display "CENT_26 = " %20.6f f13
* f14 = CENT_25; expected 271934792.0
quietly summarize value if role == "CENT_25"
scalar f14 = r(sum)
display "CENT_25 = " %20.6f f14
* f15 = CENT_pct; expected 4.42501928918313
scalar f15 = (f13/f14-1)*100
display "CENT_pct = " %20.6f f15
* f16 = CENT_days; expected 331.0
quietly summarize value if role == "CENT_26"
scalar f16 = r(N)
display "CENT_days = " %20.6f f16
* f17 = FLA_26; expected 251744406.0
quietly summarize value if role == "FLA_26"
scalar f17 = r(sum)
display "FLA_26 = " %20.6f f17
* f18 = FLA_25; expected 246734183.0
quietly summarize value if role == "FLA_25"
scalar f18 = r(sum)
display "FLA_25 = " %20.6f f18
* f19 = FLA_pct; expected 2.0306156767909256
scalar f19 = (f17/f18-1)*100
display "FLA_pct = " %20.6f f19
* f20 = FLA_days; expected 331.0
quietly summarize value if role == "FLA_26"
scalar f20 = r(N)
display "FLA_days = " %20.6f f20
* f21 = MIDA_26; expected 783828951.0
quietly summarize value if role == "MIDA_26"
scalar f21 = r(sum)
display "MIDA_26 = " %20.6f f21
* f22 = MIDA_25; expected 758479419.0
quietly summarize value if role == "MIDA_25"
scalar f22 = r(sum)
display "MIDA_25 = " %20.6f f22
* f23 = MIDA_pct; expected 3.342151595019094
scalar f23 = (f21/f22-1)*100
display "MIDA_pct = " %20.6f f23
* f24 = MIDA_days; expected 331.0
quietly summarize value if role == "MIDA_26"
scalar f24 = r(N)
display "MIDA_days = " %20.6f f24
* f25 = MIDW_26; expected 672686391.0
quietly summarize value if role == "MIDW_26"
scalar f25 = r(sum)
display "MIDW_26 = " %20.6f f25
* f26 = MIDW_25; expected 657260771.0
quietly summarize value if role == "MIDW_25"
scalar f26 = r(sum)
display "MIDW_25 = " %20.6f f26
* f27 = MIDW_pct; expected 2.346955832542763
scalar f27 = (f25/f26-1)*100
display "MIDW_pct = " %20.6f f27
* f28 = MIDW_days; expected 331.0
quietly summarize value if role == "MIDW_26"
scalar f28 = r(N)
display "MIDW_days = " %20.6f f28
* f29 = NE_26; expected 105011378.0
quietly summarize value if role == "NE_26"
scalar f29 = r(sum)
display "NE_26 = " %20.6f f29
* f30 = NE_25; expected 103121135.0
quietly summarize value if role == "NE_25"
scalar f30 = r(sum)
display "NE_25 = " %20.6f f30
* f31 = NE_pct; expected 1.8330316088937648
scalar f31 = (f29/f30-1)*100
display "NE_pct = " %20.6f f31
* f32 = NE_days; expected 331.0
quietly summarize value if role == "NE_26"
scalar f32 = r(N)
display "NE_days = " %20.6f f32
* f33 = NW_26; expected 340053682.0
quietly summarize value if role == "NW_26"
scalar f33 = r(sum)
display "NW_26 = " %20.6f f33
* f34 = NW_25; expected 337422812.0
quietly summarize value if role == "NW_25"
scalar f34 = r(sum)
display "NW_25 = " %20.6f f34
* f35 = NW_pct; expected 0.7796953574081389
scalar f35 = (f33/f34-1)*100
display "NW_pct = " %20.6f f35
* f36 = NW_days; expected 331.0
quietly summarize value if role == "NW_26"
scalar f36 = r(N)
display "NW_days = " %20.6f f36
* f37 = NY_26; expected 135708345.0
quietly summarize value if role == "NY_26"
scalar f37 = r(sum)
display "NY_26 = " %20.6f f37
* f38 = NY_25; expected 136457678.0
quietly summarize value if role == "NY_25"
scalar f38 = r(sum)
display "NY_25 = " %20.6f f38
* f39 = NY_pct; expected -0.54913216389334
scalar f39 = (f37/f38-1)*100
display "NY_pct = " %20.6f f39
* f40 = NY_days; expected 331.0
quietly summarize value if role == "NY_26"
scalar f40 = r(N)
display "NY_days = " %20.6f f40
* f41 = SE_26; expected 223363049.0
quietly summarize value if role == "SE_26"
scalar f41 = r(sum)
display "SE_26 = " %20.6f f41
* f42 = SE_25; expected 217338130.0
quietly summarize value if role == "SE_25"
scalar f42 = r(sum)
display "SE_25 = " %20.6f f42
* f43 = SE_pct; expected 2.7721408111867074
scalar f43 = (f41/f42-1)*100
display "SE_pct = " %20.6f f43
* f44 = SE_days; expected 331.0
quietly summarize value if role == "SE_26"
scalar f44 = r(N)
display "SE_days = " %20.6f f44
* f45 = SW_26; expected 115695133.0
quietly summarize value if role == "SW_26"
scalar f45 = r(sum)
display "SW_26 = " %20.6f f45
* f46 = SW_25; expected 112816517.0
quietly summarize value if role == "SW_25"
scalar f46 = r(sum)
display "SW_25 = " %20.6f f46
* f47 = SW_pct; expected 2.5515909164258277
scalar f47 = (f45/f46-1)*100
display "SW_pct = " %20.6f f47
* f48 = SW_days; expected 331.0
quietly summarize value if role == "SW_26"
scalar f48 = r(N)
display "SW_days = " %20.6f f48
* f49 = TEN_26; expected 158093529.0
quietly summarize value if role == "TEN_26"
scalar f49 = r(sum)
display "TEN_26 = " %20.6f f49
* f50 = TEN_25; expected 154537558.0
quietly summarize value if role == "TEN_25"
scalar f50 = r(sum)
display "TEN_25 = " %20.6f f50
* f51 = TEN_pct; expected 2.301039984079467
scalar f51 = (f49/f50-1)*100
display "TEN_pct = " %20.6f f51
* f52 = TEN_days; expected 331.0
quietly summarize value if role == "TEN_26"
scalar f52 = r(N)
display "TEN_days = " %20.6f f52
* f53 = TEX_26; expected 468581013.0
quietly summarize value if role == "TEX_26"
scalar f53 = r(sum)
display "TEX_26 = " %20.6f f53
* f54 = TEX_25; expected 447434984.0
quietly summarize value if role == "TEX_25"
scalar f54 = r(sum)
display "TEX_25 = " %20.6f f54
* f55 = TEX_pct; expected 4.726056244184962
scalar f55 = (f53/f54-1)*100
display "TEX_pct = " %20.6f f55
* f56 = TEX_days; expected 331.0
quietly summarize value if role == "TEX_26"
scalar f56 = r(N)
display "TEX_days = " %20.6f f56
