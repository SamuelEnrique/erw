* Reprint the figures of question q325 of chain 920 from q325.csv (Stata; not run here).
* Does road work stop in winter: how much less asphalt does the country use in December than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q325.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kbbl_m01; expected 58784.0
quietly summarize value if role == "m01"
scalar f1 = r(sum)
display "kbbl_m01 = " %20.6f f1
* f2 = kbbl_m02; expected 56828.0
quietly summarize value if role == "m02"
scalar f2 = r(sum)
display "kbbl_m02 = " %20.6f f2
* f3 = kbbl_m03; expected 71147.0
quietly summarize value if role == "m03"
scalar f3 = r(sum)
display "kbbl_m03 = " %20.6f f3
* f4 = kbbl_m04; expected 83635.0
quietly summarize value if role == "m04"
scalar f4 = r(sum)
display "kbbl_m04 = " %20.6f f4
* f5 = kbbl_m05; expected 107996.0
quietly summarize value if role == "m05"
scalar f5 = r(sum)
display "kbbl_m05 = " %20.6f f5
* f6 = kbbl_m06; expected 128963.0
quietly summarize value if role == "m06"
scalar f6 = r(sum)
display "kbbl_m06 = " %20.6f f6
* f7 = kbbl_m07; expected 131844.0
quietly summarize value if role == "m07"
scalar f7 = r(sum)
display "kbbl_m07 = " %20.6f f7
* f8 = kbbl_m08; expected 141231.0
quietly summarize value if role == "m08"
scalar f8 = r(sum)
display "kbbl_m08 = " %20.6f f8
* f9 = kbbl_m09; expected 122808.0
quietly summarize value if role == "m09"
scalar f9 = r(sum)
display "kbbl_m09 = " %20.6f f9
* f10 = kbbl_m10; expected 121734.0
quietly summarize value if role == "m10"
scalar f10 = r(sum)
display "kbbl_m10 = " %20.6f f10
* f11 = kbbl_m11; expected 88361.0
quietly summarize value if role == "m11"
scalar f11 = r(sum)
display "kbbl_m11 = " %20.6f f11
* f12 = kbbl_m12; expected 62417.0
quietly summarize value if role == "m12"
scalar f12 = r(sum)
display "kbbl_m12 = " %20.6f f12
