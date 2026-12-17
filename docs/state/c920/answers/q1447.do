* Reprint the figures of question q1447 of chain 920 from q1447.csv (Stata; not run here).
* Which of eGRID's subregions had the highest and the lowest CO2 per MWh generated in 2023, and in how many was it above 500 kg?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1447.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
