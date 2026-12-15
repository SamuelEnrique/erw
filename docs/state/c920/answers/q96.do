* Reprint the figures of question q96 of chain 920 from q96.csv (Stata; not run here).
* On how many days of 2026 did California's batteries give more power than its gas plants at the evening peak?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q96.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days26; expected 343.0
quietly summarize value if role == "bat26"
scalar f1 = r(N)
display "days26 = " %20.6f f1
* f2 = days25; expected 345.0
quietly summarize value if role == "bat25"
scalar f2 = r(N)
display "days25 = " %20.6f f2
* f3 = win26; expected 198.0
quietly summarize value if role == "win26"
scalar f3 = r(N)
display "win26 = " %20.6f f3
* f4 = win25; expected 130.0
quietly summarize value if role == "win25"
scalar f4 = r(N)
display "win25 = " %20.6f f4
* f5 = bat26_mw; expected 7720.416181341108
quietly summarize value if role == "bat26"
scalar f5 = r(mean)
display "bat26_mw = " %20.6f f5
* f6 = gas26_mw; expected 7233.973514868804
quietly summarize value if role == "gas26"
scalar f6 = r(mean)
display "gas26_mw = " %20.6f f6
* f7 = bat25_mw; expected 6345.541304347826
quietly summarize value if role == "bat25"
scalar f7 = r(mean)
display "bat25_mw = " %20.6f f7
* f8 = gas25_mw; expected 8033.807244347826
quietly summarize value if role == "gas25"
scalar f8 = r(mean)
display "gas25_mw = " %20.6f f8
* f9 = bat26_max_mw; expected 12680.5
quietly summarize value if role == "bat26"
scalar f9 = r(max)
display "bat26_max_mw = " %20.6f f9
* f10 = bat26_max_day; expected 2026-08-19
quietly summarize value if role == "bat26"
levelsof label if role == "bat26" & value == r(max), local(f10) clean
display "bat26_max_day = `f10'"
