* Reprint the figures of question q1182 of chain 920 from q1182.csv (Stata; not run here).
* How much more fuel did America's gas turbines (peakers) burn for each kWh in 2025 than its combined-cycle gas plants, against 2015?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1182.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
