* Reprint the figures of question q1437 of chain 920 from q1437.csv (Stata; not run here).
* In how many of EIA's 13 regions was October 2026 warmer than every October from 2018 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1437.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
