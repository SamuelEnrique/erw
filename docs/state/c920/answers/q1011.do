* Reprint the figures of question q1011 of chain 920 from q1011.csv (Stata; not run here).
* Which region's refineries took in the most more crude oil from January to July 2026 than in the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1011.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
