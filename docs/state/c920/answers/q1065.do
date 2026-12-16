* Reprint the figures of question q1065 of chain 920 from q1065.csv (Stata; not run here).
* Which American grid's power gave off the least carbon dioxide for each MWh from 1 January to 11 December 2026, and which the most, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1065.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
