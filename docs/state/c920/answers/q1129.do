* Reprint the figures of question q1129 of chain 920 from q1129.csv (Stata; not run here).
* How many of the companies in pre-application talks with the NRC in October 2026 propose microreactors, and how many of the projects are inactive?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1129.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
