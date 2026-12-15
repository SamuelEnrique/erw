* Reprint the figures of question q136 of chain 920 from q136.csv (Stata; not run here).
* Did US power plants put out more CO2 in 2026 than in 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q136.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = e26; expected 1287346417.2508557
quietly summarize value if role == "e26"
scalar f1 = r(sum)
display "e26 = " %20.6f f1
* f2 = e25; expected 1307332839.785901
quietly summarize value if role == "e25"
scalar f2 = r(sum)
display "e25 = " %20.6f f2
* f3 = e_pct; expected -1.528793733837397
scalar f3 = (f1/f2-1)*100
display "e_pct = " %20.6f f3
* f4 = hours26; expected 7704.0
quietly summarize value if role == "e26"
scalar f4 = r(N)
display "hours26 = " %20.6f f4
* f5 = hours25; expected 7704.0
quietly summarize value if role == "e25"
scalar f5 = r(N)
display "hours25 = " %20.6f f5
