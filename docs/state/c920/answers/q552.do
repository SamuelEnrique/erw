* Reprint the figures of question q552 of chain 920 from q552.csv (Stata; not run here).
* How many of America's wind turbines are more than twenty years old?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q552.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_gen; expected 1573.0
quietly summarize value if role == "all_mw"
scalar f1 = r(N)
display "all_gen = " %20.6f f1
* f2 = all_mw; expected 159732.2
quietly summarize value if role == "all_mw"
scalar f2 = r(sum)
display "all_mw = " %20.6f f2
* f3 = all_turbines; expected 75944.0
quietly summarize value if role == "all_tu"
scalar f3 = r(sum)
display "all_turbines = " %20.6f f3
* f4 = old_gen; expected 185.0
quietly summarize value if role == "old_mw"
scalar f4 = r(N)
display "old_gen = " %20.6f f4
* f5 = old_mw; expected 7241.2
quietly summarize value if role == "old_mw"
scalar f5 = r(sum)
display "old_mw = " %20.6f f5
* f6 = old_turbines; expected 7988.0
quietly summarize value if role == "old_tu"
scalar f6 = r(sum)
display "old_turbines = " %20.6f f6
* f7 = old_share_of_mw_pct; expected 4.533337673931743
scalar f7 = f5/f2*100
display "old_share_of_mw_pct = " %20.6f f7
* f8 = old_share_of_turbines_pct; expected 10.51827662488149
scalar f8 = f6/f3*100
display "old_share_of_turbines_pct = " %20.6f f8
