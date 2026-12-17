* Reprint the figures of question q1117 of chain 920 from q1117.csv (Stata; not run here).
* How much of America's coal power is fitted to scrub sulphur from its smoke, in EIA's list of October 2026, and in which state the most?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q1117.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
