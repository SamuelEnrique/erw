* Reprint the figures of question q198 of chain 920 from q198.csv (Stata; not run here).
* Did the lower 48 use more electricity in the first two weeks of this December than in the same days of last December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q198.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = y25; expected 158188742.0
quietly summarize value if role == "y25"
scalar f1 = r(sum)
display "y25 = " %20.6f f1
* f2 = y26; expected 147479054.0
quietly summarize value if role == "y26"
scalar f2 = r(sum)
display "y26 = " %20.6f f2
* f3 = pct; expected -6.770196073750934
scalar f3 = (f2/f1-1)*100
display "pct = " %20.6f f3
* f4 = n25; expected 13.0
quietly summarize value if role == "y25"
scalar f4 = r(N)
display "n25 = " %20.6f f4
* f5 = n26; expected 13.0
quietly summarize value if role == "y26"
scalar f5 = r(N)
display "n26 = " %20.6f f5
* f6 = max25; expected 12599682.0
quietly summarize value if role == "y25"
scalar f6 = r(max)
display "max25 = " %20.6f f6
* f7 = max26; expected 11736641.0
quietly summarize value if role == "y26"
scalar f7 = r(max)
display "max26 = " %20.6f f7
* f8 = max25_at; expected 2025-12-04
quietly summarize value if role == "y25"
levelsof label if role == "y25" & value == r(max), local(f8) clean
display "max25_at = `f8'"
* f9 = max26_at; expected 2026-12-08
quietly summarize value if role == "y26"
levelsof label if role == "y26" & value == r(max), local(f9) clean
display "max26_at = `f9'"
