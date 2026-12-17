* Reprint the figures of question q1341 of chain 920 from q1341.csv (Stata; not run here).
* At how many of the grid operators EIA reports was the busiest day from 1 January to 13 December 2026 busier than any day from 2019 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1341.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
