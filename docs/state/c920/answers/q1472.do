* Reprint the figures of question q1472 of chain 920 from q1472.csv (Stata; not run here).
* In which region did utility-scale solar avoid the most CO2 per MWh in 2023, against 2017?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1472.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
