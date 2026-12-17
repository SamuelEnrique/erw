* Reprint the figures of question q1190 of chain 920 from q1190.csv (Stata; not run here).
* How much of California's electricity came from coal in 2025, against 2009?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1190.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
