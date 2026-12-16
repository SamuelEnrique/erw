* Reprint the figures of question q941 of chain 920 from q941.csv (Stata; not run here).
* In which state was the newest month held furthest from its usual temperature for that month, and was it warmer or colder?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q941.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
