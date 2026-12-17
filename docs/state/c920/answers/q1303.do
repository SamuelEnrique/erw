* Reprint the figures of question q1303 of chain 920 from q1303.csv (Stata; not run here).
* How many of America's utilities serving 100,000 homes or more charged homes 25 cents or more for a kilowatt-hour from January to July 2026, against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1303.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
