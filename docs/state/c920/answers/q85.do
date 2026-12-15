* Reprint the figures of question q85 of chain 920 from q85.csv (Stata; not run here).
* What was the largest share of Texas's power the sun supplied in a single hour this year, and when?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q85.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sol25_mw; expected 25757.0
quietly summarize value if role == "sol25"
assert r(N) == 1
scalar f1 = r(mean)
display "sol25_mw = " %20.6f f1
* f2 = gen25_mw; expected 44311.0
quietly summarize value if role == "gen25"
assert r(N) == 1
scalar f2 = r(mean)
display "gen25_mw = " %20.6f f2
* f3 = share25_pct; expected 58.127778655412875
scalar f3 = f1/f2*100
display "share25_pct = " %20.6f f3
* f4 = hour25; expected 2025-11-02 09:00
quietly summarize value if role == "sol25"
levelsof label if role == "sol25" & value == r(max), local(f4) clean
display "hour25 = `f4'"
* f5 = sol26_mw; expected 33645.0
quietly summarize value if role == "sol26"
assert r(N) == 1
scalar f5 = r(mean)
display "sol26_mw = " %20.6f f5
* f6 = gen26_mw; expected 47315.0
quietly summarize value if role == "gen26"
assert r(N) == 1
scalar f6 = r(mean)
display "gen26_mw = " %20.6f f6
* f7 = share26_pct; expected 71.10852795096693
scalar f7 = f5/f6*100
display "share26_pct = " %20.6f f7
* f8 = hour26; expected 2026-05-02 11:00
quietly summarize value if role == "sol26"
levelsof label if role == "sol26" & value == r(max), local(f8) clean
display "hour26 = `f8'"
