* Reprint the figures of question q1001 of chain 920 from q1001.csv (Stata; not run here).
* Which state held the most more natural gas in underground storage at the end of July 2026 than at the end of July 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1001.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
