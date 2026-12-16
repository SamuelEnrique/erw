* Reprint the figures of question q292 of chain 920 from q292.csv (Stata; not run here).
* Do the oil companies' tanks hold more crude oil than the government's emergency reserve?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q292.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = com_last; expected 424555.0
quietly summarize value if role == "com_last"
assert r(N) == 1
scalar f1 = r(mean)
display "com_last = " %20.6f f1
* f2 = spr_last; expected 267072.0
quietly summarize value if role == "spr_last"
assert r(N) == 1
scalar f2 = r(mean)
display "spr_last = " %20.6f f2
* f3 = tot_last; expected 691627.0
quietly summarize value if role == "tot_last"
assert r(N) == 1
scalar f3 = r(mean)
display "tot_last = " %20.6f f3
* f4 = com_over_spr; expected 1.5896649592619219
scalar f4 = f1/f2
display "com_over_spr = " %20.6f f4
* f5 = spr_max; expected 726617.0
quietly summarize value if role == "spr"
scalar f5 = r(max)
display "spr_max = " %20.6f f5
* f6 = com_max; expected 540722.0
quietly summarize value if role == "com"
scalar f6 = r(max)
display "com_max = " %20.6f f6
* f7 = weeks; expected 2306.0
quietly summarize value if role == "com"
scalar f7 = r(N)
display "weeks = " %20.6f f7
* f8 = com_at_lastover; expected 429633.0
quietly summarize value if role == "com_over"
assert r(N) == 1
scalar f8 = r(mean)
display "com_at_lastover = " %20.6f f8
* f9 = spr_at_lastover; expected 434057.0
quietly summarize value if role == "spr_over"
assert r(N) == 1
scalar f9 = r(mean)
display "spr_at_lastover = " %20.6f f9
