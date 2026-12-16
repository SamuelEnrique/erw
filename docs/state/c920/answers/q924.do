* Reprint the figures of question q924 of chain 920 from q924.csv (Stata; not run here).
* Which nuclear reactor has been switched off the longest as 2026 ends, and since when?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q924.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
