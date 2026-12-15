* Reprint the figures of question q06 of chain 920 from q06.csv (Stata; not run here).
* Is each unit of power cleaner on Christmas Day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q06.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_kg_mwh; expected 295.5224
quietly summarize value if role == "xmas"
assert r(N) == 1
scalar f1 = r(mean)
display "xmas_kg_mwh = " %20.6f f1
* f2 = thu_kg_mwh; expected 354.8695
quietly summarize value if role == "thu"
scalar f2 = r(mean)
display "thu_kg_mwh = " %20.6f f2
* f3 = xmas_vs_thu_pct; expected -16.72364066227162
scalar f3 = (f1/f2-1)*100
display "xmas_vs_thu_pct = " %20.6f f3
