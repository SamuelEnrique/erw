* Reprint the figures of question q1308 of chain 920 from q1308.csv (Stata; not run here).
* In how many states was at least one registered vehicle in fifty battery-electric in 2025, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1308.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
