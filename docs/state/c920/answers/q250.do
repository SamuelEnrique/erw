* Reprint the figures of question q250 of chain 920 from q250.csv (Stata; not run here).
* What does a kilowatt-hour cost in Puerto Rico, and how much of its power comes from oil?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q250.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pr_usd; expected 1641443000.0
quietly summarize value if role == "pr_usd"
scalar f1 = r(sum)
display "pr_usd = " %20.6f f1
* f2 = pr_mwh; expected 6871934.0
quietly summarize value if role == "pr_mwh"
scalar f2 = r(sum)
display "pr_mwh = " %20.6f f2
* f3 = pr_cus; expected 1387840.0
quietly summarize value if role == "pr_cus"
scalar f3 = r(sum)
display "pr_cus = " %20.6f f3
* f4 = pr_usd_mwh; expected 238.86186916230568
scalar f4 = f1/f2
display "pr_usd_mwh = " %20.6f f4
* f5 = us_mwh; expected 1519150969.1
quietly summarize value if role == "us_mwh"
scalar f5 = r(sum)
display "us_mwh = " %20.6f f5
* f6 = PR_ALL; expected 12536998.66
quietly summarize value if role == "PR_ALL"
scalar f6 = r(sum)
display "PR_ALL = " %20.6f f6
* f7 = PR_PET; expected 3938962.41
quietly summarize value if role == "PR_PET"
scalar f7 = r(sum)
display "PR_PET = " %20.6f f7
* f8 = PR_NG; expected 5863305.6
quietly summarize value if role == "PR_NG"
scalar f8 = r(sum)
display "PR_NG = " %20.6f f8
* f9 = PR_COW; expected 2401660.0
quietly summarize value if role == "PR_COW"
scalar f9 = r(sum)
display "PR_COW = " %20.6f f9
* f10 = PR_SUN; expected 155500.66
quietly summarize value if role == "PR_SUN"
scalar f10 = r(sum)
display "PR_SUN = " %20.6f f10
* f11 = PR_WND; expected 177967.0
quietly summarize value if role == "PR_WND"
scalar f11 = r(sum)
display "PR_WND = " %20.6f f11
* f12 = PR_PET_pct; expected 31.418703286357374
scalar f12 = f7/f6*100
display "PR_PET_pct = " %20.6f f12
* f13 = PR_NG_pct; expected 46.76801648473654
scalar f13 = f8/f6*100
display "PR_NG_pct = " %20.6f f13
* f14 = PR_COW_pct; expected 19.156578580985506
scalar f14 = f9/f6*100
display "PR_COW_pct = " %20.6f f14
* f15 = PR_SUN_pct; expected 1.2403340242520215
scalar f15 = f10/f6*100
display "PR_SUN_pct = " %20.6f f15
* f16 = US_ALL; expected 3468022969.23
quietly summarize value if role == "US_ALL"
scalar f16 = r(sum)
display "US_ALL = " %20.6f f16
* f17 = US_PET; expected 19328239.330000002
quietly summarize value if role == "US_PET"
scalar f17 = r(sum)
display "US_PET = " %20.6f f17
* f18 = US_NG; expected 1428130927.08
quietly summarize value if role == "US_NG"
scalar f18 = r(sum)
display "US_NG = " %20.6f f18
* f19 = US_COW; expected 522893728.67
quietly summarize value if role == "US_COW"
scalar f19 = r(sum)
display "US_COW = " %20.6f f19
* f20 = US_SUN; expected 288377155.65999997
quietly summarize value if role == "US_SUN"
scalar f20 = r(sum)
display "US_SUN = " %20.6f f20
* f21 = US_WND; expected 367014437.03
quietly summarize value if role == "US_WND"
scalar f21 = r(sum)
display "US_WND = " %20.6f f21
* f22 = US_PET_pct; expected 0.5573273159229225
scalar f22 = f17/f16*100
display "US_PET_pct = " %20.6f f22
* f23 = US_NG_pct; expected 41.17997313602238
scalar f23 = f18/f16*100
display "US_NG_pct = " %20.6f f23
* f24 = US_COW_pct; expected 15.077573975413932
scalar f24 = f19/f16*100
display "US_COW_pct = " %20.6f f24
* f25 = US_SUN_pct; expected 8.315318503326635
scalar f25 = f20/f16*100
display "US_SUN_pct = " %20.6f f25
* f26 = HI_ALL; expected 7042865.79
quietly summarize value if role == "HI_ALL"
scalar f26 = r(sum)
display "HI_ALL = " %20.6f f26
* f27 = HI_PET; expected 5339048.15
quietly summarize value if role == "HI_PET"
scalar f27 = r(sum)
display "HI_PET = " %20.6f f27
* f28 = HI_SUN; expected 706004.3
quietly summarize value if role == "HI_SUN"
scalar f28 = r(sum)
display "HI_SUN = " %20.6f f28
* f29 = HI_WND; expected 400292.12
quietly summarize value if role == "HI_WND"
scalar f29 = r(sum)
display "HI_WND = " %20.6f f29
* f30 = HI_PET_pct; expected 75.80789282653646
scalar f30 = f27/f26*100
display "HI_PET_pct = " %20.6f f30
* f31 = HI_SUN_pct; expected 10.024389517722161
scalar f31 = f28/f26*100
display "HI_SUN_pct = " %20.6f f31
