* Reprint the figures of question q550 of chain 920 from q550.csv (Stata; not run here).
* How fast is Malaysia's electricity use growing, with the data centres built there?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q550.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = consumption_local_2025; expected 179379487.24955404
quietly summarize value if role == "consumption_local_2025"
scalar f1 = r(sum)
display "consumption_local_2025 = " %20.6f f1
* f2 = consumption_local_2022; expected 156039429.7221224
quietly summarize value if role == "consumption_local_2022"
scalar f2 = r(sum)
display "consumption_local_2022 = " %20.6f f2
* f3 = consumption_local_2019; expected 149754414.37407115
quietly summarize value if role == "consumption_local_2019"
scalar f3 = r(sum)
display "consumption_local_2019 = " %20.6f f3
* f4 = consumption_local_change_25_19_pct; expected 19.782437131691143
scalar f4 = (f1/f3-1)*100
display "consumption_local_change_25_19_pct = " %20.6f f4
* f5 = consumption_local_change_25_22_pct; expected 14.95779468625078
scalar f5 = (f1/f2-1)*100
display "consumption_local_change_25_22_pct = " %20.6f f5
* f6 = consumption_local_commercial_2025; expected 134970462.50068304
quietly summarize value if role == "consumption_local_commercial_2025"
scalar f6 = r(sum)
display "consumption_local_commercial_2025 = " %20.6f f6
* f7 = consumption_local_commercial_2022; expected 117794463.63180387
quietly summarize value if role == "consumption_local_commercial_2022"
scalar f7 = r(sum)
display "consumption_local_commercial_2022 = " %20.6f f7
* f8 = consumption_local_commercial_2019; expected 116368755.71587114
quietly summarize value if role == "consumption_local_commercial_2019"
scalar f8 = r(sum)
display "consumption_local_commercial_2019 = " %20.6f f8
* f9 = consumption_local_commercial_change_25_19_pct; expected 15.985138511088227
scalar f9 = (f6/f8-1)*100
display "consumption_local_commercial_change_25_19_pct = " %20.6f f9
* f10 = consumption_local_commercial_change_25_22_pct; expected 14.581329494879359
scalar f10 = (f6/f7-1)*100
display "consumption_local_commercial_change_25_22_pct = " %20.6f f10
* f11 = consumption_local_domestic_2025; expected 44409024.748871
quietly summarize value if role == "consumption_local_domestic_2025"
scalar f11 = r(sum)
display "consumption_local_domestic_2025 = " %20.6f f11
* f12 = consumption_local_domestic_2022; expected 38244966.090318546
quietly summarize value if role == "consumption_local_domestic_2022"
scalar f12 = r(sum)
display "consumption_local_domestic_2022 = " %20.6f f12
* f13 = consumption_local_domestic_2019; expected 33385658.658200003
quietly summarize value if role == "consumption_local_domestic_2019"
scalar f13 = r(sum)
display "consumption_local_domestic_2019 = " %20.6f f13
* f14 = consumption_local_domestic_change_25_19_pct; expected 33.01826752476995
scalar f14 = (f11/f13-1)*100
display "consumption_local_domestic_change_25_19_pct = " %20.6f f14
* f15 = consumption_local_domestic_change_25_22_pct; expected 16.117307161406647
scalar f15 = (f11/f12-1)*100
display "consumption_local_domestic_change_25_22_pct = " %20.6f f15
