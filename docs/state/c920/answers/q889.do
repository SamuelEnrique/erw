* Reprint the figures of question q889 of chain 920 from q889.csv (Stata; not run here).
* How much power did America's grid batteries give at the evening peak in early December 2026, against early September?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q889.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
