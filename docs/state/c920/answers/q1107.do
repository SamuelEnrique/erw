* Reprint the figures of question q1107 of chain 920 from q1107.csv (Stata; not run here).
* Of the gas generators that can switch to oil, how many can switch while running, in EIA's list of October 2026, and in which state the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1107.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
