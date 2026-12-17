* Reprint the figures of question q514 of chain 920 from q514.csv (Stata; not run here).
* How many ethanol plants does the country have, and in which states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q514.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = plants; expected 189.0
quietly summarize value if role == "cap"
scalar f1 = r(N)
display "plants = " %20.6f f1
* f2 = capacity_mmgal; expected 18439.0
quietly summarize value if role == "cap"
scalar f2 = r(sum)
display "capacity_mmgal = " %20.6f f2
* f3 = ia_plants; expected 42.0
quietly summarize value if role == "st_IA"
scalar f3 = r(N)
display "ia_plants = " %20.6f f3
* f4 = ne_plants; expected 24.0
quietly summarize value if role == "st_NE"
scalar f4 = r(N)
display "ne_plants = " %20.6f f4
* f5 = top_capacity_mmgal; expected 5079.0
quietly summarize value if role == "st_IA"
scalar f5 = r(sum)
display "top_capacity_mmgal = " %20.6f f5
* f6 = top_share_pct; expected 27.54487770486469
scalar f6 = f5/f2*100
display "top_share_pct = " %20.6f f6
