* Reprint the figures of question q810 of chain 920 from q810.csv (Stata; not run here).
* How much battery capacity did America add in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q810.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
