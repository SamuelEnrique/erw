* Reprint the figures of question q1196 of chain 920 from q1196.csv (Stata; not run here).
* What share of the world's people had electricity in 2024, against 2000, and which country gained the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1196.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
