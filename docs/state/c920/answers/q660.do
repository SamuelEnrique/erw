* Reprint the figures of question q660 of chain 920 from q660.csv (Stata; not run here).
* On Åland, the Finnish islands, how much of the electricity sold goes to homes, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q660.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hh2005; expected 105000.0
quietly summarize value if role == "hh2005"
assert r(N) == 1
scalar f1 = r(mean)
display "hh2005 = " %20.6f f1
* f2 = tot2005; expected 241000.0
quietly summarize value if role == "tot2005"
assert r(N) == 1
scalar f2 = r(mean)
display "tot2005 = " %20.6f f2
* f3 = households_share_pct_2005; expected 43.56846473029046
scalar f3 = f1/f2*100
display "households_share_pct_2005 = " %20.6f f3
* f4 = hh2015; expected 118000.0
quietly summarize value if role == "hh2015"
assert r(N) == 1
scalar f4 = r(mean)
display "hh2015 = " %20.6f f4
* f5 = tot2015; expected 264000.0
quietly summarize value if role == "tot2015"
assert r(N) == 1
scalar f5 = r(mean)
display "tot2015 = " %20.6f f5
* f6 = households_share_pct_2015; expected 44.696969696969695
scalar f6 = f4/f5*100
display "households_share_pct_2015 = " %20.6f f6
* f7 = hh2025; expected 121000.0
quietly summarize value if role == "hh2025"
assert r(N) == 1
scalar f7 = r(mean)
display "hh2025 = " %20.6f f7
* f8 = tot2025; expected 276000.0
quietly summarize value if role == "tot2025"
assert r(N) == 1
scalar f8 = r(mean)
display "tot2025 = " %20.6f f8
* f9 = households_share_pct_2025; expected 43.84057971014493
scalar f9 = f7/f8*100
display "households_share_pct_2025 = " %20.6f f9
* f10 = total_mwh_2025; expected 276000.0
scalar f10 = f8*1
display "total_mwh_2025 = " %20.6f f10
* f11 = households_mwh_2025; expected 121000.0
scalar f11 = f7*1
display "households_mwh_2025 = " %20.6f f11
* f12 = exports_mwh_2018; expected 0.0
quietly summarize value if role == "ex2018"
assert r(N) == 1
scalar f12 = r(mean)
display "exports_mwh_2018 = " %20.6f f12
* f13 = exports_mwh_2019; expected 0.0
quietly summarize value if role == "ex2019"
assert r(N) == 1
scalar f13 = r(mean)
display "exports_mwh_2019 = " %20.6f f13
* f14 = exports_mwh_2020; expected 0.0
quietly summarize value if role == "ex2020"
assert r(N) == 1
scalar f14 = r(mean)
display "exports_mwh_2020 = " %20.6f f14
* f15 = exports_mwh_2021; expected 0.0
quietly summarize value if role == "ex2021"
assert r(N) == 1
scalar f15 = r(mean)
display "exports_mwh_2021 = " %20.6f f15
* f16 = exports_mwh_2022; expected 22000.0
quietly summarize value if role == "ex2022"
assert r(N) == 1
scalar f16 = r(mean)
display "exports_mwh_2022 = " %20.6f f16
* f17 = exports_mwh_2023; expected 38000.0
quietly summarize value if role == "ex2023"
assert r(N) == 1
scalar f17 = r(mean)
display "exports_mwh_2023 = " %20.6f f17
* f18 = exports_mwh_2024; expected 44000.0
quietly summarize value if role == "ex2024"
assert r(N) == 1
scalar f18 = r(mean)
display "exports_mwh_2024 = " %20.6f f18
* f19 = exports_mwh_2025; expected 47000.0
quietly summarize value if role == "ex2025"
assert r(N) == 1
scalar f19 = r(mean)
display "exports_mwh_2025 = " %20.6f f19
