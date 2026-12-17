* Reprint the figures of question q738 of chain 920 from q738.csv (Stata; not run here).
* Which region does the government's 2026 outlook expect to add the most electricity use by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q738.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_2025_mwh; expected 4069278076.0
quietly summarize value if role == "us2025"
assert r(N) == 1
scalar f1 = r(mean)
display "us_2025_mwh = " %20.6f f1
* f2 = us_2030_mwh; expected 4290362305.0
quietly summarize value if role == "us2030"
assert r(N) == 1
scalar f2 = r(mean)
display "us_2030_mwh = " %20.6f f2
* f3 = us_growth_pct; expected 5.433008628825897
scalar f3 = (f2/f1-1)*100
display "us_growth_pct = " %20.6f f3
* f4 = regions; expected 25.0
quietly summarize value if role == "r2025"
scalar f4 = r(N)
display "regions = " %20.6f f4
