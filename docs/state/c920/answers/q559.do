* Reprint the figures of question q559 of chain 920 from q559.csv (Stata; not run here).
* How much oil comes from federal land and waters, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q559.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = onshore_bbl_2025; expected 620549906.0
quietly summarize value if role == "onshore_2025"
scalar f1 = r(sum)
display "onshore_bbl_2025 = " %20.6f f1
* f2 = offshore_bbl_2025; expected 713673419.0
quietly summarize value if role == "offshore_2025"
scalar f2 = r(sum)
display "offshore_bbl_2025 = " %20.6f f2
* f3 = federal_bbl_2025; expected 1334223325.0
quietly summarize value if role == "fed_2025"
scalar f3 = r(sum)
display "federal_bbl_2025 = " %20.6f f3
* f4 = onshore_bbl_2015; expected 183791557.0
quietly summarize value if role == "onshore_2015"
scalar f4 = r(sum)
display "onshore_bbl_2015 = " %20.6f f4
* f5 = offshore_bbl_2015; expected 565026980.0
quietly summarize value if role == "offshore_2015"
scalar f5 = r(sum)
display "offshore_bbl_2015 = " %20.6f f5
* f6 = federal_bbl_2015; expected 748818537.0
quietly summarize value if role == "fed_2015"
scalar f6 = r(sum)
display "federal_bbl_2015 = " %20.6f f6
* f7 = change_pct; expected 78.17712290421038
scalar f7 = (f3/f6-1)*100
display "change_pct = " %20.6f f7
* f8 = onshore_change_pct; expected 237.63787419244724
scalar f8 = (f1/f4-1)*100
display "onshore_change_pct = " %20.6f f8
