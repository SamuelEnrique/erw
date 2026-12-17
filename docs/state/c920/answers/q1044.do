* Reprint the figures of question q1044 of chain 920 from q1044.csv (Stata; not run here).
* On which day from 1 January to 15 December 2026 was the most of America's nuclear capacity out of service, and how much, against the most on any day of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1044.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
