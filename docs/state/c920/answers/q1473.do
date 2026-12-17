* Reprint the figures of question q1473 of chain 920 from q1473.csv (Stata; not run here).
* In which hour of the day was the marginal CO2 rate lowest in 2023, in Texas and in California?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1473.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
