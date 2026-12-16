* Reprint the figures of question q511 of chain 920 from q511.csv (Stata; not run here).
* How many coal-burning units still run without scrubbers for sulfur?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q511.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_boilers_so2_plant; expected 353.0
quietly summarize value if role == "coal_boiler"
scalar f1 = r(N)
display "coal_boilers_so2_plant = " %20.6f f1
* f2 = coal_boilers_no_so2_plant; expected 62.0
quietly summarize value if role == "coal_boiler_no"
scalar f2 = r(N)
display "coal_boilers_no_so2_plant = " %20.6f f2
* f3 = coal_plants_with_so2; expected 158.0
quietly summarize value if role == "coal_plant_so2"
scalar f3 = r(N)
display "coal_plants_with_so2 = " %20.6f f3
* f4 = coal_plants_no_so2; expected 33.0
quietly summarize value if role == "coal_plant_no"
scalar f4 = r(N)
display "coal_plants_no_so2 = " %20.6f f4
