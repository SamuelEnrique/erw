* Reprint the figures of question q529 of chain 920 from q529.csv (Stata; not run here).
* Does Estonia still make most of its own electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q529.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = production_2025; expected 5940000.0
quietly summarize value if role == "production_2025"
scalar f1 = r(sum)
display "production_2025 = " %20.6f f1
* f2 = imports_2025; expected 5793000.0
quietly summarize value if role == "imports_2025"
scalar f2 = r(sum)
display "imports_2025 = " %20.6f f2
* f3 = exports_2025; expected 2769000.0
quietly summarize value if role == "exports_2025"
scalar f3 = r(sum)
display "exports_2025 = " %20.6f f3
* f4 = net_imports_2025; expected 3024000.0
scalar f4 = f2-f3
display "net_imports_2025 = " %20.6f f4
* f5 = production_2018; expected 12327000.0
quietly summarize value if role == "production_2018"
scalar f5 = r(sum)
display "production_2018 = " %20.6f f5
* f6 = imports_2018; expected 3053000.0
quietly summarize value if role == "imports_2018"
scalar f6 = r(sum)
display "imports_2018 = " %20.6f f6
* f7 = exports_2018; expected 4950000.0
quietly summarize value if role == "exports_2018"
scalar f7 = r(sum)
display "exports_2018 = " %20.6f f7
* f8 = net_imports_2018; expected -1897000.0
scalar f8 = f6-f7
display "net_imports_2018 = " %20.6f f8
