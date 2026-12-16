* Reprint the figures of question q679 of chain 920 from q679.csv (Stata; not run here).
* Did Panama make more electricity in its newest year held than in any year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q679.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_year; expected 2021
quietly summarize value if role == "t"
levelsof label if role == "t" & value == r(max), local(f1) clean
display "top_year = `f1'"
* f2 = total_mwh_2021; expected 13886520.0
quietly summarize value if role == "t2021"
assert r(N) == 1
scalar f2 = r(mean)
display "total_mwh_2021 = " %20.6f f2
* f3 = t20; expected 12767470.0
quietly summarize value if role == "t2020"
assert r(N) == 1
scalar f3 = r(mean)
display "t20 = " %20.6f f3
* f4 = pct_2021_on_2020; expected 8.764853177645993
scalar f4 = (f2/f3-1)*100
display "pct_2021_on_2020 = " %20.6f f4
* f5 = h21; expected 8341900.0
quietly summarize value if role == "h21"
assert r(N) == 1
scalar f5 = r(mean)
display "h21 = " %20.6f f5
* f6 = hydro_share_pct_2021; expected 60.07192586767599
scalar f6 = f5/f2*100
display "hydro_share_pct_2021 = " %20.6f f6
