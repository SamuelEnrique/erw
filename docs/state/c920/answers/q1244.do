* Reprint the figures of question q1244 of chain 920 from q1244.csv (Stata; not run here).
* Which of Hong Kong's users of electricity, homes, businesses or industry, used the most more from January to August 2026 than in the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1244.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
