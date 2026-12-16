* Reprint the figures of question q774 of chain 920 from q774.csv (Stata; not run here).
* Which state is split among the most electric utilities' service territories?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q774.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
