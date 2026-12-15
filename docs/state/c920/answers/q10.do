* Reprint the figures of question q10 of chain 920 from q10.csv (Stata; not run here).
* Which part of the country slows down most on Christmas?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q10.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = CAL_xmas; expected 648620.0
quietly summarize value if role == "CAL_xmas"
assert r(N) == 1
scalar f1 = r(mean)
display "CAL_xmas = " %20.6f f1
* f2 = CAL_thu; expected 753306.0
quietly summarize value if role == "CAL_thu"
scalar f2 = r(mean)
display "CAL_thu = " %20.6f f2
* f3 = CAL_pct; expected -13.896875904346972
scalar f3 = (f1/f2-1)*100
display "CAL_pct = " %20.6f f3
* f4 = CAR_xmas; expected 426757.0
quietly summarize value if role == "CAR_xmas"
assert r(N) == 1
scalar f4 = r(mean)
display "CAR_xmas = " %20.6f f4
* f5 = CAR_thu; expected 658768.0
quietly summarize value if role == "CAR_thu"
scalar f5 = r(mean)
display "CAR_thu = " %20.6f f5
* f6 = CAR_pct; expected -35.218923809292505
scalar f6 = (f4/f5-1)*100
display "CAR_pct = " %20.6f f6
* f7 = CENT_xmas; expected 704951.0
quietly summarize value if role == "CENT_xmas"
assert r(N) == 1
scalar f7 = r(mean)
display "CENT_xmas = " %20.6f f7
* f8 = CENT_thu; expected 882631.0
quietly summarize value if role == "CENT_thu"
scalar f8 = r(mean)
display "CENT_thu = " %20.6f f8
* f9 = CENT_pct; expected -20.13072280488676
scalar f9 = (f7/f8-1)*100
display "CENT_pct = " %20.6f f9
* f10 = FLA_xmas; expected 564735.0
quietly summarize value if role == "FLA_xmas"
assert r(N) == 1
scalar f10 = r(mean)
display "FLA_xmas = " %20.6f f10
* f11 = FLA_thu; expected 611266.3333333334
quietly summarize value if role == "FLA_thu"
scalar f11 = r(mean)
display "FLA_thu = " %20.6f f11
* f12 = FLA_pct; expected -7.612284661514169
scalar f12 = (f10/f11-1)*100
display "FLA_pct = " %20.6f f12
* f13 = MIDA_xmas; expected 2054680.0
quietly summarize value if role == "MIDA_xmas"
assert r(N) == 1
scalar f13 = r(mean)
display "MIDA_xmas = " %20.6f f13
* f14 = MIDA_thu; expected 2568245.3333333335
quietly summarize value if role == "MIDA_thu"
scalar f14 = r(mean)
display "MIDA_thu = " %20.6f f14
* f15 = MIDA_pct; expected -19.996739667653774
scalar f15 = (f13/f14-1)*100
display "MIDA_pct = " %20.6f f15
* f16 = MIDW_xmas; expected 1671384.0
quietly summarize value if role == "MIDW_xmas"
assert r(N) == 1
scalar f16 = r(mean)
display "MIDW_xmas = " %20.6f f16
* f17 = MIDW_thu; expected 2129715.0
quietly summarize value if role == "MIDW_thu"
scalar f17 = r(mean)
display "MIDW_thu = " %20.6f f17
* f18 = MIDW_pct; expected -21.520766863171836
scalar f18 = (f16/f17-1)*100
display "MIDW_pct = " %20.6f f18
* f19 = NE_xmas; expected 345401.0
quietly summarize value if role == "NE_xmas"
assert r(N) == 1
scalar f19 = r(mean)
display "NE_xmas = " %20.6f f19
* f20 = NE_thu; expected 354584.6666666667
quietly summarize value if role == "NE_thu"
scalar f20 = r(mean)
display "NE_thu = " %20.6f f20
* f21 = NE_pct; expected -2.5899785100690575
scalar f21 = (f19/f20-1)*100
display "NE_pct = " %20.6f f21
* f22 = NW_xmas; expected 952204.0
quietly summarize value if role == "NW_xmas"
assert r(N) == 1
scalar f22 = r(mean)
display "NW_xmas = " %20.6f f22
* f23 = NW_thu; expected 1055439.0
quietly summarize value if role == "NW_thu"
scalar f23 = r(mean)
display "NW_thu = " %20.6f f23
* f24 = NW_pct; expected -9.781237949327249
scalar f24 = (f22/f23-1)*100
display "NW_pct = " %20.6f f24
* f25 = NY_xmas; expected 403690.0
quietly summarize value if role == "NY_xmas"
assert r(N) == 1
scalar f25 = r(mean)
display "NY_xmas = " %20.6f f25
* f26 = NY_thu; expected 447139.3333333333
quietly summarize value if role == "NY_thu"
scalar f26 = r(mean)
display "NY_thu = " %20.6f f26
* f27 = NY_pct; expected -9.717179879798831
scalar f27 = (f25/f26-1)*100
display "NY_pct = " %20.6f f27
* f28 = SE_xmas; expected 486400.0
quietly summarize value if role == "SE_xmas"
assert r(N) == 1
scalar f28 = r(mean)
display "SE_xmas = " %20.6f f28
* f29 = SE_thu; expected 673699.0
quietly summarize value if role == "SE_thu"
scalar f29 = r(mean)
display "SE_thu = " %20.6f f29
* f30 = SE_pct; expected -27.80158498082972
scalar f30 = (f28/f29-1)*100
display "SE_pct = " %20.6f f30
* f31 = SW_xmas; expected 266642.0
quietly summarize value if role == "SW_xmas"
assert r(N) == 1
scalar f31 = r(mean)
display "SW_xmas = " %20.6f f31
* f32 = SW_thu; expected 294936.6666666667
quietly summarize value if role == "SW_thu"
scalar f32 = r(mean)
display "SW_thu = " %20.6f f32
* f33 = SW_pct; expected -9.593472044845797
scalar f33 = (f31/f32-1)*100
display "SW_pct = " %20.6f f33
* f34 = TEN_xmas; expected 335647.0
quietly summarize value if role == "TEN_xmas"
assert r(N) == 1
scalar f34 = r(mean)
display "TEN_xmas = " %20.6f f34
* f35 = TEN_thu; expected 508187.3333333333
quietly summarize value if role == "TEN_thu"
scalar f35 = r(mean)
display "TEN_thu = " %20.6f f35
* f36 = TEN_pct; expected -33.952112147620106
scalar f36 = (f34/f35-1)*100
display "TEN_pct = " %20.6f f36
* f37 = TEX_xmas; expected 1131463.0
quietly summarize value if role == "TEX_xmas"
assert r(N) == 1
scalar f37 = r(mean)
display "TEX_xmas = " %20.6f f37
* f38 = TEX_thu; expected 1215151.0
quietly summarize value if role == "TEX_thu"
scalar f38 = r(mean)
display "TEX_thu = " %20.6f f38
* f39 = TEX_pct; expected -6.887045313709983
scalar f39 = (f37/f38-1)*100
display "TEX_pct = " %20.6f f39
