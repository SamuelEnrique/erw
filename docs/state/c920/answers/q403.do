* Reprint the figures of question q403 of chain 920 from q403.csv (Stata; not run here).
* How much of Iceland's electricity goes to aluminium smelters and other heavy industry, against its homes?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q403.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gen_first; expected 2421400.0
quietly summarize value if role == "g1976"
assert r(N) == 1
scalar f1 = r(mean)
display "gen_first = " %20.6f f1
* f2 = gen_newest; expected 19488835.0
quietly summarize value if role == "g2019"
assert r(N) == 1
scalar f2 = r(mean)
display "gen_newest = " %20.6f f2
* f3 = gen_times; expected 8.048581399190551
scalar f3 = f2/f1
display "gen_times = " %20.6f f3
* f4 = gen_1990; expected 4447200.0
quietly summarize value if role == "g1990"
assert r(N) == 1
scalar f4 = r(mean)
display "gen_1990 = " %20.6f f4
* f5 = gen_2005; expected 8679600.0
quietly summarize value if role == "g2005"
assert r(N) == 1
scalar f5 = r(mean)
display "gen_2005 = " %20.6f f5
