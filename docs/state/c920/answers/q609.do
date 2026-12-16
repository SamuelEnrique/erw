* Reprint the figures of question q609 of chain 920 from q609.csv (Stata; not run here).
* How much crude oil did America's refineries run in 2026, against 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q609.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = months_2026; expected 7.0
quietly summarize value if role == "m2026"
scalar f1 = r(N)
display "months_2026 = " %20.6f f1
* f2 = max_month; expected 2018-06
quietly summarize value if role == "d_all"
levelsof label if role == "d_all" & value == r(max), local(f2) clean
display "max_month = `f2'"
* f3 = max_kbd; expected 17666.0
quietly summarize value if role == "d_all"
scalar f3 = r(max)
display "max_kbd = " %20.6f f3
* f4 = kbd_2026_07; expected 17230.0
quietly summarize value if role == "d_2026_07"
assert r(N) == 1
scalar f4 = r(mean)
display "kbd_2026_07 = " %20.6f f4
* f5 = kbbl_jan_jul_2019; expected 3515972.0
quietly summarize value if role == "jj_2019"
scalar f5 = r(sum)
display "kbbl_jan_jul_2019 = " %20.6f f5
* f6 = kbd_jan_jul_2019; expected 16584.77358490566
scalar f6 = f5*0.0047169811320754715
display "kbd_jan_jul_2019 = " %20.6f f6
* f7 = kbbl_jan_jul_2025; expected 3449511.0
quietly summarize value if role == "jj_2025"
scalar f7 = r(sum)
display "kbbl_jan_jul_2025 = " %20.6f f7
* f8 = kbd_jan_jul_2025; expected 16271.278301886792
scalar f8 = f7*0.0047169811320754715
display "kbd_jan_jul_2025 = " %20.6f f8
* f9 = kbbl_jan_jul_2026; expected 3514968.0
quietly summarize value if role == "jj_2026"
scalar f9 = r(sum)
display "kbbl_jan_jul_2026 = " %20.6f f9
* f10 = kbd_jan_jul_2026; expected 16580.037735849055
scalar f10 = f9*0.0047169811320754715
display "kbd_jan_jul_2026 = " %20.6f f10
* f11 = pct_2026_on_2019; expected -0.028555403740415652
scalar f11 = (f10/f6-1)*100
display "pct_2026_on_2019 = " %20.6f f11
* f12 = pct_2026_on_2025; expected 1.8975733082167157
scalar f12 = (f10/f8-1)*100
display "pct_2026_on_2025 = " %20.6f f12
