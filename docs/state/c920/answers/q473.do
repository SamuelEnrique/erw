* Reprint the figures of question q473 of chain 920 from q473.csv (Stata; not run here).
* How much do the largest listed utilities spend on building in a year now, against five years ago?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q473.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = companies_universe; expected 83.0
quietly summarize value if role == "universe"
scalar f1 = r(N)
display "companies_universe = " %20.6f f1
* f2 = companies_both; expected 34.0
quietly summarize value if role == "c2025"
scalar f2 = r(N)
display "companies_both = " %20.6f f2
* f3 = capex_2025; expected 124642440000.0
quietly summarize value if role == "c2025"
scalar f3 = r(sum)
display "capex_2025 = " %20.6f f3
* f4 = capex_2020; expected 74043896000.0
quietly summarize value if role == "c2020"
scalar f4 = r(sum)
display "capex_2020 = " %20.6f f4
* f5 = capex_change; expected 68.33587470869982
scalar f5 = (f3/f4-1)*100
display "capex_change = " %20.6f f5
* f6 = capex_top_2025; expected 14024000000.0
quietly summarize value if role == "c2025"
scalar f6 = r(max)
display "capex_top_2025 = " %20.6f f6
* f7 = capex_top_2025_label; expected Duke Energy CORP, filed 2026-02-26
quietly summarize value if role == "c2025"
levelsof label if role == "c2025" & value == r(max), local(f7) clean
display "capex_top_2025_label = `f7'"
