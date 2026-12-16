* Reprint the figures of question q437 of chain 920 from q437.csv (Stata; not run here).
* What is a California low-carbon fuel credit worth now, against its highest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q437.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_newest; expected 87.27
quietly summarize value if role == "new"
assert r(N) == 1
scalar f1 = r(mean)
display "usd_newest = " %20.6f f1
* f2 = usd_max; expected 211.02
quietly summarize value if role == "all"
scalar f2 = r(max)
display "usd_max = " %20.6f f2
* f3 = usd_max_week; expected 2020-02-10
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f3) clean
display "usd_max_week = `f3'"
* f4 = weeks; expected 410.0
quietly summarize value if role == "all"
scalar f4 = r(N)
display "weeks = " %20.6f f4
* f5 = usd_2025_mean; expected 59.25826923076923
quietly summarize value if role == "y2025"
scalar f5 = r(mean)
display "usd_2025_mean = " %20.6f f5
* f6 = below_max_pct; expected -58.64373045208986
scalar f6 = (f1/f2-1)*100
display "below_max_pct = " %20.6f f6
