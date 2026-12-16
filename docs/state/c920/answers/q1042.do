* Reprint the figures of question q1042 of chain 920 from q1042.csv (Stata; not run here).
* What was the most power California's batteries gave to the grid at one moment from 1 January to 13 December 2026, and when, against the most in 2025?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q1042.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
