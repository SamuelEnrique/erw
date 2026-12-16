* Reprint the figures of question q733 of chain 920 from q733.csv (Stata; not run here).
* Which of California's transmission limits bound for the most hours last December, and at what cost a MWh?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q733.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_hours; expected 699.0
quietly summarize value if role == "top"
scalar f1 = r(N)
display "top_hours = " %20.6f f1
* f2 = top_mean_usd; expected 97.42595389127324
quietly summarize value if role == "top"
scalar f2 = r(mean)
display "top_mean_usd = " %20.6f f2
