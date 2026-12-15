* Reprint the figures of question q64 of chain 920 from q64.csv (Stata; not run here).
* How many hours in 2026 did Texas wholesale power cost less than nothing, against 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q64.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hubavg_2026_h; expected 173.5
quietly summarize value if role == "hubavg_2026"
scalar f1 = r(sum)
display "hubavg_2026_h = " %20.6f f1
* f2 = hubavg_2025_h; expected 209.75
quietly summarize value if role == "hubavg_2025"
scalar f2 = r(sum)
display "hubavg_2025_h = " %20.6f f2
* f3 = hubavg_pct; expected -17.282479141835516
scalar f3 = (f1/f2-1)*100
display "hubavg_pct = " %20.6f f3
* f4 = west_2026_h; expected 1054.25
quietly summarize value if role == "west_2026"
scalar f4 = r(sum)
display "west_2026_h = " %20.6f f4
* f5 = west_2025_h; expected 618.75
quietly summarize value if role == "west_2025"
scalar f5 = r(sum)
display "west_2025_h = " %20.6f f5
* f6 = west_pct; expected 70.3838383838384
scalar f6 = (f4/f5-1)*100
display "west_pct = " %20.6f f6
* f7 = days_2026; expected 347.0
quietly summarize value if role == "hubavg_2026"
scalar f7 = r(N)
display "days_2026 = " %20.6f f7
* f8 = days_2025; expected 347.0
quietly summarize value if role == "hubavg_2025"
scalar f8 = r(N)
display "days_2025 = " %20.6f f8
