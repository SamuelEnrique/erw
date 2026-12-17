* Reprint the figures of question q457 of chain 920 from q457.csv (Stata; not run here).
* What does a pound of uranium cost now, against a year ago and its highest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q457.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = price_now; expected 73.20138673619049
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "price_now = " %20.6f f1
* f2 = price_1y; expected 62.240225054
quietly summarize value if role == "y1"
assert r(N) == 1
scalar f2 = r(mean)
display "price_1y = " %20.6f f2
* f3 = price_2019_01; expected 28.71086956521739
quietly summarize value if role == "first"
assert r(N) == 1
scalar f3 = r(mean)
display "price_2019_01 = " %20.6f f3
* f4 = price_max; expected 81.3182006
quietly summarize value if role == "all"
scalar f4 = r(max)
display "price_max = " %20.6f f4
* f5 = price_max_month; expected 2024-02
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f5) clean
display "price_max_month = `f5'"
* f6 = price_min; expected 24.475
quietly summarize value if role == "all"
scalar f6 = r(min)
display "price_min = " %20.6f f6
* f7 = change_1y; expected 17.61105727474557
scalar f7 = (f1/f2-1)*100
display "change_1y = " %20.6f f7
