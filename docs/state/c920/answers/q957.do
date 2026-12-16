* Reprint the figures of question q957 of chain 920 from q957.csv (Stata; not run here).
* How much electricity did the Netherlands make from the wind in the newest month held, against the same month a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q957.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
