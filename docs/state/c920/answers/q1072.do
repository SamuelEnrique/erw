* Reprint the figures of question q1072 of chain 920 from q1072.csv (Stata; not run here).
* How many coal mines are active in the Mine Safety and Health Administration's list of October 2026, and which state has the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1072.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
