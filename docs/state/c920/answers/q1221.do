* Reprint the figures of question q1221 of chain 920 from q1221.csv (Stata; not run here).
* How much did a gallon of propane cost America's homes in the week of 19 October 2026, against the same week of each year since 2012?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1221.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
