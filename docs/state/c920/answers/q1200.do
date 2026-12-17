* Reprint the figures of question q1200 of chain 920 from q1200.csv (Stata; not run here).
* Which of Britain's neighbours sent it the most electricity in 2025, and how did Norway's flow compare with 2022?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1200.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
