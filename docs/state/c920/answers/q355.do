* Reprint the figures of question q355 of chain 920 from q355.csv (Stata; not run here).
* Which single American power plant put out the most CO2, and how much against a city's cars?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q355.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top; expected 16428570.8
quietly summarize value if role == "p"
scalar f1 = r(max)
display "top = " %20.6f f1
* f2 = top_at; expected James H Miller Jr; US-AL
quietly summarize value if role == "p"
levelsof label if role == "p" & value == r(max), local(f2) clean
display "top_at = `f2'"
* f3 = all; expected 1439075903.7746987
quietly summarize value if role == "p"
scalar f3 = r(sum)
display "all = " %20.6f f3
* f4 = n; expected 1091.0
quietly summarize value if role == "p"
scalar f4 = r(N)
display "n = " %20.6f f4
* f5 = top_share; expected 1.141605578754243
scalar f5 = f1/f3*100
display "top_share = " %20.6f f5
