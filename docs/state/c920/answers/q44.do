* Reprint the figures of question q44 of chain 920 from q44.csv (Stata; not run here).
* Going into this winter, does the country have more or less natural gas in storage than last year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q44.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now_bcf; expected 3834.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now_bcf = " %20.6f f1
* f2 = last_bcf; expected 3913.0
quietly summarize value if role == "last"
assert r(N) == 1
scalar f2 = r(mean)
display "last_bcf = " %20.6f f2
* f3 = five_year_mean_bcf; expected 3746.6
quietly summarize value if role == "five"
scalar f3 = r(mean)
display "five_year_mean_bcf = " %20.6f f3
* f4 = vs_last_pct; expected -2.0189113212369048
scalar f4 = (f1/f2-1)*100
display "vs_last_pct = " %20.6f f4
* f5 = vs_five_pct; expected 2.332781722094701
scalar f5 = (f1/f3-1)*100
display "vs_five_pct = " %20.6f f5
