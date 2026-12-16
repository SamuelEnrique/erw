* Reprint the figures of question q881 of chain 920 from q881.csv (Stata; not run here).
* How much did the forecast temperature for a December day in the grid's cities change between the earliest forecast held and the latest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q881.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
