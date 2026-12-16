* Reprint the figures of question q465 of chain 920 from q465.csv (Stata; not run here).
* How much electricity did the country's grid batteries give back this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q465.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us48_hours_2025; expected 8328.0
quietly summarize value if role == "us48_2025"
scalar f1 = r(N)
display "us48_hours_2025 = " %20.6f f1
* f2 = us48_dis_2025; expected 8615687.0
quietly summarize value if role == "us48_dis_2025"
scalar f2 = r(sum)
display "us48_dis_2025 = " %20.6f f2
* f3 = us48_chg_2025; expected -1316611.0
quietly summarize value if role == "us48_chg_2025"
scalar f3 = r(sum)
display "us48_chg_2025 = " %20.6f f3
* f4 = us48_negative_hours_2025; expected 2925.0
quietly summarize value if role == "us48_chg_2025"
scalar f4 = r(N)
display "us48_negative_hours_2025 = " %20.6f f4
* f5 = us48_hours_2026; expected 8328.0
quietly summarize value if role == "us48_2026"
scalar f5 = r(N)
display "us48_hours_2026 = " %20.6f f5
* f6 = us48_dis_2026; expected 14971669.0
quietly summarize value if role == "us48_dis_2026"
scalar f6 = r(sum)
display "us48_dis_2026 = " %20.6f f6
* f7 = us48_chg_2026; expected -11060003.0
quietly summarize value if role == "us48_chg_2026"
scalar f7 = r(sum)
display "us48_chg_2026 = " %20.6f f7
* f8 = us48_negative_hours_2026; expected 4197.0
quietly summarize value if role == "us48_chg_2026"
scalar f8 = r(N)
display "us48_negative_hours_2026 = " %20.6f f8
* f9 = erco_hours_2025; expected 8280.0
quietly summarize value if role == "erco_2025"
scalar f9 = r(N)
display "erco_hours_2025 = " %20.6f f9
* f10 = erco_dis_2025; expected 5181403.0
quietly summarize value if role == "erco_dis_2025"
scalar f10 = r(sum)
display "erco_dis_2025 = " %20.6f f10
* f11 = erco_hours_2026; expected 8328.0
quietly summarize value if role == "erco_2026"
scalar f11 = r(N)
display "erco_hours_2026 = " %20.6f f11
* f12 = erco_dis_2026; expected 7448334.0
quietly summarize value if role == "erco_dis_2026"
scalar f12 = r(sum)
display "erco_dis_2026 = " %20.6f f12
* f13 = erco_chg_2026; expected -9437314.0
quietly summarize value if role == "erco_chg_2026"
scalar f13 = r(sum)
display "erco_chg_2026 = " %20.6f f13
* f14 = erco_negative_hours_2026; expected 5333.0
quietly summarize value if role == "erco_chg_2026"
scalar f14 = r(N)
display "erco_negative_hours_2026 = " %20.6f f14
