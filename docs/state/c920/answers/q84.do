* Reprint the figures of question q84 of chain 920 from q84.csv (Stata; not run here).
* How many hours of 2026 did Texas's demand pass 80 GW, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q84.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours26; expected 636.0
quietly summarize value if role == "h26"
scalar f1 = r(N)
display "hours26 = " %20.6f f1
* f2 = hours25; expected 118.0
quietly summarize value if role == "h25"
scalar f2 = r(N)
display "hours25 = " %20.6f f2
* f3 = max26_mw; expected 91075.0
quietly summarize value if role == "max26"
assert r(N) == 1
scalar f3 = r(mean)
display "max26_mw = " %20.6f f3
* f4 = max26_hour; expected 2026-07-22 17:00
quietly summarize value if role == "max26"
levelsof label if role == "max26" & value == r(max), local(f4) clean
display "max26_hour = `f4'"
* f5 = max25_mw; expected 83597.0
quietly summarize value if role == "max25"
assert r(N) == 1
scalar f5 = r(mean)
display "max25_mw = " %20.6f f5
* f6 = max25_hour; expected 2025-08-18 17:00
quietly summarize value if role == "max25"
levelsof label if role == "max25" & value == r(max), local(f6) clean
display "max25_hour = `f6'"
