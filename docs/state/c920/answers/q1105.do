* Reprint the figures of question q1105 of chain 920 from q1105.csv (Stata; not run here).
* What did the central plains' grid (SPP) pay on average for an hour of regulation reserve in September 2026, against September 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1105.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
