* Reprint the figures of question q714 of chain 920 from q714.csv (Stata; not run here).
* Which grid has the most batteries waiting to be built, against its gas plants?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q714.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_battery_mw; expected 64734.8
quietly summarize value if role == "bat"
scalar f1 = r(sum)
display "us_battery_mw = " %20.6f f1
* f2 = us_gas_mw; expected 71102.5
quietly summarize value if role == "gas"
scalar f2 = r(sum)
display "us_gas_mw = " %20.6f f2
