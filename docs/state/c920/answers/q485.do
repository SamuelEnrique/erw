* Reprint the figures of question q485 of chain 920 from q485.csv (Stata; not run here).
* How much of America's oil and gas comes from federal land and water?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q485.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = onrr_oil_bbl_2025; expected 1426547888.0
quietly summarize value if role == "onrr_2025"
scalar f1 = r(sum)
display "onrr_oil_bbl_2025 = " %20.6f f1
* f2 = off_bbl_2025; expected 715820770.0
quietly summarize value if role == "off_2025"
scalar f2 = r(sum)
display "off_bbl_2025 = " %20.6f f2
* f3 = us_kbbl_2025; expected 4986606.0
quietly summarize value if role == "us_2025"
scalar f3 = r(sum)
display "us_kbbl_2025 = " %20.6f f3
* f4 = us_oil_bbl_2025; expected 4986606000.0
scalar f4 = f3*1000
display "us_oil_bbl_2025 = " %20.6f f4
* f5 = share_pct_2025; expected 28.60759177685183
scalar f5 = f1/f4*100
display "share_pct_2025 = " %20.6f f5
* f6 = offshore_share_pct_2025; expected 14.354869223676383
scalar f6 = f2/f4*100
display "offshore_share_pct_2025 = " %20.6f f6
* f7 = onrr_oil_bbl_2015; expected 812868846.0
quietly summarize value if role == "onrr_2015"
scalar f7 = r(sum)
display "onrr_oil_bbl_2015 = " %20.6f f7
* f8 = off_bbl_2015; expected 565026978.0
quietly summarize value if role == "off_2015"
scalar f8 = r(sum)
display "off_bbl_2015 = " %20.6f f8
* f9 = us_kbbl_2015; expected 3443219.0
quietly summarize value if role == "us_2015"
scalar f9 = r(sum)
display "us_kbbl_2015 = " %20.6f f9
* f10 = us_oil_bbl_2015; expected 3443219000.0
scalar f10 = f9*1000
display "us_oil_bbl_2015 = " %20.6f f10
* f11 = share_pct_2015; expected 23.607817161789594
scalar f11 = f7/f10*100
display "share_pct_2015 = " %20.6f f11
* f12 = offshore_share_pct_2015; expected 16.409847238877344
scalar f12 = f8/f10*100
display "offshore_share_pct_2015 = " %20.6f f12
