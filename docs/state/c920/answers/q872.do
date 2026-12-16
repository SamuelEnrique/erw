* Reprint the figures of question q872 of chain 920 from q872.csv (Stata; not run here).
* What could a battery have earned in November 2026, against every November held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q872.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
