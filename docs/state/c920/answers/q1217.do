* Reprint the figures of question q1217 of chain 920 from q1217.csv (Stata; not run here).
* How much electricity did Luxembourg make in 2024, against the year it made the most, and from what?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1217.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
