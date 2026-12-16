* Reprint the figures of question q617 of chain 920 from q617.csv (Stata; not run here).
* How fast is Oman's electricity use growing?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q617.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_production_2023; expected 44965600.0
quietly summarize value if role == "total_production_2023"
assert r(N) == 1
scalar f1 = r(mean)
display "total_production_2023 = " %20.6f f1
* f2 = total_production_2025; expected 50973500.0
quietly summarize value if role == "total_production_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "total_production_2025 = " %20.6f f2
* f3 = total_distribution_2023; expected 39296000.0
quietly summarize value if role == "total_distribution_2023"
assert r(N) == 1
scalar f3 = r(mean)
display "total_distribution_2023 = " %20.6f f3
* f4 = total_distribution_2025; expected 45033100.0
quietly summarize value if role == "total_distribution_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "total_distribution_2025 = " %20.6f f4
* f5 = total_connections_2023; expected 1449400.0
quietly summarize value if role == "total_connections_2023"
assert r(N) == 1
scalar f5 = r(mean)
display "total_connections_2023 = " %20.6f f5
* f6 = total_connections_2025; expected 1544000.0
quietly summarize value if role == "total_connections_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "total_connections_2025 = " %20.6f f6
* f7 = production_pct_2025_on_2023; expected 13.361102709626916
scalar f7 = (f2/f1-1)*100
display "production_pct_2025_on_2023 = " %20.6f f7
* f8 = distribution_pct_2025_on_2023; expected 14.599704804560254
scalar f8 = (f4/f3-1)*100
display "distribution_pct_2025_on_2023 = " %20.6f f8
* f9 = connections_pct_2025_on_2023; expected 6.526838691872494
scalar f9 = (f6/f5-1)*100
display "connections_pct_2025_on_2023 = " %20.6f f9
* f10 = production_mwh_2025; expected 50973500.0
quietly summarize value if role == "total_production_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "production_mwh_2025 = " %20.6f f10
* f11 = solar_mwh_2023; expected 2100000.0
quietly summarize value if role == "solar_production_by_source_2023"
assert r(N) == 1
scalar f11 = r(mean)
display "solar_mwh_2023 = " %20.6f f11
* f12 = solar_mwh_2025; expected 4400000.0
quietly summarize value if role == "solar_production_by_source_2025"
assert r(N) == 1
scalar f12 = r(mean)
display "solar_mwh_2025 = " %20.6f f12
* f13 = gas_mwh_2025; expected 44500000.0
quietly summarize value if role == "gas_production_by_source_2025"
assert r(N) == 1
scalar f13 = r(mean)
display "gas_mwh_2025 = " %20.6f f13
* f14 = bysource_mwh_2025; expected 50900000.0
quietly summarize value if role == "total_production_by_source_2025"
assert r(N) == 1
scalar f14 = r(mean)
display "bysource_mwh_2025 = " %20.6f f14
* f15 = gas_share_pct_2025; expected 87.42632612966601
scalar f15 = f13/f14*100
display "gas_share_pct_2025 = " %20.6f f15
