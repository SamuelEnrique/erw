* Reprint the figures of question q1480 of chain 920 from q1480.csv (Stata; not run here).
* On how many days from 1 to 15 December 2026 did America's batteries (the lower 48) discharge more than on any day of the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1480.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
