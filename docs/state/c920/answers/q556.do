* Reprint the figures of question q556 of chain 920 from q556.csv (Stata; not run here).
* What is the cheapest coal America mines, and where does it come from?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q556.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cheapest_state; expected WY
quietly summarize value if role == "st"
levelsof label if role == "st" & value == r(min), local(f1) clean
display "cheapest_state = `f1'"
* f2 = cheapest_usd_ton; expected 15.23
quietly summarize value if role == "st"
scalar f2 = r(min)
display "cheapest_usd_ton = " %20.6f f2
* f3 = dearest_state; expected AL
quietly summarize value if role == "st"
levelsof label if role == "st" & value == r(max), local(f3) clean
display "dearest_state = `f3'"
* f4 = dearest_usd_ton; expected 180.91
quietly summarize value if role == "st"
scalar f4 = r(max)
display "dearest_usd_ton = " %20.6f f4
* f5 = us_usd_ton; expected 52.47
quietly summarize value if role == "us"
assert r(N) == 1
scalar f5 = r(mean)
display "us_usd_ton = " %20.6f f5
* f6 = states; expected 15.0
quietly summarize value if role == "st"
scalar f6 = r(N)
display "states = " %20.6f f6
