* Reprint the figures of question q1361 of chain 920 from q1361.csv (Stata; not run here).
* In how many states (DC counted) did homes pay a tenth or more for a kilowatt-hour of electricity in September 2026 than in September 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1361.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
