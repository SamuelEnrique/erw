* Reprint the figures of question q750 of chain 920 from q750.csv (Stata; not run here).
* How far off was the forecast temperature a day ahead on the coldest days held, against ordinary days?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q750.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
