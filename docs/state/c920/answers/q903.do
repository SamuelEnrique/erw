* Reprint the figures of question q903 of chain 920 from q903.csv (Stata; not run here).
* Which of California's utility areas used the most more power at its December peak this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q903.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
