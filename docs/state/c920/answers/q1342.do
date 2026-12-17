* Reprint the figures of question q1342 of chain 920 from q1342.csv (Stata; not run here).
* At how many of the grid operators EIA reports was electricity use from 1 January to 13 December 2026 a tenth or more above the same days of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1342.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
