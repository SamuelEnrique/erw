* Reprint the figures of question q611 of chain 920 from q611.csv (Stata; not run here).
* How much of Belgium's electricity came from gas in the newest year held, against ten years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q611.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gas_mwh_2018; expected 23980500.0
quietly summarize value if role == "gas_2018"
assert r(N) == 1
scalar f1 = r(mean)
display "gas_mwh_2018 = " %20.6f f1
* f2 = total_mwh_2018; expected 75039900.0
quietly summarize value if role == "total_2018"
assert r(N) == 1
scalar f2 = r(mean)
display "total_mwh_2018 = " %20.6f f2
* f3 = gas_share_pct_2018; expected 31.95699887659765
scalar f3 = f1/f2*100
display "gas_share_pct_2018 = " %20.6f f3
* f4 = gas_mwh_2025; expected 15550900.0
quietly summarize value if role == "gas_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "gas_mwh_2025 = " %20.6f f4
* f5 = total_mwh_2025; expected 73054100.0
quietly summarize value if role == "total_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "total_mwh_2025 = " %20.6f f5
* f6 = gas_share_pct_2025; expected 21.28682715959816
scalar f6 = f4/f5*100
display "gas_share_pct_2025 = " %20.6f f6
* f7 = nuclear_mwh_2025; expected 23835300.0
quietly summarize value if role == "nuc"
assert r(N) == 1
scalar f7 = r(mean)
display "nuclear_mwh_2025 = " %20.6f f7
* f8 = solar_mwh_2025; expected 10460000.0
quietly summarize value if role == "sol"
assert r(N) == 1
scalar f8 = r(mean)
display "solar_mwh_2025 = " %20.6f f8
