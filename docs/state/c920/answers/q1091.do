* Reprint the figures of question q1091 of chain 920 from q1091.csv (Stata; not run here).
* Which country made the largest share of its electricity from the wind in 2025, and whose share rose the most from 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1091.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
