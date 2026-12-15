* Reprint the figures of question q108 of chain 920 from q108.csv (Stata; not run here).
* In which states does energy take the largest share of a low-income household's income?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q108.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = low_max_pct; expected 26.3772
quietly summarize value if role == "low_all"
scalar f1 = r(max)
display "low_max_pct = " %20.6f f1
* f2 = low_max_state; expected ME
quietly summarize value if role == "low_all"
levelsof label if role == "low_all" & value == r(max), local(f2) clean
display "low_max_state = `f2'"
* f3 = low_min_pct; expected 9.697
quietly summarize value if role == "low_all"
scalar f3 = r(min)
display "low_min_pct = " %20.6f f3
* f4 = low_min_state; expected WA
quietly summarize value if role == "low_all"
levelsof label if role == "low_all" & value == r(min), local(f4) clean
display "low_min_state = `f4'"
* f5 = states; expected 51.0
quietly summarize value if role == "low_all"
scalar f5 = r(N)
display "states = " %20.6f f5
* f6 = low_mean_of_states; expected 18.424811764705883
quietly summarize value if role == "low_all"
scalar f6 = r(mean)
display "low_mean_of_states = " %20.6f f6
* f7 = low_households; expected 16354595.5226
quietly summarize value if role == "hh_low"
scalar f7 = r(sum)
display "low_households = " %20.6f f7
* f8 = CA_low_pct; expected 10.9827
quietly summarize value if role == "CA_low"
assert r(N) == 1
scalar f8 = r(mean)
display "CA_low_pct = " %20.6f f8
* f9 = TX_low_pct; expected 17.0857
quietly summarize value if role == "TX_low"
assert r(N) == 1
scalar f9 = r(mean)
display "TX_low_pct = " %20.6f f9
* f10 = OH_low_pct; expected 18.9712
quietly summarize value if role == "OH_low"
assert r(N) == 1
scalar f10 = r(mean)
display "OH_low_pct = " %20.6f f10
* f11 = ME_low_pct; expected 26.3772
quietly summarize value if role == "ME_low"
assert r(N) == 1
scalar f11 = r(mean)
display "ME_low_pct = " %20.6f f11
* f12 = NY_low_pct; expected 14.6647
quietly summarize value if role == "NY_low"
assert r(N) == 1
scalar f12 = r(mean)
display "NY_low_pct = " %20.6f f12
* f13 = FL_low_pct; expected 15.5408
quietly summarize value if role == "FL_low"
assert r(N) == 1
scalar f13 = r(mean)
display "FL_low_pct = " %20.6f f13
