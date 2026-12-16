* Reprint the figures of question q458 of chain 920 from q458.csv (Stata; not run here).
* How much more electricity does the government's world outlook show the world using in 2050, against the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q458.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = world_2022; expected 28238859800.0
quietly summarize value if role == "world_2022"
assert r(N) == 1
scalar f1 = r(mean)
display "world_2022 = " %20.6f f1
* f2 = world_2050; expected 42297838000.0
quietly summarize value if role == "world_2050"
assert r(N) == 1
scalar f2 = r(mean)
display "world_2050 = " %20.6f f2
* f3 = us_2022; expected 4320806600.0
quietly summarize value if role == "us_2022"
assert r(N) == 1
scalar f3 = r(mean)
display "us_2022 = " %20.6f f3
* f4 = us_2050; expected 5520090400.0
quietly summarize value if role == "us_2050"
assert r(N) == 1
scalar f4 = r(mean)
display "us_2050 = " %20.6f f4
* f5 = world_change; expected 49.785927263253036
scalar f5 = (f2/f1-1)*100
display "world_change = " %20.6f f5
* f6 = us_change; expected 27.756016665962324
scalar f6 = (f4/f3-1)*100
display "us_change = " %20.6f f6
* f7 = us_share_2022; expected 15.300924437466131
scalar f7 = f3/f1*100
display "us_share_2022 = " %20.6f f7
* f8 = us_share_2050; expected 13.050526128545862
scalar f8 = f4/f2*100
display "us_share_2050 = " %20.6f f8
