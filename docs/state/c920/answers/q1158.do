* Reprint the figures of question q1158 of chain 920 from q1158.csv (Stata; not run here).
* From which countries did Luxembourg bring its electricity in 2024, and how did Germany's share change since 1990?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1158.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
