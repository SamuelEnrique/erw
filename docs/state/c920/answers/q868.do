* Reprint the figures of question q868 of chain 920 from q868.csv (Stata; not run here).
* What did natural gas cost at Henry Hub in the first days of December 2026, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q868.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
