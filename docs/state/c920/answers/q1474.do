* Reprint the figures of question q1474 of chain 920 from q1474.csv (Stata; not run here).
* What share of the coal shipped to America's power plants in 2024 went by railroad, and which origin shipped the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1474.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
