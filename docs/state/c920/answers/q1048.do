* Reprint the figures of question q1048 of chain 920 from q1048.csv (Stata; not run here).
* How much crude oil does EIA's newest Short-Term Energy Outlook expect the US to produce in 2027, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1048.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
