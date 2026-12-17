* Reprint the figures of question q1494 of chain 920 from q1494.csv (Stata; not run here).
* Which countries produced the most natural gas in the newest year held, and what share of the world's did the United States produce, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1494.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
