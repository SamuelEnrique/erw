* Reprint the figures of question q503 of chain 920 from q503.csv (Stata; not run here).
* How much natural gas do America's cars, buses and trucks run on?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q503.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = vehicle_mmcf_2024; expected 63626.0
quietly summarize value if role == "vehicle_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "vehicle_mmcf_2024 = " %20.6f f1
* f2 = delivered_mmcf_2024; expected 29826721.0
quietly summarize value if role == "delivered_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "delivered_mmcf_2024 = " %20.6f f2
* f3 = vehicle_share_pct_2024; expected 0.21331878888061478
scalar f3 = f1/f2*100
display "vehicle_share_pct_2024 = " %20.6f f3
* f4 = vehicle_mmcf_2014; expected 35282.0
quietly summarize value if role == "vehicle_2014"
assert r(N) == 1
scalar f4 = r(mean)
display "vehicle_mmcf_2014 = " %20.6f f4
* f5 = delivered_mmcf_2014; expected 24381082.0
quietly summarize value if role == "delivered_2014"
assert r(N) == 1
scalar f5 = r(mean)
display "delivered_mmcf_2014 = " %20.6f f5
* f6 = vehicle_share_pct_2014; expected 0.14471055878488084
scalar f6 = f4/f5*100
display "vehicle_share_pct_2014 = " %20.6f f6
* f7 = vehicle_change; expected 80.3355818831132
scalar f7 = (f1/f4-1)*100
display "vehicle_change = " %20.6f f7
