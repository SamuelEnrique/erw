* Reprint the figures of question q1450 of chain 920 from q1450.csv (Stata; not run here).
* Which oil and gas basin's onshore production reported the most greenhouse gas in 2023, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1450.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
