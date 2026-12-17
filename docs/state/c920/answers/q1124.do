* Reprint the figures of question q1124 of chain 920 from q1124.csv (Stata; not run here).
* What was the most power Texas's batteries drew to charge in a single hour from 1 February to 27 August 2026, and when?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1124.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
