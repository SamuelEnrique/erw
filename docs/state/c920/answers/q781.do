* Reprint the figures of question q781 of chain 920 from q781.csv (Stata; not run here).
* How much solar and wind power does California throw away in December, against April?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q781.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
