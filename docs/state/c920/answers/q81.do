* Reprint the figures of question q81 of chain 920 from q81.csv (Stata; not run here).
* Did Texas use more electricity in the first two weeks of this December than in the same days of last December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q81.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec26_mwh; expected 16043835.0
quietly summarize value if role == "d26"
scalar f1 = r(sum)
display "dec26_mwh = " %20.6f f1
* f2 = dec25_mwh; expected 16087545.0
quietly summarize value if role == "d25"
scalar f2 = r(sum)
display "dec25_mwh = " %20.6f f2
* f3 = days26; expected 13.0
quietly summarize value if role == "d26"
scalar f3 = r(N)
display "days26 = " %20.6f f3
* f4 = days25; expected 13.0
quietly summarize value if role == "d25"
scalar f4 = r(N)
display "days25 = " %20.6f f4
* f5 = dec_pct; expected -0.27170087169919865
scalar f5 = (f1/f2-1)*100
display "dec_pct = " %20.6f f5
* f6 = max26_mwh; expected 1277823.0
quietly summarize value if role == "d26"
scalar f6 = r(max)
display "max26_mwh = " %20.6f f6
* f7 = max26_day; expected 2026-12-08
quietly summarize value if role == "d26"
levelsof label if role == "d26" & value == r(max), local(f7) clean
display "max26_day = `f7'"
* f8 = max25_mwh; expected 1341780.0
quietly summarize value if role == "d25"
scalar f8 = r(max)
display "max25_mwh = " %20.6f f8
* f9 = max25_day; expected 2025-12-02
quietly summarize value if role == "d25"
levelsof label if role == "d25" & value == r(max), local(f9) clean
display "max25_day = `f9'"
