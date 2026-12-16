* Reprint the figures of question q916 of chain 920 from q916.csv (Stata; not run here).
* How much crude oil does the Strategic Petroleum Reserve hold in December 2026, against a year before and the most it ever held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q916.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
