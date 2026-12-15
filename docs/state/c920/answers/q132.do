* Reprint the figures of question q132 of chain 920 from q132.csv (Stata; not run here).
* How old is the average coal plant still running, against the average gas plant?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q132.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_am; expected 8275972.8
quietly summarize value if role == "coal_am"
scalar f1 = r(sum)
display "coal_am = " %20.6f f1
* f2 = coal_mw; expected 181826.5
quietly summarize value if role == "coal_mw"
scalar f2 = r(sum)
display "coal_mw = " %20.6f f2
* f3 = coal_age; expected 45.515768053611545
scalar f3 = f1/f2
display "coal_age = " %20.6f f3
* f4 = gas_am; expected 15293493.9
quietly summarize value if role == "gas_am"
scalar f4 = r(sum)
display "gas_am = " %20.6f f4
* f5 = gas_mw; expected 583052.1
quietly summarize value if role == "gas_mw"
scalar f5 = r(sum)
display "gas_mw = " %20.6f f5
* f6 = gas_age; expected 26.230064002856693
scalar f6 = f4/f5
display "gas_age = " %20.6f f6
* f7 = coal_oldest_year; expected 1930.0
quietly summarize value if role == "coal_year"
scalar f7 = r(min)
display "coal_oldest_year = " %20.6f f7
* f8 = coal_oldest; expected Neenah Paper Munising Mill; MI
quietly summarize value if role == "coal_year"
levelsof label if role == "coal_year" & value == r(min), local(f8) clean
display "coal_oldest = `f8'"
* f9 = coal_newest_year; expected 2025.0
quietly summarize value if role == "coal_year"
scalar f9 = r(max)
display "coal_newest_year = " %20.6f f9
* f10 = coal_newest; expected Eielson AFB Central Heat & Power Plant; AK
quietly summarize value if role == "coal_year"
levelsof label if role == "coal_year" & value == r(max), local(f10) clean
display "coal_newest = `f10'"
