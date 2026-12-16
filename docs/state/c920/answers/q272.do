* Reprint the figures of question q272 of chain 920 from q272.csv (Stata; not run here).
* Does the US still buy more crude oil abroad than it sells abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q272.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
