* Reprint the figures of question q1374 of chain 920 from q1374.csv (Stata; not run here).
* In how many states is there a solar farm of 100 MW or more in the US solar facilities database of October 2026, against those in service by the end of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1374.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
