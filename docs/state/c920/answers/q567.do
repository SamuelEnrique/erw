* Reprint the figures of question q567 of chain 920 from q567.csv (Stata; not run here).
* Which European country's homes pay the most for electricity, and which the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q567.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = _eu_h; expected 113873225.0
quietly summarize value if role == "eu_space_heating"
scalar f1 = r(sum)
display "_eu_h = " %20.6f f1
* f2 = _eu_t; expected 712357936.0
quietly summarize value if role == "eu_total"
scalar f2 = r(sum)
display "_eu_t = " %20.6f f2
* f3 = eu27_heating_pct; expected 15.985394314467213
scalar f3 = f1/f2*100
display "eu27_heating_pct = " %20.6f f3
