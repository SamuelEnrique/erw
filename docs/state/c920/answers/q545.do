* Reprint the figures of question q545 of chain 920 from q545.csv (Stata; not run here).
* How many power plants still run mainly on oil, and where are they?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q545.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = oil_plants; expected 878.0
quietly summarize value if role == "oil_mw"
scalar f1 = r(N)
display "oil_plants = " %20.6f f1
* f2 = oil_mw; expected 35585.0
quietly summarize value if role == "oil_mw"
scalar f2 = r(sum)
display "oil_mw = " %20.6f f2
* f3 = oil_gen_mwh; expected 23216289.593
quietly summarize value if role == "oil_gen"
scalar f3 = r(sum)
display "oil_gen_mwh = " %20.6f f3
* f4 = all_mw; expected 1303568.8
quietly summarize value if role == "all_mw"
scalar f4 = r(sum)
display "all_mw = " %20.6f f4
* f5 = all_gen; expected 4190970937.357
quietly summarize value if role == "all_gen"
scalar f5 = r(sum)
display "all_gen = " %20.6f f5
* f6 = oil_share_of_mw_pct; expected 2.7298137236791797
scalar f6 = f2/f4*100
display "oil_share_of_mw_pct = " %20.6f f6
* f7 = oil_share_of_gen_pct; expected 0.5539596895329738
scalar f7 = f3/f5*100
display "oil_share_of_gen_pct = " %20.6f f7
