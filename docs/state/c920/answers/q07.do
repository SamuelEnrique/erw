* Reprint the figures of question q07 of chain 920 from q07.csv (Stata; not run here).
* Does anything show on the grid at midnight on New Year's Eve?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q07.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nye_2300; expected 486342.0
quietly summarize value if role == "nye_h23"
assert r(N) == 1
scalar f1 = r(mean)
display "nye_2300 = " %20.6f f1
* f2 = nye_0000; expected 478235.0
quietly summarize value if role == "nye_h00"
assert r(N) == 1
scalar f2 = r(mean)
display "nye_0000 = " %20.6f f2
* f3 = nye_drop_pct; expected -1.666933968277462
scalar f3 = (f2/f1-1)*100
display "nye_drop_pct = " %20.6f f3
* f4 = ord_2300; expected 5732952.0
quietly summarize value if role == "ord_h23"
scalar f4 = r(sum)
display "ord_2300 = " %20.6f f4
* f5 = ord_0000; expected 5549888.0
quietly summarize value if role == "ord_h00"
scalar f5 = r(sum)
display "ord_0000 = " %20.6f f5
* f6 = ord_drop_pct; expected -3.1931891283931924
scalar f6 = (f5/f4-1)*100
display "ord_drop_pct = " %20.6f f6
