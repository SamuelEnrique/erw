* Reprint the figures of question q528 of chain 920 from q528.csv (Stata; not run here).
* How does Singapore make its electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q528.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = consumption; expected 57639700.0
quietly summarize value if role == "cons"
assert r(N) == 1
scalar f1 = r(mean)
display "consumption = " %20.6f f1
* f2 = households; expected 8422300.0
quietly summarize value if role == "households"
assert r(N) == 1
scalar f2 = r(mean)
display "households = " %20.6f f2
* f3 = share_pct_households; expected 14.61197750855747
scalar f3 = f2/f1*100
display "share_pct_households = " %20.6f f3
* f4 = commerce_and_service_related; expected 23195000.0
quietly summarize value if role == "commerce_and_service_related"
assert r(N) == 1
scalar f4 = r(mean)
display "commerce_and_service_related = " %20.6f f4
* f5 = share_pct_commerce_and_service_related; expected 40.24136142276938
scalar f5 = f4/f1*100
display "share_pct_commerce_and_service_related = " %20.6f f5
* f6 = industrial_related; expected 22704000.0
quietly summarize value if role == "industrial_related"
assert r(N) == 1
scalar f6 = r(mean)
display "industrial_related = " %20.6f f6
* f7 = share_pct_industrial_related; expected 39.389517988469755
scalar f7 = f6/f1*100
display "share_pct_industrial_related = " %20.6f f7
* f8 = transport_related; expected 3199800.0
quietly summarize value if role == "transport_related"
assert r(N) == 1
scalar f8 = r(mean)
display "transport_related = " %20.6f f8
* f9 = share_pct_transport_related; expected 5.551382120309439
scalar f9 = f8/f1*100
display "share_pct_transport_related = " %20.6f f9
* f10 = others; expected 118600.0
quietly summarize value if role == "others"
assert r(N) == 1
scalar f10 = r(mean)
display "others = " %20.6f f10
* f11 = share_pct_others; expected 0.20576095989396198
scalar f11 = f10/f1*100
display "share_pct_others = " %20.6f f11
* f12 = generation_2025; expected 60410400.0
quietly summarize value if role == "gen25"
scalar f12 = r(sum)
display "generation_2025 = " %20.6f f12
