* Reprint the figures of question q547 of chain 920 from q547.csv (Stata; not run here).
* How much of Italy's electricity comes from the sun, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q547.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = _solar_mw_2026; expected 55296561.0
quietly summarize value if role == "solar_2026"
scalar f1 = r(sum)
display "_solar_mw_2026 = " %20.6f f1
* f2 = solar_mwh_jja_2026; expected 13824140.25
scalar f2 = f1*0.25
display "solar_mwh_jja_2026 = " %20.6f f2
* f3 = _load_mw_2026; expected 314049332.0
quietly summarize value if role == "load_2026"
scalar f3 = r(sum)
display "_load_mw_2026 = " %20.6f f3
* f4 = load_mwh_jja_2026; expected 78512333.0
scalar f4 = f3*0.25
display "load_mwh_jja_2026 = " %20.6f f4
* f5 = solar_share_pct_jja_2026; expected 17.60760344492629
scalar f5 = f2/f4*100
display "solar_share_pct_jja_2026 = " %20.6f f5
* f6 = _solar_mw_2021; expected 7185128.0
quietly summarize value if role == "solar_2021"
scalar f6 = r(sum)
display "_solar_mw_2021 = " %20.6f f6
* f7 = solar_mwh_jja_2021; expected 7185128.0
scalar f7 = f6*1.0
display "solar_mwh_jja_2021 = " %20.6f f7
* f8 = _load_mw_2021; expected 76512019.0
quietly summarize value if role == "load_2021"
scalar f8 = r(sum)
display "_load_mw_2021 = " %20.6f f8
* f9 = load_mwh_jja_2021; expected 76512019.0
scalar f9 = f8*1.0
display "load_mwh_jja_2021 = " %20.6f f9
* f10 = solar_share_pct_jja_2021; expected 9.390848776321011
scalar f10 = f7/f9*100
display "solar_share_pct_jja_2021 = " %20.6f f10
