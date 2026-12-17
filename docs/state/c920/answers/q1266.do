* Reprint the figures of question q1266 of chain 920 from q1266.csv (Stata; not run here).
* In the week of 7 December 2026, how much more did a gallon of diesel cost than a gallon of regular gasoline in each region, against the same week of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1266.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
