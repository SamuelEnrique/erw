* Reprint the figures of question q1160 of chain 920 from q1160.csv (Stata; not run here).
* Which European countries' data centres used the most electricity in 2024, and how much did each grow since 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1160.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
