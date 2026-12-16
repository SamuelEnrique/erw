* Reprint the figures of question q695 of chain 920 from q695.csv (Stata; not run here).
* On California's alert days, how much did power cost a day ahead, against the days before them?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q695.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = alert_days; expected 44.0
quietly summarize value if role == "a"
scalar f1 = r(N)
display "alert_days = " %20.6f f1
* f2 = other_days; expected 19.0
quietly summarize value if role == "o"
scalar f2 = r(N)
display "other_days = " %20.6f f2
* f3 = alert_mean; expected 64.1304475
quietly summarize value if role == "a"
scalar f3 = r(mean)
display "alert_mean = " %20.6f f3
* f4 = other_mean; expected 64.42974028508772
quietly summarize value if role == "o"
scalar f4 = r(mean)
display "other_mean = " %20.6f f4
* f5 = ratio; expected 0.9953547417114611
scalar f5 = f3/f4
display "ratio = " %20.6f f5
