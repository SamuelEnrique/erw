* Reprint the figures of question q837 of chain 920 from q837.csv (Stata; not run here).
* Which grid's power gave off the least carbon dioxide for each MWh in the first days of December 2026, and which the most, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q837.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
