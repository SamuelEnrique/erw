* Reprint the figures of question q804 of chain 920 from q804.csv (Stata; not run here).
* In which EU country do homes use the most electricity, and how much against the EU as a whole?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q804.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
