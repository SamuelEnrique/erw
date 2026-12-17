* Reprint the figures of question q1073 of chain 920 from q1073.csv (Stata; not run here).
* In September 2026, how many times America's price did natural gas cost in Europe and in Japan, against September 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1073.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
