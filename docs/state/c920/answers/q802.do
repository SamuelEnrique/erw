* Reprint the figures of question q802 of chain 920 from q802.csv (Stata; not run here).
* How much natural gas did the European Union import in the newest December held, against December 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q802.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
