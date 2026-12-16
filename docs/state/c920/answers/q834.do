* Reprint the figures of question q834 of chain 920 from q834.csv (Stata; not run here).
* How much solar and wind power did California hold back in 2026 so far, against the same span of 2025, and how much of it in December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q834.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
