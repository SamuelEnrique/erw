* Reprint the figures of question q605 of chain 920 from q605.csv (Stata; not run here).
* How much new generating capacity does Texas's grid expect to add by 2030, and of what kind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q605.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = planned_mw_diesel; expected 19.9
quietly summarize value if role == "p_diesel"
scalar f1 = r(sum)
display "planned_mw_diesel = " %20.6f f1
* f2 = planned_mw_gas; expected 3395.99
quietly summarize value if role == "p_gas"
scalar f2 = r(sum)
display "planned_mw_gas = " %20.6f f2
* f3 = planned_mw_solar; expected 29441.27
quietly summarize value if role == "p_solar"
scalar f3 = r(sum)
display "planned_mw_solar = " %20.6f f3
* f4 = planned_mw_storage; expected 22965.85
quietly summarize value if role == "p_storage"
scalar f4 = r(sum)
display "planned_mw_storage = " %20.6f f4
* f5 = planned_mw_wind; expected 4792.98
quietly summarize value if role == "p_wind"
scalar f5 = r(sum)
display "planned_mw_wind = " %20.6f f5
* f6 = planned_mw_total; expected 60615.99
quietly summarize value if role == "p_all"
scalar f6 = r(sum)
display "planned_mw_total = " %20.6f f6
* f7 = planned_units; expected 313.0
quietly summarize value if role == "p_all"
scalar f7 = r(N)
display "planned_units = " %20.6f f7
* f8 = storage_share_pct; expected 37.88744521041395
scalar f8 = f4/f6*100
display "storage_share_pct = " %20.6f f8
* f9 = operating_mw_total; expected 171187.99
quietly summarize value if role == "o_all"
scalar f9 = r(sum)
display "operating_mw_total = " %20.6f f9
* f10 = operating_mw_gas; expected 57828.28
quietly summarize value if role == "o_gas"
scalar f10 = r(sum)
display "operating_mw_gas = " %20.6f f10
* f11 = operating_mw_storage; expected 15592.57
quietly summarize value if role == "o_storage"
scalar f11 = r(sum)
display "operating_mw_storage = " %20.6f f11
