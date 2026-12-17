* Reprint the figures of question q847 of chain 920 from q847.csv (Stata; not run here).
* How far off was California's next-day forecast of its solar power in the first half of December 2026, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q847.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
