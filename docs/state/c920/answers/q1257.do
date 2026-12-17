* Reprint the figures of question q1257 of chain 920 from q1257.csv (Stata; not run here).
* Which of Malaysia's sectors used the most more electricity from January to June 2026 than in the same months of 2019, in percent?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1257.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
