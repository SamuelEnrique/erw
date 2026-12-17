* Reprint the figures of question q1053 of chain 920 from q1053.csv (Stata; not run here).
* How much electricity did Italy bring in from abroad from 1 January to 21 October 2026, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1053.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
