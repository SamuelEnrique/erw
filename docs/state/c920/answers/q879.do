* Reprint the figures of question q879 of chain 920 from q879.csv (Stata; not run here).
* What does it cost to borrow for ten years at the end of 2026, the rate that power projects are priced against, against the end of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q879.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
