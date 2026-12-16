* Reprint the figures of question q970 of chain 920 from q970.csv (Stata; not run here).
* How much gasoline did America's refineries make in the weeks of 2026 held, against the same weeks of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q970.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
