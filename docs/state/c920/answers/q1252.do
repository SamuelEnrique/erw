* Reprint the figures of question q1252 of chain 920 from q1252.csv (Stata; not run here).
* What did America's liquefied natural gas sell for in September 2026, against September 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1252.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
