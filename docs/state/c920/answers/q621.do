* Reprint the figures of question q621 of chain 920 from q621.csv (Stata; not run here).
* Which American nuclear plant was out of service the longest this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q621.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = longest_days; expected 294.0
quietly summarize value if role == "run_top"
scalar f1 = r(N)
display "longest_days = " %20.6f f1
* f2 = longest_plant; expected Palisades
quietly summarize value if role == "run_top"
levelsof label if role == "run_top" & value == r(max), local(f2) clean
display "longest_plant = `f2'"
* f3 = longest_plant_capacity_mw; expected 815.6
quietly summarize value if role == "cap_top"
assert r(N) == 1
scalar f3 = r(mean)
display "longest_plant_capacity_mw = " %20.6f f3
* f4 = second_days; expected 50.0
quietly summarize value if role == "run_sec"
scalar f4 = r(N)
display "second_days = " %20.6f f4
* f5 = second_plant; expected Fermi
quietly summarize value if role == "run_sec"
levelsof label if role == "run_sec" & value == r(max), local(f5) clean
display "second_plant = `f5'"
* f6 = second_capacity_mw; expected 1141.0
quietly summarize value if role == "cap_sec"
assert r(N) == 1
scalar f6 = r(mean)
display "second_capacity_mw = " %20.6f f6
