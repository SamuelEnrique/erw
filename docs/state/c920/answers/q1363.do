* Reprint the figures of question q1363 of chain 920 from q1363.csv (Stata; not run here).
* In how many states (DC counted) did homes pay less for a kilowatt-hour of electricity in September 2026 than in September 2023, in dollars as paid?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1363.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
