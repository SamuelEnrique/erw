* Reprint the figures of question q129 of chain 920 from q129.csv (Stata; not run here).
* What does the average household spend on heating, against air conditioning?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q129.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = heat_usd; expected 60780000000.0
quietly summarize value if role == "heat"
scalar f1 = r(sum)
display "heat_usd = " %20.6f f1
* f2 = ac_usd; expected 32770000000.000004
quietly summarize value if role == "ac"
assert r(N) == 1
scalar f2 = r(mean)
display "ac_usd = " %20.6f f2
* f3 = tot_usd; expected 232760000000.0
quietly summarize value if role == "tot"
assert r(N) == 1
scalar f3 = r(mean)
display "tot_usd = " %20.6f f3
* f4 = homes; expected 123530000.0
quietly summarize value if role == "hu"
assert r(N) == 1
scalar f4 = r(mean)
display "homes = " %20.6f f4
* f5 = heat_over_ac; expected 1.8547451937747939
scalar f5 = f1/f2
display "heat_over_ac = " %20.6f f5
* f6 = heat_per_home; expected 492.0262284465312
scalar f6 = f1/f4
display "heat_per_home = " %20.6f f6
* f7 = ac_per_home; expected 265.27968914433745
scalar f7 = f2/f4
display "ac_per_home = " %20.6f f7
* f8 = heat_share; expected 26.112734146760612
scalar f8 = f1/f3*100
display "heat_share = " %20.6f f8
* f9 = ac_share; expected 14.078879532565736
scalar f9 = f2/f3*100
display "ac_share = " %20.6f f9
* f10 = heat_fuels; expected 4.0
quietly summarize value if role == "heat"
scalar f10 = r(N)
display "heat_fuels = " %20.6f f10
