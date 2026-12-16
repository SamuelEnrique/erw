* Reprint the figures of question q929 of chain 920 from q929.csv (Stata; not run here).
* In which month of 2026 did the central plains grid (SPP) hold back the most wind power, and how did that month compare with the same month of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q929.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
