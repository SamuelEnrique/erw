* Reprint the figures of question q584 of chain 920 from q584.csv (Stata; not run here).
* Did the European Union use more or less oil this year than five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q584.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = products_t_2026; expected 215967551.0
quietly summarize value if role == "p2026"
scalar f1 = r(sum)
display "products_t_2026 = " %20.6f f1
* f2 = products_t_2021; expected 212367477.0
quietly summarize value if role == "p2021"
scalar f2 = r(sum)
display "products_t_2021 = " %20.6f f2
* f3 = products_t_2019; expected 242313217.0
quietly summarize value if role == "p2019"
scalar f3 = r(sum)
display "products_t_2019 = " %20.6f f3
* f4 = products_change_pct_vs_2021; expected 1.6952096671563277
scalar f4 = (f1/f2-1)*100
display "products_change_pct_vs_2021 = " %20.6f f4
* f5 = products_change_pct_vs_2019; expected -10.8725666417115
scalar f5 = (f1/f3-1)*100
display "products_change_pct_vs_2019 = " %20.6f f5
