* Reprint the figures of question q972 of chain 920 from q972.csv (Stata; not run here).
* Which part of America's economy used the most more energy from January to August 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q972.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
