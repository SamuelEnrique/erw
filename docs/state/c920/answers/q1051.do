* Reprint the figures of question q1051 of chain 920 from q1051.csv (Stata; not run here).
* What was Britain's quietest day for electricity from 1 January to 22 October 2026, and how much did it use, against the quietest day of the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1051.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
