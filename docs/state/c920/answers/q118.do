* Reprint the figures of question q118 of chain 920 from q118.csv (Stata; not run here).
* What does the government expect households to pay for electricity in 2027?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q118.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p25_usd; expected 0.1726333333333333
quietly summarize value if role == "y25"
scalar f1 = r(mean)
display "p25_usd = " %20.6f f1
* f2 = p26_usd; expected 0.181968125
quietly summarize value if role == "y26"
scalar f2 = r(mean)
display "p26_usd = " %20.6f f2
* f3 = p27_usd; expected 0.1870050333333333
quietly summarize value if role == "y27"
scalar f3 = r(mean)
display "p27_usd = " %20.6f f3
* f4 = p25; expected 17.263333333333332
scalar f4 = f1*100
display "p25 = " %20.6f f4
* f5 = p26; expected 18.1968125
scalar f5 = f2*100
display "p26 = " %20.6f f5
* f6 = p27; expected 18.70050333333333
scalar f6 = f3*100
display "p27 = " %20.6f f6
* f7 = p27_pct; expected 2.76801683445016
scalar f7 = (f6/f5-1)*100
display "p27_pct = " %20.6f f7
* f8 = p26_pct; expected 5.407293879127262
scalar f8 = (f5/f4-1)*100
display "p26_pct = " %20.6f f8
* f9 = fc27_months; expected 12.0
quietly summarize value if role == "forecast27"
scalar f9 = r(N)
display "fc27_months = " %20.6f f9
* f10 = months26; expected 12.0
quietly summarize value if role == "y26"
scalar f10 = r(N)
display "months26 = " %20.6f f10
* f11 = months27; expected 12.0
quietly summarize value if role == "y27"
scalar f11 = r(N)
display "months27 = " %20.6f f11
