* Reprint the figures of question q904 of chain 920 from q904.csv (Stata; not run here).
* How much of California's power was bought a day ahead in the first half of December 2026, against the same days of 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q904.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
