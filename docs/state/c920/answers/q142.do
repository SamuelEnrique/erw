* Reprint the figures of question q142 of chain 920 from q142.csv (Stata; not run here).
* Is there more or less crude oil in the country's tanks than usual for December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q142.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 424555.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = avg5; expected 428165.8
quietly summarize value if role == "five"
scalar f2 = r(mean)
display "avg5 = " %20.6f f2
* f3 = pct5; expected -0.8433181725396977
scalar f3 = (f1/f2-1)*100
display "pct5 = " %20.6f f3
* f4 = min5; expected 421950.0
quietly summarize value if role == "five"
scalar f4 = r(min)
display "min5 = " %20.6f f4
* f5 = max5; expected 440773.0
quietly summarize value if role == "five"
scalar f5 = r(max)
display "max5 = " %20.6f f5
* f6 = y1; expected 425691.0
quietly summarize value if role == "y1"
assert r(N) == 1
scalar f6 = r(mean)
display "y1 = " %20.6f f6
* f7 = pct1; expected -0.2668602343014026
scalar f7 = (f1/f6-1)*100
display "pct1 = " %20.6f f7
