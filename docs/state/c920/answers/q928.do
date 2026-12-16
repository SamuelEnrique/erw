* Reprint the figures of question q928 of chain 920 from q928.csv (Stata; not run here).
* For how many hours of 2026 so far did Texas's wholesale power sell below zero at its hubs, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q928.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
