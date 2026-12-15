* Reprint the figures of question q150 of chain 920 from q150.csv (Stata; not run here).
* Does a household pay more for each kilowatt-hour in winter or in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q150.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = win25; expected 16.476666666666663
quietly summarize value if role == "win25"
scalar f1 = r(mean)
display "win25 = " %20.6f f1
* f2 = sum25; expected 17.46666666666667
quietly summarize value if role == "sum25"
scalar f2 = r(mean)
display "sum25 = " %20.6f f2
* f3 = pct25; expected 6.0084968642525105
scalar f3 = (f2/f1-1)*100
display "pct25 = " %20.6f f3
* f4 = win24; expected 15.926666666666668
quietly summarize value if role == "win24"
scalar f4 = r(mean)
display "win24 = " %20.6f f4
* f5 = sum24; expected 16.533333333333335
quietly summarize value if role == "sum24"
scalar f5 = r(mean)
display "sum24 = " %20.6f f5
* f6 = pct24; expected 3.8091251569694506
scalar f6 = (f5/f4-1)*100
display "pct24 = " %20.6f f6
* f7 = mmax; expected 18.05
quietly summarize value if role == "m25"
scalar f7 = r(max)
display "mmax = " %20.6f f7
* f8 = mmax_m; expected 2025-09
quietly summarize value if role == "m25"
levelsof label if role == "m25" & value == r(max), local(f8) clean
display "mmax_m = `f8'"
* f9 = mmin; expected 15.919999999999998
quietly summarize value if role == "m25"
scalar f9 = r(min)
display "mmin = " %20.6f f9
* f10 = mmin_m; expected 2025-01
quietly summarize value if role == "m25"
levelsof label if role == "m25" & value == r(min), local(f10) clean
display "mmin_m = `f10'"
