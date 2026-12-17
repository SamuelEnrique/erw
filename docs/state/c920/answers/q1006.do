* Reprint the figures of question q1006 of chain 920 from q1006.csv (Stata; not run here).
* Which company brought the most crude oil into the US from January to July 2026, and which brought the most more than in the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1006.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
