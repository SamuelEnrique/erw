* Reprint the figures of question q1277 of chain 920 from q1277.csv (Stata; not run here).
* How much more electricity did Kazakhstan make in 2025 than in 2022, and from what?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1277.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
