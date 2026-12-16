* Reprint the figures of question q686 of chain 920 from q686.csv (Stata; not run here).
* How much energy did Texas's batteries sell a day ahead in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q686.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sold_mwh_2025-12; expected 126494.5
quietly summarize value if role == "s2025-12"
assert r(N) == 1
scalar f1 = r(mean)
display "sold_mwh_2025-12 = " %20.6f f1
* f2 = sold_mwh_2026-01; expected 181770.8
quietly summarize value if role == "s2026-01"
assert r(N) == 1
scalar f2 = r(mean)
display "sold_mwh_2026-01 = " %20.6f f2
* f3 = sold_mwh_2026-02; expected 191723.9
quietly summarize value if role == "s2026-02"
assert r(N) == 1
scalar f3 = r(mean)
display "sold_mwh_2026-02 = " %20.6f f3
* f4 = sold_mwh_2026-03; expected 262066.0
quietly summarize value if role == "s2026-03"
assert r(N) == 1
scalar f4 = r(mean)
display "sold_mwh_2026-03 = " %20.6f f4
* f5 = sold_mwh_2026-04; expected 234785.7
quietly summarize value if role == "s2026-04"
assert r(N) == 1
scalar f5 = r(mean)
display "sold_mwh_2026-04 = " %20.6f f5
* f6 = sold_mwh_2026-05; expected 233871.1
quietly summarize value if role == "s2026-05"
assert r(N) == 1
scalar f6 = r(mean)
display "sold_mwh_2026-05 = " %20.6f f6
* f7 = sold_mwh_2026-06; expected 228516.7
quietly summarize value if role == "s2026-06"
assert r(N) == 1
scalar f7 = r(mean)
display "sold_mwh_2026-06 = " %20.6f f7
* f8 = sold_mwh_2026-07; expected 280537.3
quietly summarize value if role == "s2026-07"
assert r(N) == 1
scalar f8 = r(mean)
display "sold_mwh_2026-07 = " %20.6f f8
* f9 = sold_mwh_2026-08; expected 339951.7
quietly summarize value if role == "s2026-08"
assert r(N) == 1
scalar f9 = r(mean)
display "sold_mwh_2026-08 = " %20.6f f9
* f10 = sold_mwh_2026-09; expected 19782.4
quietly summarize value if role == "s2026-09"
assert r(N) == 1
scalar f10 = r(mean)
display "sold_mwh_2026-09 = " %20.6f f10
* f11 = bought_mwh_2025-12; expected 107656.7
quietly summarize value if role == "b2025-12"
assert r(N) == 1
scalar f11 = r(mean)
display "bought_mwh_2025-12 = " %20.6f f11
* f12 = bought_mwh_2026-01; expected 137881.8
quietly summarize value if role == "b2026-01"
assert r(N) == 1
scalar f12 = r(mean)
display "bought_mwh_2026-01 = " %20.6f f12
* f13 = bought_mwh_2026-02; expected 118648.2
quietly summarize value if role == "b2026-02"
assert r(N) == 1
scalar f13 = r(mean)
display "bought_mwh_2026-02 = " %20.6f f13
* f14 = bought_mwh_2026-03; expected 133581.3
quietly summarize value if role == "b2026-03"
assert r(N) == 1
scalar f14 = r(mean)
display "bought_mwh_2026-03 = " %20.6f f14
* f15 = bought_mwh_2026-04; expected 144036.9
quietly summarize value if role == "b2026-04"
assert r(N) == 1
scalar f15 = r(mean)
display "bought_mwh_2026-04 = " %20.6f f15
* f16 = bought_mwh_2026-05; expected 196592.9
quietly summarize value if role == "b2026-05"
assert r(N) == 1
scalar f16 = r(mean)
display "bought_mwh_2026-05 = " %20.6f f16
* f17 = bought_mwh_2026-06; expected 178252.2
quietly summarize value if role == "b2026-06"
assert r(N) == 1
scalar f17 = r(mean)
display "bought_mwh_2026-06 = " %20.6f f17
* f18 = bought_mwh_2026-07; expected 242249.5
quietly summarize value if role == "b2026-07"
assert r(N) == 1
scalar f18 = r(mean)
display "bought_mwh_2026-07 = " %20.6f f18
* f19 = bought_mwh_2026-08; expected 237543.9
quietly summarize value if role == "b2026-08"
assert r(N) == 1
scalar f19 = r(mean)
display "bought_mwh_2026-08 = " %20.6f f19
* f20 = bought_mwh_2026-09; expected 15083.2
quietly summarize value if role == "b2026-09"
assert r(N) == 1
scalar f20 = r(mean)
display "bought_mwh_2026-09 = " %20.6f f20
* f21 = top_sold_month; expected 2026-08
quietly summarize value if role == "sw"
levelsof label if role == "sw" & value == r(max), local(f21) clean
display "top_sold_month = `f21'"
* f22 = sold_mwh_jan_aug_2026; expected 1953223.2
quietly summarize value if role == "sw"
scalar f22 = r(sum)
display "sold_mwh_jan_aug_2026 = " %20.6f f22
