* Reprint the figures of question q708 of chain 920 from q708.csv (Stata; not run here).
* On the grid's most strained days of 2026, how much did a modelled Texas battery earn, against an ordinary day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q708.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = elliott_top_day; expected 2022-12-24
quietly summarize value if role == "el"
levelsof label if role == "el" & value == r(max), local(f1) clean
display "elliott_top_day = `f1'"
* f2 = elliott_top_usd_per_mw; expected 20617.0238
quietly summarize value if role == "el"
scalar f2 = r(max)
display "elliott_top_usd_per_mw = " %20.6f f2
* f3 = elliott_days; expected 11.0
quietly summarize value if role == "el"
scalar f3 = r(N)
display "elliott_days = " %20.6f f3
* f4 = elliott_sum_usd_per_mw; expected 29122.3443
quietly summarize value if role == "el"
scalar f4 = r(sum)
display "elliott_sum_usd_per_mw = " %20.6f f4
