* Reprint the figures of question q1106 of chain 920 from q1106.csv (Stata; not run here).
* How much reserve power did Texas's grid buy on average each hour from 3 September to 12 October 2026, by service?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1106.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
