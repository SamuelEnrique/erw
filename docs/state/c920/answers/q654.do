* Reprint the figures of question q654 of chain 920 from q654.csv (Stata; not run here).
* Did Germany's industry use less electricity after the gas crisis, and has it come back?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q654.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_mwh_2021; expected 219328000.0
quietly summarize value if role == "TOTAL_2021"
assert r(N) == 1
scalar f1 = r(mean)
display "total_mwh_2021 = " %20.6f f1
* f2 = total_mwh_2022; expected 206135000.0
quietly summarize value if role == "TOTAL_2022"
assert r(N) == 1
scalar f2 = r(mean)
display "total_mwh_2022 = " %20.6f f2
* f3 = total_mwh_2023; expected 190458000.0
quietly summarize value if role == "TOTAL_2023"
assert r(N) == 1
scalar f3 = r(mean)
display "total_mwh_2023 = " %20.6f f3
* f4 = total_mwh_2024; expected 190603000.0
quietly summarize value if role == "TOTAL_2024"
assert r(N) == 1
scalar f4 = r(mean)
display "total_mwh_2024 = " %20.6f f4
* f5 = pct_2024_on_2021; expected -13.09682302305223
scalar f5 = (f4/f1-1)*100
display "pct_2024_on_2021 = " %20.6f f5
* f6 = pct_2024_on_2023; expected 0.07613227063183459
scalar f6 = (f4/f3-1)*100
display "pct_2024_on_2023 = " %20.6f f6
* f7 = c20_2021; expected 50462000.0
quietly summarize value if role == "C20_2021"
assert r(N) == 1
scalar f7 = r(mean)
display "c20_2021 = " %20.6f f7
* f8 = c20_2024; expected 43345000.0
quietly summarize value if role == "C20_2024"
assert r(N) == 1
scalar f8 = r(mean)
display "c20_2024 = " %20.6f f8
* f9 = chem_pct_2024_on_2021; expected -14.10368197851849
scalar f9 = (f8/f7-1)*100
display "chem_pct_2024_on_2021 = " %20.6f f9
* f10 = alu_2021; expected 9989000.0
quietly summarize value if role == "C2442_2021"
assert r(N) == 1
scalar f10 = r(mean)
display "alu_2021 = " %20.6f f10
* f11 = alu_2024; expected 5140000.0
quietly summarize value if role == "C2442_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "alu_2024 = " %20.6f f11
* f12 = alu_pct_2024_on_2021; expected -48.54339773751126
scalar f12 = (f11/f10-1)*100
display "alu_pct_2024_on_2021 = " %20.6f f12
