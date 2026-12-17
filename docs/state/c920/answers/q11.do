* Reprint the figures of question q11 of chain 920 from q11.csv (Stata; not run here).
* What does a gallon of gas cost for the drive home this Christmas, against last Christmas?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q11.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now_usd_gal; expected 3.464
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now_usd_gal = " %20.6f f1
* f2 = xmas2025_usd_gal; expected 2.841
quietly summarize value if role == "xmas25"
assert r(N) == 1
scalar f2 = r(mean)
display "xmas2025_usd_gal = " %20.6f f2
* f3 = yearago_usd_gal; expected 2.94
quietly summarize value if role == "yearago"
assert r(N) == 1
scalar f3 = r(mean)
display "yearago_usd_gal = " %20.6f f3
* f4 = now_minus_xmas2025; expected 0.6229999999999998
scalar f4 = f1-f2
display "now_minus_xmas2025 = " %20.6f f4
* f5 = now_minus_yearago; expected 0.524
scalar f5 = f1-f3
display "now_minus_yearago = " %20.6f f5
