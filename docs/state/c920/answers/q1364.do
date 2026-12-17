* Reprint the figures of question q1364 of chain 920 from q1364.csv (Stata; not run here).
* In how many of EIA's regions did a gallon of regular gasoline cost less in the week of 7 December 2026 than in the same week of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1364.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
