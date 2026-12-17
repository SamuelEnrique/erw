* Reprint the figures of question q1064 of chain 920 from q1064.csv (Stata; not run here).
* Which state had the largest share of its land in severe drought or worse on 20 October 2026, and how much against a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1064.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
