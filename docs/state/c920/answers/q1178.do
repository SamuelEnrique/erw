* Reprint the figures of question q1178 of chain 920 from q1178.csv (Stata; not run here).
* How much electricity did Kenya sell in the year to June 2025, against the year to June 2023, and to which kinds of customers?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1178.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
