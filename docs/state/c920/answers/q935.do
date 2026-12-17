* Reprint the figures of question q935 of chain 920 from q935.csv (Stata; not run here).
* After China, which country does the government's world outlook expect to add the most electricity use by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q935.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
