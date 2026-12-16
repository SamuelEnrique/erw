* Reprint the figures of question q896 of chain 920 from q896.csv (Stata; not run here).
* In which grid did congestion add the most to power prices in 2026 so far, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q896.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
