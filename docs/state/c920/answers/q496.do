* Reprint the figures of question q496 of chain 920 from q496.csv (Stata; not run here).
* How much new hydropower is being built or planned in the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q496.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_HY; expected 128.0
quietly summarize value if role == "type_HY"
scalar f1 = r(N)
display "n_HY = " %20.6f f1
* f2 = mw_HY; expected 1391.3799
quietly summarize value if role == "type_HY"
scalar f2 = r(sum)
display "mw_HY = " %20.6f f2
* f3 = n_PSH; expected 68.0
quietly summarize value if role == "type_PSH"
scalar f3 = r(N)
display "n_PSH = " %20.6f f3
* f4 = mw_PSH; expected 59349.586
quietly summarize value if role == "type_PSH"
scalar f4 = r(sum)
display "mw_PSH = " %20.6f f4
* f5 = n_uc; expected 7.0
quietly summarize value if role == "type_uc"
scalar f5 = r(N)
display "n_uc = " %20.6f f5
* f6 = mw_uc; expected 14.0419
quietly summarize value if role == "type_uc"
scalar f6 = r(sum)
display "mw_uc = " %20.6f f6
