* Reprint the figures of question q537 of chain 920 from q537.csv (Stata; not run here).
* By the national lab's estimate, what will power from a new solar farm cost against a new gas plant?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q537.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lcoe_landbasedwind_2025; expected 37.008271306759816
quietly summarize value if role == "lcoe_landbasedwind_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "lcoe_landbasedwind_2025 = " %20.6f f1
* f2 = lcoe_landbasedwind_2030; expected 30.887314198316133
quietly summarize value if role == "lcoe_landbasedwind_2030"
assert r(N) == 1
scalar f2 = r(mean)
display "lcoe_landbasedwind_2030 = " %20.6f f2
* f3 = lcoe_nuclear_2030; expected 91.77405237296284
quietly summarize value if role == "lcoe_nuclear_2030"
assert r(N) == 1
scalar f3 = r(mean)
display "lcoe_nuclear_2030 = " %20.6f f3
* f4 = lcoe_utility_scale_pv_plus_battery_2025; expected 73.9064116224434
quietly summarize value if role == "lcoe_utility_scale_pv_plus_battery_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "lcoe_utility_scale_pv_plus_battery_2025 = " %20.6f f4
* f5 = lcoe_utility_scale_pv_plus_battery_2030; expected 61.604251429181446
quietly summarize value if role == "lcoe_utility_scale_pv_plus_battery_2030"
assert r(N) == 1
scalar f5 = r(mean)
display "lcoe_utility_scale_pv_plus_battery_2030 = " %20.6f f5
* f6 = lcoe_utilitypv_2025; expected 44.56085746092109
quietly summarize value if role == "lcoe_utilitypv_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "lcoe_utilitypv_2025 = " %20.6f f6
* f7 = lcoe_utilitypv_2030; expected 34.93378105929707
quietly summarize value if role == "lcoe_utilitypv_2030"
assert r(N) == 1
scalar f7 = r(mean)
display "lcoe_utilitypv_2030 = " %20.6f f7
