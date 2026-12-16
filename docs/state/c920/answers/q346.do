* Reprint the figures of question q346 of chain 920 from q346.csv (Stata; not run here).
* How many American homes still heat with wood?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q346.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all; expected 123530000.0
quietly summarize value if role == "all"
assert r(N) == 1
scalar f1 = r(mean)
display "all = " %20.6f f1
* f2 = wood; expected 2250000.0
quietly summarize value if role == "wood"
assert r(N) == 1
scalar f2 = r(mean)
display "wood = " %20.6f f2
* f3 = wood_share; expected 1.8214198980004856
scalar f3 = f2/f1*100
display "wood_share = " %20.6f f3
* f4 = fuels; expected 123460000.0
quietly summarize value if role == "fuel"
scalar f4 = r(sum)
display "fuels = " %20.6f f4
* f5 = top; expected 62710000.0
quietly summarize value if role == "fuel"
scalar f5 = r(max)
display "top = " %20.6f f5
* f6 = top_fuel; expected natural_gas
quietly summarize value if role == "fuel"
levelsof label if role == "fuel" & value == r(max), local(f6) clean
display "top_fuel = `f6'"
