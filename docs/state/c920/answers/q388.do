* Reprint the figures of question q388 of chain 920 from q388.csv (Stata; not run here).
* How many oil refineries does the country have now, and can they make more fuel than when there were more of them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q388.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = refineries_1982; expected 301.0
quietly summarize value if role == "n1982"
assert r(N) == 1
scalar f1 = r(mean)
display "refineries_1982 = " %20.6f f1
* f2 = kbd_1982; expected 17889.734
quietly summarize value if role == "k1982"
assert r(N) == 1
scalar f2 = r(mean)
display "kbd_1982 = " %20.6f f2
* f3 = refineries_2026; expected 130.0
quietly summarize value if role == "n2026"
assert r(N) == 1
scalar f3 = r(mean)
display "refineries_2026 = " %20.6f f3
* f4 = kbd_2026; expected 18160.493
quietly summarize value if role == "k2026"
assert r(N) == 1
scalar f4 = r(mean)
display "kbd_2026 = " %20.6f f4
* f5 = kbd_per_refinery_2026; expected 139.6961
scalar f5 = f4/f3
display "kbd_per_refinery_2026 = " %20.6f f5
* f6 = kbd_per_refinery_1982; expected 59.43433222591362
scalar f6 = f2/f1
display "kbd_per_refinery_1982 = " %20.6f f6
* f7 = refineries_change; expected -56.81063122923589
scalar f7 = (f3/f1-1)*100
display "refineries_change = " %20.6f f7
* f8 = kbd_change; expected 1.5134881267658828
scalar f8 = (f4/f2-1)*100
display "kbd_change = " %20.6f f8
* f9 = refineries_min; expected 129.0
quietly summarize value if role == "n_all"
scalar f9 = r(min)
display "refineries_min = " %20.6f f9
* f10 = refineries_min_at; expected 2021
quietly summarize value if role == "n_all"
levelsof label if role == "n_all" & value == r(min), local(f10) clean
display "refineries_min_at = `f10'"
