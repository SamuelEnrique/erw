* Reprint the figures of question q736 of chain 920 from q736.csv (Stata; not run here).
* How many GW of batteries does California's queue expect to switch on in 2027, against solar?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q736.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_storage; expected 2520.6034
quietly summarize value if role == "storage"
scalar f1 = r(sum)
display "mw_storage = " %20.6f f1
* f2 = n_storage; expected 11.0
quietly summarize value if role == "storage"
scalar f2 = r(N)
display "n_storage = " %20.6f f2
* f3 = mw_solar; expected 124.5
quietly summarize value if role == "solar"
scalar f3 = r(sum)
display "mw_solar = " %20.6f f3
* f4 = n_solar; expected 2.0
quietly summarize value if role == "solar"
scalar f4 = r(N)
display "n_solar = " %20.6f f4
* f5 = mw_hybrid_solar_storage; expected 7315.38
quietly summarize value if role == "hybrid_solar_storage"
scalar f5 = r(sum)
display "mw_hybrid_solar_storage = " %20.6f f5
* f6 = n_hybrid_solar_storage; expected 29.0
quietly summarize value if role == "hybrid_solar_storage"
scalar f6 = r(N)
display "n_hybrid_solar_storage = " %20.6f f6
* f7 = mw_other; expected 473.71
quietly summarize value if role == "other"
scalar f7 = r(sum)
display "mw_other = " %20.6f f7
* f8 = n_other; expected 8.0
quietly summarize value if role == "other"
scalar f8 = r(N)
display "n_other = " %20.6f f8
