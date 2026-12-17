* Reprint the figures of question q487 of chain 920 from q487.csv (Stata; not run here).
* Which state digs the most coal, and what share of the country's coal is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q487.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_tons_2024; expected 511955947.0
quietly summarize value if role == "st_2024"
scalar f1 = r(sum)
display "us_tons_2024 = " %20.6f f1
* f2 = wy_tons_2024; expected 190730914.0
quietly summarize value if role == "wy_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "wy_tons_2024 = " %20.6f f2
* f3 = wv_tons_2024; expected 79532981.0
quietly summarize value if role == "wv_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "wv_tons_2024 = " %20.6f f3
* f4 = ky_tons_2024; expected 24308599.0
quietly summarize value if role == "ky_2024"
assert r(N) == 1
scalar f4 = r(mean)
display "ky_tons_2024 = " %20.6f f4
* f5 = wy_share_pct_2024; expected 37.255337127668916
scalar f5 = f2/f1*100
display "wy_share_pct_2024 = " %20.6f f5
* f6 = top_2024; expected WY
quietly summarize value if role == "st_2024"
levelsof label if role == "st_2024" & value == r(max), local(f6) clean
display "top_2024 = `f6'"
* f7 = us_row_tons_2024; expected 512540324.0
quietly summarize value if role == "usrow_2024"
assert r(N) == 1
scalar f7 = r(mean)
display "us_row_tons_2024 = " %20.6f f7
* f8 = us_tons_2001; expected 1125934920.0
quietly summarize value if role == "st_2001"
scalar f8 = r(sum)
display "us_tons_2001 = " %20.6f f8
* f9 = wy_tons_2001; expected 368749172.0
quietly summarize value if role == "wy_2001"
assert r(N) == 1
scalar f9 = r(mean)
display "wy_tons_2001 = " %20.6f f9
* f10 = wv_tons_2001; expected 162415815.0
quietly summarize value if role == "wv_2001"
assert r(N) == 1
scalar f10 = r(mean)
display "wv_tons_2001 = " %20.6f f10
* f11 = ky_tons_2001; expected 133834374.0
quietly summarize value if role == "ky_2001"
assert r(N) == 1
scalar f11 = r(mean)
display "ky_tons_2001 = " %20.6f f11
* f12 = wy_share_pct_2001; expected 32.75048721288438
scalar f12 = f9/f8*100
display "wy_share_pct_2001 = " %20.6f f12
* f13 = top_2001; expected WY
quietly summarize value if role == "st_2001"
levelsof label if role == "st_2001" & value == r(max), local(f13) clean
display "top_2001 = `f13'"
* f14 = us_row_tons_2001; expected 1127688806.0
quietly summarize value if role == "usrow_2001"
assert r(N) == 1
scalar f14 = r(mean)
display "us_row_tons_2001 = " %20.6f f14
