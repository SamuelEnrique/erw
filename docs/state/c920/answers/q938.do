* Reprint the figures of question q938 of chain 920 from q938.csv (Stata; not run here).
* How much do the utilities forecast their winter peak to grow by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q938.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
