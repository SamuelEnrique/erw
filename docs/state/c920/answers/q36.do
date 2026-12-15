* Reprint the figures of question q36 of chain 920 from q36.csv (Stata; not run here).
* Was there a day this year when California's grid ran close to entirely on clean power?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q36.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cleanest_2026; expected 16.7619
quietly summarize value if role == "y2026"
scalar f1 = r(min)
display "cleanest_2026 = " %20.6f f1
* f2 = cleanest_2026_day; expected 2026-05-16
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(min), local(f2) clean
display "cleanest_2026_day = `f2'"
* f3 = mean_2026; expected 107.04560416666666
quietly summarize value if role == "y2026"
scalar f3 = r(mean)
display "mean_2026 = " %20.6f f3
* f4 = cleanest_2025; expected 60.912
quietly summarize value if role == "y2025"
scalar f4 = r(min)
display "cleanest_2025 = " %20.6f f4
* f5 = cleanest_2025_day; expected 2025-12-27
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(min), local(f5) clean
display "cleanest_2025_day = `f5'"
* f6 = cleanest_vs_mean_pct; expected 15.658653272583006
scalar f6 = f1/f3*100
display "cleanest_vs_mean_pct = " %20.6f f6
