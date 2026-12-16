* Reprint the figures of question q525 of chain 920 from q525.csv (Stata; not run here).
* Does Switzerland make enough electricity in winter, or does it buy from its neighbours?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q525.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = national_generation_w2425; expected 34798000.0
quietly summarize value if role == "national_generation_w2425"
scalar f1 = r(sum)
display "national_generation_w2425 = " %20.6f f1
* f2 = national_consumption_w2425; expected 33607000.0
quietly summarize value if role == "national_consumption_w2425"
scalar f2 = r(sum)
display "national_consumption_w2425 = " %20.6f f2
* f3 = imports_w2425; expected 17029000.0
quietly summarize value if role == "imports_w2425"
scalar f3 = r(sum)
display "imports_w2425 = " %20.6f f3
* f4 = exports_w2425; expected 16300000.0
quietly summarize value if role == "exports_w2425"
scalar f4 = r(sum)
display "exports_w2425 = " %20.6f f4
* f5 = gen_over_cons_pct_w2425; expected 103.54390454369626
scalar f5 = f1/f2*100
display "gen_over_cons_pct_w2425 = " %20.6f f5
* f6 = net_imports_w2425; expected 729000.0
scalar f6 = f3-f4
display "net_imports_w2425 = " %20.6f f6
* f7 = national_generation_w2526; expected 29099000.0
quietly summarize value if role == "national_generation_w2526"
scalar f7 = r(sum)
display "national_generation_w2526 = " %20.6f f7
* f8 = national_consumption_w2526; expected 34162000.0
quietly summarize value if role == "national_consumption_w2526"
scalar f8 = r(sum)
display "national_consumption_w2526 = " %20.6f f8
* f9 = imports_w2526; expected 19285000.0
quietly summarize value if role == "imports_w2526"
scalar f9 = r(sum)
display "imports_w2526 = " %20.6f f9
* f10 = exports_w2526; expected 12525000.0
quietly summarize value if role == "exports_w2526"
scalar f10 = r(sum)
display "exports_w2526 = " %20.6f f10
* f11 = gen_over_cons_pct_w2526; expected 85.17943914290733
scalar f11 = f7/f8*100
display "gen_over_cons_pct_w2526 = " %20.6f f11
* f12 = net_imports_w2526; expected 6760000.0
scalar f12 = f9-f10
display "net_imports_w2526 = " %20.6f f12
* f13 = national_generation_s2025; expected 36575000.0
quietly summarize value if role == "national_generation_s2025"
scalar f13 = r(sum)
display "national_generation_s2025 = " %20.6f f13
* f14 = national_consumption_s2025; expected 28503000.0
quietly summarize value if role == "national_consumption_s2025"
scalar f14 = r(sum)
display "national_consumption_s2025 = " %20.6f f14
* f15 = imports_s2025; expected 12518000.0
quietly summarize value if role == "imports_s2025"
scalar f15 = r(sum)
display "imports_s2025 = " %20.6f f15
* f16 = exports_s2025; expected 17127000.0
quietly summarize value if role == "exports_s2025"
scalar f16 = r(sum)
display "exports_s2025 = " %20.6f f16
* f17 = gen_over_cons_pct_s2025; expected 128.31982598322983
scalar f17 = f13/f14*100
display "gen_over_cons_pct_s2025 = " %20.6f f17
* f18 = net_imports_s2025; expected -4609000.0
scalar f18 = f15-f16
display "net_imports_s2025 = " %20.6f f18
