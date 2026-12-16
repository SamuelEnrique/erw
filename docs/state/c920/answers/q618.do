* Reprint the figures of question q618 of chain 920 from q618.csv (Stata; not run here).
* How much of Mauritius's electricity comes from sugar cane?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q618.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = generation_bagasse_2022; expected 282951.597
quietly summarize value if role == "generation_bagasse_2022"
assert r(N) == 1
scalar f1 = r(mean)
display "generation_bagasse_2022 = " %20.6f f1
* f2 = generation_bagasse_2025; expected 295021.703
quietly summarize value if role == "generation_bagasse_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "generation_bagasse_2025 = " %20.6f f2
* f3 = generation_total_2022; expected 3119225.643
quietly summarize value if role == "generation_total_2022"
assert r(N) == 1
scalar f3 = r(mean)
display "generation_total_2022 = " %20.6f f3
* f4 = generation_total_2025; expected 3551556.36
quietly summarize value if role == "generation_total_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "generation_total_2025 = " %20.6f f4
* f5 = generation_coal_2025; expected 1116796.864
quietly summarize value if role == "generation_coal_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "generation_coal_2025 = " %20.6f f5
* f6 = generation_fuel_oil_diesel_2025; expected 1760523.173
quietly summarize value if role == "generation_fuel_oil_diesel_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "generation_fuel_oil_diesel_2025 = " %20.6f f6
* f7 = bagasse_share_pct_2022; expected 9.07121283883341
scalar f7 = f1/f3*100
display "bagasse_share_pct_2022 = " %20.6f f7
* f8 = bagasse_share_pct_2025; expected 8.306828699742216
scalar f8 = f2/f4*100
display "bagasse_share_pct_2025 = " %20.6f f8
* f9 = bagasse_mwh_2025; expected 295021.703
quietly summarize value if role == "generation_bagasse_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "bagasse_mwh_2025 = " %20.6f f9
* f10 = renewable_share_pct_2025; expected 17.8
quietly summarize value if role == "renewable_share_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "renewable_share_pct_2025 = " %20.6f f10
* f11 = coal_share_pct_2025; expected 31.445280626209748
scalar f11 = f5/f4*100
display "coal_share_pct_2025 = " %20.6f f11
* f12 = oil_share_pct_2025; expected 49.57046980383552
scalar f12 = f6/f4*100
display "oil_share_pct_2025 = " %20.6f f12
