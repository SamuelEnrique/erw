* Reprint the figures of question q328 of chain 920 from q328.csv (Stata; not run here).
* Do homes of a co-op spend longer without power than homes of investor-owned utilities?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q328.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_coop; expected 371.0
quietly summarize value if role == "cust_coop"
scalar f1 = r(N)
display "n_coop = " %20.6f f1
* f2 = n_iou; expected 144.0
quietly summarize value if role == "cust_iou"
scalar f2 = r(N)
display "n_iou = " %20.6f f2
* f3 = cust_coop; expected 16202733.1
quietly summarize value if role == "cust_coop"
scalar f3 = r(sum)
display "cust_coop = " %20.6f f3
* f4 = cust_iou; expected 101055243.0
quietly summarize value if role == "cust_iou"
scalar f4 = r(sum)
display "cust_iou = " %20.6f f4
