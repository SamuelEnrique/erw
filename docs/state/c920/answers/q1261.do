* Reprint the figures of question q1261 of chain 920 from q1261.csv (Stata; not run here).
* Of the American utilities serving a million homes or more, whose homes paid the most for a kilowatt-hour from January to July 2026, and how much more than in the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1261.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
