* Reprint the figures of question q1041 of chain 920 from q1041.csv (Stata; not run here).
* How much electricity did the Northwest's federal grid (Bonneville) take from the wind from 1 January to 22 October 2026, against the same span of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1041.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
