* Reprint the figures of question q1145 of chain 920 from q1145.csv (Stata; not run here).
* Which energy tax credit took the most money on America's tax returns in 2023, the clean energy credit for homes or the home improvement credit, against 2022?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1145.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
