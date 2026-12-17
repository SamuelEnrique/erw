* Reprint the figures of question q1169 of chain 920 from q1169.csv (Stata; not run here).
* How large was the typical home solar system installed in America in 2024, against 2010, and in which state the largest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1169.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
