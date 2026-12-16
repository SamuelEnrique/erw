* Reprint the figures of question q721 of chain 920 from q721.csv (Stata; not run here).
* Which grid leaned most on its neighbours' power last December, and is that the same grid as in July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q721.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_iso_2024-12; expected CISO
quietly summarize value if role == "sh202412"
levelsof label if role == "sh202412" & value == r(max), local(f1) clean
display "top_iso_2024-12 = `f1'"
* f2 = top_iso_2025-07; expected NYIS
quietly summarize value if role == "sh202507"
levelsof label if role == "sh202507" & value == r(max), local(f2) clean
display "top_iso_2025-07 = `f2'"
* f3 = top_iso_share_pct_2024-12; expected 25.3942
quietly summarize value if role == "sh202412"
scalar f3 = r(max)
display "top_iso_share_pct_2024-12 = " %20.6f f3
* f4 = top_iso_share_pct_2025-07; expected 13.1381
quietly summarize value if role == "sh202507"
scalar f4 = r(max)
display "top_iso_share_pct_2025-07 = " %20.6f f4
