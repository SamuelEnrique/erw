* Reprint the figures of question q698 of chain 920 from q698.csv (Stata; not run here).
* How many power plants did Brazil switch on in 2026, and how many of them were solar?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q698.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_all_2025; expected 209.0
quietly summarize value if role == "all_2025"
scalar f1 = r(N)
display "n_all_2025 = " %20.6f f1
* f2 = n_all_2026; expected 145.0
quietly summarize value if role == "all_2026"
scalar f2 = r(N)
display "n_all_2026 = " %20.6f f2
* f3 = mw_all_2025; expected 7354.26634
quietly summarize value if role == "all_2025"
scalar f3 = r(sum)
display "mw_all_2025 = " %20.6f f3
* f4 = mw_all_2026; expected 5074.8871
quietly summarize value if role == "all_2026"
scalar f4 = r(sum)
display "mw_all_2026 = " %20.6f f4
* f5 = n_solar_2025; expected 141.0
quietly summarize value if role == "sol_2025"
scalar f5 = r(N)
display "n_solar_2025 = " %20.6f f5
* f6 = n_solar_2026; expected 124.0
quietly summarize value if role == "sol_2026"
scalar f6 = r(N)
display "n_solar_2026 = " %20.6f f6
* f7 = mw_solar_2025; expected 2853.14086
quietly summarize value if role == "sol_2025"
scalar f7 = r(sum)
display "mw_solar_2025 = " %20.6f f7
* f8 = mw_solar_2026; expected 3529.5103
quietly summarize value if role == "sol_2026"
scalar f8 = r(sum)
display "mw_solar_2026 = " %20.6f f8
