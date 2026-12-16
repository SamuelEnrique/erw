* Reprint the figures of question q339 of chain 920 from q339.csv (Stata; not run here).
* Does the price homes pay for a kilowatt-hour jump in January, when new rates start?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q339.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_m01; expected 26.0
quietly summarize value if role == "m01"
scalar f1 = r(N)
display "n_m01 = " %20.6f f1
* f2 = n_m02; expected 26.0
quietly summarize value if role == "m02"
scalar f2 = r(N)
display "n_m02 = " %20.6f f2
* f3 = n_m03; expected 26.0
quietly summarize value if role == "m03"
scalar f3 = r(N)
display "n_m03 = " %20.6f f3
* f4 = n_m04; expected 26.0
quietly summarize value if role == "m04"
scalar f4 = r(N)
display "n_m04 = " %20.6f f4
* f5 = n_m05; expected 26.0
quietly summarize value if role == "m05"
scalar f5 = r(N)
display "n_m05 = " %20.6f f5
* f6 = n_m06; expected 26.0
quietly summarize value if role == "m06"
scalar f6 = r(N)
display "n_m06 = " %20.6f f6
* f7 = n_m07; expected 26.0
quietly summarize value if role == "m07"
scalar f7 = r(N)
display "n_m07 = " %20.6f f7
* f8 = n_m08; expected 26.0
quietly summarize value if role == "m08"
scalar f8 = r(N)
display "n_m08 = " %20.6f f8
* f9 = n_m09; expected 26.0
quietly summarize value if role == "m09"
scalar f9 = r(N)
display "n_m09 = " %20.6f f9
* f10 = n_m10; expected 25.0
quietly summarize value if role == "m10"
scalar f10 = r(N)
display "n_m10 = " %20.6f f10
* f11 = n_m11; expected 25.0
quietly summarize value if role == "m11"
scalar f11 = r(N)
display "n_m11 = " %20.6f f11
* f12 = n_m12; expected 25.0
quietly summarize value if role == "m12"
scalar f12 = r(N)
display "n_m12 = " %20.6f f12
