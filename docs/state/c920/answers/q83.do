* Reprint the figures of question q83 of chain 920 from q83.csv (Stata; not run here).
* On a winter day in Texas, how much of the power does the sun give at its best hour, against a summer day?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q83.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = w_sol_mw; expected 19343.65168539326
quietly summarize value if role == "w_sol"
scalar f1 = r(mean)
display "w_sol_mw = " %20.6f f1
* f2 = w_dem_mw; expected 52158.10112359551
quietly summarize value if role == "w_dem"
scalar f2 = r(mean)
display "w_dem_mw = " %20.6f f2
* f3 = w_share_pct; expected 37.086571920162356
scalar f3 = f1/f2*100
display "w_share_pct = " %20.6f f3
* f4 = w_days; expected 89.0
quietly summarize value if role == "w_sol"
scalar f4 = r(N)
display "w_days = " %20.6f f4
* f5 = s_sol_mw; expected 29800.07608695652
quietly summarize value if role == "s_sol"
scalar f5 = r(mean)
display "s_sol_mw = " %20.6f f5
* f6 = s_dem_mw; expected 78867.0
quietly summarize value if role == "s_dem"
scalar f6 = r(mean)
display "s_dem_mw = " %20.6f f6
* f7 = s_share_pct; expected 37.78522840599556
scalar f7 = f5/f6*100
display "s_share_pct = " %20.6f f7
* f8 = s_days; expected 92.0
quietly summarize value if role == "s_sol"
scalar f8 = r(N)
display "s_days = " %20.6f f8
* f9 = w_over_s; expected 0.6491141710158239
scalar f9 = f1/f5
display "w_over_s = " %20.6f f9
