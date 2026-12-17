* Reprint the figures of question q1102 of chain 920 from q1102.csv (Stata; not run here).
* Which of the climate reference stations held had its sunniest January to September in 2026, against the same months of each year it holds?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1102.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
