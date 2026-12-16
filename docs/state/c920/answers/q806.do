* Reprint the figures of question q806 of chain 920 from q806.csv (Stata; not run here).
* In which year were America's grids most stressed, by the ERW's measure, and where does 2026 stand?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q806.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
