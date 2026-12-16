* Reprint the figures of question q564 of chain 920 from q564.csv (Stata; not run here).
* How much power could America get from the dams it already has that make none?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q564.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dams; expected 597.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "dams = " %20.6f f1
* f2 = total_mw; expected 10801.259791
quietly summarize value if role == "all"
scalar f2 = r(sum)
display "total_mw = " %20.6f f2
* f3 = mwh_year; expected 40380065.62756
quietly summarize value if role == "mwh"
scalar f3 = r(sum)
display "mwh_year = " %20.6f f3
* f4 = top_mw; expected 496.049783
quietly summarize value if role == "all"
scalar f4 = r(max)
display "top_mw = " %20.6f f4
* f5 = top_name; expected OHIO RIVER LOCKS & DAM 53
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f5) clean
display "top_name = `f5'"
* f6 = top10_mw; expected 3063.470846
quietly summarize value if role == "top10"
scalar f6 = r(sum)
display "top10_mw = " %20.6f f6
* f7 = top10_share_pct; expected 28.36216242620694
scalar f7 = f6/f2*100
display "top10_share_pct = " %20.6f f7
* f8 = dams_over_100mw; expected 23.0
quietly summarize value if role == "over100"
scalar f8 = r(N)
display "dams_over_100mw = " %20.6f f8
* f9 = border_dams; expected 36.0
quietly summarize value if role == "border"
scalar f9 = r(N)
display "border_dams = " %20.6f f9
* f10 = border_mw; expected 3504.26269
quietly summarize value if role == "border"
scalar f10 = r(sum)
display "border_mw = " %20.6f f10
