* Reprint the figures of question q765 of chain 920 from q765.csv (Stata; not run here).
* In which December of the years held did the lower 48 states take the most power from Canada, net?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q765.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
