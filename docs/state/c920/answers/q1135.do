* Reprint the figures of question q1135 of chain 920 from q1135.csv (Stata; not run here).
* How many wood pellet mills did America have in May 2026, against May of each year since 2016, and how many people did they employ?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1135.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
