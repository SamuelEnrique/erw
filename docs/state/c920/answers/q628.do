* Reprint the figures of question q628 of chain 920 from q628.csv (Stata; not run here).
* Which state holds the most crude oil in its tanks?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q628.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_state_2025-12; expected STX
quietly summarize value if role == "st2025-12"
levelsof label if role == "st2025-12" & value == r(max), local(f1) clean
display "top_state_2025-12 = `f1'"
* f2 = top_kbbl_2025-12; expected 29003.0
quietly summarize value if role == "st2025-12"
scalar f2 = r(max)
display "top_kbbl_2025-12 = " %20.6f f2
* f3 = us_kbbl_2025-12; expected 100195.0
quietly summarize value if role == "us2025-12"
assert r(N) == 1
scalar f3 = r(mean)
display "us_kbbl_2025-12 = " %20.6f f3
* f4 = top_share_pct_2025-12; expected 28.946554219272418
scalar f4 = f2/f3*100
display "top_share_pct_2025-12 = " %20.6f f4
* f5 = top_state_2026-07; expected STX
quietly summarize value if role == "st2026-07"
levelsof label if role == "st2026-07" & value == r(max), local(f5) clean
display "top_state_2026-07 = `f5'"
* f6 = top_kbbl_2026-07; expected 22802.0
quietly summarize value if role == "st2026-07"
scalar f6 = r(max)
display "top_kbbl_2026-07 = " %20.6f f6
* f7 = us_kbbl_2026-07; expected 83315.0
quietly summarize value if role == "us2026-07"
assert r(N) == 1
scalar f7 = r(mean)
display "us_kbbl_2026-07 = " %20.6f f7
* f8 = top_share_pct_2026-07; expected 27.368421052631582
scalar f8 = f6/f7*100
display "top_share_pct_2026-07 = " %20.6f f8
