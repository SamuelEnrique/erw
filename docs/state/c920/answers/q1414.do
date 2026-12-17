* Reprint the figures of question q1414 of chain 920 from q1414.csv (Stata; not run here).
* In how many of the months from January to July 2026 did America send Mexico more natural gas by pipeline than in any month before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1414.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
