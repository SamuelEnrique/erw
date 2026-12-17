* Reprint the figures of question q641 of chain 920 from q641.csv (Stata; not run here).
* How much jet fuel do the country's tanks hold going into the holiday flights, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q641.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gasoline_kbbl_2026_07; expected 214632.0
quietly summarize value if role == "g26"
assert r(N) == 1
scalar f1 = r(mean)
display "gasoline_kbbl_2026_07 = " %20.6f f1
* f2 = gasoline_kbbl_2025_07; expected 229626.0
quietly summarize value if role == "g25"
assert r(N) == 1
scalar f2 = r(mean)
display "gasoline_kbbl_2025_07 = " %20.6f f2
* f3 = gasoline_pct_on_2025; expected -6.529748373442034
scalar f3 = (f1/f2-1)*100
display "gasoline_pct_on_2025 = " %20.6f f3
* f4 = gasoline_rank_july_2026; expected 11.0
quietly summarize value if role == "gjul" & label == "2026"
scalar key = r(mean)
quietly count if role == "gjul" & value < key
scalar f4 = r(N) + 1
display "gasoline_rank_july_2026 = " %20.0f f4
* f5 = distillate_kbbl_2026_07; expected 108797.0
quietly summarize value if role == "d26"
assert r(N) == 1
scalar f5 = r(mean)
display "distillate_kbbl_2026_07 = " %20.6f f5
* f6 = distillate_kbbl_2025_07; expected 113157.0
quietly summarize value if role == "d25"
assert r(N) == 1
scalar f6 = r(mean)
display "distillate_kbbl_2025_07 = " %20.6f f6
