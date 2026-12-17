* Reprint the figures of question q215 of chain 920 from q215.csv (Stata; not run here).
* At the evening peak, how much of the lower 48's power came from batteries at their best hour of 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q215.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = stor_2025; expected 9650.0
quietly summarize value if role == "s2025"
scalar f1 = r(sum)
display "stor_2025 = " %20.6f f1
* f2 = all_2025; expected 628031.0
quietly summarize value if role == "a2025"
scalar f2 = r(sum)
display "all_2025 = " %20.6f f2
* f3 = share_2025; expected 1.536548355097121
scalar f3 = f1/f2*100
display "share_2025 = " %20.6f f3
* f4 = stor_2026; expected 15951.0
quietly summarize value if role == "s2026"
scalar f4 = r(sum)
display "stor_2026 = " %20.6f f4
* f5 = all_2026; expected 603310.0
quietly summarize value if role == "a2026"
scalar f5 = r(sum)
display "all_2026 = " %20.6f f5
* f6 = share_2026; expected 2.643914405529496
scalar f6 = f4/f5*100
display "share_2026 = " %20.6f f6
* f7 = stor_pct; expected 65.29533678756476
scalar f7 = (f4/f1-1)*100
display "stor_pct = " %20.6f f7
