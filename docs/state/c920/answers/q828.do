* Reprint the figures of question q828 of chain 920 from q828.csv (Stata; not run here).
* Which grid held back the most wind and solar power from January to November 2026, and did it hold back more than in the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q828.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
