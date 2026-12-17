* Reprint the figures of question q1400 of chain 920 from q1400.csv (Stata; not run here).
* To how many countries did America send more crude oil and petroleum products than it bought from them in July 2026, against July 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1400.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
