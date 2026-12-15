* Reprint the figures of question q107 of chain 920 from q107.csv (Stata; not run here).
* Do Americans burn more jet fuel in December than in the rest of the year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q107.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_kbd; expected 1673.5
quietly summarize value if role == "dec"
scalar f1 = r(mean)
display "dec_kbd = " %20.6f f1
* f2 = other_kbd; expected 1657.909090909091
quietly summarize value if role == "other"
scalar f2 = r(mean)
display "other_kbd = " %20.6f f2
* f3 = dec_vs_other_pct; expected 0.9403958984482097
scalar f3 = (f1/f2-1)*100
display "dec_vs_other_pct = " %20.6f f3
* f4 = decs; expected 4.0
quietly summarize value if role == "dec"
scalar f4 = r(N)
display "decs = " %20.6f f4
* f5 = m01_kbd; expected 1530.25
quietly summarize value if role == "m01"
scalar f5 = r(mean)
display "m01_kbd = " %20.6f f5
* f6 = m02_kbd; expected 1509.5
quietly summarize value if role == "m02"
scalar f6 = r(mean)
display "m02_kbd = " %20.6f f6
* f7 = m03_kbd; expected 1609.75
quietly summarize value if role == "m03"
scalar f7 = r(mean)
display "m03_kbd = " %20.6f f7
* f8 = m04_kbd; expected 1654.75
quietly summarize value if role == "m04"
scalar f8 = r(mean)
display "m04_kbd = " %20.6f f8
* f9 = m05_kbd; expected 1695.75
quietly summarize value if role == "m05"
scalar f9 = r(mean)
display "m05_kbd = " %20.6f f9
* f10 = m06_kbd; expected 1764.75
quietly summarize value if role == "m06"
scalar f10 = r(mean)
display "m06_kbd = " %20.6f f10
* f11 = m07_kbd; expected 1756.25
quietly summarize value if role == "m07"
scalar f11 = r(mean)
display "m07_kbd = " %20.6f f11
* f12 = m08_kbd; expected 1741.5
quietly summarize value if role == "m08"
scalar f12 = r(mean)
display "m08_kbd = " %20.6f f12
* f13 = m09_kbd; expected 1647.25
quietly summarize value if role == "m09"
scalar f13 = r(mean)
display "m09_kbd = " %20.6f f13
* f14 = m10_kbd; expected 1688.25
quietly summarize value if role == "m10"
scalar f14 = r(mean)
display "m10_kbd = " %20.6f f14
* f15 = m11_kbd; expected 1639.0
quietly summarize value if role == "m11"
scalar f15 = r(mean)
display "m11_kbd = " %20.6f f15
* f16 = m12_kbd; expected 1673.5
quietly summarize value if role == "m12"
scalar f16 = r(mean)
display "m12_kbd = " %20.6f f16
