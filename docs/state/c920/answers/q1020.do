* Reprint the figures of question q1020 of chain 920 from q1020.csv (Stata; not run here).
* In the UK's list of major power stations of October 2026, which fuel holds the most capacity, and how many coal stations are left?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1020.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
