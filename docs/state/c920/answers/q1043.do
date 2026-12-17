* Reprint the figures of question q1043 of chain 920 from q1043.csv (Stata; not run here).
* On which day from 1 January to 11 December 2026 was the lower 48's next-day forecast of its electricity use furthest off, and by how much?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q1043.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
