* Reprint the figures of question q786 of chain 920 from q786.csv (Stata; not run here).
* In Ireland, which month uses the most electricity, and how far above the year's lightest month is December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q786.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
