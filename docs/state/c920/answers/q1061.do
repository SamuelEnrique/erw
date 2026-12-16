* Reprint the figures of question q1061 of chain 920 from q1061.csv (Stata; not run here).
* On how many days from 1 January to 7 October 2026 did California's grid operator issue an emergency notice of any kind, against the same span of each year held since 1998?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1061.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
