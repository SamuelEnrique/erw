* Reprint the figures of question q467 of chain 920 from q467.csv (Stata; not run here).
* And the grid of the central plains (the Southwest Power Pool)?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q467.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = regdn_2025; expected 3.984170138888889
quietly summarize value if role == "regdn_2025"
scalar f1 = r(mean)
display "regdn_2025 = " %20.6f f1
* f2 = regdn_hours_2025; expected 6624.0
quietly summarize value if role == "regdn_2025"
scalar f2 = r(N)
display "regdn_hours_2025 = " %20.6f f2
* f3 = regdn_2026; expected 3.2883717995169084
quietly summarize value if role == "regdn_2026"
scalar f3 = r(mean)
display "regdn_2026 = " %20.6f f3
* f4 = regdn_hours_2026; expected 6624.0
quietly summarize value if role == "regdn_2026"
scalar f4 = r(N)
display "regdn_hours_2026 = " %20.6f f4
* f5 = regup_2025; expected 14.16925175120773
quietly summarize value if role == "regup_2025"
scalar f5 = r(mean)
display "regup_2025 = " %20.6f f5
* f6 = regup_hours_2025; expected 6624.0
quietly summarize value if role == "regup_2025"
scalar f6 = r(N)
display "regup_hours_2025 = " %20.6f f6
* f7 = regup_2026; expected 14.179828094806762
quietly summarize value if role == "regup_2026"
scalar f7 = r(mean)
display "regup_2026 = " %20.6f f7
* f8 = regup_hours_2026; expected 6624.0
quietly summarize value if role == "regup_2026"
scalar f8 = r(N)
display "regup_hours_2026 = " %20.6f f8
* f9 = spin_2025; expected 6.481757336956522
quietly summarize value if role == "spin_2025"
scalar f9 = r(mean)
display "spin_2025 = " %20.6f f9
* f10 = spin_hours_2025; expected 6624.0
quietly summarize value if role == "spin_2025"
scalar f10 = r(N)
display "spin_hours_2025 = " %20.6f f10
* f11 = spin_2026; expected 5.3571251509661835
quietly summarize value if role == "spin_2026"
scalar f11 = r(mean)
display "spin_2026 = " %20.6f f11
* f12 = spin_hours_2026; expected 6624.0
quietly summarize value if role == "spin_2026"
scalar f12 = r(N)
display "spin_hours_2026 = " %20.6f f12
* f13 = supp_2025; expected 0.9854141002415459
quietly summarize value if role == "supp_2025"
scalar f13 = r(mean)
display "supp_2025 = " %20.6f f13
* f14 = supp_hours_2025; expected 6624.0
quietly summarize value if role == "supp_2025"
scalar f14 = r(N)
display "supp_hours_2025 = " %20.6f f14
* f15 = supp_2026; expected 1.443891470410628
quietly summarize value if role == "supp_2026"
scalar f15 = r(mean)
display "supp_2026 = " %20.6f f15
* f16 = supp_hours_2026; expected 6624.0
quietly summarize value if role == "supp_2026"
scalar f16 = r(N)
display "supp_hours_2026 = " %20.6f f16
* f17 = regup_change; expected 0.07464292246859294
scalar f17 = (f7/f5-1)*100
display "regup_change = " %20.6f f17
* f18 = spin_change; expected -17.35072955567332
scalar f18 = (f11/f9-1)*100
display "spin_change = " %20.6f f18
