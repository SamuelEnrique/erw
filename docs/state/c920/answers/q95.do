* Reprint the figures of question q95 of chain 920 from q95.csv (Stata; not run here).
* Are new solar farms getting bigger?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q95.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean26_mw; expected 52.93479381443299
quietly summarize value if role == "s26"
scalar f1 = r(mean)
display "mean26_mw = " %20.6f f1
* f2 = mean20_mw; expected 15.185856079404466
quietly summarize value if role == "s20"
scalar f2 = r(mean)
display "mean20_mw = " %20.6f f2
* f3 = units26; expected 388.0
quietly summarize value if role == "s26"
scalar f3 = r(N)
display "units26 = " %20.6f f3
* f4 = units20; expected 403.0
quietly summarize value if role == "s20"
scalar f4 = r(N)
display "units20 = " %20.6f f4
* f5 = sum26_mw; expected 20538.7
quietly summarize value if role == "s26"
scalar f5 = r(sum)
display "sum26_mw = " %20.6f f5
* f6 = sum20_mw; expected 6119.9
quietly summarize value if role == "s20"
scalar f6 = r(sum)
display "sum20_mw = " %20.6f f6
* f7 = size_ratio; expected 3.4857958311764077
scalar f7 = f1/f2
display "size_ratio = " %20.6f f7
