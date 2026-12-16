* Reprint the figures of question q842 of chain 920 from q842.csv (Stata; not run here).
* Which place on Texas's grid paid the most for power in real time in the first half of December 2026, and how far above the hub?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q842.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
