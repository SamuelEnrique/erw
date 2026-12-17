* Reprint the figures of question q1097 of chain 920 from q1097.csv (Stata; not run here).
* How much gas did Britain produce from its own fields in April to June 2026, against the same quarter of each year since 1998?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1097.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
