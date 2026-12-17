* Reprint the figures of question q506 of chain 920 from q506.csv (Stata; not run here).
* Does Sweden make more electricity than it uses, and how much does it sell abroad?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q506.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exports_mwh_2024; expected 42156540.0
quietly summarize value if role == "exports_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "exports_mwh_2024 = " %20.6f f1
* f2 = imports_mwh_2024; expected 8718170.0
quietly summarize value if role == "imports_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "imports_mwh_2024 = " %20.6f f2
* f3 = net_exports_mwh_2024; expected 33438370.0
scalar f3 = f1-f2
display "net_exports_mwh_2024 = " %20.6f f3
* f4 = supply_2024; expected 175416000.0
quietly summarize value if role == "scb_sum_of_supply_2024"
scalar f4 = r(sum)
display "supply_2024 = " %20.6f f4
* f5 = scb_import_2024; expected 5704000.0
quietly summarize value if role == "scb_import_2024"
scalar f5 = r(sum)
display "scb_import_2024 = " %20.6f f5
* f6 = generation_mwh_2024; expected 169712000.0
scalar f6 = f4-f5
display "generation_mwh_2024 = " %20.6f f6
* f7 = net_exports_share_pct_2024; expected 19.703008626378807
scalar f7 = f3/f6*100
display "net_exports_share_pct_2024 = " %20.6f f7
* f8 = exports_mwh_2014; expected 29475000.0
quietly summarize value if role == "exports_2014"
assert r(N) == 1
scalar f8 = r(mean)
display "exports_mwh_2014 = " %20.6f f8
* f9 = imports_mwh_2014; expected 13852000.0
quietly summarize value if role == "imports_2014"
assert r(N) == 1
scalar f9 = r(mean)
display "imports_mwh_2014 = " %20.6f f9
* f10 = net_exports_mwh_2014; expected 15623000.0
scalar f10 = f8-f9
display "net_exports_mwh_2014 = " %20.6f f10
* f11 = supply_2014; expected 165043000.0
quietly summarize value if role == "scb_sum_of_supply_2014"
scalar f11 = r(sum)
display "supply_2014 = " %20.6f f11
* f12 = scb_import_2014; expected 13851000.0
quietly summarize value if role == "scb_import_2014"
scalar f12 = r(sum)
display "scb_import_2014 = " %20.6f f12
* f13 = generation_mwh_2014; expected 151192000.0
scalar f13 = f11-f12
display "generation_mwh_2014 = " %20.6f f13
* f14 = net_exports_share_pct_2014; expected 10.333218688819516
scalar f14 = f10/f13*100
display "net_exports_share_pct_2014 = " %20.6f f14
