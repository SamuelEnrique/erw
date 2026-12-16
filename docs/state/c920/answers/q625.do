* Reprint the figures of question q625 of chain 920 from q625.csv (Stata; not run here).
* How much more electricity does the government's outlook expect America's industry to use by 2050?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q625.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rows_summed; expected 23.0
quietly summarize value if role == "cb2025"
scalar f1 = r(N)
display "rows_summed = " %20.6f f1
* f2 = cb_2025_tbtu; expected 3613.464333
quietly summarize value if role == "cb2025"
scalar f2 = r(sum)
display "cb_2025_tbtu = " %20.6f f2
* f3 = cb_2050_tbtu; expected 4262.840042
quietly summarize value if role == "cb2050"
scalar f3 = r(sum)
display "cb_2050_tbtu = " %20.6f f3
* f4 = cb_pct_2050_on_2025; expected 17.97100093308157
scalar f4 = (f3/f2-1)*100
display "cb_pct_2050_on_2025 = " %20.6f f4
