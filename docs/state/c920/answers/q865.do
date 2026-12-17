* Reprint the figures of question q865 of chain 920 from q865.csv (Stata; not run here).
* Where did the price at a power plant's own node fall furthest below its hub in the first half of December 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q865.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
