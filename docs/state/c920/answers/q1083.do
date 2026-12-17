* Reprint the figures of question q1083 of chain 920 from q1083.csv (Stata; not run here).
* How warm or cool was the Pacific's El Nino index for June to August 2026, against the same season of each year since 1950?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1083.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
