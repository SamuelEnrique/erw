* Reprint the figures of question q480 of chain 920 from q480.csv (Stata; not run here).
* Which two neighbouring grids sent each other the most power this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q480.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_mwh_2026; expected 27302904.5
quietly summarize value if role == "top_2026"
scalar f1 = r(sum)
display "top_mwh_2026 = " %20.6f f1
* f2 = top_mwh_2025; expected 26713683.0
quietly summarize value if role == "top_2025"
scalar f2 = r(sum)
display "top_mwh_2025 = " %20.6f f2
* f3 = top_change; expected 2.2056917423179723
scalar f3 = (f1/f2-1)*100
display "top_change = " %20.6f f3
