* Reprint the figures of question q426 of chain 920 from q426.csv (Stata; not run here).
* Which country makes the largest share of its electricity from the sun?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q426.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = entities_2025; expected 106.0
quietly summarize value if role == "d2025"
scalar f1 = r(N)
display "entities_2025 = " %20.6f f1
