* Reprint the figures of question q1156 of chain 920 from q1156.csv (Stata; not run here).
* Who used the Faroe Islands' electricity in 2025, homes, fishing and industry or others, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1156.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
