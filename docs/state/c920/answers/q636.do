* Reprint the figures of question q636 of chain 920 from q636.csv (Stata; not run here).
* How much of Poland's electricity came from coal this year, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q636.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c2023; expected 26907933.7
quietly summarize value if role == "coal2023"
scalar f1 = r(sum)
display "c2023 = " %20.6f f1
* f2 = a2023; expected 71553970.6
quietly summarize value if role == "all2023"
scalar f2 = r(sum)
display "a2023 = " %20.6f f2
* f3 = cz_coal_share_pct_2023; expected 37.60508812350939
scalar f3 = f1/f2*100
display "cz_coal_share_pct_2023 = " %20.6f f3
* f4 = cz_coal_twh_2023; expected 26.907933699999997
scalar f4 = f1*1e-06
display "cz_coal_twh_2023 = " %20.6f f4
* f5 = cz_all_twh_2023; expected 71.55397059999999
scalar f5 = f2*1e-06
display "cz_all_twh_2023 = " %20.6f f5
* f6 = c2025; expected 23720295.650000002
quietly summarize value if role == "coal2025"
scalar f6 = r(sum)
display "c2025 = " %20.6f f6
* f7 = a2025; expected 71424463.675
quietly summarize value if role == "all2025"
scalar f7 = r(sum)
display "a2025 = " %20.6f f7
* f8 = cz_coal_share_pct_2025; expected 33.21032378756606
scalar f8 = f6/f7*100
display "cz_coal_share_pct_2025 = " %20.6f f8
* f9 = cz_coal_twh_2025; expected 23.72029565
scalar f9 = f6*1e-06
display "cz_coal_twh_2025 = " %20.6f f9
* f10 = cz_all_twh_2025; expected 71.424463675
scalar f10 = f7*1e-06
display "cz_all_twh_2025 = " %20.6f f10
* f11 = n2025; expected 30285957.975
quietly summarize value if role == "nuc2025"
assert r(N) == 1
scalar f11 = r(mean)
display "n2025 = " %20.6f f11
* f12 = cz_nuclear_share_pct_2025; expected 42.4027796873758
scalar f12 = f11/f7*100
display "cz_nuclear_share_pct_2025 = " %20.6f f12
