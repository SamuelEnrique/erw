* Reprint the figures of question q143 of chain 920 from q143.csv (Stata; not run here).
* Going into this winter, does the country hold more or less diesel and heating oil than usual?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q143.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 112703.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = avg5; expected 119118.2
quietly summarize value if role == "five"
scalar f2 = r(mean)
display "avg5 = " %20.6f f2
* f3 = pct5; expected -5.3855750002938185
scalar f3 = (f1/f2-1)*100
display "pct5 = " %20.6f f3
* f4 = min5; expected 113539.0
quietly summarize value if role == "five"
scalar f4 = r(min)
display "min5 = " %20.6f f4
* f5 = max5; expected 123758.0
quietly summarize value if role == "five"
scalar f5 = r(max)
display "max5 = " %20.6f f5
* f6 = y1; expected 116788.0
quietly summarize value if role == "y1"
assert r(N) == 1
scalar f6 = r(mean)
display "y1 = " %20.6f f6
* f7 = pct1; expected -3.497790868924888
scalar f7 = (f1/f6-1)*100
display "pct1 = " %20.6f f7
