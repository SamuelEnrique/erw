* Reprint the figures of question q699 of chain 920 from q699.csv (Stata; not run here).
* How much electricity did the UK bring in from abroad in the newest quarter held, against a year earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q699.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = net_imports; expected 7615000.0
quietly summarize value if role == "ni1"
assert r(N) == 1
scalar f1 = r(mean)
display "net_imports = " %20.6f f1
* f2 = net_imports_year_before; expected 7382000.0
quietly summarize value if role == "ni0"
assert r(N) == 1
scalar f2 = r(mean)
display "net_imports_year_before = " %20.6f f2
* f3 = pct; expected 3.1563261988621027
scalar f3 = (f1/f2-1)*100
display "pct = " %20.6f f3
* f4 = total_supplied; expected 72162900.0
quietly summarize value if role == "tot1"
assert r(N) == 1
scalar f4 = r(mean)
display "total_supplied = " %20.6f f4
