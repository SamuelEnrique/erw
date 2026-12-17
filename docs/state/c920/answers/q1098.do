* Reprint the figures of question q1098 of chain 920 from q1098.csv (Stata; not run here).
* Which country's carbon dioxide from energy rose the most from 2024 to 2025, and how much did the world's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1098.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
