* Reprint the figures of question q920 of chain 920 from q920.csv (Stata; not run here).
* What did propane and other fuels cost at wholesale in early December 2026, against a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q920.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
