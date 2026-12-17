* Reprint the figures of question q1146 of chain 920 from q1146.csv (Stata; not run here).
* Which European countries added the most public charging power for electric cars in 2025, and which the most since 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1146.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
