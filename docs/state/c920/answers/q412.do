* Reprint the figures of question q412 of chain 920 from q412.csv (Stata; not run here).
* How many of the country's hydropower dams need a new licence in the next ten years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q412.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_in_relicensing; expected 200.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "n_in_relicensing = " %20.6f f1
* f2 = n_pending; expected 160.0
quietly summarize value if role == "pending"
scalar f2 = r(N)
display "n_pending = " %20.6f f2
* f3 = mw_in_relicensing; expected 18929.601
quietly summarize value if role == "mw"
scalar f3 = r(sum)
display "mw_in_relicensing = " %20.6f f3
