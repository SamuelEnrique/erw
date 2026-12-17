* Reprint the figures of question q1143 of chain 920 from q1143.csv (Stata; not run here).
* In which months of the year have winter storms and freezes cost America a billion dollars or more, from 1980 to October 2024, and what did they cost in all?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1143.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
