* Reprint the figures of question q741 of chain 920 from q741.csv (Stata; not run here).
* On Christmas Day 2023, which pair of neighbouring grids sent the most power between them, and is it the same pair as on an ordinary December weekday?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q741.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
