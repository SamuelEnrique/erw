* Reprint the figures of question q902 of chain 920 from q902.csv (Stata; not run here).
* What share of California's power came from gas, and what share from imports, in the first half of December 2026, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q902.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
