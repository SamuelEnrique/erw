* Reprint the figures of question q1122 of chain 920 from q1122.csv (Stata; not run here).
* Which kind of notice has California's grid operator issued most often from 1998 to 7 October 2026, and in which months of the year do its notices fall?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1122.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
