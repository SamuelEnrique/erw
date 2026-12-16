* Reprint the figures of question q576 of chain 920 from q576.csv (Stata; not run here).
* Which oil field sends the most crude oil to the European Union?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q576.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_kbbl_2025; expected 435433.05
quietly summarize value if role == "top2025"
scalar f1 = r(sum)
display "top_kbbl_2025 = " %20.6f f1
* f2 = second_kbbl_2025; expected 386056.904
quietly summarize value if role == "sec2025"
scalar f2 = r(sum)
display "second_kbbl_2025 = " %20.6f f2
* f3 = total_kbbl_2025; expected 3703240.816
quietly summarize value if role == "tot2025"
scalar f3 = r(sum)
display "total_kbbl_2025 = " %20.6f f3
* f4 = top_share_pct_2025; expected 11.758161881309313
scalar f4 = f1/f3*100
display "top_share_pct_2025 = " %20.6f f4
* f5 = _un2025; expected 238444.752
quietly summarize value if role == "un2025"
scalar f5 = r(sum)
display "_un2025 = " %20.6f f5
* f6 = unnamed_share_pct_2025; expected 6.4388130247914175
scalar f6 = f5/f3*100
display "unnamed_share_pct_2025 = " %20.6f f6
* f7 = top_kbbl_2021; expected 396161.032
quietly summarize value if role == "top2021"
scalar f7 = r(sum)
display "top_kbbl_2021 = " %20.6f f7
* f8 = second_kbbl_2021; expected 219591.24599999998
quietly summarize value if role == "sec2021"
scalar f8 = r(sum)
display "second_kbbl_2021 = " %20.6f f8
* f9 = total_kbbl_2021; expected 2976820.202
quietly summarize value if role == "tot2021"
scalar f9 = r(sum)
display "total_kbbl_2021 = " %20.6f f9
* f10 = top_share_pct_2021; expected 13.30819482257733
scalar f10 = f7/f9*100
display "top_share_pct_2021 = " %20.6f f10
* f11 = _un2021; expected 651257.769
quietly summarize value if role == "un2021"
scalar f11 = r(sum)
display "_un2021 = " %20.6f f11
* f12 = unnamed_share_pct_2021; expected 21.877631996801398
scalar f12 = f11/f9*100
display "unnamed_share_pct_2021 = " %20.6f f12
* f13 = months_2025; expected 12.0
quietly summarize value if role == "tot2025"
scalar f13 = r(N)
display "months_2025 = " %20.6f f13
* f14 = months_2021; expected 11.0
quietly summarize value if role == "tot2021"
scalar f14 = r(N)
display "months_2021 = " %20.6f f14
* f15 = top_kbbl_2025_months_of_2021; expected 401409.99
quietly summarize value if role == "top2025m"
scalar f15 = r(sum)
display "top_kbbl_2025_months_of_2021 = " %20.6f f15
* f16 = total_kbbl_2025_months_of_2021; expected 3389933.769
quietly summarize value if role == "tot2025m"
scalar f16 = r(sum)
display "total_kbbl_2025_months_of_2021 = " %20.6f f16
* f17 = top_share_pct_2025_months_of_2021; expected 11.841233999046901
scalar f17 = f15/f16*100
display "top_share_pct_2025_months_of_2021 = " %20.6f f17
