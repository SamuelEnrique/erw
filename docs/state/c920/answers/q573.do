* Reprint the figures of question q573 of chain 920 from q573.csv (Stata; not run here).
* How much of the electricity Moldova uses does it make itself?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q573.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = production_mwh_2025; expected 1163420.7
quietly summarize value if role == "p2025"
scalar f1 = r(sum)
display "production_mwh_2025 = " %20.6f f1
* f2 = gross_inland_mwh_2025; expected 4111963.1
quietly summarize value if role == "g2025"
scalar f2 = r(sum)
display "gross_inland_mwh_2025 = " %20.6f f2
* f3 = production_share_pct_2025; expected 28.293558860000466
scalar f3 = f1/f2*100
display "production_share_pct_2025 = " %20.6f f3
* f4 = _i2025; expected 3296776.3
quietly summarize value if role == "i2025"
scalar f4 = r(sum)
display "_i2025 = " %20.6f f4
* f5 = imports_share_pct_2025; expected 80.17524038579043
scalar f5 = f4/f2*100
display "imports_share_pct_2025 = " %20.6f f5
* f6 = _o2025; expected 0.0
quietly summarize value if role == "o2025"
scalar f6 = r(sum)
display "_o2025 = " %20.6f f6
* f7 = other_sources_share_pct_2025; expected 0.0
scalar f7 = f6/f2*100
display "other_sources_share_pct_2025 = " %20.6f f7
* f8 = production_mwh_2015; expected 934443.9
quietly summarize value if role == "p2015"
scalar f8 = r(sum)
display "production_mwh_2015 = " %20.6f f8
* f9 = gross_inland_mwh_2015; expected 4256124.9
quietly summarize value if role == "g2015"
scalar f9 = r(sum)
display "gross_inland_mwh_2015 = " %20.6f f9
* f10 = production_share_pct_2015; expected 21.955274385862126
scalar f10 = f8/f9*100
display "production_share_pct_2015 = " %20.6f f10
* f11 = _i2015; expected 17686.9
quietly summarize value if role == "i2015"
scalar f11 = r(sum)
display "_i2015 = " %20.6f f11
* f12 = imports_share_pct_2015; expected 0.4155634624350427
scalar f12 = f11/f9*100
display "imports_share_pct_2015 = " %20.6f f12
* f13 = _o2015; expected 3304108.5
quietly summarize value if role == "o2015"
scalar f13 = r(sum)
display "_o2015 = " %20.6f f13
* f14 = other_sources_share_pct_2015; expected 77.63185004274662
scalar f14 = f13/f9*100
display "other_sources_share_pct_2015 = " %20.6f f14
