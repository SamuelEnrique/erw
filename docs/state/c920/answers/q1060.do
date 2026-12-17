* Reprint the figures of question q1060 of chain 920 from q1060.csv (Stata; not run here).
* Which pair of US regions traded the most electricity with each other from 1 January to 14 December 2026, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1060.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
