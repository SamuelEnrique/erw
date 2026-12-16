* Reprint the figures of question q671 of chain 920 from q671.csv (Stata; not run here).
* How much of California's electricity came from out of state in the newest year held, against ten years earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q671.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imports_mwh_2015; expected 99212000.0
quietly summarize value if role == "imports_2015"
scalar f1 = r(sum)
display "imports_mwh_2015 = " %20.6f f1
* f2 = total_mwh_2015; expected 295407000.0
quietly summarize value if role == "total_system_power_2015"
scalar f2 = r(sum)
display "total_mwh_2015 = " %20.6f f2
* f3 = imports_share_pct_2015; expected 33.584850731363844
scalar f3 = f1/f2*100
display "imports_share_pct_2015 = " %20.6f f3
* f4 = nw_mwh_2015; expected 35800000.0
quietly summarize value if role == "nw_2015"
scalar f4 = r(sum)
display "nw_mwh_2015 = " %20.6f f4
* f5 = sw_mwh_2015; expected 63412000.0
quietly summarize value if role == "sw_2015"
scalar f5 = r(sum)
display "sw_mwh_2015 = " %20.6f f5
* f6 = imports_mwh_2025; expected 61963000.0
quietly summarize value if role == "imports_2025"
scalar f6 = r(sum)
display "imports_mwh_2025 = " %20.6f f6
* f7 = total_mwh_2025; expected 267660000.0
quietly summarize value if role == "total_system_power_2025"
scalar f7 = r(sum)
display "total_mwh_2025 = " %20.6f f7
* f8 = imports_share_pct_2025; expected 23.149891653590377
scalar f8 = f6/f7*100
display "imports_share_pct_2025 = " %20.6f f8
* f9 = nw_mwh_2025; expected 19957000.0
quietly summarize value if role == "nw_2025"
scalar f9 = r(sum)
display "nw_mwh_2025 = " %20.6f f9
* f10 = sw_mwh_2025; expected 42006000.0
quietly summarize value if role == "sw_2025"
scalar f10 = r(sum)
display "sw_mwh_2025 = " %20.6f f10
