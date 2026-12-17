* Reprint the figures of question q1193 of chain 920 from q1193.csv (Stata; not run here).
* How much of America's coal came from surface mines in 2024, against 2001?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1193.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
