* Reprint the figures of question q489 of chain 920 from q489.csv (Stata; not run here).
* How much oil comes from under the Gulf of Mexico now, against ten years ago?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q489.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gulf_kbbl_2025; expected 710965.735
quietly summarize value if role == "gulf_2025"
scalar f1 = r(sum)
display "gulf_kbbl_2025 = " %20.6f f1
* f2 = gulf_kbbl_2015; expected 553176.545
quietly summarize value if role == "gulf_2015"
scalar f2 = r(sum)
display "gulf_kbbl_2015 = " %20.6f f2
* f3 = us_kbbl_2025; expected 4986606.0
quietly summarize value if role == "us_2025"
scalar f3 = r(sum)
display "us_kbbl_2025 = " %20.6f f3
* f4 = us_kbbl_2015; expected 3443219.0
quietly summarize value if role == "us_2015"
scalar f4 = r(sum)
display "us_kbbl_2015 = " %20.6f f4
* f5 = gulf_share_pct_2025; expected 14.257507711657988
scalar f5 = f1/f3*100
display "gulf_share_pct_2025 = " %20.6f f5
* f6 = gulf_share_pct_2015; expected 16.065679964010425
scalar f6 = f2/f4*100
display "gulf_share_pct_2015 = " %20.6f f6
