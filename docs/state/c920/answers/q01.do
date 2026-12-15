* Reprint the figures of question q01 of chain 920 from q01.csv (Stata; not run here).
* Does the country use less electricity on Christmas Day than on an ordinary December day, and by how much?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q01.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_mwh; expected 9992574.0
quietly summarize value if role == "xmas"
assert r(N) == 1
scalar f1 = r(mean)
display "xmas_mwh = " %20.6f f1
* f2 = thu_mean_mwh; expected 12153068.666666666
quietly summarize value if role == "thu"
scalar f2 = r(mean)
display "thu_mean_mwh = " %20.6f f2
* f3 = sun_mean_mwh; expected 11762405.666666666
quietly summarize value if role == "sun"
scalar f3 = r(mean)
display "sun_mean_mwh = " %20.6f f3
* f4 = xmas_vs_thu_pct; expected -17.777359166845265
scalar f4 = (f1/f2-1)*100
display "xmas_vs_thu_pct = " %20.6f f4
* f5 = xmas_vs_sun_pct; expected -15.046511035426791
scalar f5 = (f1/f3-1)*100
display "xmas_vs_sun_pct = " %20.6f f5
