* Reprint the figures of question q1476 of chain 920 from q1476.csv (Stata; not run here).
* What did the battery add, per MWh of solar, to the price of solar-plus-battery PPAs signed from 2022, against those signed before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1476.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
