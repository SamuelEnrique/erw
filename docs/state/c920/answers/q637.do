* Reprint the figures of question q637 of chain 920 from q637.csv (Stata; not run here).
* How many of Spain's homes heat with electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q637.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dwellings; expected 26623708.0
quietly summarize value if role == "tot"
assert r(N) == 1
scalar f1 = r(mean)
display "dwellings = " %20.6f f1
* f2 = empty; expected 3828307.0
quietly summarize value if role == "emp"
assert r(N) == 1
scalar f2 = r(mean)
display "empty = " %20.6f f2
* f3 = empty_pct; expected 14.379315608479478
scalar f3 = f2/f1*100
display "empty_pct = " %20.6f f3
* f4 = median_mwh; expected 2.196
quietly summarize value if role == "med"
assert r(N) == 1
scalar f4 = r(mean)
display "median_mwh = " %20.6f f4
