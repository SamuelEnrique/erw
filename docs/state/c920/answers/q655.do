* Reprint the figures of question q655 of chain 920 from q655.csv (Stata; not run here).
* Which EU country added the most wind power capacity in the newest year held, and how do the EU's additions compare with its best year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q655.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_country_2024; expected DE
quietly summarize value if role == "add"
levelsof label if role == "add" & value == r(max), local(f1) clean
display "top_country_2024 = `f1'"
* f2 = top_country_mw_2024; expected 3307.0
quietly summarize value if role == "add"
scalar f2 = r(max)
display "top_country_mw_2024 = " %20.6f f2
* f3 = members_with_both_years; expected 27.0
quietly summarize value if role == "add"
scalar f3 = r(N)
display "members_with_both_years = " %20.6f f3
* f4 = eu_best_year; expected 2022
quietly summarize value if role == "eua"
levelsof label if role == "eua" & value == r(max), local(f4) clean
display "eu_best_year = `f4'"
* f5 = eu_best_mw; expected 15883.258999999991
quietly summarize value if role == "eua"
scalar f5 = r(max)
display "eu_best_mw = " %20.6f f5
* f6 = eu_capacity_mw_2024; expected 231146.179
quietly summarize value if role == "eu24"
assert r(N) == 1
scalar f6 = r(mean)
display "eu_capacity_mw_2024 = " %20.6f f6
