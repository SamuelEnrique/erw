* Reprint the figures of question q931 of chain 920 from q931.csv (Stata; not run here).
* How much did the listed utilities take in revenue in the latest quarter held, against the same quarter a year before?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q931.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
