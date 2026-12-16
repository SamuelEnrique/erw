* Reprint the figures of question q257 of chain 920 from q257.csv (Stata; not run here).
* What is the largest battery on the US grid, and where is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q257.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = b0_mw; expected 680.0
quietly summarize value if role == "b0"
scalar f1 = r(sum)
display "b0_mw = " %20.6f f1
* f2 = b0_units; expected 5.0
quietly summarize value if role == "b0"
scalar f2 = r(N)
display "b0_units = " %20.6f f2
* f3 = b0_mwh; expected 2720.0
quietly summarize value if role == "b0_e"
scalar f3 = r(sum)
display "b0_mwh = " %20.6f f3
* f4 = b1_mw; expected 530.0
quietly summarize value if role == "b1"
scalar f4 = r(sum)
display "b1_mw = " %20.6f f4
* f5 = b1_units; expected 2.0
quietly summarize value if role == "b1"
scalar f5 = r(N)
display "b1_units = " %20.6f f5
* f6 = b1_mwh; expected 1590.0
quietly summarize value if role == "b1_e"
scalar f6 = r(sum)
display "b1_mwh = " %20.6f f6
* f7 = b2_mw; expected 500.0
quietly summarize value if role == "b2"
scalar f7 = r(sum)
display "b2_mw = " %20.6f f7
* f8 = b2_units; expected 1.0
quietly summarize value if role == "b2"
scalar f8 = r(N)
display "b2_units = " %20.6f f8
* f9 = b2_mwh; expected 2000.0
quietly summarize value if role == "b2_e"
scalar f9 = r(sum)
display "b2_mwh = " %20.6f f9
* f10 = b3_mw; expected 450.0
quietly summarize value if role == "b3"
scalar f10 = r(sum)
display "b3_mw = " %20.6f f10
* f11 = b3_units; expected 2.0
quietly summarize value if role == "b3"
scalar f11 = r(N)
display "b3_units = " %20.6f f11
* f12 = b3_mwh; expected 1800.0
quietly summarize value if role == "b3_e"
scalar f12 = r(sum)
display "b3_mwh = " %20.6f f12
* f13 = b4_mw; expected 409.0
quietly summarize value if role == "b4"
scalar f13 = r(sum)
display "b4_mw = " %20.6f f13
* f14 = b4_units; expected 1.0
quietly summarize value if role == "b4"
scalar f14 = r(N)
display "b4_units = " %20.6f f14
* f15 = b4_mwh; expected 900.0
quietly summarize value if role == "b4_e"
scalar f15 = r(sum)
display "b4_mwh = " %20.6f f15
* f16 = all_b_mw; expected 56226.0
quietly summarize value if role == "all_b"
scalar f16 = r(sum)
display "all_b_mw = " %20.6f f16
* f17 = b0_share; expected 1.2094049016469248
scalar f17 = f1/f16*100
display "b0_share = " %20.6f f17
