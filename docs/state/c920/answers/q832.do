* Reprint the figures of question q832 of chain 920 from q832.csv (Stata; not run here).
* Which grids' batteries sent out the most power in the first days of December 2026, and by how much more than in the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q832.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
