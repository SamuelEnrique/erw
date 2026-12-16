* Reprint the figures of question q895 of chain 920 from q895.csv (Stata; not run here).
* Which grid threw away the most wind and solar power in 2026 so far, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q895.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
