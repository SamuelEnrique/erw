* Reprint the figures of question q33 of chain 920 from q33.csv (Stata; not run here).
* What was the most power batteries gave the grid in one hour this year, in California and in Texas?
* The csv's first 11 lines are its provenance comment; its header is line 12.
import delimited using "q33.csv", clear varnames(12) rowrange(13) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tx_2025; expected 8664.0
quietly summarize value if role == "tx2025"
scalar f1 = r(max)
display "tx_2025 = " %20.6f f1
* f2 = tx_2026; expected 11928.0
quietly summarize value if role == "tx2026"
scalar f2 = r(max)
display "tx_2026 = " %20.6f f2
* f3 = tx_2026_hour; expected 2026-09-03T00:00:00Z
quietly summarize value if role == "tx2026"
levelsof label if role == "tx2026" & value == r(max), local(f3) clean
display "tx_2026_hour = `f3'"
* f4 = tx_pct; expected 37.67313019390581
scalar f4 = (f2/f1-1)*100
display "tx_pct = " %20.6f f4
* f5 = tx_demand_at_peak; expected 83132.0
quietly summarize value if role == "tx_demand_at_peak"
assert r(N) == 1
scalar f5 = r(mean)
display "tx_demand_at_peak = " %20.6f f5
* f6 = tx_share_of_demand; expected 14.348265409228697
scalar f6 = f2/f5*100
display "tx_share_of_demand = " %20.6f f6
* f7 = ca_2026; expected 13441.0
quietly summarize value if role == "ca2026"
scalar f7 = r(max)
display "ca_2026 = " %20.6f f7
* f8 = ca_2026_time; expected 2026-08-19T03:10:00Z
quietly summarize value if role == "ca2026"
levelsof label if role == "ca2026" & value == r(max), local(f8) clean
display "ca_2026_time = `f8'"
