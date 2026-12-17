* Reprint the figures of question q544 of chain 920 from q544.csv (Stata; not run here).
* How much of America's coal power is set to close by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q544.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_mw_retired_by_2028_sheet; expected 5025.5
quietly summarize value if role == "r28"
scalar f1 = r(sum)
display "coal_mw_retired_by_2028_sheet = " %20.6f f1
* f2 = coal_mw_active; expected 154003.8
quietly summarize value if role == "active"
scalar f2 = r(sum)
display "coal_mw_active = " %20.6f f2
* f3 = coal_mw_active_retiring_by_2030; expected 13046.0
quietly summarize value if role == "active_ret"
scalar f3 = r(sum)
display "coal_mw_active_retiring_by_2030 = " %20.6f f3
* f4 = coal_mw_retired_sheet_2026_2030; expected 1300.0
quietly summarize value if role == "r28_p"
scalar f4 = r(sum)
display "coal_mw_retired_sheet_2026_2030 = " %20.6f f4
* f5 = coal_mw_dropped_planned_2026_2030; expected 9511.0
quietly summarize value if role == "drop_p"
scalar f5 = r(sum)
display "coal_mw_dropped_planned_2026_2030 = " %20.6f f5
* f6 = coal_mw_dropped_planned_2025; expected 6470.1
quietly summarize value if role == "drop_25"
scalar f6 = r(sum)
display "coal_mw_dropped_planned_2025 = " %20.6f f6
