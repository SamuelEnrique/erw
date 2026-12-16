* Reprint the figures of question q744 of chain 920 from q744.csv (Stata; not run here).
* So far this December, which grid has taken power from its neighbours in the largest share of its hours?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q744.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
