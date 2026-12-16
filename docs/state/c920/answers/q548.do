* Reprint the figures of question q548 of chain 920 from q548.csv (Stata; not run here).
* Do Canadians buy more or less gasoline than before the pandemic?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q548.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gasoline_m3_2025; expected 43186046.0
quietly summarize value if role == "g2025"
scalar f1 = r(sum)
display "gasoline_m3_2025 = " %20.6f f1
* f2 = gasoline_m3_2024; expected 42036586.0
quietly summarize value if role == "g2024"
scalar f2 = r(sum)
display "gasoline_m3_2024 = " %20.6f f2
* f3 = gasoline_m3_2019; expected 43178384.0
quietly summarize value if role == "g2019"
scalar f3 = r(sum)
display "gasoline_m3_2019 = " %20.6f f3
* f4 = change_25_19_pct; expected 0.017744990178414355
scalar f4 = (f1/f3-1)*100
display "change_25_19_pct = " %20.6f f4
