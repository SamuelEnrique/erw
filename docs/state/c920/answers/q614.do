* Reprint the figures of question q614 of chain 920 from q614.csv (Stata; not run here).
* How much of the Åland Islands' electricity comes from their own wind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q614.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_mwh_2005; expected 18700.0
quietly summarize value if role == "w_2005"
assert r(N) == 1
scalar f1 = r(mean)
display "wind_mwh_2005 = " %20.6f f1
* f2 = supply_mwh_2005; expected 266600.0
quietly summarize value if role == "t_2005"
assert r(N) == 1
scalar f2 = r(mean)
display "supply_mwh_2005 = " %20.6f f2
* f3 = wind_share_pct_2005; expected 7.014253563390847
scalar f3 = f1/f2*100
display "wind_share_pct_2005 = " %20.6f f3
* f4 = wind_mwh_2015; expected 64600.0
quietly summarize value if role == "w_2015"
assert r(N) == 1
scalar f4 = r(mean)
display "wind_mwh_2015 = " %20.6f f4
* f5 = supply_mwh_2015; expected 287500.0
quietly summarize value if role == "t_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "supply_mwh_2015 = " %20.6f f5
* f6 = wind_share_pct_2015; expected 22.469565217391306
scalar f6 = f4/f5*100
display "wind_share_pct_2015 = " %20.6f f6
* f7 = wind_mwh_2025; expected 202400.0
quietly summarize value if role == "w_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "wind_mwh_2025 = " %20.6f f7
* f8 = supply_mwh_2025; expected 350600.0
quietly summarize value if role == "t_2025"
assert r(N) == 1
scalar f8 = r(mean)
display "supply_mwh_2025 = " %20.6f f8
* f9 = wind_share_pct_2025; expected 57.72960638904735
scalar f9 = f7/f8*100
display "wind_share_pct_2025 = " %20.6f f9
* f10 = import_sweden_mwh_2025; expected 127400.0
quietly summarize value if role == "se"
assert r(N) == 1
scalar f10 = r(mean)
display "import_sweden_mwh_2025 = " %20.6f f10
