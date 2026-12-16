* Reprint the figures of question q624 of chain 920 from q624.csv (Stata; not run here).
* Which state's industry uses the most energy, and how much of it is natural gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q624.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_state; expected US-TX
quietly summarize value if role == "st24"
levelsof label if role == "st24" & value == r(max), local(f1) clean
display "top_state = `f1'"
* f2 = top_tbtu_2024; expected 8113.456
quietly summarize value if role == "t24"
assert r(N) == 1
scalar f2 = r(mean)
display "top_tbtu_2024 = " %20.6f f2
* f3 = us_tbtu_2024; expected 31356.63
quietly summarize value if role == "us24"
assert r(N) == 1
scalar f3 = r(mean)
display "us_tbtu_2024 = " %20.6f f3
* f4 = top_share_of_us_pct; expected 25.8747703436243
scalar f4 = f2/f3*100
display "top_share_of_us_pct = " %20.6f f4
* f5 = top_tbtu_2014; expected 6254.663
quietly summarize value if role == "t14"
assert r(N) == 1
scalar f5 = r(mean)
display "top_tbtu_2014 = " %20.6f f5
* f6 = second_tbtu_2024; expected 2997.206
quietly summarize value if role == "s24"
assert r(N) == 1
scalar f6 = r(mean)
display "second_tbtu_2024 = " %20.6f f6
* f7 = second_state; expected US-LA
quietly summarize value if role == "s24"
levelsof label if role == "s24" & value == r(max), local(f7) clean
display "second_state = `f7'"
* f8 = tng; expected 4062000000.0
quietly summarize value if role == "tng"
assert r(N) == 1
scalar f8 = r(mean)
display "tng = " %20.6f f8
* f9 = tall; expected 51475400000.0
quietly summarize value if role == "tall"
assert r(N) == 1
scalar f9 = r(mean)
display "tall = " %20.6f f9
* f10 = top_gas_spend_share_pct_2024; expected 7.891148004677963
scalar f10 = f8/f9*100
display "top_gas_spend_share_pct_2024 = " %20.6f f10
* f11 = ung; expected 39680300000.0
quietly summarize value if role == "ung"
assert r(N) == 1
scalar f11 = r(mean)
display "ung = " %20.6f f11
* f12 = uall; expected 230504400000.0
quietly summarize value if role == "uall"
assert r(N) == 1
scalar f12 = r(mean)
display "uall = " %20.6f f12
* f13 = us_gas_spend_share_pct_2024; expected 17.214552086641298
scalar f13 = f11/f12*100
display "us_gas_spend_share_pct_2024 = " %20.6f f13
