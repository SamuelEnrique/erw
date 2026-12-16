* Reprint the figures of question q602 of chain 920 from q602.csv (Stata; not run here).
* How much of Britain's power plant capacity can its grid count on at the winter peak?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q602.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = derated_all_mw_2010; expected 90393.3079
quietly summarize value if role == "all_2010"
assert r(N) == 1
scalar f1 = r(mean)
display "derated_all_mw_2010 = " %20.6f f1
* f2 = derated_all_mw_2015; expected 79539.6466
quietly summarize value if role == "all_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "derated_all_mw_2015 = " %20.6f f2
* f3 = derated_all_mw_2025; expected 74509.6045
quietly summarize value if role == "all_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "derated_all_mw_2025 = " %20.6f f3
* f4 = derated_all_max_year; expected 2010
quietly summarize value if role == "all_y"
levelsof label if role == "all_y" & value == r(max), local(f4) clean
display "derated_all_max_year = `f4'"
* f5 = derated_all_max_mw; expected 90393.3079
quietly summarize value if role == "all_y"
scalar f5 = r(max)
display "derated_all_max_mw = " %20.6f f5
* f6 = derated_renewables_mw_2025; expected 27729.8133
quietly summarize value if role == "ren"
assert r(N) == 1
scalar f6 = r(mean)
display "derated_renewables_mw_2025 = " %20.6f f6
* f7 = derated_fossil_mw_2025; expected 38152.7912
quietly summarize value if role == "fos"
assert r(N) == 1
scalar f7 = r(mean)
display "derated_fossil_mw_2025 = " %20.6f f7
* f8 = derated_mpp_mw_2025; expected 61931.2117
quietly summarize value if role == "mpp"
assert r(N) == 1
scalar f8 = r(mean)
display "derated_mpp_mw_2025 = " %20.6f f8
* f9 = uk_max_load_mw_2025; expected 51538.393
quietly summarize value if role == "maxload"
assert r(N) == 1
scalar f9 = r(mean)
display "uk_max_load_mw_2025 = " %20.6f f9
* f10 = derated_all_over_max_load_2025; expected 1.4457106666092598
scalar f10 = f3/f9
display "derated_all_over_max_load_2025 = " %20.6f f10
* f11 = max_demand_share_pct_2025; expected 83.2188
quietly summarize value if role == "share_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "max_demand_share_pct_2025 = " %20.6f f11
* f12 = max_demand_share_max_year; expected 2002
quietly summarize value if role == "share_y"
levelsof label if role == "share_y" & value == r(max), local(f12) clean
display "max_demand_share_max_year = `f12'"
* f13 = max_demand_share_years; expected 30.0
quietly summarize value if role == "share_y"
scalar f13 = r(N)
display "max_demand_share_years = " %20.6f f13
