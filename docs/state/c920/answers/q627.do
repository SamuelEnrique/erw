* Reprint the figures of question q627 of chain 920 from q627.csv (Stata; not run here).
* At what hour of the day does California throw away the most solar power?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q627.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_mwh_2026; expected 5137254.8
quietly summarize value if role == "t26"
scalar f1 = r(sum)
display "solar_mwh_2026 = " %20.6f f1
* f2 = months_2026; expected 11.0
quietly summarize value if role == "t26"
scalar f2 = r(N)
display "months_2026 = " %20.6f f2
* f3 = solar_mwh_2025; expected 3482322.8
quietly summarize value if role == "t25"
scalar f3 = r(sum)
display "solar_mwh_2025 = " %20.6f f3
* f4 = solar_mwh_2025_jan_nov; expected 3458397.6
quietly summarize value if role == "t25p"
scalar f4 = r(sum)
display "solar_mwh_2025_jan_nov = " %20.6f f4
* f5 = pct_2026_on_2025_jan_nov; expected 48.54436632734187
scalar f5 = (f1/f4-1)*100
display "pct_2026_on_2025_jan_nov = " %20.6f f5
* f6 = h2026_all; expected 5137254.6
quietly summarize value if role == "h2026"
scalar f6 = r(sum)
display "h2026_all = " %20.6f f6
* f7 = h1415; expected 1247209.3
quietly summarize value if role == "h1415"
scalar f7 = r(sum)
display "h1415 = " %20.6f f7
* f8 = h14_h15_share_pct_2026; expected 24.27773970945493
scalar f8 = f7/f6*100
display "h14_h15_share_pct_2026 = " %20.6f f8
