* Reprint the figures of question q752 of chain 920 from q752.csv (Stata; not run here).
* How did December's price in the hours between peak and off-peak compare with July's, and how many such hours does December hold?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q752.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
