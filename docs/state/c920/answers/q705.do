* Reprint the figures of question q705 of chain 920 from q705.csv (Stata; not run here).
* On Christmas Day 2025, which grid sent its neighbours the most power, against an ordinary December day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q705.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_exporter; expected BPAT
quietly summarize value if role == "x"
levelsof label if role == "x" & value == r(max), local(f1) clean
display "top_exporter = `f1'"
* f2 = top_importer; expected CISO
quietly summarize value if role == "x"
levelsof label if role == "x" & value == r(min), local(f2) clean
display "top_importer = `f2'"
* f3 = bas; expected 60.0
quietly summarize value if role == "x"
scalar f3 = r(N)
display "bas = " %20.6f f3
