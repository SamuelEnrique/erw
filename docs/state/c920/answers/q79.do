* Reprint the figures of question q79 of chain 920 from q79.csv (Stata; not run here).
* On which day of 2026 did wind supply the biggest share of Texas's power?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q79.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind26; expected 113682992.0
quietly summarize value if role == "wind26"
scalar f1 = r(sum)
display "wind26 = " %20.6f f1
* f2 = all26; expected 497374089.0
quietly summarize value if role == "all26"
scalar f2 = r(sum)
display "all26 = " %20.6f f2
* f3 = year_2026_pct; expected 22.856637391096584
scalar f3 = f1/f2*100
display "year_2026_pct = " %20.6f f3
* f4 = days_2026; expected 347.0
quietly summarize value if role == "wind26"
scalar f4 = r(N)
display "days_2026 = " %20.6f f4
* f5 = wind25; expected 111927295.0
quietly summarize value if role == "wind25"
scalar f5 = r(sum)
display "wind25 = " %20.6f f5
* f6 = all25; expected 480749282.0
quietly summarize value if role == "all25"
scalar f6 = r(sum)
display "all25 = " %20.6f f6
* f7 = year_2025_pct; expected 23.281843403772363
scalar f7 = f5/f6*100
display "year_2025_pct = " %20.6f f7
* f8 = days_2025; expected 355.0
quietly summarize value if role == "wind25"
scalar f8 = r(N)
display "days_2025 = " %20.6f f8
* f9 = best26_w; expected 576035.0
quietly summarize value if role == "best26_w"
assert r(N) == 1
scalar f9 = r(mean)
display "best26_w = " %20.6f f9
* f10 = best26_a; expected 1209987.0
quietly summarize value if role == "best26_a"
assert r(N) == 1
scalar f10 = r(mean)
display "best26_a = " %20.6f f10
* f11 = best26_pct; expected 47.60670982415513
scalar f11 = f9/f10*100
display "best26_pct = " %20.6f f11
* f12 = best25_w; expected 611630.0
quietly summarize value if role == "best25_w"
assert r(N) == 1
scalar f12 = r(mean)
display "best25_w = " %20.6f f12
* f13 = best25_a; expected 1138856.0
quietly summarize value if role == "best25_a"
assert r(N) == 1
scalar f13 = r(mean)
display "best25_a = " %20.6f f13
* f14 = best25_pct; expected 53.70564847531206
scalar f14 = f12/f13*100
display "best25_pct = " %20.6f f14
* f15 = low26_w; expected 57519.0
quietly summarize value if role == "low26_w"
assert r(N) == 1
scalar f15 = r(mean)
display "low26_w = " %20.6f f15
* f16 = low26_a; expected 1263100.0
quietly summarize value if role == "low26_a"
assert r(N) == 1
scalar f16 = r(mean)
display "low26_a = " %20.6f f16
* f17 = low26_pct; expected 4.553796215659885
scalar f17 = f15/f16*100
display "low26_pct = " %20.6f f17
