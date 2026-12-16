* Reprint the figures of question q251 of chain 920 from q251.csv (Stata; not run here).
* How much of Hawaii's electricity is still made by burning oil, and how much less than ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q251.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = HI_ALL_2016; expected 7442891.72
quietly summarize value if role == "HI_ALL_2016"
scalar f1 = r(sum)
display "HI_ALL_2016 = " %20.6f f1
* f2 = HI_PET_2016; expected 5013511.08
quietly summarize value if role == "HI_PET_2016"
scalar f2 = r(sum)
display "HI_PET_2016 = " %20.6f f2
* f3 = HI_COW_2016; expected 1118133.83
quietly summarize value if role == "HI_COW_2016"
scalar f3 = r(sum)
display "HI_COW_2016 = " %20.6f f3
* f4 = HI_SUN_2016; expected 67544.06
quietly summarize value if role == "HI_SUN_2016"
scalar f4 = r(sum)
display "HI_SUN_2016 = " %20.6f f4
* f5 = HI_DPV_2016; expected 588105.92
quietly summarize value if role == "HI_DPV_2016"
scalar f5 = r(sum)
display "HI_DPV_2016 = " %20.6f f5
* f6 = HI_WND_2016; expected 459501.3
quietly summarize value if role == "HI_WND_2016"
scalar f6 = r(sum)
display "HI_WND_2016 = " %20.6f f6
* f7 = US_ALL_2016; expected 3122179468.35
quietly summarize value if role == "US_ALL_2016"
scalar f7 = r(sum)
display "US_ALL_2016 = " %20.6f f7
* f8 = US_PET_2016; expected 18728950.16
quietly summarize value if role == "US_PET_2016"
scalar f8 = r(sum)
display "US_PET_2016 = " %20.6f f8
* f9 = US_PET_pct_2016; expected 0.5998678279022128
scalar f9 = f8/f7*100
display "US_PET_pct_2016 = " %20.6f f9
* f10 = HI_PET_pct_2016; expected 67.35972077261391
scalar f10 = f2/f1*100
display "HI_PET_pct_2016 = " %20.6f f10
* f11 = HI_ALL_2026; expected 7042865.79
quietly summarize value if role == "HI_ALL_2026"
scalar f11 = r(sum)
display "HI_ALL_2026 = " %20.6f f11
* f12 = HI_PET_2026; expected 5339048.15
quietly summarize value if role == "HI_PET_2026"
scalar f12 = r(sum)
display "HI_PET_2026 = " %20.6f f12
* f13 = HI_SUN_2026; expected 706004.3
quietly summarize value if role == "HI_SUN_2026"
scalar f13 = r(sum)
display "HI_SUN_2026 = " %20.6f f13
* f14 = HI_DPV_2026; expected 1362926.49
quietly summarize value if role == "HI_DPV_2026"
scalar f14 = r(sum)
display "HI_DPV_2026 = " %20.6f f14
* f15 = HI_WND_2026; expected 400292.12
quietly summarize value if role == "HI_WND_2026"
scalar f15 = r(sum)
display "HI_WND_2026 = " %20.6f f15
* f16 = US_ALL_2026; expected 3468022969.23
quietly summarize value if role == "US_ALL_2026"
scalar f16 = r(sum)
display "US_ALL_2026 = " %20.6f f16
* f17 = US_PET_2026; expected 19328239.330000002
quietly summarize value if role == "US_PET_2026"
scalar f17 = r(sum)
display "US_PET_2026 = " %20.6f f17
* f18 = US_PET_pct_2026; expected 0.5573273159229225
scalar f18 = f17/f16*100
display "US_PET_pct_2026 = " %20.6f f18
* f19 = HI_PET_pct_2026; expected 75.80789282653646
scalar f19 = f12/f11*100
display "HI_PET_pct_2026 = " %20.6f f19
