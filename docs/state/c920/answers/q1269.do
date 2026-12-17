* Reprint the figures of question q1269 of chain 920 from q1269.csv (Stata; not run here).
* How much gasoline did America hold in its tanks in the week of 4 December 2026, against the same week of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1269.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
