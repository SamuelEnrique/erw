* Reprint the figures of question q332 of chain 920 from q332.csv (Stata; not run here).
* How much natural gas do the pipelines burn just to move the country's gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q332.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total; expected 33515700.0
quietly summarize value if role == "total"
scalar f1 = r(sum)
display "total = " %20.6f f1
* f2 = residential; expected 4842571.0
quietly summarize value if role == "residential"
scalar f2 = r(sum)
display "residential = " %20.6f f2
* f3 = commercial; expected 3605656.0
quietly summarize value if role == "commercial"
scalar f3 = r(sum)
display "commercial = " %20.6f f3
* f4 = industrial; expected 8626093.0
quietly summarize value if role == "industrial"
scalar f4 = r(sum)
display "industrial = " %20.6f f4
* f5 = electric_power; expected 13054265.0
quietly summarize value if role == "electric_power"
scalar f5 = r(sum)
display "electric_power = " %20.6f f5
* f6 = a; expected 28673129.0
scalar f6 = f1-f2
display "a = " %20.6f f6
* f7 = b; expected 25067473.0
scalar f7 = f6-f3
display "b = " %20.6f f7
* f8 = c; expected 16441380.0
scalar f8 = f7-f4
display "c = " %20.6f f8
* f9 = rest; expected 3387115.0
scalar f9 = f8-f5
display "rest = " %20.6f f9
* f10 = rest_share; expected 10.106054774329642
scalar f10 = f9/f1*100
display "rest_share = " %20.6f f10
* f11 = rest_vs_res; expected 69.94456044113757
scalar f11 = f9/f2*100
display "rest_vs_res = " %20.6f f11
