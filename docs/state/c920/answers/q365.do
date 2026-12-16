* Reprint the figures of question q365 of chain 920 from q365.csv (Stata; not run here).
* Is this winter an El Nino or a La Nina one, and how strong?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q365.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 2.16
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = rank_from_lowest; expected 77.0
quietly summarize value if role == "same" & label == "JAS 2026"
scalar key = r(mean)
quietly count if role == "same" & value < key
scalar f2 = r(N) + 1
display "rank_from_lowest = " %20.0f f2
* f3 = n_same_season; expected 77.0
quietly summarize value if role == "same"
scalar f3 = r(N)
display "n_same_season = " %20.6f f3
* f4 = max_same; expected 2.16
quietly summarize value if role == "same"
scalar f4 = r(max)
display "max_same = " %20.6f f4
* f5 = max_same_at; expected JAS 2026
quietly summarize value if role == "same"
levelsof label if role == "same" & value == r(max), local(f5) clean
display "max_same_at = `f5'"
* f6 = max_all; expected 2.59
quietly summarize value if role == "all"
scalar f6 = r(max)
display "max_all = " %20.6f f6
* f7 = max_all_at; expected NDJ, centred on 2015-12
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f7) clean
display "max_all_at = `f7'"
* f8 = last_winter; expected -0.39
quietly summarize value if role == "last_winter"
assert r(N) == 1
scalar f8 = r(mean)
display "last_winter = " %20.6f f8
