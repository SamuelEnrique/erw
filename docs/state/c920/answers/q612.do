* Reprint the figures of question q612 of chain 920 from q612.csv (Stata; not run here).
* How much of the electricity Denmark uses does it bring in from abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q612.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imports_mwh_2015; expected 15645000.0
quietly summarize value if role == "imp_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "imports_mwh_2015 = " %20.6f f1
* f2 = supply_mwh_2015; expected 44473000.0
quietly summarize value if role == "sup_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "supply_mwh_2015 = " %20.6f f2
* f3 = production_mwh_2015; expected 28828000.0
quietly summarize value if role == "prod_2015"
assert r(N) == 1
scalar f3 = r(mean)
display "production_mwh_2015 = " %20.6f f3
* f4 = imports_share_supply_pct_2015; expected 35.178647718840644
scalar f4 = f1/f2*100
display "imports_share_supply_pct_2015 = " %20.6f f4
* f5 = imports_mwh_2025; expected 26249000.0
quietly summarize value if role == "imp_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "imports_mwh_2025 = " %20.6f f5
* f6 = supply_mwh_2025; expected 59287000.0
quietly summarize value if role == "sup_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "supply_mwh_2025 = " %20.6f f6
* f7 = production_mwh_2025; expected 33038000.0
quietly summarize value if role == "prod_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "production_mwh_2025 = " %20.6f f7
* f8 = imports_share_supply_pct_2025; expected 44.27446151770202
scalar f8 = f5/f6*100
display "imports_share_supply_pct_2025 = " %20.6f f8
