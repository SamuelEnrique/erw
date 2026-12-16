* Reprint the figures of question q405 of chain 920 from q405.csv (Stata; not run here).
* What does a ton of coal cost at the mine, against what the power plant pays for it delivered?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q405.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mine_2015; expected 31.83
quietly summarize value if role == "mine2015"
assert r(N) == 1
scalar f1 = r(mean)
display "mine_2015 = " %20.6f f1
* f2 = mine_2024; expected 52.47
quietly summarize value if role == "mine2024"
assert r(N) == 1
scalar f2 = r(mean)
display "mine_2024 = " %20.6f f2
* f3 = power_2015; expected 42.6
quietly summarize value if role == "pw2015"
assert r(N) == 1
scalar f3 = r(mean)
display "power_2015 = " %20.6f f3
* f4 = power_2024; expected 46.45
quietly summarize value if role == "pw2024"
assert r(N) == 1
scalar f4 = r(mean)
display "power_2024 = " %20.6f f4
* f5 = power_2025; expected 45.85
quietly summarize value if role == "pw2025"
assert r(N) == 1
scalar f5 = r(mean)
display "power_2025 = " %20.6f f5
* f6 = delivered_9_2024; expected 189.68
quietly summarize value if role == "s9"
assert r(N) == 1
scalar f6 = r(mean)
display "delivered_9_2024 = " %20.6f f6
* f7 = delivered_10_2024; expected 78.04
quietly summarize value if role == "s10"
assert r(N) == 1
scalar f7 = r(mean)
display "delivered_10_2024 = " %20.6f f7
* f8 = delivered_8_2024; expected 99.2
quietly summarize value if role == "s8"
assert r(N) == 1
scalar f8 = r(mean)
display "delivered_8_2024 = " %20.6f f8
* f9 = power_vs_mine_2024; expected -11.4732227939775
scalar f9 = (f4/f2-1)*100
display "power_vs_mine_2024 = " %20.6f f9
