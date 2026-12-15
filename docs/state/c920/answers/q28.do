* Reprint the figures of question q28 of chain 920 from q28.csv (Stata; not run here).
* How many power plants were switched on this year, and how many closed?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q28.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = units_on26; expected 656.0
quietly summarize value if role == "on26"
scalar f1 = r(N)
display "units_on26 = " %20.6f f1
* f2 = mw_on26; expected 47033.2
quietly summarize value if role == "on26"
scalar f2 = r(sum)
display "mw_on26 = " %20.6f f2
* f3 = units_on25; expected 778.0
quietly summarize value if role == "on25"
scalar f3 = r(N)
display "units_on25 = " %20.6f f3
* f4 = mw_on25; expected 41091.1
quietly summarize value if role == "on25"
scalar f4 = r(sum)
display "mw_on25 = " %20.6f f4
* f5 = units_off26; expected 56.0
quietly summarize value if role == "off26"
scalar f5 = r(N)
display "units_off26 = " %20.6f f5
* f6 = mw_off26; expected 2233.8
quietly summarize value if role == "off26"
scalar f6 = r(sum)
display "mw_off26 = " %20.6f f6
* f7 = mw_on_per_off; expected 21.05524218819948
scalar f7 = f2/f6
display "mw_on_per_off = " %20.6f f7
