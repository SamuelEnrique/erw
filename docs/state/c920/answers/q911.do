* Reprint the figures of question q911 of chain 920 from q911.csv (Stata; not run here).
* How much power did the lower 48 take from Canada and from Mexico from mid-September to mid-December 2026, and how much did it send back?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q911.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
