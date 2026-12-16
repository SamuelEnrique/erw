* Reprint the figures of question q1055 of chain 920 from q1055.csv (Stata; not run here).
* How much of Denmark's electricity came from the sun from 1 January to 12 October 2026, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1055.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
