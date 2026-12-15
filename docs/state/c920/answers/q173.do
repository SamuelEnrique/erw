* Reprint the figures of question q173 of chain 920 from q173.csv (Stata; not run here).
* What is the oldest power plant still running in the US, and what does it burn?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q173.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = oldest; expected 1891.0
quietly summarize value if role == "first"
scalar f1 = r(min)
display "oldest = " %20.6f f1
* f2 = oldest_at; expected Whiting; WI; Conventional Hydroelectric; 0.5 MW
quietly summarize value if role == "first"
levelsof label if role == "first" & value == r(min), local(f2) clean
display "oldest_at = `f2'"
* f3 = oldest_nh; expected 1915.0
quietly summarize value if role == "first_nh"
scalar f3 = r(min)
display "oldest_nh = " %20.6f f3
* f4 = oldest_nh_at; expected Wakefield; NE; Petroleum Liquids; 0.6 MW
quietly summarize value if role == "first_nh"
levelsof label if role == "first_nh" & value == r(min), local(f4) clean
display "oldest_nh_at = `f4'"
* f5 = n_pre1940; expected 1438.0
quietly summarize value if role == "pre1940"
scalar f5 = r(N)
display "n_pre1940 = " %20.6f f5
