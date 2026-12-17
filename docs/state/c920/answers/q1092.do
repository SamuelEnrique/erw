* Reprint the figures of question q1092 of chain 920 from q1092.csv (Stata; not run here).
* Which European Union country added the most public charging points for electric cars in 2025, against 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1092.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
