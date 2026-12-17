* Reprint the figures of question q894 of chain 920 from q894.csv (Stata; not run here).
* On which day of 2026 did the lower 48 use the most electricity, against the peak day of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q894.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
