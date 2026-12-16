* Reprint the figures of question q707 of chain 920 from q707.csv (Stata; not run here).
* On the coldest day of last winter, which place on Texas's grid paid the most for power in real time, and how far above the hub?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q707.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
