* Reprint the figures of question q769 of chain 920 from q769.csv (Stata; not run here).
* What does the ERW's own demand forecast expect for Christmas Day 2026, against the days around it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q769.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
