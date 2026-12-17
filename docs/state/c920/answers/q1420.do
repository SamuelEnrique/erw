* Reprint the figures of question q1420 of chain 920 from q1420.csv (Stata; not run here).
* How many transmission lines of 765 kV or more are under construction in the federal map of November 2026, against those in service, and how many kilometres of line is that?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1420.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
