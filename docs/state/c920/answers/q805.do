* Reprint the figures of question q805 of chain 920 from q805.csv (Stata; not run here).
* How much more electricity does Britain use in the winter quarter than in the summer quarter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q805.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
