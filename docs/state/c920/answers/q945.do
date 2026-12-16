* Reprint the figures of question q945 of chain 920 from q945.csv (Stata; not run here).
* On Britain's busiest day of 2026 so far, how much electricity did it use, against the busiest day of the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q945.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
