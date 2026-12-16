* Reprint the figures of question q659 of chain 920 from q659.csv (Stata; not run here).
* In which month does Peru make the most electricity, and did 2025 make more than 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q659.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_mwh_2025; expected 65109261.055
quietly summarize value if role == "t2025"
scalar f1 = r(sum)
display "total_mwh_2025 = " %20.6f f1
* f2 = total_mwh_2024; expected 63565113.14
quietly summarize value if role == "t2024"
scalar f2 = r(sum)
display "total_mwh_2024 = " %20.6f f2
* f3 = pct_2025_on_2024; expected 2.429238050122029
scalar f3 = (f1/f2-1)*100
display "pct_2025_on_2024 = " %20.6f f3
* f4 = top_month_2025; expected 2025-03
quietly summarize value if role == "t2025"
levelsof label if role == "t2025" & value == r(max), local(f4) clean
display "top_month_2025 = `f4'"
* f5 = h1_2025; expected 32366680.155
quietly summarize value if role == "h2025"
scalar f5 = r(sum)
display "h1_2025 = " %20.6f f5
* f6 = h1_2026; expected 33859037.392
quietly summarize value if role == "h2026"
scalar f6 = r(sum)
display "h1_2026 = " %20.6f f6
* f7 = months_2026; expected 6.0
quietly summarize value if role == "h2026"
scalar f7 = r(N)
display "months_2026 = " %20.6f f7
* f8 = pct_h1_2026_on_2025; expected 4.610782538874192
scalar f8 = (f6/f5-1)*100
display "pct_h1_2026_on_2025 = " %20.6f f8
