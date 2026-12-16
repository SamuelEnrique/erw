* Reprint the figures of question q692 of chain 920 from q692.csv (Stata; not run here).
* How much reserve power did the central plains' grid buy in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q692.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rampdn_2025; expected 3656604.0
quietly summarize value if role == "rampdn_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "rampdn_2025 = " %20.6f f1
* f2 = rampdn_2026; expected 3999733.0
quietly summarize value if role == "rampdn_2026"
assert r(N) == 1
scalar f2 = r(mean)
display "rampdn_2026 = " %20.6f f2
* f3 = rampup_2025; expected 3821056.0
quietly summarize value if role == "rampup_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "rampup_2025 = " %20.6f f3
* f4 = rampup_2026; expected 4161959.0
quietly summarize value if role == "rampup_2026"
assert r(N) == 1
scalar f4 = r(mean)
display "rampup_2026 = " %20.6f f4
* f5 = regdn_2025; expected 2914020.0
quietly summarize value if role == "regdn_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "regdn_2025 = " %20.6f f5
* f6 = regdn_2026; expected 3123782.0
quietly summarize value if role == "regdn_2026"
assert r(N) == 1
scalar f6 = r(mean)
display "regdn_2026 = " %20.6f f6
* f7 = regup_2025; expected 3289896.0
quietly summarize value if role == "regup_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "regup_2025 = " %20.6f f7
* f8 = regup_2026; expected 3224945.0
quietly summarize value if role == "regup_2026"
assert r(N) == 1
scalar f8 = r(mean)
display "regup_2026 = " %20.6f f8
* f9 = spin_2025; expected 4428455.0
quietly summarize value if role == "spin_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "spin_2025 = " %20.6f f9
* f10 = spin_2026; expected 4519293.0
quietly summarize value if role == "spin_2026"
assert r(N) == 1
scalar f10 = r(mean)
display "spin_2026 = " %20.6f f10
* f11 = supp_2025; expected 4706668.0
quietly summarize value if role == "supp_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "supp_2025 = " %20.6f f11
* f12 = supp_2026; expected 4640988.0
quietly summarize value if role == "supp_2026"
assert r(N) == 1
scalar f12 = r(mean)
display "supp_2026 = " %20.6f f12
* f13 = uncup_2025; expected 5425772.0
quietly summarize value if role == "uncup_2025"
assert r(N) == 1
scalar f13 = r(mean)
display "uncup_2025 = " %20.6f f13
* f14 = uncup_2026; expected 6179549.0
quietly summarize value if role == "uncup_2026"
assert r(N) == 1
scalar f14 = r(mean)
display "uncup_2026 = " %20.6f f14
* f15 = total_2025; expected 28242471.0
quietly summarize value if role == "all_2025"
scalar f15 = r(sum)
display "total_2025 = " %20.6f f15
* f16 = total_2026; expected 29850249.0
quietly summarize value if role == "all_2026"
scalar f16 = r(sum)
display "total_2026 = " %20.6f f16
* f17 = total_pct; expected 5.692766755430156
scalar f17 = (f16/f15-1)*100
display "total_pct = " %20.6f f17
