* Reprint the figures of question q572 of chain 920 from q572.csv (Stata; not run here).
* How much of Belgium's electricity came from its nuclear plants this year, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q572.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nuclear_mwh_q1_2026; expected 4470420.4
quietly summarize value if role == "n2026"
scalar f1 = r(sum)
display "nuclear_mwh_q1_2026 = " %20.6f f1
* f2 = load_mwh_q1_2026; expected 22087657.3
quietly summarize value if role == "l2026"
scalar f2 = r(sum)
display "load_mwh_q1_2026 = " %20.6f f2
* f3 = nuclear_share_q1_pct_2026; expected 20.239450201900773
scalar f3 = f1/f2*100
display "nuclear_share_q1_pct_2026 = " %20.6f f3
* f4 = nuclear_hours_q1_2026; expected 2160.0
quietly summarize value if role == "n2026"
scalar f4 = r(N)
display "nuclear_hours_q1_2026 = " %20.6f f4
* f5 = load_hours_q1_2026; expected 2160.0
quietly summarize value if role == "l2026"
scalar f5 = r(N)
display "load_hours_q1_2026 = " %20.6f f5
* f6 = nuclear_mwh_q1_2021; expected 12305475.4
quietly summarize value if role == "n2021"
scalar f6 = r(sum)
display "nuclear_mwh_q1_2021 = " %20.6f f6
* f7 = load_mwh_q1_2021; expected 22439532.1
quietly summarize value if role == "l2021"
scalar f7 = r(sum)
display "load_mwh_q1_2021 = " %20.6f f7
* f8 = nuclear_share_q1_pct_2021; expected 54.83837784656838
scalar f8 = f6/f7*100
display "nuclear_share_q1_pct_2021 = " %20.6f f8
* f9 = nuclear_hours_q1_2021; expected 2160.0
quietly summarize value if role == "n2021"
scalar f9 = r(N)
display "nuclear_hours_q1_2021 = " %20.6f f9
* f10 = load_hours_q1_2021; expected 2160.0
quietly summarize value if role == "l2021"
scalar f10 = r(N)
display "load_hours_q1_2021 = " %20.6f f10
* f11 = nuclear_mwh_year_2025; expected 22627171.9
quietly summarize value if role == "N2025"
scalar f11 = r(sum)
display "nuclear_mwh_year_2025 = " %20.6f f11
* f12 = _load_year_2025; expected 80232663.3
quietly summarize value if role == "L2025"
scalar f12 = r(sum)
display "_load_year_2025 = " %20.6f f12
* f13 = nuclear_share_year_pct_2025; expected 28.20194540394872
scalar f13 = f11/f12*100
display "nuclear_share_year_pct_2025 = " %20.6f f13
* f14 = nuclear_mwh_year_2021; expected 47963440.6
quietly summarize value if role == "N2021"
scalar f14 = r(sum)
display "nuclear_mwh_year_2021 = " %20.6f f14
* f15 = _load_year_2021; expected 84499090.1
quietly summarize value if role == "L2021"
scalar f15 = r(sum)
display "_load_year_2021 = " %20.6f f15
* f16 = nuclear_share_year_pct_2021; expected 56.76207938243824
scalar f16 = f14/f15*100
display "nuclear_share_year_pct_2021 = " %20.6f f16
* f17 = q1_change_pct; expected -63.67129058662779
scalar f17 = (f1/f6-1)*100
display "q1_change_pct = " %20.6f f17
