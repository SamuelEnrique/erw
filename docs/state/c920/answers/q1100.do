* Reprint the figures of question q1100 of chain 920 from q1100.csv (Stata; not run here).
* Which state gained the most energy jobs from 2024 to 2025, and which lost the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1100.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
