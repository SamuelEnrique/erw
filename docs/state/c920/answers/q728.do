* Reprint the figures of question q728 of chain 920 from q728.csv (Stata; not run here).
* How much of the nuclear fleet's capacity was out in long outages in 2025, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q728.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = outage_share_2020; expected 0.0906
quietly summarize value if role == "outage_share_2020"
assert r(N) == 1
scalar f1 = r(mean)
display "outage_share_2020 = " %20.6f f1
* f2 = outage_share_2025; expected 0.0882
quietly summarize value if role == "outage_share_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "outage_share_2025 = " %20.6f f2
* f3 = capacity_mw_2020; expected 99341.6
quietly summarize value if role == "capacity_mw_2020"
assert r(N) == 1
scalar f3 = r(mean)
display "capacity_mw_2020 = " %20.6f f3
* f4 = capacity_mw_2025; expected 99219.8
quietly summarize value if role == "capacity_mw_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "capacity_mw_2025 = " %20.6f f4
* f5 = reactors_2020; expected 95.0
quietly summarize value if role == "reactors_2020"
assert r(N) == 1
scalar f5 = r(mean)
display "reactors_2020 = " %20.6f f5
* f6 = reactors_2025; expected 94.0
quietly summarize value if role == "reactors_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "reactors_2025 = " %20.6f f6
