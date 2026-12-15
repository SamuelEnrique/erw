* Reprint the figures of question q186 of chain 920 from q186.csv (Stata; not run here).
* Does the country hold more or less propane than last year, going into winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q186.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 100439.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = y2025; expected 101770.0
quietly summarize value if role == "y2025"
assert r(N) == 1
scalar f2 = r(mean)
display "y2025 = " %20.6f f2
* f3 = pct_last_year; expected -1.3078510366512752
scalar f3 = (f1/f2-1)*100
display "pct_last_year = " %20.6f f3
* f4 = past_max; expected 101770.0
quietly summarize value if role == "past"
scalar f4 = r(max)
display "past_max = " %20.6f f4
* f5 = past_max_wk; expected 2025-12-05
quietly summarize value if role == "past"
levelsof label if role == "past" & value == r(max), local(f5) clean
display "past_max_wk = `f5'"
* f6 = past_mean; expected 63353.48484848485
quietly summarize value if role == "past"
scalar f6 = r(mean)
display "past_mean = " %20.6f f6
* f7 = years; expected 33.0
quietly summarize value if role == "past"
scalar f7 = r(N)
display "years = " %20.6f f7
* f8 = five_mean; expected 90391.2
quietly summarize value if role == "five"
scalar f8 = r(mean)
display "five_mean = " %20.6f f8
* f9 = pct_five; expected 11.115905088105915
scalar f9 = (f1/f8-1)*100
display "pct_five = " %20.6f f9
