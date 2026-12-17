* Reprint the figures of question q1110 of chain 920 from q1110.csv (Stata; not run here).
* How much of America's large solar uses panels that take light on both faces, in EIA's list of October 2026, and in which state the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1110.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
