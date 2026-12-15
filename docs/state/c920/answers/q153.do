* Reprint the figures of question q153 of chain 920 from q153.csv (Stata; not run here).
* Which states make electricity from the heat of the earth, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q153.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = CA_g; expected 10898667.0
quietly summarize value if role == "CA_g"
scalar f1 = r(sum)
display "CA_g = " %20.6f f1
* f2 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f2 = r(sum)
display "CA_a = " %20.6f f2
* f3 = CA_sh; expected 5.313680180342019
scalar f3 = f1/f2*100
display "CA_sh = " %20.6f f3
* f4 = HI_g; expected 207927.0
quietly summarize value if role == "HI_g"
scalar f4 = r(sum)
display "HI_g = " %20.6f f4
* f5 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f5 = r(sum)
display "HI_a = " %20.6f f5
* f6 = HI_sh; expected 2.230226237196974
scalar f6 = f4/f5*100
display "HI_sh = " %20.6f f6
* f7 = ID_g; expected 88141.0
quietly summarize value if role == "ID_g"
scalar f7 = r(sum)
display "ID_g = " %20.6f f7
* f8 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f8 = r(sum)
display "ID_a = " %20.6f f8
* f9 = ID_sh; expected 0.4345057050607455
scalar f9 = f7/f8*100
display "ID_sh = " %20.6f f9
* f10 = NM_g; expected 58113.0
quietly summarize value if role == "NM_g"
scalar f10 = r(sum)
display "NM_g = " %20.6f f10
* f11 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f11 = r(sum)
display "NM_a = " %20.6f f11
* f12 = NM_sh; expected 0.14734715481897454
scalar f12 = f10/f11*100
display "NM_sh = " %20.6f f12
* f13 = NV_g; expected 3752707.0
quietly summarize value if role == "NV_g"
scalar f13 = r(sum)
display "NV_g = " %20.6f f13
* f14 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f14 = r(sum)
display "NV_a = " %20.6f f14
* f15 = NV_sh; expected 8.303774594041112
scalar f15 = f13/f14*100
display "NV_sh = " %20.6f f15
* f16 = OR_g; expected 152267.0
quietly summarize value if role == "OR_g"
scalar f16 = r(sum)
display "OR_g = " %20.6f f16
* f17 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f17 = r(sum)
display "OR_a = " %20.6f f17
* f18 = OR_sh; expected 0.23687145491411163
scalar f18 = f16/f17*100
display "OR_sh = " %20.6f f18
* f19 = UT_g; expected 469680.0
quietly summarize value if role == "UT_g"
scalar f19 = r(sum)
display "UT_g = " %20.6f f19
* f20 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f20 = r(sum)
display "UT_a = " %20.6f f20
* f21 = UT_sh; expected 1.2313321242561408
scalar f21 = f19/f20*100
display "UT_sh = " %20.6f f21
* f22 = US_g; expected 15627502.0
quietly summarize value if role == "US_g"
scalar f22 = r(sum)
display "US_g = " %20.6f f22
* f23 = US_a; expected 4425028525.98
quietly summarize value if role == "US_a"
scalar f23 = r(sum)
display "US_a = " %20.6f f23
* f24 = US_sh; expected 0.35316161033196997
scalar f24 = f22/f23*100
display "US_sh = " %20.6f f24
* f25 = CA_of_us; expected 69.74030142501341
scalar f25 = f1/f22*100
display "CA_of_us = " %20.6f f25
* f26 = HI_of_us; expected 1.3305197465340268
scalar f26 = f4/f22*100
display "HI_of_us = " %20.6f f26
* f27 = ID_of_us; expected 0.5640120858727133
scalar f27 = f7/f22*100
display "ID_of_us = " %20.6f f27
* f28 = NM_of_us; expected 0.3718636542167776
scalar f28 = f10/f22*100
display "NM_of_us = " %20.6f f28
* f29 = NV_of_us; expected 24.013479569543488
scalar f29 = f13/f22*100
display "NV_of_us = " %20.6f f29
* f30 = OR_of_us; expected 0.9743527788382302
scalar f30 = f16/f22*100
display "OR_of_us = " %20.6f f30
* f31 = UT_of_us; expected 3.0054707399813485
scalar f31 = f19/f22*100
display "UT_of_us = " %20.6f f31
