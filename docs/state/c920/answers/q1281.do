* Reprint the figures of question q1281 of chain 920 from q1281.csv (Stata; not run here).
* In how many states did the average home use more electricity from January to September 2026 than in the same months of 2019, and where did use per home rise the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1281.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
