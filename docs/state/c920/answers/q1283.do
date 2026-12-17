* Reprint the figures of question q1283 of chain 920 from q1283.csv (Stata; not run here).
* In the week of 19 October 2026, did a gallon of heating oil cost homes more or less than a gallon of diesel cost drivers, and how has that gap moved since 2012?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1283.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
