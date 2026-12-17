* Reprint the figures of question q1280 of chain 920 from q1280.csv (Stata; not run here).
* Which of Canada's natural gas pipelines carried the most from January to June 2026, and how much against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1280.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
