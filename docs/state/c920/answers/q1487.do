* Reprint the figures of question q1487 of chain 920 from q1487.csv (Stata; not run here).
* What share of the wind and solar power ERCOT's plants could have made from 1 to 14 December 2026 went unmade, against October and November 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1487.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
