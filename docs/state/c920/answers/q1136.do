* Reprint the figures of question q1136 of chain 920 from q1136.csv (Stata; not run here).
* How much of Germany's net electricity in July 2026 came from combined heat and power plants, and from which fuels?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1136.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
