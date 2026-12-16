* Reprint the figures of question q543 of chain 920 from q543.csv (Stata; not run here).
* What did power plants pay for natural gas last December, against the December before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q543.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ng_usd_mmbtu_2025-12; expected 5.0808
quietly summarize value if role == "ng_2025-12"
assert r(N) == 1
scalar f1 = r(mean)
display "ng_usd_mmbtu_2025-12 = " %20.6f f1
* f2 = ng_usd_mmbtu_2024-12; expected 3.894
quietly summarize value if role == "ng_2024-12"
assert r(N) == 1
scalar f2 = r(mean)
display "ng_usd_mmbtu_2024-12 = " %20.6f f2
* f3 = ow_usd_mmbtu_2025-12; expected 2.3637
quietly summarize value if role == "ow_2025-12"
assert r(N) == 1
scalar f3 = r(mean)
display "ow_usd_mmbtu_2025-12 = " %20.6f f3
* f4 = ow_usd_mmbtu_2024-12; expected 2.3925
quietly summarize value if role == "ow_2024-12"
assert r(N) == 1
scalar f4 = r(mean)
display "ow_usd_mmbtu_2024-12 = " %20.6f f4
* f5 = ng_change_pct; expected 30.477657935285052
scalar f5 = (f1/f2-1)*100
display "ng_change_pct = " %20.6f f5
