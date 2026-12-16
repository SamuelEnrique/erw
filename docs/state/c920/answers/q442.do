* Reprint the figures of question q442 of chain 920 from q442.csv (Stata; not run here).
* Which part of the country used the most more electricity this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q442.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = subregions_2025; expected 79.0
quietly summarize value if role == "g2025"
scalar f1 = r(N)
display "subregions_2025 = " %20.6f f1
* f2 = max_2025; expected 16.3078
quietly summarize value if role == "g2025"
scalar f2 = r(max)
display "max_2025 = " %20.6f f2
* f3 = top_2025; expected North (Electric Reliability Council of Texas, Inc.)
quietly summarize value if role == "g2025"
levelsof label if role == "g2025" & value == r(max), local(f3) clean
display "top_2025 = `f3'"
* f4 = min_2025; expected -23.7098
quietly summarize value if role == "g2025"
scalar f4 = r(min)
display "min_2025 = " %20.6f f4
* f5 = bottom_2025; expected Freeport (Public Service Company of New Mexico)
quietly summarize value if role == "g2025"
levelsof label if role == "g2025" & value == r(min), local(f5) clean
display "bottom_2025 = `f5'"
