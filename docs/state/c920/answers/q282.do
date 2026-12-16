* Reprint the figures of question q282 of chain 920 from q282.csv (Stata; not run here).
* Of the power plants planned to switch on in 2026, how much has not switched on with the year nearly over?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q282.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = on_mw; expected 47033.2
quietly summarize value if role == "on26"
scalar f1 = r(sum)
display "on_mw = " %20.6f f1
* f2 = on_units; expected 656.0
quietly summarize value if role == "on26"
scalar f2 = r(N)
display "on_units = " %20.6f f2
* f3 = late_mw; expected 376.7
quietly summarize value if role == "late26"
scalar f3 = r(sum)
display "late_mw = " %20.6f f3
* f4 = late_units; expected 22.0
quietly summarize value if role == "late26"
scalar f4 = r(N)
display "late_units = " %20.6f f4
* f5 = left_mw; expected 31430.6
quietly summarize value if role == "left26"
scalar f5 = r(sum)
display "left_mw = " %20.6f f5
* f6 = left_units; expected 414.0
quietly summarize value if role == "left26"
scalar f6 = r(N)
display "left_units = " %20.6f f6
