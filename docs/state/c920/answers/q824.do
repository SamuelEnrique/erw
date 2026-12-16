* Reprint the figures of question q824 of chain 920 from q824.csv (Stata; not run here).
* In the first two weeks of December 2026, which of the country's large grids used the most more power than in the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q824.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
