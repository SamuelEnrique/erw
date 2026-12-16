* Reprint the figures of question q613 of chain 920 from q613.csv (Stata; not run here).
* How much of Serbia's electricity comes from coal, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q613.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gross_mwh_2024; expected 37488627.0
quietly summarize value if role == "tot"
assert r(N) == 1
scalar f1 = r(mean)
display "gross_mwh_2024 = " %20.6f f1
* f2 = thermal_mwh; expected 23219626.0
quietly summarize value if role == "th"
assert r(N) == 1
scalar f2 = r(mean)
display "thermal_mwh = " %20.6f f2
* f3 = thermal_chp_mwh; expected 24827568.0
quietly summarize value if role == "thchp"
scalar f3 = r(sum)
display "thermal_chp_mwh = " %20.6f f3
* f4 = hydro_mwh; expected 10511634.0
quietly summarize value if role == "hy"
assert r(N) == 1
scalar f4 = r(mean)
display "hydro_mwh = " %20.6f f4
* f5 = thermal_share_pct_2024; expected 61.93778715875617
scalar f5 = f2/f1*100
display "thermal_share_pct_2024 = " %20.6f f5
* f6 = thermal_chp_share_pct_2024; expected 66.22693330433253
scalar f6 = f3/f1*100
display "thermal_chp_share_pct_2024 = " %20.6f f6
* f7 = hydro_share_pct_2024; expected 28.039527827999677
scalar f7 = f4/f1*100
display "hydro_share_pct_2024 = " %20.6f f7
* f8 = imports_mwh_2024; expected 6936172.0
quietly summarize value if role == "imp"
assert r(N) == 1
scalar f8 = r(mean)
display "imports_mwh_2024 = " %20.6f f8
* f9 = exports_mwh_2024; expected 6416312.0
quietly summarize value if role == "exp"
assert r(N) == 1
scalar f9 = r(mean)
display "exports_mwh_2024 = " %20.6f f9
