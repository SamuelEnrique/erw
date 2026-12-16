* Reprint the figures of question q727 of chain 920 from q727.csv (Stata; not run here).
* Across the country, has that share of home gas grown or shrunk in ten years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q727.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_share_2014; expected 0.14
quietly summarize value if role == "sh2014"
assert r(N) == 1
scalar f1 = r(mean)
display "us_share_2014 = " %20.6f f1
* f2 = us_share_2024; expected 0.12
quietly summarize value if role == "sh2024"
assert r(N) == 1
scalar f2 = r(mean)
display "us_share_2024 = " %20.6f f2
* f3 = us_for_others_mmcf_2014; expected 733941.0
quietly summarize value if role == "vo2014"
assert r(N) == 1
scalar f3 = r(mean)
display "us_for_others_mmcf_2014 = " %20.6f f3
* f4 = us_for_others_mmcf_2024; expected 532042.0
quietly summarize value if role == "vo2024"
assert r(N) == 1
scalar f4 = r(mean)
display "us_for_others_mmcf_2024 = " %20.6f f4
* f5 = for_others_change_pct; expected -27.508886954128464
scalar f5 = (f4/f3-1)*100
display "for_others_change_pct = " %20.6f f5
