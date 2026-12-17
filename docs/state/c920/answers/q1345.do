* Reprint the figures of question q1345 of chain 920 from q1345.csv (Stata; not run here).
* In how many states did factories pay 10 cents or more for a kilowatt-hour from January to September 2026, against the same months of 2019?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1345.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
