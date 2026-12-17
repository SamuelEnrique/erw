* Reprint the figures of question q1251 of chain 920 from q1251.csv (Stata; not run here).
* Which crude oil sold for the most a barrel in October 2026, which for the least, and how far apart were they?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1251.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
