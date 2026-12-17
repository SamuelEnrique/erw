* Reprint the figures of question q1157 of chain 920 from q1157.csv (Stata; not run here).
* How much of the Åland Islands' electricity came by cable from Sweden or Finland in 2025, against 2000?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1157.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
