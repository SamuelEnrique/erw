* Reprint the figures of question q1089 of chain 920 from q1089.csv (Stata; not run here).
* Which state's federal land and waters gave the most natural gas in 2025, and how much against 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1089.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
