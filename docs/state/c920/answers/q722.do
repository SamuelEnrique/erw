* Reprint the figures of question q722 of chain 920 from q722.csv (Stata; not run here).
* Which piece of a big grid empties most on Christmas Day, against the same hours of an ordinary December weekday?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q722.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_mwh_all; expected 6755565.0
quietly summarize value if role == "x24"
scalar f1 = r(sum)
display "xmas_mwh_all = " %20.6f f1
* f2 = weekday_mwh_all; expected 7680754.533333333
quietly summarize value if role == "o24"
scalar f2 = r(sum)
display "weekday_mwh_all = " %20.6f f2
* f3 = all_change_pct; expected -12.045555281296238
scalar f3 = (f1/f2-1)*100
display "all_change_pct = " %20.6f f3
