* Reprint the figures of question q490 of chain 920 from q490.csv (Stata; not run here).
* Which country sells Europe the most crude oil now, against 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q490.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_t_2025; expected 455847433.0
quietly summarize value if role == "total_2025"
scalar f1 = r(sum)
display "total_t_2025 = " %20.6f f1
* f2 = ru_t_2025; expected 9219773.0
quietly summarize value if role == "ru_2025"
scalar f2 = r(sum)
display "ru_t_2025 = " %20.6f f2
* f3 = ru_share_pct_2025; expected 2.022556744330729
scalar f3 = f2/f1*100
display "ru_share_pct_2025 = " %20.6f f3
* f4 = us_t_2025; expected 59954665.0
quietly summarize value if role == "us_2025"
scalar f4 = r(sum)
display "us_t_2025 = " %20.6f f4
* f5 = us_share_pct_2025; expected 13.152353322564394
scalar f5 = f4/f1*100
display "us_share_pct_2025 = " %20.6f f5
* f6 = no_t_2025; expected 63430201.0
quietly summarize value if role == "no_2025"
scalar f6 = r(sum)
display "no_t_2025 = " %20.6f f6
* f7 = no_share_pct_2025; expected 13.914787362639377
scalar f7 = f6/f1*100
display "no_share_pct_2025 = " %20.6f f7
* f8 = top_t_2025; expected 63430201.0
quietly summarize value if role == "top_2025"
scalar f8 = r(sum)
display "top_t_2025 = " %20.6f f8
* f9 = top_share_pct_2025; expected 13.914787362639377
scalar f9 = f8/f1*100
display "top_share_pct_2025 = " %20.6f f9
* f10 = top_partner_2025; expected NO
quietly summarize value if role == "top_2025"
levelsof label if role == "top_2025" & value == r(max), local(f10) clean
display "top_partner_2025 = `f10'"
* f11 = total_t_2021; expected 446380750.0
quietly summarize value if role == "total_2021"
scalar f11 = r(sum)
display "total_t_2021 = " %20.6f f11
* f12 = ru_t_2021; expected 112454090.0
quietly summarize value if role == "ru_2021"
scalar f12 = r(sum)
display "ru_t_2021 = " %20.6f f12
* f13 = ru_share_pct_2021; expected 25.192414771470318
scalar f13 = f12/f11*100
display "ru_share_pct_2021 = " %20.6f f13
* f14 = us_t_2021; expected 37453601.0
quietly summarize value if role == "us_2021"
scalar f14 = r(sum)
display "us_t_2021 = " %20.6f f14
* f15 = us_share_pct_2021; expected 8.390505414940048
scalar f15 = f14/f11*100
display "us_share_pct_2021 = " %20.6f f15
* f16 = no_t_2021; expected 43708108.0
quietly summarize value if role == "no_2021"
scalar f16 = r(sum)
display "no_t_2021 = " %20.6f f16
* f17 = no_share_pct_2021; expected 9.791665075162852
scalar f17 = f16/f11*100
display "no_share_pct_2021 = " %20.6f f17
* f18 = top_t_2021; expected 112454090.0
quietly summarize value if role == "top_2021"
scalar f18 = r(sum)
display "top_t_2021 = " %20.6f f18
* f19 = top_share_pct_2021; expected 25.192414771470318
scalar f19 = f18/f11*100
display "top_share_pct_2021 = " %20.6f f19
* f20 = top_partner_2021; expected RU
quietly summarize value if role == "top_2021"
levelsof label if role == "top_2021" & value == r(max), local(f20) clean
display "top_partner_2021 = `f20'"
