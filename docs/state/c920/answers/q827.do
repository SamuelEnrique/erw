* Reprint the figures of question q827 of chain 920 from q827.csv (Stata; not run here).
* In November 2026, how much more did gas cost in Europe and in Asia than in the United States, against November 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q827.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
