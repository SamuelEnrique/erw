* Reprint the figures of question q493 of chain 920 from q493.csv (Stata; not run here).
* How much of Canada's electricity comes from dams, and did it fall this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q493.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hydro_mwh_2026; expected 217840409.0
quietly summarize value if role == "hydro_2026"
scalar f1 = r(sum)
display "hydro_mwh_2026 = " %20.6f f1
* f2 = total_mwh_2026; expected 383334328.0
quietly summarize value if role == "total_2026"
scalar f2 = r(sum)
display "total_mwh_2026 = " %20.6f f2
* f3 = hydro_share_pct_2026; expected 56.82778532685964
scalar f3 = f1/f2*100
display "hydro_share_pct_2026 = " %20.6f f3
* f4 = hydro_mwh_2025; expected 210819116.0
quietly summarize value if role == "hydro_2025"
scalar f4 = r(sum)
display "hydro_mwh_2025 = " %20.6f f4
* f5 = total_mwh_2025; expected 373934536.0
quietly summarize value if role == "total_2025"
scalar f5 = r(sum)
display "total_mwh_2025 = " %20.6f f5
* f6 = hydro_share_pct_2025; expected 56.37861596180568
scalar f6 = f4/f5*100
display "hydro_share_pct_2025 = " %20.6f f6
* f7 = hydro_mwh_2024; expected 202998458.0
quietly summarize value if role == "hydro_2024"
scalar f7 = r(sum)
display "hydro_mwh_2024 = " %20.6f f7
* f8 = total_mwh_2024; expected 355865288.0
quietly summarize value if role == "total_2024"
scalar f8 = r(sum)
display "total_mwh_2024 = " %20.6f f8
* f9 = hydro_share_pct_2024; expected 57.043624327866446
scalar f9 = f7/f8*100
display "hydro_share_pct_2024 = " %20.6f f9
* f10 = hydro_change_26_25; expected 3.330482137113222
scalar f10 = (f1/f4-1)*100
display "hydro_change_26_25 = " %20.6f f10
