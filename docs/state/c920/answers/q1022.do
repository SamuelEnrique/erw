* Reprint the figures of question q1022 of chain 920 from q1022.csv (Stata; not run here).
* What was the hottest hour of 2026, from 1 January to 7 November, at the weather stations held, and where was it?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1022.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
