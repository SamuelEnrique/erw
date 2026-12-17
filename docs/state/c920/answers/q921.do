* Reprint the figures of question q921 of chain 920 from q921.csv (Stata; not run here).
* Which state has the most new generating capacity planned to switch on in 2027, and of what kind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q921.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
