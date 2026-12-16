* Reprint the figures of question q519 of chain 920 from q519.csv (Stata; not run here).
* How many people work for companies that build power lines and power plants, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q519.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = census_cbp_2362_2023; expected 716082.0
quietly summarize value if role == "census_cbp_2362_2023"
scalar f1 = r(sum)
display "census_cbp_2362_2023 = " %20.6f f1
* f2 = census_cbp_2362_2018; expected 671149.0
quietly summarize value if role == "census_cbp_2362_2018"
scalar f2 = r(sum)
display "census_cbp_2362_2018 = " %20.6f f2
* f3 = census_cbp_238_2023; expected 4986759.0
quietly summarize value if role == "census_cbp_238_2023"
scalar f3 = r(sum)
display "census_cbp_238_2023 = " %20.6f f3
* f4 = census_cbp_238_2018; expected 4423714.0
quietly summarize value if role == "census_cbp_238_2018"
scalar f4 = r(sum)
display "census_cbp_238_2018 = " %20.6f f4
* f5 = change_238; expected 12.727879786080209
scalar f5 = (f3/f4-1)*100
display "change_238 = " %20.6f f5
* f6 = change_2362; expected 6.694936593811507
scalar f6 = (f1/f2-1)*100
display "change_2362 = " %20.6f f6
