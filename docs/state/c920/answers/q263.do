* Reprint the figures of question q263 of chain 920 from q263.csv (Stata; not run here).
* What is the most natural gas the country has ever drawn out of storage in one week, and when was it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q263.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rec_before; expected 3126.0
quietly summarize value if role == "rec0"
assert r(N) == 1
scalar f1 = r(mean)
display "rec_before = " %20.6f f1
* f2 = rec_after; expected 2767.0
quietly summarize value if role == "rec1"
assert r(N) == 1
scalar f2 = r(mean)
display "rec_after = " %20.6f f2
* f3 = record_change; expected -359.0
scalar f3 = f2-f1
display "record_change = " %20.6f f3
* f4 = weeks; expected 883.0
quietly summarize value if role == "w"
scalar f4 = r(N)
display "weeks = " %20.6f f4
