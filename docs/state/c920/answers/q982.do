* Reprint the figures of question q982 of chain 920 from q982.csv (Stata; not run here).
* How many acres burned in American wildfires from 1 January to 21 October 2026, against the same span of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q982.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
