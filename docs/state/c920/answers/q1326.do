* Reprint the figures of question q1326 of chain 920 from q1326.csv (Stata; not run here).
* In how many states did the average customer go without power for more than eight hours in 2025, counting major storms, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1326.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
