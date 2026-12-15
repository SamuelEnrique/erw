* Reprint the figures of question q09 of chain 920 from q09.csv (Stata; not run here).
* Which is quieter on the grid, Christmas Day or New Year's Day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q09.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas2025_rank; expected 23.0
quietly summarize value if role == "y2025" & label == "2025-12-25 Thu"
scalar key = r(mean)
quietly count if role == "y2025" & value < key
scalar f1 = r(N) + 1
display "xmas2025_rank = " %20.0f f1
* f2 = easter2025_rank; expected 1.0
quietly summarize value if role == "y2025" & label == "2025-04-20 Sun"
scalar key = r(mean)
quietly count if role == "y2025" & value < key
scalar f2 = r(N) + 1
display "easter2025_rank = " %20.0f f2
* f3 = quietest_2025; expected 2025-04-20 Sun
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(min), local(f3) clean
display "quietest_2025 = `f3'"
* f4 = days_2025; expected 365.0
quietly summarize value if role == "y2025"
scalar f4 = r(N)
display "days_2025 = " %20.6f f4
* f5 = nyd2026_rank; expected 161.0
quietly summarize value if role == "y2026" & label == "2026-01-01 Thu"
scalar key = r(mean)
quietly count if role == "y2026" & value < key
scalar f5 = r(N) + 1
display "nyd2026_rank = " %20.0f f5
* f6 = days_2026; expected 344.0
quietly summarize value if role == "y2026"
scalar f6 = r(N)
display "days_2026 = " %20.6f f6
