* Reprint the figures of question q995 of chain 920 from q995.csv (Stata; not run here).
* Did Singapore use more electricity from January to June 2026 than in the same months of any year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q995.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
