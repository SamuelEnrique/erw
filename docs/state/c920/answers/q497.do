* Reprint the figures of question q497 of chain 920 from q497.csv (Stata; not run here).
* How many American homes buy their electricity from a company other than their utility?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q497.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = part_A_2025; expected 121962043.0
quietly summarize value if role == "part_A_2025"
scalar f1 = r(sum)
display "part_A_2025 = " %20.6f f1
* f2 = part_B_2025; expected 13927016.0
quietly summarize value if role == "part_B_2025"
scalar f2 = r(sum)
display "part_B_2025 = " %20.6f f2
* f3 = part_C_2025; expected 14644612.0
quietly summarize value if role == "part_C_2025"
scalar f3 = r(sum)
display "part_C_2025 = " %20.6f f3
* f4 = part_D_2025; expected 7085894.0
quietly summarize value if role == "part_D_2025"
scalar f4 = r(sum)
display "part_D_2025 = " %20.6f f4
* f5 = sup_homes_2025; expected 21012910.0
quietly summarize value if role == "sup_2025"
scalar f5 = r(sum)
display "sup_homes_2025 = " %20.6f f5
* f6 = all_homes_2025; expected 142974953.0
quietly summarize value if role == "homes_2025"
scalar f6 = r(sum)
display "all_homes_2025 = " %20.6f f6
* f7 = supplier_share_pct_2025; expected 14.696916878860595
scalar f7 = f5/f6*100
display "supplier_share_pct_2025 = " %20.6f f7
* f8 = part_A_2015; expected 114087916.0
quietly summarize value if role == "part_A_2015"
scalar f8 = r(sum)
display "part_A_2015 = " %20.6f f8
* f9 = part_B_2015; expected 10692533.0
quietly summarize value if role == "part_B_2015"
scalar f9 = r(sum)
display "part_B_2015 = " %20.6f f9
* f10 = part_C_2015; expected 10333769.0
quietly summarize value if role == "part_C_2015"
scalar f10 = r(sum)
display "part_C_2015 = " %20.6f f10
* f11 = part_D_2015; expected 5871121.0
quietly summarize value if role == "part_D_2015"
scalar f11 = r(sum)
display "part_D_2015 = " %20.6f f11
* f12 = sup_homes_2015; expected 16563654.0
quietly summarize value if role == "sup_2015"
scalar f12 = r(sum)
display "sup_homes_2015 = " %20.6f f12
* f13 = all_homes_2015; expected 130651570.0
quietly summarize value if role == "homes_2015"
scalar f13 = r(sum)
display "all_homes_2015 = " %20.6f f13
* f14 = supplier_share_pct_2015; expected 12.677730546980797
scalar f14 = f12/f13*100
display "supplier_share_pct_2015 = " %20.6f f14
