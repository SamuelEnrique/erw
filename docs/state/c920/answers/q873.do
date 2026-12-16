* Reprint the figures of question q873 of chain 920 from q873.csv (Stata; not run here).
* Which grid's power plants gave off the most carbon dioxide for each MWh in November 2026, against November 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q873.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
