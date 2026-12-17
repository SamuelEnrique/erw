* Reprint the figures of question q148 of chain 920 from q148.csv (Stata; not run here).
* What was the quietest hour of 2026 on the grid of the lower 48, and how little did it use?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q148.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dmin; expected 404560.5
quietly summarize value if role == "d26"
scalar f1 = r(min)
display "dmin = " %20.6f f1
* f2 = dmin_day; expected 2026-05-03
quietly summarize value if role == "d26"
levelsof label if role == "d26" & value == r(min), local(f2) clean
display "dmin_day = `f2'"
* f3 = dmax; expected 637053.8333333334
quietly summarize value if role == "d26"
scalar f3 = r(max)
display "dmax = " %20.6f f3
* f4 = dmax_day; expected 2026-07-02
quietly summarize value if role == "d26"
levelsof label if role == "d26" & value == r(max), local(f4) clean
display "dmax_day = `f4'"
* f5 = dratio; expected 1.5746812487460673
scalar f5 = f3/f1
display "dratio = " %20.6f f5
* f6 = days; expected 343.0
quietly summarize value if role == "d26"
scalar f6 = r(N)
display "days = " %20.6f f6
* f7 = hmin; expected 370103.0
quietly summarize value if role == "h"
scalar f7 = r(min)
display "hmin = " %20.6f f7
* f8 = hmin_at; expected 2026-11-01T09 UTC (2026-11-01 04:00 Eastern)
quietly summarize value if role == "h"
levelsof label if role == "h" & value == r(min), local(f8) clean
display "hmin_at = `f8'"
* f9 = hmax; expected 735139.0
quietly summarize value if role == "h"
scalar f9 = r(max)
display "hmax = " %20.6f f9
* f10 = hmax_at; expected 2026-09-01T21 UTC (2026-09-01 17:00 Eastern)
quietly summarize value if role == "h"
levelsof label if role == "h" & value == r(max), local(f10) clean
display "hmax_at = `f10'"
* f11 = hratio; expected 1.9863092166234806
scalar f11 = f9/f7
display "hratio = " %20.6f f11
* f12 = hours; expected 2640.0
quietly summarize value if role == "h"
scalar f12 = r(N)
display "hours = " %20.6f f12
