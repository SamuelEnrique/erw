* Reprint the figures of question q121 of chain 920 from q121.csv (Stata; not run here).
* What did a barrel of crude oil cost in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q121.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wti26; expected 87.13000000000001
quietly summarize value if role == "wti26"
scalar f1 = r(mean)
display "wti26 = " %20.6f f1
* f2 = wti25; expected 65.93672413793104
quietly summarize value if role == "wti25"
scalar f2 = r(mean)
display "wti25 = " %20.6f f2
* f3 = wti_pct; expected 32.14183922412555
scalar f3 = (f1/f2-1)*100
display "wti_pct = " %20.6f f3
* f4 = wti_days26; expected 237.0
quietly summarize value if role == "wti26"
scalar f4 = r(N)
display "wti_days26 = " %20.6f f4
* f5 = wti_days25; expected 232.0
quietly summarize value if role == "wti25"
scalar f5 = r(N)
display "wti_days25 = " %20.6f f5
* f6 = brent26; expected 96.35865546218487
quietly summarize value if role == "brent26"
scalar f6 = r(mean)
display "brent26 = " %20.6f f6
* f7 = brent25; expected 69.59189075630252
quietly summarize value if role == "brent25"
scalar f7 = r(mean)
display "brent25 = " %20.6f f7
* f8 = brent_pct; expected 38.46247661184323
scalar f8 = (f6/f7-1)*100
display "brent_pct = " %20.6f f8
* f9 = brent_days26; expected 238.0
quietly summarize value if role == "brent26"
scalar f9 = r(N)
display "brent_days26 = " %20.6f f9
* f10 = brent_days25; expected 238.0
quietly summarize value if role == "brent25"
scalar f10 = r(N)
display "brent_days25 = " %20.6f f10
* f11 = wti_max26; expected 114.58
quietly summarize value if role == "wti26"
scalar f11 = r(max)
display "wti_max26 = " %20.6f f11
* f12 = wti_max26_day; expected 2026-04-07
quietly summarize value if role == "wti26"
levelsof label if role == "wti26" & value == r(max), local(f12) clean
display "wti_max26_day = `f12'"
* f13 = wti_min26; expected 56.01
quietly summarize value if role == "wti26"
scalar f13 = r(min)
display "wti_min26 = " %20.6f f13
* f14 = wti_min26_day; expected 2026-01-07
quietly summarize value if role == "wti26"
levelsof label if role == "wti26" & value == r(min), local(f14) clean
display "wti_min26_day = `f14'"
