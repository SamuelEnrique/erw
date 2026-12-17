* Reprint the figures of question q1466 of chain 920 from q1466.csv (Stata; not run here).
* Which of the seven airports had the coldest hour from 1 to 15 December 2026, and how many hours did each spend below freezing?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1466.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
