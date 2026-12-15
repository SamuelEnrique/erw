* Reprint the figures of question q154 of chain 920 from q154.csv (Stata; not run here).
* What was the largest power plant switched on in 2026, and what did it burn?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q154.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p2026_0; expected 2561.2
quietly summarize value if role == "p2026_0"
scalar f1 = r(sum)
display "p2026_0 = " %20.6f f1
* f2 = p2026_1; expected 1306.0
quietly summarize value if role == "p2026_1"
scalar f2 = r(sum)
display "p2026_1 = " %20.6f f2
* f3 = p2026_2; expected 1089.0
quietly summarize value if role == "p2026_2"
scalar f3 = r(sum)
display "p2026_2 = " %20.6f f3
* f4 = p2025_0; expected 1093.2
quietly summarize value if role == "p2025_0"
scalar f4 = r(sum)
display "p2025_0 = " %20.6f f4
