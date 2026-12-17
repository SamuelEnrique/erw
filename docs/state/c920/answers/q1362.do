* Reprint the figures of question q1362 of chain 920 from q1362.csv (Stata; not run here).
* In how many states did homes pay more for natural gas from January to July 2026 than in the same months of 2022, the year of the last price spike?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1362.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
