* Reprint the figures of question q770 of chain 920 from q770.csv (Stata; not run here).
* What does the ERW's own price forecast expect for the last week of December 2026, against the first?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q770.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
