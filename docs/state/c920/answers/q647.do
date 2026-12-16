* Reprint the figures of question q647 of chain 920 from q647.csv (Stata; not run here).
* How far off is California's next-day forecast of its solar power in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q647.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ab_w2023; expected 1005800.38402
quietly summarize value if role == "ab_w2023"
assert r(N) == 1
scalar f1 = r(mean)
display "ab_w2023 = " %20.6f f1
* f2 = ac_w2023; expected 6065000.72834
quietly summarize value if role == "ac_w2023"
assert r(N) == 1
scalar f2 = r(mean)
display "ac_w2023 = " %20.6f f2
* f3 = error_pct_w2023; expected 16.58368117451635
scalar f3 = f1/f2*100
display "error_pct_w2023 = " %20.6f f3
* f4 = ab_w2024; expected 1278151.21343
quietly summarize value if role == "ab_w2024"
assert r(N) == 1
scalar f4 = r(mean)
display "ab_w2024 = " %20.6f f4
* f5 = ac_w2024; expected 7752759.71507
quietly summarize value if role == "ac_w2024"
assert r(N) == 1
scalar f5 = r(mean)
display "ac_w2024 = " %20.6f f5
* f6 = error_pct_w2024; expected 16.486403041042262
scalar f6 = f4/f5*100
display "error_pct_w2024 = " %20.6f f6
* f7 = ab_w2025; expected 1070687.27019
quietly summarize value if role == "ab_w2025"
assert r(N) == 1
scalar f7 = r(mean)
display "ab_w2025 = " %20.6f f7
* f8 = ac_w2025; expected 7944425.34733
quietly summarize value if role == "ac_w2025"
assert r(N) == 1
scalar f8 = r(mean)
display "ac_w2025 = " %20.6f f8
* f9 = error_pct_w2025; expected 13.477214818940197
scalar f9 = f7/f8*100
display "error_pct_w2025 = " %20.6f f9
* f10 = ab_s2024; expected 1144871.03181
quietly summarize value if role == "ab_s2024"
assert r(N) == 1
scalar f10 = r(mean)
display "ab_s2024 = " %20.6f f10
* f11 = ac_s2024; expected 14586580.359269999
quietly summarize value if role == "ac_s2024"
assert r(N) == 1
scalar f11 = r(mean)
display "ac_s2024 = " %20.6f f11
* f12 = error_pct_s2024; expected 7.848796658377964
scalar f12 = f10/f11*100
display "error_pct_s2024 = " %20.6f f12
* f13 = ab_s2025; expected 1413317.47375
quietly summarize value if role == "ab_s2025"
assert r(N) == 1
scalar f13 = r(mean)
display "ab_s2025 = " %20.6f f13
* f14 = ac_s2025; expected 16541183.11735
quietly summarize value if role == "ac_s2025"
assert r(N) == 1
scalar f14 = r(mean)
display "ac_s2025 = " %20.6f f14
* f15 = error_pct_s2025; expected 8.544234494735598
scalar f15 = f13/f14*100
display "error_pct_s2025 = " %20.6f f15
* f16 = ab_s2026; expected 1801895.61316
quietly summarize value if role == "ab_s2026"
assert r(N) == 1
scalar f16 = r(mean)
display "ab_s2026 = " %20.6f f16
* f17 = ac_s2026; expected 16998551.26964
quietly summarize value if role == "ac_s2026"
assert r(N) == 1
scalar f17 = r(mean)
display "ac_s2026 = " %20.6f f17
* f18 = error_pct_s2026; expected 10.600289310408751
scalar f18 = f16/f17*100
display "error_pct_s2026 = " %20.6f f18
