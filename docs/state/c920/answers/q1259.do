* Reprint the figures of question q1259 of chain 920 from q1259.csv (Stata; not run here).
* Which EU country used the most less natural gas from January to September 2026 than in the same months of 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1259.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
