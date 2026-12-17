* Reprint the figures of question q1153 of chain 920 from q1153.csv (Stata; not run here).
* Which of America's nuclear plants had the most inspection findings from 2015 to 2024, and how many of them were more serious than green?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1153.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
