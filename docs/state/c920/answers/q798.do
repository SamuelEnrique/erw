* Reprint the figures of question q798 of chain 920 from q798.csv (Stata; not run here).
* Which energy story of the autumn did the most other stories link to?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q798.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
