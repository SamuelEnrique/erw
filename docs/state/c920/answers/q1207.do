* Reprint the figures of question q1207 of chain 920 from q1207.csv (Stata; not run here).
* How many American power plants put out a million tonnes of CO2 or more in 2023, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1207.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
