* Reprint the figures of question q1385 of chain 920 from q1385.csv (Stata; not run here).
* In how many of EIA's 13 regions of the lower 48 did coal make more electricity in January 2026 than in January 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1385.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
