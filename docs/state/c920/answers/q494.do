* Reprint the figures of question q494 of chain 920 from q494.csv (Stata; not run here).
* How many of the country's reactors are licensed to run for 80 years?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q494.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = renewals_issued; expected 63.0
quietly summarize value if role == "renewal_issued"
scalar f1 = r(N)
display "renewals_issued = " %20.6f f1
* f2 = renewals_withdrawn; expected 1.0
quietly summarize value if role == "renewal_withdrawn"
scalar f2 = r(N)
display "renewals_withdrawn = " %20.6f f2
* f3 = units_renewed; expected 100.0
quietly summarize value if role == "units"
scalar f3 = r(sum)
display "units_renewed = " %20.6f f3
* f4 = renewed_plants_shut; expected 5.0
quietly summarize value if role == "shut"
scalar f4 = r(N)
display "renewed_plants_shut = " %20.6f f4
* f5 = operating_units; expected 95.0
quietly summarize value if role == "operating"
scalar f5 = r(N)
display "operating_units = " %20.6f f5
