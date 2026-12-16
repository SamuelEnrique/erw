* Reprint the figures of question q718 of chain 920 from q718.csv (Stata; not run here).
* How many miles of pipeline carry propane and the other gas liquids that heat homes in winter, and where do they run?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q718.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lines; expected 133.0
quietly summarize value if role == "km"
scalar f1 = r(N)
display "lines = " %20.6f f1
* f2 = total_km; expected 57715.4
quietly summarize value if role == "km"
scalar f2 = r(sum)
display "total_km = " %20.6f f2
* f3 = total_miles; expected 35862.68690845463
scalar f3 = f2*0.621371192237334
display "total_miles = " %20.6f f3
* f4 = longest_km; expected 2594.2
quietly summarize value if role == "km"
scalar f4 = r(max)
display "longest_km = " %20.6f f4
* f5 = longest_name; expected TEPPCO
quietly summarize value if role == "km"
levelsof label if role == "km" & value == r(max), local(f5) clean
display "longest_name = `f5'"
