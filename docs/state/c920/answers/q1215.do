* Reprint the figures of question q1215 of chain 920 from q1215.csv (Stata; not run here).
* How much electricity did the federal dams of the West (the Western Area Power Administration) sell in the newest fiscal year held, against the first?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1215.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
