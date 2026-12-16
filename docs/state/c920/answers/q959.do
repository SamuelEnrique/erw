* Reprint the figures of question q959 of chain 920 from q959.csv (Stata; not run here).
* On the Wednesdays held in 2026, did Switzerland bring in electricity or send it out, against the same Wednesdays of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q959.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
