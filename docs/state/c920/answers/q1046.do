* Reprint the figures of question q1046 of chain 920 from q1046.csv (Stata; not run here).
* Which cities' areas used more electricity in one hour from 1 January to 27 November 2026 than in any hour of 2025, and by how much?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1046.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
