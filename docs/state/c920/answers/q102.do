* Reprint the figures of question q102 of chain 920 from q102.csv (Stata; not run here).
* Is there more natural gas in storage going into this winter than in the winters before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q102.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now_bcf; expected 3834.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now_bcf = " %20.6f f1
* f2 = five_avg_bcf; expected 3746.6
quietly summarize value if role == "five"
scalar f2 = r(mean)
display "five_avg_bcf = " %20.6f f2
* f3 = vs_five_pct; expected 2.332781722094701
scalar f3 = (f1/f2-1)*100
display "vs_five_pct = " %20.6f f3
* f4 = last_bcf; expected 3913.0
quietly summarize value if role == "last"
assert r(N) == 1
scalar f4 = r(mean)
display "last_bcf = " %20.6f f4
* f5 = vs_last_pct; expected -2.0189113212369048
scalar f5 = (f1/f4-1)*100
display "vs_last_pct = " %20.6f f5
* f6 = five_max_bcf; expected 3937.0
quietly summarize value if role == "five"
scalar f6 = r(max)
display "five_max_bcf = " %20.6f f6
* f7 = five_max_week; expected 2024-11-29
quietly summarize value if role == "five"
levelsof label if role == "five" & value == r(max), local(f7) clean
display "five_max_week = `f7'"
* f8 = five_min_bcf; expected 3483.0
quietly summarize value if role == "five"
scalar f8 = r(min)
display "five_min_bcf = " %20.6f f8
* f9 = five_min_week; expected 2022-11-25
quietly summarize value if role == "five"
levelsof label if role == "five" & value == r(min), local(f9) clean
display "five_min_week = `f9'"
