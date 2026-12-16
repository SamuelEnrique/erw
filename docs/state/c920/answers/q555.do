* Reprint the figures of question q555 of chain 920 from q555.csv (Stata; not run here).
* Which state processes the most natural gas, and how has it changed?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q555.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_state_2024; expected TX
quietly summarize value if role == "p2024"
levelsof label if role == "p2024" & value == r(max), local(f1) clean
display "top_state_2024 = `f1'"
* f2 = top_mmcf_2024; expected 11125620.0
quietly summarize value if role == "p2024"
scalar f2 = r(max)
display "top_mmcf_2024 = " %20.6f f2
* f3 = states_sum_mmcf_2024; expected 26545637.0
quietly summarize value if role == "p2024"
scalar f3 = r(sum)
display "states_sum_mmcf_2024 = " %20.6f f3
* f4 = _tx2024; expected 11125620.0
quietly summarize value if role == "tx2024"
assert r(N) == 1
scalar f4 = r(mean)
display "_tx2024 = " %20.6f f4
* f5 = tx_share_pct_2024; expected 41.91129412339964
scalar f5 = f4/f3*100
display "tx_share_pct_2024 = " %20.6f f5
* f6 = top_state_2014; expected TX
quietly summarize value if role == "p2014"
levelsof label if role == "p2014" & value == r(max), local(f6) clean
display "top_state_2014 = `f6'"
* f7 = top_mmcf_2014; expected 6834017.0
quietly summarize value if role == "p2014"
scalar f7 = r(max)
display "top_mmcf_2014 = " %20.6f f7
* f8 = states_sum_mmcf_2014; expected 18753838.0
quietly summarize value if role == "p2014"
scalar f8 = r(sum)
display "states_sum_mmcf_2014 = " %20.6f f8
* f9 = _tx2014; expected 6834017.0
quietly summarize value if role == "tx2014"
assert r(N) == 1
scalar f9 = r(mean)
display "_tx2014 = " %20.6f f9
* f10 = tx_share_pct_2014; expected 36.44063151233364
scalar f10 = f9/f8*100
display "tx_share_pct_2014 = " %20.6f f10
