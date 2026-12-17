* Reprint the figures of question q1354 of chain 920 from q1354.csv (Stata; not run here).
* On how many trading days from 1 January to 8 December 2026 did natural gas at Henry Hub cost $4 or more per million Btu, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1354.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
