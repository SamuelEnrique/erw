* Reprint the figures of question q652 of chain 920 from q652.csv (Stata; not run here).
* On winter Wednesdays, how much of Switzerland's electricity comes from its nuclear plants, against summer Wednesdays?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q652.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nu_winter_2025_26; expected 610202.0
quietly summarize value if role == "nu_winter_2025_26"
assert r(N) == 1
scalar f1 = r(mean)
display "nu_winter_2025_26 = " %20.6f f1
* f2 = ge_winter_2025_26; expected 2252355.0
quietly summarize value if role == "ge_winter_2025_26"
assert r(N) == 1
scalar f2 = r(mean)
display "ge_winter_2025_26 = " %20.6f f2
* f3 = nuclear_share_pct_winter_2025_26; expected 27.091732875146235
scalar f3 = f1/f2*100
display "nuclear_share_pct_winter_2025_26 = " %20.6f f3
* f4 = nu_summer_2025; expected 523751.0
quietly summarize value if role == "nu_summer_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "nu_summer_2025 = " %20.6f f4
* f5 = ge_summer_2025; expected 2836655.0
quietly summarize value if role == "ge_summer_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "ge_summer_2025 = " %20.6f f5
* f6 = nuclear_share_pct_summer_2025; expected 18.463683458157583
scalar f6 = f4/f5*100
display "nuclear_share_pct_summer_2025 = " %20.6f f6
* f7 = nu_winter_2024_25; expected 921360.0
quietly summarize value if role == "nu_winter_2024_25"
assert r(N) == 1
scalar f7 = r(mean)
display "nu_winter_2024_25 = " %20.6f f7
* f8 = ge_winter_2024_25; expected 2577693.0
quietly summarize value if role == "ge_winter_2024_25"
assert r(N) == 1
scalar f8 = r(mean)
display "ge_winter_2024_25 = " %20.6f f8
* f9 = nuclear_share_pct_winter_2024_25; expected 35.74358932580412
scalar f9 = f7/f8*100
display "nuclear_share_pct_winter_2024_25 = " %20.6f f9
* f10 = nu_summer_2024; expected 767465.0
quietly summarize value if role == "nu_summer_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "nu_summer_2024 = " %20.6f f10
* f11 = ge_summer_2024; expected 3547750.0
quietly summarize value if role == "ge_summer_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "ge_summer_2024 = " %20.6f f11
* f12 = nuclear_share_pct_summer_2024; expected 21.632443097738
scalar f12 = f10/f11*100
display "nuclear_share_pct_summer_2024 = " %20.6f f12
