* Reprint the figures of question q919 of chain 920 from q919.csv (Stata; not run here).
* How much more electricity does EIA expect the US to use in 2027 than in 2026, and in which sector most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q919.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
