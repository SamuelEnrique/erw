* Reprint the figures of question q1286 of chain 920 from q1286.csv (Stata; not run here).
* Of the American utilities serving 500,000 homes or more, whose homes used the most electricity each in July 2026, and whose the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1286.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
