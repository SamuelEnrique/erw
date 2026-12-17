* Reprint the figures of question q1112 of chain 920 from q1112.csv (Stata; not run here).
* Which state has the most gas power capacity older than 50 years, in EPA's list of units of 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1112.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
