* Reprint the figures of question q863 of chain 920 from q863.csv (Stata; not run here).
* Which grid's next-day forecast of its demand was furthest off in the first half of December 2026, against the same days of 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q863.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
