* Reprint the figures of question q726 of chain 920 from q726.csv (Stata; not run here).
* In which state do homes buy the largest share of their gas from a supplier other than their utility?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q726.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_state; expected GA
quietly summarize value if role == "s24"
levelsof label if role == "s24" & value == r(max), local(f1) clean
display "top_state = `f1'"
* f2 = top_share; expected 0.88
quietly summarize value if role == "s24"
scalar f2 = r(max)
display "top_share = " %20.6f f2
* f3 = states_2024; expected 24.0
quietly summarize value if role == "s24"
scalar f3 = r(N)
display "states_2024 = " %20.6f f3
