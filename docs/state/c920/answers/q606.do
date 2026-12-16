* Reprint the figures of question q606 of chain 920 from q606.csv (Stata; not run here).
* How many of America's uranium mills and processing plants are working?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q606.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = facilities; expected 24.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "facilities = " %20.6f f1
* f2 = operating_2025; expected 6.0
quietly summarize value if role == "op25"
scalar f2 = r(N)
display "operating_2025 = " %20.6f f2
* f3 = operating_2026q2; expected 8.0
quietly summarize value if role == "op26"
scalar f3 = r(N)
display "operating_2026q2 = " %20.6f f3
* f4 = standby_2026q2; expected 5.0
quietly summarize value if role == "sb26"
scalar f4 = r(N)
display "standby_2026q2 = " %20.6f f4
* f5 = mills; expected 4.0
quietly summarize value if role == "mill"
scalar f5 = r(N)
display "mills = " %20.6f f5
* f6 = mills_operating_2026q2; expected 1.0
quietly summarize value if role == "mill26"
scalar f6 = r(N)
display "mills_operating_2026q2 = " %20.6f f6
* f7 = isr_operating_capacity_lb_2026q2; expected 18300000.0
quietly summarize value if role == "isrcap"
scalar f7 = r(sum)
display "isr_operating_capacity_lb_2026q2 = " %20.6f f7
