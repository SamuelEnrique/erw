* Reprint the figures of question q492 of chain 920 from q492.csv (Stata; not run here).
* Is Britain's electricity cleaner than America's now, for each kilowatt-hour?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q492.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = uk_2025; expected 147.25
quietly summarize value if role == "uk_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "uk_2025 = " %20.6f f1
* f2 = uk_2015; expected 337.95
quietly summarize value if role == "uk_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "uk_2015 = " %20.6f f2
* f3 = us48_2025_mean_of_months; expected 344.75445833333333
quietly summarize value if role == "us48"
scalar f3 = r(mean)
display "us48_2025_mean_of_months = " %20.6f f3
* f4 = us_over_uk; expected 2.341286644029428
scalar f4 = f3/f1
display "us_over_uk = " %20.6f f4
