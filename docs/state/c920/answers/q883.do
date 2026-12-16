* Reprint the figures of question q883 of chain 920 from q883.csv (Stata; not run here).
* What peak demand does SPP forecast for the week before Christmas 2026, against the peaks of the first half of December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q883.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
