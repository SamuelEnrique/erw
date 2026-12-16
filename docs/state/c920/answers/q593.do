* Reprint the figures of question q593 of chain 920 from q593.csv (Stata; not run here).
* How much of the electricity Botswana uses does it make itself?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q593.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = generation_mwh_2025; expected 2515250.0
quietly summarize value if role == "gen_2025"
scalar f1 = r(sum)
display "generation_mwh_2025 = " %20.6f f1
* f2 = imports_mwh_2025; expected 1863853.0
quietly summarize value if role == "imp_2025"
scalar f2 = r(sum)
display "imports_mwh_2025 = " %20.6f f2
* f3 = supply_mwh_2025; expected 4379103.0
quietly summarize value if role == "both_2025"
scalar f3 = r(sum)
display "supply_mwh_2025 = " %20.6f f3
* f4 = own_share_pct_2025; expected 57.437561984726095
scalar f4 = f1/f3*100
display "own_share_pct_2025 = " %20.6f f4
* f5 = generation_mwh_2016; expected 2374202.0
quietly summarize value if role == "gen_2016"
scalar f5 = r(sum)
display "generation_mwh_2016 = " %20.6f f5
* f6 = imports_mwh_2016; expected 1554486.0
quietly summarize value if role == "imp_2016"
scalar f6 = r(sum)
display "imports_mwh_2016 = " %20.6f f6
* f7 = supply_mwh_2016; expected 3928688.0
quietly summarize value if role == "both_2016"
scalar f7 = r(sum)
display "supply_mwh_2016 = " %20.6f f7
* f8 = own_share_pct_2016; expected 60.432439531976065
scalar f8 = f5/f7*100
display "own_share_pct_2016 = " %20.6f f8
* f9 = generation_mwh_2026h; expected 1896425.0
quietly summarize value if role == "gen_2026h"
scalar f9 = r(sum)
display "generation_mwh_2026h = " %20.6f f9
* f10 = imports_mwh_2026h; expected 403496.0
quietly summarize value if role == "imp_2026h"
scalar f10 = r(sum)
display "imports_mwh_2026h = " %20.6f f10
* f11 = supply_mwh_2026h; expected 2299921.0
quietly summarize value if role == "both_2026h"
scalar f11 = r(sum)
display "supply_mwh_2026h = " %20.6f f11
* f12 = own_share_pct_2026h; expected 82.45609305710934
scalar f12 = f9/f11*100
display "own_share_pct_2026h = " %20.6f f12
* f13 = generation_mwh_2025h; expected 1157225.0
quietly summarize value if role == "gen_2025h"
scalar f13 = r(sum)
display "generation_mwh_2025h = " %20.6f f13
* f14 = imports_mwh_2025h; expected 1029220.0
quietly summarize value if role == "imp_2025h"
scalar f14 = r(sum)
display "imports_mwh_2025h = " %20.6f f14
* f15 = supply_mwh_2025h; expected 2186445.0
quietly summarize value if role == "both_2025h"
scalar f15 = r(sum)
display "supply_mwh_2025h = " %20.6f f15
* f16 = own_share_pct_2025h; expected 52.92724033762569
scalar f16 = f13/f15*100
display "own_share_pct_2025h = " %20.6f f16
