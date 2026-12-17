* Reprint the figures of question q1162 of chain 920 from q1162.csv (Stata; not run here).
* In which month of 2025 did America's wind farms run hardest, and its solar farms least, and how hard did each run in December 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1162.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
