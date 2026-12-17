* Reprint the figures of question q635 of chain 920 from q635.csv (Stata; not run here).
* In which EU country does fossil fuel make the largest share of electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q635.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = members_held; expected 27.0
quietly summarize value if role == "eu"
scalar f1 = r(N)
display "members_held = " %20.6f f1
* f2 = highest; expected MT
quietly summarize value if role == "eu"
levelsof label if role == "eu" & value == r(max), local(f2) clean
display "highest = `f2'"
* f3 = highest_pct; expected 94.91
quietly summarize value if role == "eu"
scalar f3 = r(max)
display "highest_pct = " %20.6f f3
* f4 = lowest; expected SE
quietly summarize value if role == "eu"
levelsof label if role == "eu" & value == r(min), local(f4) clean
display "lowest = `f4'"
* f5 = lowest_pct; expected 32.06
quietly summarize value if role == "eu"
scalar f5 = r(min)
display "lowest_pct = " %20.6f f5
* f6 = eu27_pct; expected 68.12
quietly summarize value if role == "eu27"
assert r(N) == 1
scalar f6 = r(mean)
display "eu27_pct = " %20.6f f6
* f7 = pl_pct; expected 84.78
quietly summarize value if role == "pl"
assert r(N) == 1
scalar f7 = r(mean)
display "pl_pct = " %20.6f f7
