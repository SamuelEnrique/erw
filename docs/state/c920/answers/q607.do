* Reprint the figures of question q607 of chain 920 from q607.csv (Stata; not run here).
* Which state's power plant capacity grew the most since 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q607.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = most_mw_state; expected TX
quietly summarize value if role == "gro"
levelsof label if role == "gro" & value == r(max), local(f1) clean
display "most_mw_state = `f1'"
* f2 = most_mw; expected 51172.5
quietly summarize value if role == "gro"
scalar f2 = r(max)
display "most_mw = " %20.6f f2
* f3 = most_pct_state; expected DC
quietly summarize value if role == "pct"
levelsof label if role == "pct" & value == r(max), local(f3) clean
display "most_pct_state = `f3'"
* f4 = most_pct; expected 194.28571428571425
quietly summarize value if role == "pct"
scalar f4 = r(max)
display "most_pct = " %20.6f f4
* f5 = most_pct_state_ex_dc; expected SD
quietly summarize value if role == "pct_s"
levelsof label if role == "pct_s" & value == r(max), local(f5) clean
display "most_pct_state_ex_dc = `f5'"
* f6 = most_pct_ex_dc; expected 75.12905649402582
quietly summarize value if role == "pct_s"
scalar f6 = r(max)
display "most_pct_ex_dc = " %20.6f f6
* f7 = areas; expected 51.0
quietly summarize value if role == "gro"
scalar f7 = r(N)
display "areas = " %20.6f f7
* f8 = tx_mw_2015; expected 117144.0
quietly summarize value if role == "TX_2015"
assert r(N) == 1
scalar f8 = r(mean)
display "tx_mw_2015 = " %20.6f f8
* f9 = tx_mw_2024; expected 168316.5
quietly summarize value if role == "TX_2024"
assert r(N) == 1
scalar f9 = r(mean)
display "tx_mw_2024 = " %20.6f f9
* f10 = us_mw_2015; expected 1064054.5
quietly summarize value if role == "US_2015"
assert r(N) == 1
scalar f10 = r(mean)
display "us_mw_2015 = " %20.6f f10
* f11 = us_mw_2024; expected 1230416.3
quietly summarize value if role == "US_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "us_mw_2024 = " %20.6f f11
* f12 = dc_mw_2015; expected 21.0
quietly summarize value if role == "DC_2015"
assert r(N) == 1
scalar f12 = r(mean)
display "dc_mw_2015 = " %20.6f f12
* f13 = dc_mw_2024; expected 61.8
quietly summarize value if role == "DC_2024"
assert r(N) == 1
scalar f13 = r(mean)
display "dc_mw_2024 = " %20.6f f13
* f14 = most_mw_pct; expected 43.68341528375333
scalar f14 = (f9/f8-1)*100
display "most_mw_pct = " %20.6f f14
* f15 = tx_gain; expected 51172.5
scalar f15 = f9-f8
display "tx_gain = " %20.6f f15
* f16 = us_gain; expected 166361.80000000005
scalar f16 = f11-f10
display "us_gain = " %20.6f f16
* f17 = tx_share_of_us_growth_pct; expected 30.759765763534645
scalar f17 = f15/f16*100
display "tx_share_of_us_growth_pct = " %20.6f f17
