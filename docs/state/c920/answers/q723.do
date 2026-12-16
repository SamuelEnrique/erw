* Reprint the figures of question q723 of chain 920 from q723.csv (Stata; not run here).
* Has the Christmas dip in those pieces of the grid grown or shrunk since 2019?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q723.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = subbas_both; expected 71.0
quietly summarize value if role == "d24"
scalar f1 = r(N)
display "subbas_both = " %20.6f f1
