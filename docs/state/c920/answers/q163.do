* Reprint the figures of question q163 of chain 920 from q163.csv (Stata; not run here).
* If the refineries stopped, how many days of gasoline does the country keep in its tanks?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q163.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = g_now; expected 223235.0
quietly summarize value if role == "g_now"
assert r(N) == 1
scalar f1 = r(mean)
display "g_now = " %20.6f f1
* f2 = use12; expected 8844.25
quietly summarize value if role == "use12"
scalar f2 = r(mean)
display "use12 = " %20.6f f2
* f3 = days_now; expected 25.240693105690138
scalar f3 = f1/f2
display "days_now = " %20.6f f3
* f4 = g_19; expected 237297.0
quietly summarize value if role == "g_19"
assert r(N) == 1
scalar f4 = r(mean)
display "g_19 = " %20.6f f4
* f5 = use19; expected 9325.5
quietly summarize value if role == "use19"
scalar f5 = r(mean)
display "use19 = " %20.6f f5
* f6 = days_19; expected 25.44603506514396
scalar f6 = f4/f5
display "days_19 = " %20.6f f6
* f7 = m12; expected 12.0
quietly summarize value if role == "use12"
scalar f7 = r(N)
display "m12 = " %20.6f f7
* f8 = m19; expected 12.0
quietly summarize value if role == "use19"
scalar f8 = r(N)
display "m19 = " %20.6f f8
