* Reprint the figures of question q1365 of chain 920 from q1365.csv (Stata; not run here).
* In how many weeks of 2026 to 7 December did a gallon of regular gasoline cost Americans less than $3, against the same weeks of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1365.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
