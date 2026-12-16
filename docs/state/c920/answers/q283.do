* Reprint the figures of question q283 of chain 920 from q283.csv (Stata; not run here).
* What is planned to switch on in January 2027, against what switched on in January 2026?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q283.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = j27_mw; expected 5972.6
quietly summarize value if role == "j27"
scalar f1 = r(sum)
display "j27_mw = " %20.6f f1
* f2 = j27_units; expected 80.0
quietly summarize value if role == "j27"
scalar f2 = r(N)
display "j27_units = " %20.6f f2
* f3 = j26_mw; expected 3961.4
quietly summarize value if role == "j26"
scalar f3 = r(sum)
display "j26_mw = " %20.6f f3
* f4 = j26_units; expected 59.0
quietly summarize value if role == "j26"
scalar f4 = r(N)
display "j26_units = " %20.6f f4
* f5 = j27_vs_j26; expected 50.76992982278994
scalar f5 = (f1/f3-1)*100
display "j27_vs_j26 = " %20.6f f5
