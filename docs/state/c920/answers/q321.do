* Reprint the figures of question q321 of chain 920 from q321.csv (Stata; not run here).
* What was the biggest jump in the lower 48's electricity use from one day to the next in 2026, and when was it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q321.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_day; expected 12096973.433139535
quietly summarize value if role == "day"
scalar f1 = r(mean)
display "mean_day = " %20.6f f1
* f2 = n_days; expected 344.0
quietly summarize value if role == "day"
scalar f2 = r(N)
display "n_days = " %20.6f f2
* f3 = up_a; expected 13074252.0
quietly summarize value if role == "up_a"
assert r(N) == 1
scalar f3 = r(mean)
display "up_a = " %20.6f f3
* f4 = up_b; expected 14430613.0
quietly summarize value if role == "up_b"
assert r(N) == 1
scalar f4 = r(mean)
display "up_b = " %20.6f f4
* f5 = up; expected 1356361.0
scalar f5 = f4-f3
display "up = " %20.6f f5
* f6 = up_pct; expected 10.374291393496172
scalar f6 = (f4/f3-1)*100
display "up_pct = " %20.6f f6
* f7 = dn_a; expected 11257542.0
quietly summarize value if role == "dn_a"
assert r(N) == 1
scalar f7 = r(mean)
display "dn_a = " %20.6f f7
* f8 = dn_b; expected 10041399.0
quietly summarize value if role == "dn_b"
assert r(N) == 1
scalar f8 = r(mean)
display "dn_b = " %20.6f f8
* f9 = dn; expected -1216143.0
scalar f9 = f8-f7
display "dn = " %20.6f f9
* f10 = dn_pct; expected -10.802917723957862
scalar f10 = (f8/f7-1)*100
display "dn_pct = " %20.6f f10
* f11 = max_day; expected 15289292.0
quietly summarize value if role == "day"
scalar f11 = r(max)
display "max_day = " %20.6f f11
* f12 = max_day_at; expected 2026-07-02
quietly summarize value if role == "day"
levelsof label if role == "day" & value == r(max), local(f12) clean
display "max_day_at = `f12'"
