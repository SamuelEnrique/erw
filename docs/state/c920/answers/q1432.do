* Reprint the figures of question q1432 of chain 920 from q1432.csv (Stata; not run here).
* At how many border crossings could natural gas flow by pipeline from the United States into Mexico in 2025, against 2015, and with how much capacity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1432.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
