* Reprint the figures of question q860 of chain 920 from q860.csv (Stata; not run here).
* In the darkest, calmest hour of December 2026 so far, how much wind and solar power could Texas's grid have made, against December 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q860.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
