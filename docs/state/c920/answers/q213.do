* Reprint the figures of question q213 of chain 920 from q213.csv (Stata; not run here).
* How much offshore wind is running in the US, and how much is planned?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q213.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = off_mw; expected 1687.0
quietly summarize value if role == "off"
scalar f1 = r(sum)
display "off_mw = " %20.6f f1
* f2 = off_n; expected 5.0
quietly summarize value if role == "off"
scalar f2 = r(N)
display "off_n = " %20.6f f2
* f3 = on_mw; expected 166422.7
quietly summarize value if role == "on"
scalar f3 = r(sum)
display "on_mw = " %20.6f f3
* f4 = off_share; expected 1.0136838303909261
scalar f4 = f1/f3*100
display "off_share = " %20.6f f4
* f5 = plan_mw; expected 4374.0
quietly summarize value if role == "plan"
scalar f5 = r(sum)
display "plan_mw = " %20.6f f5
* f6 = plan_n; expected 3.0
quietly summarize value if role == "plan"
scalar f6 = r(N)
display "plan_n = " %20.6f f6
* f7 = plan_U_mw; expected 3564.0
quietly summarize value if role == "plan_U"
scalar f7 = r(sum)
display "plan_U_mw = " %20.6f f7
* f8 = plan_V_mw; expected 810.0
quietly summarize value if role == "plan_V"
scalar f8 = r(sum)
display "plan_V_mw = " %20.6f f8
