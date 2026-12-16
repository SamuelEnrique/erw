* Reprint the figures of question q516 of chain 920 from q516.csv (Stata; not run here).
* How much grid money has the Energy Department awarded to make the grid stronger, and which states got the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q516.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = federal_usd; expected 7641680026.0
quietly summarize value if role == "fed"
scalar f1 = r(sum)
display "federal_usd = " %20.6f f1
* f2 = projects; expected 104.0
quietly summarize value if role == "fed"
scalar f2 = r(N)
display "projects = " %20.6f f2
* f3 = projects_multistate; expected 31.0
quietly summarize value if role == "multi"
scalar f3 = r(N)
display "projects_multistate = " %20.6f f3
* f4 = top_state_usd; expected 947057594.0
quietly summarize value if role == "one_CA"
scalar f4 = r(sum)
display "top_state_usd = " %20.6f f4
* f5 = top_state_projects; expected 8.0
quietly summarize value if role == "one_CA"
scalar f5 = r(N)
display "top_state_projects = " %20.6f f5
* f6 = multistate_usd; expected 3507961942.0
quietly summarize value if role == "multi"
scalar f6 = r(sum)
display "multistate_usd = " %20.6f f6
