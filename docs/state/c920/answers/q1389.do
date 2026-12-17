* Reprint the figures of question q1389 of chain 920 from q1389.csv (Stata; not run here).
* In how many states did power plants pay more for natural gas, per million Btu, in September 2026 than in September 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1389.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
