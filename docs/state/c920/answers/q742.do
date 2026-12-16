* Reprint the figures of question q742 of chain 920 from q742.csv (Stata; not run here).
* Is the power traded between grids on New Year's Day higher or lower than on December weekdays, and has that changed from 2018 to 2024?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q742.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
