* Reprint the figures of question q1096 of chain 920 from q1096.csv (Stata; not run here).
* How much electricity did Britain's offshore wind make in April to June 2026, against the same quarter of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1096.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
