* Reprint the figures of question q825 of chain 920 from q825.csv (Stata; not run here).
* At California's newest carbon allowance auction, how far above the floor price did allowances sell, and how much of what was offered sold, against the same auction a year earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q825.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
