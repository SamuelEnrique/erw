* Reprint the figures of question q164 of chain 920 from q164.csv (Stata; not run here).
* Has a kilowatt-hour for homes risen faster than a gallon of gasoline since 2016?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q164.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = e16; expected 125.63333333333334
quietly summarize value if role == "e16"
scalar f1 = r(mean)
display "e16 = " %20.6f f1
* f2 = e26; expected 182.2111111111111
quietly summarize value if role == "e26"
scalar f2 = r(mean)
display "e26 = " %20.6f f2
* f3 = e_pct; expected 45.034049703723355
scalar f3 = (f2/f1-1)*100
display "e_pct = " %20.6f f3
* f4 = e16n; expected 9.0
quietly summarize value if role == "e16"
scalar f4 = r(N)
display "e16n = " %20.6f f4
* f5 = e26n; expected 9.0
quietly summarize value if role == "e26"
scalar f5 = r(N)
display "e26n = " %20.6f f5
* f6 = g16; expected 2.1143333333333336
quietly summarize value if role == "g16"
scalar f6 = r(mean)
display "g16 = " %20.6f f6
* f7 = g26; expected 3.822179487179487
quietly summarize value if role == "g26"
scalar f7 = r(mean)
display "g26 = " %20.6f f7
* f8 = g_pct; expected 80.77468802677691
scalar f8 = (f7/f6-1)*100
display "g_pct = " %20.6f f8
* f9 = g16n; expected 39.0
quietly summarize value if role == "g16"
scalar f9 = r(N)
display "g16n = " %20.6f f9
* f10 = g26n; expected 39.0
quietly summarize value if role == "g26"
scalar f10 = r(N)
display "g26n = " %20.6f f10
