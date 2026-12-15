* Reprint the figures of question q131 of chain 920 from q131.csv (Stata; not run here).
* How many coal power plants are still running in the US, and in how many states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q131.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_generators; expected 447.0
quietly summarize value if role == "coal"
scalar f1 = r(N)
display "coal_generators = " %20.6f f1
* f2 = coal_mw; expected 181826.5
quietly summarize value if role == "coal"
scalar f2 = r(sum)
display "coal_mw = " %20.6f f2
