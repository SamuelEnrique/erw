* Reprint the figures of question q157 of chain 920 from q157.csv (Stata; not run here).
* Does the US buy electricity from Canada, and how much against what it sells back?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q157.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s2026; expected 25729103.0
quietly summarize value if role == "s2026"
scalar f1 = r(sum)
display "s2026 = " %20.6f f1
* f2 = n2026; expected 5121385.0
quietly summarize value if role == "n2026"
scalar f2 = r(sum)
display "n2026 = " %20.6f f2
* f3 = net2026; expected 20607718.0
scalar f3 = f1-f2
display "net2026 = " %20.6f f3
* f4 = ratio2026; expected 5.0238564372723395
scalar f4 = f1/f2
display "ratio2026 = " %20.6f f4
* f5 = s2025; expected 15991014.0
quietly summarize value if role == "s2025"
scalar f5 = r(sum)
display "s2025 = " %20.6f f5
* f6 = n2025; expected 8921542.0
quietly summarize value if role == "n2025"
scalar f6 = r(sum)
display "n2025 = " %20.6f f6
* f7 = net2025; expected 7069472.0
scalar f7 = f5-f6
display "net2025 = " %20.6f f7
* f8 = net_pct; expected 191.5029297803287
scalar f8 = (f3/f7-1)*100
display "net_pct = " %20.6f f8
