* Reprint the figures of question q578 of chain 920 from q578.csv (Stata; not run here).
* How much of the energy Canada produces does it send abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q578.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = production_mwh_2024; expected 6851210277.778
quietly summarize value if role == "production2024"
assert r(N) == 1
scalar f1 = r(mean)
display "production_mwh_2024 = " %20.6f f1
* f2 = exports_mwh_2024; expected 4020753888.889
quietly summarize value if role == "exports2024"
assert r(N) == 1
scalar f2 = r(mean)
display "exports_mwh_2024 = " %20.6f f2
* f3 = imports_mwh_2024; expected 918282777.778
quietly summarize value if role == "imports2024"
assert r(N) == 1
scalar f3 = r(mean)
display "imports_mwh_2024 = " %20.6f f3
* f4 = export_share_pct_2024; expected 58.686768116435914
scalar f4 = f2/f1*100
display "export_share_pct_2024 = " %20.6f f4
* f5 = production_mwh_2014; expected 5256997500.0
quietly summarize value if role == "production2014"
assert r(N) == 1
scalar f5 = r(mean)
display "production_mwh_2014 = " %20.6f f5
* f6 = exports_mwh_2014; expected 3000301944.444
quietly summarize value if role == "exports2014"
assert r(N) == 1
scalar f6 = r(mean)
display "exports_mwh_2014 = " %20.6f f6
* f7 = imports_mwh_2014; expected 769136666.667
quietly summarize value if role == "imports2014"
assert r(N) == 1
scalar f7 = r(mean)
display "imports_mwh_2014 = " %20.6f f7
* f8 = export_share_pct_2014; expected 57.072538924433566
scalar f8 = f6/f5*100
display "export_share_pct_2014 = " %20.6f f8
