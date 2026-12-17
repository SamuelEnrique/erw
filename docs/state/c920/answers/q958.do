* Reprint the figures of question q958 of chain 920 from q958.csv (Stata; not run here).
* Did Germany bring in more electricity from its neighbours than it sent them in 2026 so far, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q958.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
