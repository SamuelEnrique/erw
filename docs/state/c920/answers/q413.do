* Reprint the figures of question q413 of chain 920 from q413.csv (Stata; not run here).
* How many oil and gas platforms are still standing in the Gulf, against the most there have been?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q413.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_installed; expected 7092.0
quietly summarize value if role == "inst"
scalar f1 = r(N)
display "n_installed = " %20.6f f1
* f2 = n_removed; expected 5780.0
quietly summarize value if role == "rem"
scalar f2 = r(N)
display "n_removed = " %20.6f f2
* f3 = n_active; expected 1312.0
quietly summarize value if role == "active"
scalar f3 = r(N)
display "n_active = " %20.6f f3
* f4 = installed_2025; expected 2.0
quietly summarize value if role == "inst2025"
scalar f4 = r(N)
display "installed_2025 = " %20.6f f4
* f5 = removed_2025; expected 76.0
quietly summarize value if role == "rem2025"
scalar f5 = r(N)
display "removed_2025 = " %20.6f f5
