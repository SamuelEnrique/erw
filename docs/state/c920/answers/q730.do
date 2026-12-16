* Reprint the figures of question q730 of chain 920 from q730.csv (Stata; not run here).
* How far do Texas's settlement points stray from the hub's price in December, against July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q730.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = basis_p10_2025-12; expected -5.0056
quietly summarize value if role == "basis_p10_2025-12"
assert r(N) == 1
scalar f1 = r(mean)
display "basis_p10_2025-12 = " %20.6f f1
* f2 = basis_p10_2026-07; expected -4.9791
quietly summarize value if role == "basis_p10_2026-07"
assert r(N) == 1
scalar f2 = r(mean)
display "basis_p10_2026-07 = " %20.6f f2
* f3 = basis_p50_2025-12; expected -1.0206
quietly summarize value if role == "basis_p50_2025-12"
assert r(N) == 1
scalar f3 = r(mean)
display "basis_p50_2025-12 = " %20.6f f3
* f4 = basis_p50_2026-07; expected 0.1755
quietly summarize value if role == "basis_p50_2026-07"
assert r(N) == 1
scalar f4 = r(mean)
display "basis_p50_2026-07 = " %20.6f f4
* f5 = basis_p90_2025-12; expected 12.6001
quietly summarize value if role == "basis_p90_2025-12"
assert r(N) == 1
scalar f5 = r(mean)
display "basis_p90_2025-12 = " %20.6f f5
* f6 = basis_p90_2026-07; expected 2.2825
quietly summarize value if role == "basis_p90_2026-07"
assert r(N) == 1
scalar f6 = r(mean)
display "basis_p90_2026-07 = " %20.6f f6
* f7 = points_2025-12; expected 806.0
quietly summarize value if role == "points_2025-12"
assert r(N) == 1
scalar f7 = r(mean)
display "points_2025-12 = " %20.6f f7
* f8 = points_2026-07; expected 852.0
quietly summarize value if role == "points_2026-07"
assert r(N) == 1
scalar f8 = r(mean)
display "points_2026-07 = " %20.6f f8
* f9 = days_2025-12; expected 31.0
quietly summarize value if role == "days_2025-12"
assert r(N) == 1
scalar f9 = r(mean)
display "days_2025-12 = " %20.6f f9
* f10 = days_2026-07; expected 31.0
quietly summarize value if role == "days_2026-07"
assert r(N) == 1
scalar f10 = r(mean)
display "days_2026-07 = " %20.6f f10
* f11 = spread_4h_p50_2025-12; expected 41.5098
quietly summarize value if role == "spread_4h_p50_2025-12"
assert r(N) == 1
scalar f11 = r(mean)
display "spread_4h_p50_2025-12 = " %20.6f f11
* f12 = spread_4h_p50_2026-07; expected 37.4245
quietly summarize value if role == "spread_4h_p50_2026-07"
assert r(N) == 1
scalar f12 = r(mean)
display "spread_4h_p50_2026-07 = " %20.6f f12
* f13 = hub_spread_4h_2025-12; expected 38.9648
quietly summarize value if role == "hub_spread_4h_2025-12"
assert r(N) == 1
scalar f13 = r(mean)
display "hub_spread_4h_2025-12 = " %20.6f f13
* f14 = hub_spread_4h_2026-07; expected 35.4354
quietly summarize value if role == "hub_spread_4h_2026-07"
assert r(N) == 1
scalar f14 = r(mean)
display "hub_spread_4h_2026-07 = " %20.6f f14
* f15 = p90_minus_p10_2025-12; expected 17.6057
scalar f15 = f5-f1
display "p90_minus_p10_2025-12 = " %20.6f f15
* f16 = p90_minus_p10_2026-07; expected 7.2616
scalar f16 = f6-f2
display "p90_minus_p10_2026-07 = " %20.6f f16
* f17 = spread_dec_over_jul; expected 2.4244932246336894
scalar f17 = f15/f16
display "spread_dec_over_jul = " %20.6f f17
