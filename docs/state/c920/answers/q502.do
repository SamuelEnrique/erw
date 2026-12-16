* Reprint the figures of question q502 of chain 920 from q502.csv (Stata; not run here).
* Which state stores the most natural gas for the winter, and how full was it going into December?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q502.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_working_gas; expected 3901202.0
quietly summarize value if role == "us_wg"
assert r(N) == 1
scalar f1 = r(mean)
display "us_working_gas = " %20.6f f1
* f2 = us_working_capacity; expected 4819020.0
quietly summarize value if role == "us_wc"
assert r(N) == 1
scalar f2 = r(mean)
display "us_working_capacity = " %20.6f f2
* f3 = us_full_pct; expected 80.95426040979287
scalar f3 = f1/f2*100
display "us_full_pct = " %20.6f f3
* f4 = top_working_gas; expected 601745.0
quietly summarize value if role == "top_wg"
assert r(N) == 1
scalar f4 = r(mean)
display "top_working_gas = " %20.6f f4
* f5 = top_capacity; expected 688390.0
quietly summarize value if role == "top_wc"
assert r(N) == 1
scalar f5 = r(mean)
display "top_capacity = " %20.6f f5
* f6 = top_full_pct; expected 87.41338485451561
scalar f6 = f4/f5*100
display "top_full_pct = " %20.6f f6
* f7 = top_share_pct; expected 15.424605031987577
scalar f7 = f4/f1*100
display "top_share_pct = " %20.6f f7
* f8 = states_held; expected 31.0
quietly summarize value if role == "st_wg"
scalar f8 = r(N)
display "states_held = " %20.6f f8
* f9 = sum_states_working_gas; expected 3901204.0
quietly summarize value if role == "st_wg"
scalar f9 = r(sum)
display "sum_states_working_gas = " %20.6f f9
* f10 = top_state; expected SMI
quietly summarize value if role == "st_wg"
levelsof label if role == "st_wg" & value == r(max), local(f10) clean
display "top_state = `f10'"
