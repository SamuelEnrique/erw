* Reprint the figures of question q1467 of chain 920 from q1467.csv (Stata; not run here).
* How many MW of batteries were operating in CAISO's area in EIA-860M's newest list, against those operating by the end of 2024 and of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1467.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
