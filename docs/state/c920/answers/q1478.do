* Reprint the figures of question q1478 of chain 920 from q1478.csv (Stata; not run here).
* Which states got the most federal money in DOE's first two rounds of grid resilience and innovation grants, and how much in all?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1478.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
