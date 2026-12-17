* Reprint the figures of question q1164 of chain 920 from q1164.csv (Stata; not run here).
* How much of Alaska's electricity came from oil in 2021, against 2001, and in which month of 2021 the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1164.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
